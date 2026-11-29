import pandas as pd
import requests

HEADLINE_URL = "https://storage.data.gov.my/transportation/ridership_headline.parquet"
OD_2026_URL = "https://storage.data.gov.my/transportation/rail/rapidrail_2026_daily.parquet"

df_head = pd.read_parquet(HEADLINE_URL)
df_head["date"] = pd.to_datetime(df_head["date"])
df_head_2026 = df_head[df_head["date"].dt.year == 2026].copy()
df_head_2026["is_weekend"] = df_head_2026["date"].dt.dayofweek >= 5

mrt_weekday_avg = df_head_2026.loc[~df_head_2026["is_weekend"], "rail_mrt_kajang"].mean()
mrt_weekend_avg = df_head_2026.loc[df_head_2026["is_weekend"], "rail_mrt_kajang"].mean()
bus_weekday_avg = df_head_2026.loc[~df_head_2026["is_weekend"], "bus_rkl"].mean()

df_od = pd.read_parquet(OD_2026_URL)
df_od["date"] = pd.to_datetime(df_od["date"])
df_od["is_weekend"] = df_od["date"].dt.dayofweek >= 5

southern_origins = [
    "KG35: Kajang", "KG34: Stadium Kajang", "KG33: Sungai Jernih",
    "KG31: Bukit Dukung", "KG30: Batu 11 Cheras", "KG29: Bandar Tun Hussein Onn",
]

corridor_flows = (
    df_od[df_od["origin"].isin(southern_origins)]
    .groupby("destination")["ridership"].sum()
    .sort_values(ascending=False).head(6)
)

top_pairs = (
    df_od.groupby(["origin", "destination"])["ridership"]
    .sum().sort_values(ascending=False).head(5)
)

POP_DIST_URL = "https://storage.dosm.gov.my/population/population_district.parquet"
df_pop = pd.read_parquet(POP_DIST_URL)
df_pop["date"] = pd.to_datetime(df_pop["date"])
latest_year = df_pop["date"].dt.year.max()
corridor_districts = ["Hulu Langat", "Petaling", "W.P. Kuala Lumpur"]
pop_summary = df_pop[
    (df_pop["date"].dt.year == latest_year)
    & (df_pop["district"].isin(corridor_districts))
    & (df_pop["sex"] == "both")
    & (df_pop["age"] == "overall")
    & (df_pop["ethnicity"] == "overall")
][["state", "district", "population"]]

latest_opr = {'date':'2026-11-05','new_opr_level':2.75,'change_in_opr':0}


print("=== 1. MRT KAJANG LINE & RAPID BUS KL (2026 YTD) ===")
print(f"MRT Kajang Line Weekday Avg : {mrt_weekday_avg:,.0f} trips/day")
print(f"MRT Kajang Line Weekend Avg : {mrt_weekend_avg:,.0f} trips/day")
print(f"Rapid Bus KL Weekday Avg    : {bus_weekday_avg:,.0f} trips/day")

print("\n=== 2. TOP DESTINATIONS FROM SOUTHERN KAJANG CORRIDOR (2026) ===")
for dest, trips in corridor_flows.items():
    print(f"  -> {dest:<30}: {trips:,} trips")

print("\n=== 3. TOP 5 STATION PAIRS ACROSS KLANG VALLEY (2026) ===")
for (orig, dest), trips in top_pairs.items():
    print(f"  {orig} -> {dest}: {trips:,} trips")

print(f"\n=== 4. OPENDOSM CORRIDOR POPULATION ({latest_year}) ===")
print(pop_summary.to_string(index=False))

print("\n=== 5. BNM MONETARY ANCHOR ===")
print(f"Latest OPR: {latest_opr}")

