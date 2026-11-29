import pandas as pd
import numpy as np
import json

DIR = r"C:\Users\10086185\The_Nations_Battery\data\fuel"

# ---------- Load ----------
fuel = pd.read_csv(f"{DIR}/fuelprice.csv", parse_dates=["date"])
fuel = fuel[fuel["series_type"] == "level"].copy()
fuel = fuel.sort_values("date")

reg = pd.read_csv(f"{DIR}/registrations_type_fuel.csv", parse_dates=["date"])

cpi = pd.read_csv(f"{DIR}/cpi_2d.csv", parse_dates=["date"])
cpi_t = cpi[cpi["division"] == "07"].copy().sort_values("date")  # Transport
cpi_all = cpi[cpi["division"] == "overall"].copy().sort_values("date")

print("=== RANGES ===")
print("fuel:", fuel.date.min().date(), "->", fuel.date.max().date(), "rows", len(fuel))
print("reg :", reg.date.min().date(), "->", reg.date.max().date(), "rows", len(reg))
print("cpi :", cpi.date.min().date(), "->", cpi.date.max().date(), "rows", len(cpi))
print("cpi transport rows:", len(cpi_t), cpi_t.date.min().date(), "->", cpi_t.date.max().date())

print("\n=== FUEL PRICE SUMMARY (latest) ===")
last = fuel.iloc[-1]
print(last[["date","ron95","ron97","diesel","diesel_eastmsia","ron95_budi95","ron95_skps","diesel_budi","diesel_skds"]])

print("\n=== FUEL: key stats (level, full history) ===")
for c in ["ron95","ron97","diesel","diesel_eastmsia"]:
    s = fuel[c].dropna()
    print(f"{c}: min={s.min():.2f} max={s.max():.2f} mean={s.mean():.3f} latest={s.iloc[-1]:.2f}")

# ---------- Fuel price events ----------
print("\n=== RON95 monthly (last 24 months) ===")
fuel["ym"] = fuel.date.dt.to_period("M")
ron95_m = fuel.groupby("ym")["ron95"].last().tail(24)
print(ron95_m.to_string())

print("\n=== Diesel monthly (last 24 months) ===")
diesel_m = fuel.groupby("ym")["diesel"].last().tail(24)
print(diesel_m.to_string())

# Diesel subsidy removal event: 10 Jun 2024 peninsular 2.15 -> 3.35
print("\n=== Diesel around Jun 2024 ===")
print(fuel[(fuel.date>="2024-06-01")&(fuel.date<="2024-06-30")][["date","diesel","diesel_eastmsia"]].to_string())

# RON95 30 Sep 2025 change to 2.60
print("\n=== RON95 around Sep 2025 ===")
print(fuel[(fuel.date>="2025-09-24")&(fuel.date<="2025-10-08")][["date","ron95","ron95_budi95","ron95_skps"]].to_string())

# ---------- Registrations ----------
print("\n=== REG: unique types & fuels ===")
print("types:", sorted(reg.type.unique()))
print("fuels:", sorted(reg.fuel.unique()))

# total registrations per year (all_types, all_fuels)
tot = reg[(reg.type=="all_types")&(reg.fuel=="all_fuels")].copy()
tot["year"] = tot.date.dt.year
yr = tot.groupby("year")["registrations"].sum()
print("\n=== Total vehicle registrations by year (last 12) ===")
print(yr.tail(12).to_string())

# fuel mix by year (all_types, each fuel)
print("\n=== Registrations by fuel type per year (all_types) ===")
af = reg[(reg.type=="all_types")&(reg.fuel!="all_fuels")].copy()
af["year"] = af.date.dt.year
piv = af.pivot_table(index="year", columns="fuel", values="registrations", aggfunc="sum", fill_value=0)
print(piv.tail(12).to_string())

# EV / electric & hybrid trend
print("\n=== Electric + hybrid registrations by year ===")
ev = piv[["electric","hybrid"]].tail(12)
print(ev.to_string())

