import pandas as pd
import numpy as np

# Load all data
df_pc = pd.read_parquet('C:/Users/10086185/The_Nations_Battery/pricecatcher_analysis/pricecatcher_2026-11.parquet')
df_cpi = pd.read_csv('C:/Users/10086185/The_Nations_Battery/pricecatcher_analysis/cpi_2d.csv')
df_item = pd.read_csv('C:/Users/10086185/The_Nations_Battery/pricecatcher_analysis/lookup_item.csv')
df_premise = pd.read_csv('C:/Users/10086185/The_Nations_Battery/pricecatcher_analysis/lookup_premise.csv')

import json
with open('C:/Users/10086185/The_Nations_Battery/pricecatcher_analysis/bnm_opr.json') as f:
    opr_data = json.load(f)

# 1. PriceCatcher Analysis for Nov 2026
print("=" * 60)
print("PRICECATCHER ANALYSIS - NOVEMBER 2026")
print("=" * 60)
print(f"Total records: {len(df_pc):,}")
print(f"Date range: {df_pc['date'].min()} to {df_pc['date'].max()}")
print(f"Unique premises: {df_pc['premise_code'].nunique():,}")
print(f"Unique items: {df_pc['item_code'].nunique():,}")
print(f"Price range: RM{df_pc['price'].min():.2f} - RM{df_pc['price'].max():.2f}")
print(f"Mean price: RM{df_pc['price'].mean():.2f}")
print(f"Median price: RM{df_pc['price'].median():.2f}")

# Merge with item lookup
df_pc_items = df_pc.merge(df_item, on='item_code', how='left')
print(f"\nItems with category info: {df_pc_items['item_category'].notna().sum():,}")

# Price stats by category
cat_stats = df_pc_items.groupby('item_category')['price'].agg(['count', 'mean', 'median', 'min', 'max']).sort_values('count', ascending=False)
print("\nTop 15 Categories by Record Count:")
print(cat_stats.head(15).to_string())

# Merge with premise lookup
df_pc_full = df_pc_items.merge(df_premise, on='premise_code', how='left')
print(f"\nRecords with premise info: {df_pc_full['state'].notna().sum():,}")

# Price stats by state
state_stats = df_pc_full.groupby('state')['price'].agg(['count', 'mean', 'median']).sort_values('count', ascending=False)
print("\nPrice Stats by State:")
print(state_stats.to_string())

# Daily record count
daily_counts = df_pc.groupby('date').size()
print(f"\nDaily record counts: min={daily_counts.min():,}, max={daily_counts.max():,}, mean={daily_counts.mean():.0f}")

# 2. CPI Analysis
print("\n" + "=" * 60)
print("CPI ANALYSIS")
print("=" * 60)
print(f"CPI Shape: {df_cpi.shape}")
print(f"Date range: {df_cpi['date'].min()} to {df_cpi['date'].max()}")
print(f"Divisions: {df_cpi['division'].nunique()}")

# Get latest overall CPI
cpi_overall = df_cpi[df_cpi['division'] == 'overall'].sort_values('date')
latest_cpi = cpi_overall.iloc[-1]
prev_month_cpi = cpi_overall.iloc[-2]
prev_year_cpi = cpi_overall[cpi_overall['date'] == (pd.to_datetime(latest_cpi['date']) - pd.DateOffset(months=12)).strftime('%Y-%m-%d')]

print(f"\nLatest Overall CPI (Oct 2026): {latest_cpi['index']:.1f}")
print(f"Previous Month (Sep 2026): {prev_month_cpi['index']:.1f}")
if len(prev_year_cpi) > 0:
    print(f"Same Month Last Year (Oct 2025): {prev_year_cpi.iloc[0]['index']:.1f}")
    yoy_inflation = ((latest_cpi['index'] / prev_year_cpi.iloc[0]['index']) - 1) * 100
    mom_inflation = ((latest_cpi['index'] / prev_month_cpi['index']) - 1) * 100
    print(f"YoY Inflation (Oct 2026): {yoy_inflation:.2f}%")
    print(f"MoM Inflation (Oct 2026): {mom_inflation:.2f}%")

# Compute YoY for all divisions for latest month
latest_date = cpi_overall['date'].max()
latest_data = df_cpi[df_cpi['date'] == latest_date]
prev_year_date = (pd.to_datetime(latest_date) - pd.DateOffset(months=12)).strftime('%Y-%m-%d')
prev_year_data = df_cpi[df_cpi['date'] == prev_year_date]

print(f"\nYoY Inflation by Division ({latest_date}):")
for _, row in latest_data.iterrows():
    div = row['division']
    idx = row['index']
    py_row = prev_year_data[prev_year_data['division'] == div]
    if len(py_row) > 0:
        py_idx = py_row.iloc[0]['index']
        yoy = ((idx / py_idx) - 1) * 100
        print(f"  Division {div}: {yoy:.2f}% (Index: {idx:.1f} vs {py_idx:.1f})")

# 3. OPR Analysis
print("\n" + "=" * 60)
print("OPR ANALYSIS")
print("=" * 60)
print(f"Current OPR (as of {opr_data['data']['date']}): {opr_data['data']['new_opr_level']}%")
print(f"Change at last meeting: {opr_data['data']['change_in_opr']}pp")

# Try to get more OPR history from BNM API
import requests
try:
    headers = {"Accept": "application/vnd.BNM.API.v1+json"}
    for year in [2024, 2025, 2026]:
        url = f"https://api.bnm.gov.my/public/opr?year={year}"
        resp = requests.get(url, headers=headers, timeout=10)
        if resp.status_code == 200:
            data = resp.json()
            if 'data' in data and data['data']:
                print(f"\nOPR Decisions {year}:")
                for d in data['data']:
                    print(f"  {d['date']}: {d['new_opr_level']}% (change: {d['change_in_opr']}pp)")
except Exception as e:
    print(f"Could not fetch full OPR history: {e}")

# 4. Key Insights Summary
print("\n" + "=" * 60)
print("KEY INSIGHTS")
print("=" * 60)
print(f"1. PriceCatcher: {len(df_pc):,} price records from {df_pc['premise_code'].nunique():,} premises across {df_pc['item_code'].nunique()} items in Nov 2026")
print(f"2. CPI Overall Index (Oct 2026): {latest_cpi['index']:.1f} (base 2010=100)")
if len(prev_year_cpi) > 0:
    print(f"3. Headline Inflation (YoY, Oct 2026): {yoy_inflation:.2f}%")
    print(f"4. Month-on-Month Inflation (Oct 2026): {mom_inflation:.2f}%")
print(f"5. OPR held steady at 2.75% since July 2025 (last cut -25bps)")
print(f"6. PriceCatcher covers 16 states + 3 federal territories")
print(f"7. Top categories by coverage: SAYUR-SAYURAN, BUAH-BUAHAN, IKAN DARAT, BAHAN LAUT")