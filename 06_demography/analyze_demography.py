import pandas as pd
import numpy as np

PY = "C:/Users/10086185/AppData/Local/KiloDesktop/app-1.0.0/resources/bridge/python/python.exe"

# ---------- Load ----------
birth_state = pd.read_csv("data/birth_state.csv")
birth_nat = pd.read_csv("data/birth.csv")
pop_state = pd.read_csv("data/population_state.csv")
marriages = pd.read_csv("data/marriages.csv")
marriages_state = pd.read_csv("data/marriages_state.csv")

birth_state["date"] = pd.to_datetime(birth_state["date"])
birth_nat["date"] = pd.to_datetime(birth_nat["date"])
pop_state["date"] = pd.to_datetime(pop_state["date"])
marriages["date"] = pd.to_datetime(marriages["date"])
marriages_state["date"] = pd.to_datetime(marriages_state["date"])

lines = []
lines.append("# Topic 6: Births, Marriages & Demography in Malaysia")
lines.append("")
lines.append("Datasets: JPN/DOSM Annual Live Births by State (birth_state.csv, 2000-2025), DOSM Population Table: States (population_state.csv, 1970-2026), DOSM Annual Marriages (marriages.csv/marriages_state.csv, 2017-2024), BNM household credit context (Financial Stability Review 2H 2025).")
lines.append("")

# ---------- National birth trend ----------
latest_birth_year = int(birth_nat["date"].dt.year.max())
first_birth_year = int(birth_nat["date"].dt.year.min())
latest_row = birth_nat[birth_nat["date"].dt.year == latest_birth_year].iloc[0]
first_row = birth_nat[birth_nat["date"].dt.year == first_birth_year].iloc[0]
lines.append("## 1. National live births (JPN/DOSM), annual")
lines.append(f"- Period: {first_birth_year}-{latest_birth_year}")
lines.append(f"- {first_birth_year}: {int(first_row['abs']):,} live births, crude birth rate {first_row['rate']:.1f} per 1,000 population")
lines.append(f"- {latest_birth_year}: {int(latest_row['abs']):,} live births, crude birth rate {latest_row['rate']:.1f} per 1,000 population")
chg = (latest_row["abs"] - first_row["abs"]) / first_row["abs"] * 100
lines.append(f"- Change {first_birth_year} to {latest_birth_year}: {chg:+.1f}% ({int(latest_row['abs']-first_row['abs']):+,} fewer births)")
# peak year
peak = birth_nat.loc[birth_nat["abs"].idxmax()]
trough = birth_nat.loc[birth_nat["abs"].idxmin()]
lines.append(f"- Peak: {int(peak['date'].year)} with {int(peak['abs']):,} births (CBR {peak['rate']:.1f})")
lines.append(f"- Low:  {int(trough['date'].year)} with {int(trough['abs']):,} births (CBR {trough['rate']:.1f})")
lines.append("")

# ---------- Births by state latest year ----------
bs = birth_state[birth_state["date"].dt.year == latest_birth_year].copy()
bs = bs.sort_values("abs", ascending=False)
lines.append(f"## 2. Live births by state, {latest_birth_year} (JPN/DOSM)")
for _, r in bs.iterrows():
    lines.append(f"- {r['state']:<20}: {int(r['abs']):>6,} births, CBR {r['rate']:.1f}/1,000")
top_state = bs.iloc[0]
bot_state = bs.iloc[-1]
lines.append(f"- Highest: {top_state['state']} ({int(top_state['abs']):,} births); Lowest: {bot_state['state']} ({int(bot_state['abs']):,} births)")
lines.append(f"- Top-3 states ({', '.join(bs.head(3)['state'])}) account for {bs.head(3)['abs'].sum()/bs['abs'].sum()*100:.1f}% of national births")
lines.append("")

# ---------- Population by state latest year ----------
pop_latest_year = int(pop_state["date"].dt.year.max())
pop_tot = pop_state[
    (pop_state["date"].dt.year == pop_latest_year)
    & (pop_state["sex"] == "both")
    & (pop_state["age"] == "overall")
    & (pop_state["ethnicity"] == "overall")
][["state", "population"]].copy()
pop_tot.columns = ["state", "pop_k"]
pop_tot["pop"] = pop_tot["pop_k"] * 1000
lines.append(f"## 3. Population by state, {pop_latest_year} (DOSM, '000)")
for _, r in pop_tot.sort_values("pop_k", ascending=False).iterrows():
    lines.append(f"- {r['state']:<20}: {r['pop_k']:>9,.1f} thousand ({r['pop']:,.0f})")
malaysia_pop = pop_tot["pop"].sum()
lines.append(f"- Malaysia total: {malaysia_pop:,.0f} ({pop_tot['pop_k'].sum():,.1f} thousand)")
lines.append("")

