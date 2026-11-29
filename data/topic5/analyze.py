"""
Crime vs Labour in Malaysia
- PDRM crime by district (data.gov.my, crime_district) 2016-2023
- Unemployment by state (OpenDOSM, lfs_state_sex) annual
- Household income by state (OpenDOSM, hh_income_state) survey years
Outputs printed stats used to write topic5_crime.md
"""
import pandas as pd
import numpy as np
from scipy import stats

D = r"C:\Users\10086185\The_Nations_Battery\data\topic5"

# ---------- Load ----------
crime = pd.read_csv(D + r"\crime_district.csv")
crime["date"] = pd.to_datetime(crime["date"])
crime["year"] = crime["date"].dt.year

lfs = pd.read_csv(D + r"\lfs_state_sex.csv")
lfs["date"] = pd.to_datetime(lfs["date"])
lfs["year"] = lfs["date"].dt.year

inc = pd.read_csv(D + r"\hh_income_state.csv")
inc["date"] = pd.to_datetime(inc["date"])
inc["year"] = inc["date"].dt.year

# ---------- Crime: state-year panel (state totals, category 'all') ----------
# district=='All' & state!='Malaysia' -> state totals; type=='all' -> category aggregate
spanel = crime[(crime["district"] == "All") & (crime["state"] != "Malaysia") & (crime["type"] == "all")].copy()
spanel = spanel.pivot_table(index=["state", "year"], columns="category", values="crimes", aggfunc="sum").reset_index()
spanel = spanel.rename(columns={"assault": "assault", "property": "property"})
spanel["total"] = spanel["assault"] + spanel["property"]
spanel = spanel[["state", "year", "assault", "property", "total"]]
print("STATE-YEAR CRIME PANEL:", spanel.shape)
print(spanel.head())

# National totals (Malaysia, All, type all)
nat = crime[(crime["state"] == "Malaysia") & (crime["district"] == "All") & (crime["type"] == "all")].copy()
nat = nat.pivot_table(index="year", columns="category", values="crimes", aggfunc="sum").reset_index()
nat["total"] = nat["assault"] + nat["property"]
nat = nat.sort_values("year")
print("\nNATIONAL CRIME 2016-2023:")
print(nat.to_string(index=False))

# ---------- LFS: both sexes, state-year ----------
lfs_b = lfs[lfs["sex"] == "both"][["state", "year", "lf", "lf_unemployed", "u_rate", "p_rate"]].copy()
print("\nLFS both-sex state-years:", lfs_b.shape, "years", lfs_b["year"].min(), "-", lfs_b["year"].max())

# ---------- Income: state-year (survey years) ----------
inc_s = inc[["state", "year", "income_mean", "income_median"]].copy()
print("\nINCOME survey years:", sorted(inc_s["year"].unique()))

# ---------- Merge panel: crime + unemployment (2016-2023) ----------
panel = spanel.merge(lfs_b, on=["state", "year"], how="inner")
print("\nPANEL crime+unemp:", panel.shape, "years", panel["year"].min(), "-", panel["year"].max())
print("states:", panel["state"].nunique())

# crimes per 1,000 labour force (scale proxy; lf in thousands)
panel["crime_per_1k_lf"] = panel["total"] / panel["lf"] * 1000.0
panel["prop_per_1k_lf"] = panel["property"] / panel["lf"] * 1000.0
panel["assault_per_1k_lf"] = panel["assault"] / panel["lf"] * 1000.0

# ---------- Income merge: carry-forward nearest prior survey year ----------
inc_sorted = inc_s.sort_values("year")
def nearest_prior_income(state, yr):
    sub = inc_sorted[(inc_sorted["state"] == state) & (inc_sorted["year"] <= yr)]
    if len(sub) == 0:
        sub = inc_sorted[inc_sorted["state"] == state]
    return sub.iloc[-1]
inc_rows = panel.apply(lambda r: nearest_prior_income(r["state"], r["year"]), axis=1)
panel["income_year"] = inc_rows["year"].values
panel["income_mean"] = inc_rows["income_mean"].values
panel["income_median"] = inc_rows["income_median"].values
print("\nPANEL with income:", panel.shape)
print(panel[["state","year","total","u_rate","income_median","income_year"]].head(10).to_string(index=False))

