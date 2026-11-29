import pandas as pd
import numpy as np

# Load CPI data
df_cpi = pd.read_csv('C:/Users/10086185/The_Nations_Battery/pricecatcher_analysis/cpi_2d.csv')

# Division names mapping
division_names = {
    'overall': 'Overall CPI',
    '01': 'Food & Non-Alcoholic Beverages',
    '02': 'Alcoholic Beverages & Tobacco',
    '03': 'Clothing & Footwear',
    '04': 'Housing, Water, Electricity, Gas & Other Fuels',
    '05': 'Furnishings, Household Equipment & Routine Maintenance',
    '06': 'Health',
    '07': 'Transport',
    '08': 'Communication',
    '09': 'Recreation Services & Culture',
    '10': 'Education',
    '11': 'Restaurants & Hotels',
    '12': 'Miscellaneous Goods & Services',
    '13': 'Non-Food'
}

# Get monthly YoY inflation for overall CPI
cpi_overall = df_cpi[df_cpi['division'] == 'overall'].sort_values('date').copy()
cpi_overall['date'] = pd.to_datetime(cpi_overall['date'])
cpi_overall = cpi_overall.set_index('date')

# Compute YoY and MoM
cpi_overall['yoy'] = cpi_overall['index'].pct_change(12) * 100
cpi_overall['mom'] = cpi_overall['index'].pct_change(1) * 100

print("OVERALL CPI TRENDS (Latest 24 months)")
print("=" * 60)
recent = cpi_overall.tail(24)
for idx, row in recent.iterrows():
    print(f"{idx.strftime('%Y-%m')}: Index={row['index']:.1f}, YoY={row['yoy']:.2f}%, MoM={row['mom']:.2f}%")

# Annual average inflation - simple approach
print("\n\nANNUAL AVERAGE INFLATION")
print("=" * 60)
for year in range(2020, 2027):
    year_data = cpi_overall[cpi_overall.index.year == year]
    if len(year_data) > 0:
        avg_idx = year_data['index'].mean()
        if year > 2020:
            prev_year_data = cpi_overall[cpi_overall.index.year == year-1]
            prev_avg = prev_year_data['index'].mean()
            yoy = ((avg_idx / prev_avg) - 1) * 100
            print(f"{year}: Avg Index={avg_idx:.1f}, YoY={yoy:.2f}%")
        else:
            print(f"{year}: Avg Index={avg_idx:.1f}")

# Division-level YoY for latest month
print("\n\nDIVISION-LEVEL YoY (Oct 2026)")
print("=" * 60)
latest_date = '2026-10-01'
latest_data = df_cpi[df_cpi['date'] == latest_date]
prev_year_date = '2025-10-01'
prev_year_data = df_cpi[df_cpi['date'] == prev_year_date]

for _, row in latest_data.iterrows():
    div = row['division']
    idx = row['index']
    py_row = prev_year_data[prev_year_data['division'] == div]
    if len(py_row) > 0:
        py_idx = py_row.iloc[0]['index']
        yoy = ((idx / py_idx) - 1) * 100
        name = division_names.get(div, div)
        print(f"{div} ({name}): {yoy:.2f}% (Index: {idx:.1f} vs {py_idx:.1f})")

# Core vs Headline
print("\n\nCORE INFLATION APPROXIMATION (Excluding Food, Transport, Alcoholic Bev)")
print("=" * 60)
core_divisions = ['03', '04', '05', '06', '08', '09', '10', '11', '12', '13']
core_latest = latest_data[latest_data['division'].isin(core_divisions)]
core_prev = prev_year_data[prev_year_data['division'].isin(core_divisions)]

core_idx_latest = core_latest['index'].mean()
core_idx_prev = core_prev['index'].mean()
core_yoy = ((core_idx_latest / core_idx_prev) - 1) * 100
print(f"Approx Core CPI (Oct 2026): {core_idx_latest:.1f}")
print(f"Approx Core CPI (Oct 2025): {core_idx_prev:.1f}")
print(f"Approx Core Inflation YoY: {core_yoy:.2f}%")

headline_latest = latest_data[latest_data['division'] == 'overall'].iloc[0]['index']
headline_prev = prev_year_data[prev_year_data['division'] == 'overall'].iloc[0]['index']
headline_yoy = ((headline_latest / headline_prev) - 1) * 100
print(f"Headline CPI (Oct 2026): {headline_latest:.1f}")
print(f"Headline CPI (Oct 2025): {headline_prev:.1f}")
print(f"Headline Inflation YoY: {headline_yoy:.2f}%")

# 2026 monthly YoY trend
print("\n\n2026 MONTHLY YoY TREND")
print("=" * 60)
for month in range(1, 11):
    date_str = f'2026-{month:02d}-01'
    if date_str in cpi_overall.index.strftime('%Y-%m-%d').values:
        row = cpi_overall[cpi_overall.index == date_str].iloc[0]
        print(f"2026-{month:02d}: Index={row['index']:.1f}, YoY={row['yoy']:.2f}%, MoM={row['mom']:.2f}%")