# latest full year
print("\n=== Latest year fuel mix shares ===")
ly = piv.index.max()
print("year", ly)
tot_ly = piv.loc[ly].sum()
print((piv.loc[ly]/tot_ly*100).round(2).to_string())

# ---------- CPI transport ----------
print("\n=== CPI Transport (div 07) recent 24 months ===")
ct = cpi_t.set_index("date")["index"]
print(ct.tail(24).to_string())

# YoY inflation transport vs overall
def yoy(s):
    return (s / s.shift(12) - 1) * 100
ct_yoy = yoy(ct)
ca_yoy = yoy(cpi_all.set_index("date")["index"])
print("\n=== YoY % latest: transport vs overall ===")
print("transport:", round(ct_yoy.dropna().iloc[-1],2), "%", "(", ct_yoy.dropna().index[-1].date(), ")")
print("overall  :", round(ca_yoy.dropna().iloc[-1],2), "%")

print("\n=== Transport YoY last 12 months ===")
print(ct_yoy.dropna().tail(12).round(2).to_string())

# ---------- Merge fuel monthly + cpi transport ----------
fm = fuel.groupby("ym").agg(ron95=("ron95","last"), ron97=("ron97","last"),
                            diesel=("diesel","last"), diesel_east=("diesel_eastmsia","last")).reset_index()
fm["date"] = fm["ym"].dt.to_timestamp()
fm = fm.set_index("date")
cpi_t_idx = cpi_t.set_index("date")["index"]

merged = fm.join(cpi_t_idx.rename("cpi_transport"), how="inner")
merged["cpi_transport_yoy"] = yoy(merged["cpi_transport"])
merged["ron95_yoy"] = yoy(merged["ron95"])
merged["diesel_yoy"] = yoy(merged["diesel"])

print("\n=== Correlation (monthly, 2017+) ron95 vs cpi_transport index ===")
print(round(merged["ron95"].corr(merged["cpi_transport"]),3))
print("=== Correlation ron95_yoy vs cpi_transport_yoy ===")
print(round(merged["ron95_yoy"].corr(merged["cpi_transport_yoy"]),3))
print("=== Correlation diesel_yoy vs cpi_transport_yoy ===")
print(round(merged["diesel_yoy"].corr(merged["cpi_transport_yoy"]),3))

print("\n=== merged tail 18 ===")
print(merged[["ron95","diesel","cpi_transport","ron95_yoy","diesel_yoy","cpi_transport_yoy"]].tail(18).round(2).to_string())

# ---------- Registrations vs fuel price (annual) ----------
reg_annual_fuel = piv.copy()
reg_annual_fuel.index = reg_annual_fuel.index.astype(int)
fuel_annual = fuel.groupby(fuel.date.dt.year).agg(ron95=("ron95","mean"), diesel=("diesel","mean"))
common = reg_annual_fuel.index.intersection(fuel_annual.index)
print("\n=== Annual: EV+hybrid share vs avg RON95 ===")
evh = (reg_annual_fuel.loc[common,"electric"]+reg_annual_fuel.loc[common,"hybrid"])
share = evh / reg_annual_fuel.loc[common].sum(axis=1) * 100
comp = pd.DataFrame({"ron95_avg":fuel_annual.loc[common,"ron95"], "ev_hybrid_share_%":share})
print(comp.tail(12).round(2).to_string())
print("corr ron95 vs ev_hybrid_share:", round(comp["ron95_avg"].corr(comp["ev_hybrid_share_%"]),3))

# ---------- Diesel share of registrations ----------
print("\n=== Diesel vs petrol car registrations (type=car) by year ===")
car = reg[(reg.type=="car")&(reg.fuel.isin(["petrol","diesel","hybrid","electric"]))].copy()
car["year"]=car.date.dt.year
cp = car.pivot_table(index="year",columns="fuel",values="registrations",aggfunc="sum",fill_value=0)
print(cp.tail(10).to_string())

print("\nDONE")