# ---------- Correlations (panel, 2016-2023) ----------
def corrs(df, x, y):
    df = df[[x, y]].dropna()
    if len(df) < 3:
        return (np.nan, np.nan, np.nan, len(df))
    pr, pp = stats.pearsonr(df[x], df[y])
    sr, sp = stats.spearmanr(df[x], df[y])
    return (pr, pp, sr, len(df))

print("\n=== PANEL CORRELATIONS (state-years 2016-2023, N) ===")
for yvar in ["total", "property", "assault", "crime_per_1k_lf"]:
    for xvar in ["u_rate", "income_median", "income_mean"]:
        pr, pp, sr, n = corrs(panel, xvar, yvar)
        print(f"{yvar:16s} ~ {xvar:14s}  Pearson r={pr:+.3f} (p={pp:.3g})  Spearman={sr:+.3f}  N={n}")

# ---------- Cross-section 2022 (latest income survey <= 2023) ----------
cs = panel[panel["year"] == 2022].copy()
print("\n=== CROSS-SECTION 2022 (N states) ===")
print("N states:", cs["state"].nunique())
for yvar in ["total", "property", "assault", "crime_per_1k_lf"]:
    for xvar in ["u_rate", "income_median"]:
        pr, pp, sr, n = corrs(cs, xvar, yvar)
        print(f"{yvar:16s} ~ {xvar:14s}  Pearson r={pr:+.3f} (p={pp:.3g})  Spearman={sr:+.3f}  N={n}")

# ---------- State rankings (2023) ----------
r23 = panel[panel["year"] == 2023].sort_values("total", ascending=False)
print("\n=== 2023 STATE CRIME RANKING (total convictions) ===")
print(r23[["state","assault","property","total","u_rate","income_median","crime_per_1k_lf"]].to_string(index=False))

print("\n=== 2023 CRIME PER 1,000 LABOUR FORCE RANKING ===")
print(r23.sort_values("crime_per_1k_lf", ascending=False)[["state","total","lf","crime_per_1k_lf","u_rate","income_median"]].to_string(index=False))

# ---------- District hotspots (2023, top 15 by total) ----------
dist = crime[(crime["year"] == 2023) & (crime["district"] != "All") & (crime["type"] == "all")].copy()
dist = dist.pivot_table(index=["state","district"], columns="category", values="crimes", aggfunc="sum").reset_index()
dist["total"] = dist["assault"] + dist["property"]
print("\n=== TOP 15 DISTRICTS 2023 (total convictions) ===")
print(dist.sort_values("total", ascending=False).head(15)[["state","district","assault","property","total"]].to_string(index=False))

# ---------- Crime type breakdown national 2023 ----------
ct = crime[(crime["year"] == 2023) & (crime["state"] == "Malaysia") & (crime["district"] == "All") & (crime["type"] != "all")].copy()
print("\n=== MALAYSIA 2023 CRIME TYPE BREAKDOWN ===")
print(ct[["category","type","crimes"]].sort_values("crimes", ascending=False).to_string(index=False))

# ---------- Trend: national 2016 vs 2023 ----------
print("\n=== NATIONAL TREND 2016 vs 2023 ===")
a = nat[nat["year"]==2016].iloc[0]; b = nat[nat["year"]==2023].iloc[0]
for col in ["assault","property","total"]:
    print(f"{col}: 2016={a[col]:.0f}  2023={b[col]:.0f}  change={b[col]-a[col]:+.0f} ({(b[col]/a[col]-1)*100:+.1f}%)")

# ---------- Unemployment trend national (both) ----------
natl_u = lfs_b[lfs_b["state"]=="W.P. Kuala Lumpur"]  # placeholder
# national u_rate: population-weighted not available; use mean of states as proxy
u_by_year = lfs_b.groupby("year")["u_rate"].mean()
print("\n=== MEAN STATE UNEMPLOYMENT RATE (both sexes) ===")
print(u_by_year.loc[2016:2023].to_string())

# ---------- Income: state 2022 snapshot ----------
inc22 = inc_s[inc_s["year"]==2022].sort_values("income_median", ascending=False)
print("\n=== 2022 HOUSEHOLD INCOME BY STATE (median, mean) ===")
print(inc22[["state","income_median","income_mean"]].to_string(index=False))

# ---------- Save merged panel ----------
panel.to_csv(D + r"\merged_panel.csv", index=False)
print("\nSaved merged_panel.csv")