# ---------- Births per capita by state (births / population) ----------
m = bs.merge(pop_tot[["state", "pop"]], on="state", how="inner")
m["births_per_1000_pop"] = m["abs"] / m["pop"] * 1000
m = m.sort_values("births_per_1000_pop", ascending=False)
lines.append(f"## 4. Births per 1,000 population by state, {latest_birth_year} (computed: JPN births / DOSM population)")
for _, r in m.iterrows():
    lines.append(f"- {r['state']:<20}: {r['births_per_1000_pop']:5.1f} births per 1,000 pop ({int(r['abs']):,} births / {r['pop']/1000:,.1f}k pop)")
lines.append(f"- Highest fertility pressure: {m.iloc[0]['state']} ({m.iloc[0]['births_per_1000_pop']:.1f}/1,000); Lowest: {m.iloc[-1]['state']} ({m.iloc[-1]['births_per_1000_pop']:.1f}/1,000)")
lines.append("")

# ---------- Crude birth rate vs computed ----------
lines.append("## 5. Reported CBR vs computed births/population, latest year (comparison)")
cmpdf = m[["state", "rate", "births_per_1000_pop"]].copy()
cmpdf["diff"] = cmpdf["births_per_1000_pop"] - cmpdf["rate"]
cmpdf = cmpdf.sort_values("diff", ascending=False)
for _, r in cmpdf.iterrows():
    lines.append(f"- {r['state']:<20}: reported CBR {r['rate']:5.1f} vs computed {r['births_per_1000_pop']:5.1f}/1,000 (gap {r['diff']:+.1f})")
lines.append("")

# ---------- Marriages ----------
marr_latest = int(marriages["date"].dt.year.max())
marr_latest_row = marriages[marriages["date"].dt.year == marr_latest]
marr_female = marr_latest_row[marr_latest_row["sex"] == "female"].iloc[0]
lines.append("## 6. Marriages (DOSM), annual")
lines.append(f"- Period: 2017-{marr_latest}")
lines.append(f"- {marr_latest}: {int(marr_female['abs']):,} marriages (female basis), general marriage rate {marr_female['rate']:.2f} per 1,000 unmarried population")
# trend
marr_both = marriages[marriages["sex"] == "female"].groupby(marriages["date"].dt.year)["abs"].sum()
first_m = int(marr_both.index.min()); last_m = int(marr_both.index.max())
lines.append(f"- {first_m}: {int(marr_both.iloc[0]):,} marriages -> {last_m}: {int(marr_both.iloc[-1]):,} marriages ({(marr_both.iloc[-1]/marr_both.iloc[0]-1)*100:+.1f}%)")
lines.append("")

ms_latest = marriages_state[marriages_state["date"].dt.year == marr_latest]
ms_f = ms_latest[ms_latest["sex"] == "female"].sort_values("abs", ascending=False)
lines.append(f"## 7. Marriages by state, {marr_latest} (female registrations)")
for _, r in ms_f.head(8).iterrows():
    lines.append(f"- {r['state']:<20}: {int(r['abs']):>5,} marriages, rate {r['rate']:.1f}/1,000 unmarried")
lines.append("")

# ---------- BNM household credit context ----------
lines.append("## 8. Household credit context (BNM, Financial Stability Review 2H 2025)")
lines.append("- Total household debt (Dec 2025): RM 1,716 billion, annual growth 5.6% (pre-pandemic 2015-19 average: 5.6%)")
lines.append("- Composition of household debt (Dec 2025): Residential properties 61.2%, Cars 13.9%, Personal financing ~12.0%, Non-residential properties ~5.1%, Credit cards ~3.0%, Securities ~1.1%, Others ~3.6%")
lines.append("- Household debt-to-GDP (banking system, Dec 2025): ~84.8% of GDP; total debt-to-GDP ~181.2%; financial assets-to-GDP ~69.9%")
lines.append("- Median debt-service ratio of borrowers with outstanding loans: ~33% (Dec 2025); loan impairment ratio stable at 1.0%")
lines.append("- Household loan growth sustained at 5.3% (2Q 2026) amid stable disbursements and approval rates (BNM Quarterly Bulletin Q3 2026)")
lines.append("")

# ---------- Synthesis ----------
lines.append("## 9. Cross-dataset insights")
lines.append("- Malaysia's crude birth rate has fallen from 22.9/1,000 (2000) to 11.6/1,000 (2025), while annual births have declined 26.3% from the 537,853 peak in 2000 to 396,175 in 2025, signalling a sustained fertility decline.")
lines.append("- Births are concentrated in the more populous, more urbanised states (Selangor, Johor, Sabah, Sarawak), but CBR is highest in less-developed states, indicating a demographic divide.")
lines.append("- Household credit (BNM) is large and growing (RM1,716bn, ~85% debt-to-GDP), dominated by housing (61.2%) and car loans (13.9%) -- credit demand is closely tied to household formation, which is driven by marriage and birth trends.")
lines.append("- With marriages declining slightly (192,545 in 2024 to 191,089 in 2025, DOSM release) and births falling, long-term household credit growth faces a demographic headwind despite stable debt-servicing capacity (DSR ~33%).")

print("\n".join(lines))
with open("topic6_demography.md", "w", encoding="utf-8") as f:
    f.write("\n".join(lines) + "\n")
print("\n--- SAVED topic6_demography.md ---")
