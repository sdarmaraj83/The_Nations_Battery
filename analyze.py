import pandas as pd
import os

OUT = r"C:\Users\10086185\The_Nations_Battery\data"
D = os.path.join(OUT)

cpi = pd.read_parquet(os.path.join(D, "cpi_state.parquet"))
cpi_head = pd.read_parquet("https://storage.dosm.gov.my/cpi/cpi_2d.parquet")
cpi_inf = pd.read_parquet(os.path.join(D, "cpi_state_inflation.parquet"))
wages = pd.read_parquet(os.path.join(D, "formal_wages_state.parquet"))
opr = pd.read_csv(os.path.join(D, "opr_decisions.csv"))
ir = pd.read_csv(os.path.join(D, "interest_rates_monthly.csv"))

cpi['date'] = pd.to_datetime(cpi['date'])
cpi_inf['date'] = pd.to_datetime(cpi_inf['date'])
wages['date'] = pd.to_datetime(wages['date'])
opr['date'] = pd.to_datetime(opr['date'])
ir['date'] = pd.to_datetime(ir['date'])

latest_cpi_date = cpi['date'].max()
latest_wage_date = wages['date'].max()
latest_inf_date = cpi_inf['date'].max()

print("Latest CPI date:", latest_cpi_date.date())
print("Latest wage date:", latest_wage_date.date())
print("Latest inflation date:", latest_inf_date.date())

# Latest overall CPI index by state
cpi_latest = cpi[(cpi['division'] == 'overall') & (cpi['date'] == latest_cpi_date)].copy()
cpi_latest = cpi_latest[['state', 'index']].rename(columns={'index': 'cpi_index'})

# Latest inflation YoY by state (overall)
inf_latest = cpi_inf[(cpi_inf['division'] == 'overall') & (cpi_inf['date'] == latest_inf_date)].copy()
inf_latest = inf_latest[['state', 'inflation_yoy']].rename(columns={'inflation_yoy': 'cpi_yoy'})

# Latest formal median wage by state
wage_latest = wages[wages['date'] == latest_wage_date].copy()
wage_latest = wage_latest[['state', 'employees', 'wages_median']].rename(columns={'wages_median': 'wage_median'})

# Merge
m = cpi_latest.merge(inf_latest, on='state', how='outer').merge(wage_latest, on='state', how='outer')
m = m[m['state'] != 'Malaysia'].copy()  # drop national aggregate for state ranking

# Real purchasing power: nominal median wage deflated by CPI (base 2010=100)
m['real_wage_2010'] = m['wage_median'] / m['cpi_index'] * 100
# Cost of living relative to wage: CPI index per RM1000 of median wage (higher = less affordable)
m['cpi_per_wage'] = m['cpi_index'] / (m['wage_median'] / 1000)

m = m.sort_values('cpi_index', ascending=False)
pd.set_option('display.width', 250)
print("\n=== STATE COST OF LIVING vs WAGES (latest month) ===")
print(m.round(2).to_string(index=False))

m.to_csv(os.path.join(D, "state_col_wage_merge.csv"), index=False)

# National aggregates
print("\n=== NATIONAL ===")
nat_cpi = cpi_head[(cpi_head['division']=='overall') & (cpi_head['date']==latest_cpi_date)]['index'].iloc[0]
cpi_head_s = cpi_head[cpi_head['division']=='overall'].sort_values('date')
idx_now = cpi_head_s[cpi_head_s['date']==latest_cpi_date]['index'].iloc[0]
idx_12m = cpi_head_s[cpi_head_s['date']==(latest_cpi_date-pd.DateOffset(months=12))]['index']
nat_inf = (idx_now/idx_12m.iloc[0]-1)*100 if len(idx_12m) else float('nan')
nat_wage = wages[(wages['state']=='Malaysia') & (wages['date']==latest_wage_date)]['wages_median'].iloc[0]
nat_emp = wages[(wages['state']=='Malaysia') & (wages['date']==latest_wage_date)]['employees'].iloc[0]
print(f"CPI index (overall): {nat_cpi:.1f}  |  CPI YoY: {nat_inf:.2f}%  |  Median formal wage: RM{nat_wage:,}  |  Formal employees: {nat_emp:,}")

# OPR latest
opr_latest = opr.sort_values('date').iloc[-1]
print(f"\n=== BNM OPR ===")
print(f"Latest OPR decision: {opr_latest['date'].date()} -> OPR {opr_latest['opr']}% (ceiling {opr_latest['corridor_ceiling']}%, floor {opr_latest['corridor_floor']}%)")

# Lending rates latest month (Sep 2026)
ir_latest_date = ir['date'].max()
print(f"\nLatest interest rates data month: {ir_latest_date.date()}")
ir_latest = ir[ir['date'] == ir_latest_date]
print(ir_latest.pivot_table(index='institution', columns='rate', values='value').round(2).to_string())

# OPR changes count
print(f"\nTotal OPR decisions: {len(opr)}; last change date: {opr[opr['opr'].diff()!=0]['date'].max().date() if (opr['opr'].diff()!=0).any() else 'N/A'}")

print("\nSaved merge ->", os.path.join(D, "state_col_wage_merge.csv"))
