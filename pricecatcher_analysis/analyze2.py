import pandas as pd
import numpy as np

# Load all data
df_pc = pd.read_parquet('C:/Users/10086185/The_Nations_Battery/pricecatcher_analysis/pricecatcher_2026-11.parquet')
df_item = pd.read_csv('C:/Users/10086185/The_Nations_Battery/pricecatcher_analysis/lookup_item.csv')
df_premise = pd.read_csv('C:/Users/10086185/The_Nations_Battery/pricecatcher_analysis/lookup_premise.csv')

# Merge
df_pc_full = df_pc.merge(df_item, on='item_code', how='left').merge(df_premise, on='premise_code', how='left')

# Analyze key items (common staples)
key_items = [
    'BERAS', 'AYAM BERSIH - STANDARD', 'TELUR', 'MINYAK DAN LEMAK',
    'BAWANG', 'SAYUR-SAYURAN', 'GULA', 'IKAN KEMBUNG',
    'ROTI', 'SUSU BAYI'
]

print("KEY ITEM PRICE ANALYSIS (Nov 2026)")
print("=" * 60)

for item_name in key_items:
    item_rows = df_item[df_item['item'].str.contains(item_name, case=False, na=False)]
    if len(item_rows) > 0:
        for _, item_row in item_rows.iterrows():
            item_code = item_row['item_code']
            item_data = df_pc_full[df_pc_full['item_code'] == item_code]
            if len(item_data) > 0:
                # Price stats by state
                state_prices = item_data.groupby('state')['price'].agg(['count', 'mean', 'min', 'max', 'median']).sort_values('count', ascending=False)
                print(f"\n{item_row['item']} (Code: {item_code}, Unit: {item_row['unit']})")
                print(f"  Total records: {len(item_data)}")
                print(f"  National: Mean=RM{item_data['price'].mean():.2f}, Median=RM{item_data['price'].median():.2f}, Range=RM{item_data['price'].min():.2f}-{item_data['price'].max():.2f}")
                print(f"  Top 5 States by volume:")
                for state, row in state_prices.head(5).iterrows():
                    if pd.notna(state):
                        print(f"    {state}: n={int(row['count'])}, Mean=RM{row['mean']:.2f}, Median=RM{row['median']:.2f}, Range=RM{row['min']:.2f}-{row['max']:.2f}")

# Price dispersion analysis - coefficient of variation by item
print("\n\nPRICE DISPERSION ANALYSIS (Top 20 items by CV)")
print("=" * 60)
item_cv = df_pc_full.groupby('item_code')['price'].agg(['count', 'mean', 'std']).reset_index()
item_cv = item_cv[item_cv['count'] > 50]  # Minimum sample size
item_cv['cv'] = (item_cv['std'] / item_cv['mean']) * 100
item_cv = item_cv.merge(df_item[['item_code', 'item', 'unit']], on='item_code', how='left')
item_cv = item_cv.sort_values('cv', ascending=False)
print(item_cv.head(20)[['item', 'unit', 'count', 'mean', 'std', 'cv']].to_string(index=False))

# Lowest dispersion
print("\n\nLOWEST PRICE DISPERSION (Top 20 items by lowest CV)")
print(item_cv.tail(20)[['item', 'unit', 'count', 'mean', 'std', 'cv']].to_string(index=False))

# Premise type analysis
print("\n\nPREMISE TYPE ANALYSIS")
print("=" * 60)
if 'premise_type' in df_pc_full.columns:
    premise_type_stats = df_pc_full.groupby('premise_type')['price'].agg(['count', 'mean', 'median']).sort_values('count', ascending=False)
    print(premise_type_stats.to_string())
else:
    print("Premise type column not found")
    print(df_premise.columns.tolist())