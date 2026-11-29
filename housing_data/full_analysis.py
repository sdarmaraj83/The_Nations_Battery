import pandas as pd
import numpy as np

# ============================================================
# LOAD ALL DATASETS
# ============================================================
pop = pd.read_parquet('C:/Users/10086185/The_Nations_Battery/housing_data/population_district.parquet')
hies = pd.read_parquet('C:/Users/10086185/The_Nations_Battery/housing_data/hies_district.parquet')
loans = pd.read_parquet('C:/Users/10086185/The_Nations_Battery/housing_data/loans_purpose_monthly.parquet')

# ============================================================
# 1. POPULATION BY DISTRICT (2026, overall, both sexes)
# ============================================================
pop_2026 = pop[
    (pop['date'] == '2026-01-01') & 
    (pop['age'] == 'overall') & 
    (pop['ethnicity'] == 'overall') & 
    (pop['sex'] == 'both')
][['state', 'district', 'population']].copy()

# Population is in thousands
pop_2026['population'] = pop_2026['population'] * 1000
print(f"Total population 2026: {pop_2026['population'].sum():,.0f}")

# ============================================================
# 2. HIES DISTRICT (2024 latest)
# ============================================================
hies_2024 = hies[hies['date'] == '2024-01-01'][['state', 'district', 'income_mean', 'income_median', 'expenditure_mean', 'gini', 'poverty']].copy()
print(f"HIES 2024 districts: {len(hies_2024)}")

# ============================================================
# 3. HOUSING LOANS OUTSTANDING (latest month)
# ============================================================
loans_latest = loans[loans['date'] == loans['date'].max()]
residential_loans = loans_latest[loans_latest['purpose'] == 'residential_property']
total_outstanding = loans_latest[loans_latest['purpose'] == 'total']['outstanding'].values[0]
residential_outstanding = residential_loans['outstanding'].values[0]

print(f"\nLatest loan data: {loans['date'].max()}")
print(f"Total banking system outstanding: RM {total_outstanding/1e9:.2f} billion")
print(f"Residential property outstanding: RM {residential_outstanding/1e9:.2f} billion")
print(f"Residential share: {residential_outstanding/total_outstanding*100:.1f}%")

# Residential by price bucket
buckets = loans_latest[loans_latest['purpose'].str.startswith('residential_property_') & 
                       ~loans_latest['purpose'].str.contains('sold_to_cagamas')]
print("\nResidential property by price bucket (outstanding RM billion):")
for _, row in buckets.iterrows():
    print(f"  {row['purpose']}: {row['outstanding']/1e9:.2f}")

# ============================================================
# 4. MERGE POPULATION + HIES
# ============================================================
# Standardize district names for merging
def normalize_district(name):
    return name.strip().lower()

pop_2026['district_norm'] = pop_2026['district'].apply(normalize_district)
hies_2024['district_norm'] = hies_2024['district'].apply(normalize_district)

# Merge
merged = pop_2026.merge(hies_2024, on=['state', 'district_norm'], how='inner', suffixes=('_pop', '_hies'))
print(f"\nMerged districts: {len(merged)}")

# Compute affordability metrics
merged['annual_income_mean'] = merged['income_mean'] * 12
merged['annual_income_median'] = merged['income_median'] * 12
merged['annual_expenditure_mean'] = merged['expenditure_mean'] * 12
merged['savings_mean'] = merged['annual_income_mean'] - merged['annual_expenditure_mean']
merged['savings_rate_mean'] = merged['savings_mean'] / merged['annual_income_mean'] * 100

# Housing affordability: assume 30% of income for housing
merged['max_annual_housing_cost'] = merged['annual_income_median'] * 0.3
merged['max_monthly_housing_cost'] = merged['max_annual_housing_cost'] / 12

# Assume 30-year loan at 4% interest, max loan = monthly payment * PV factor
# PV factor for 30yr at 4% = (1 - (1+0.04/12)^(-360)) / (0.04/12) = 209.46
pv_factor = 209.46
merged['max_affordable_loan'] = merged['max_monthly_housing_cost'] * pv_factor

print("\n=== TOP 10 DISTRICTS BY POPULATION ===")
top_pop = merged.nlargest(10, 'population')[['state', 'district_pop', 'population', 'income_median', 'expenditure_mean', 'max_affordable_loan']]
print(top_pop.to_string())

print("\n=== TOP 10 DISTRICTS BY MEDIAN INCOME ===")
top_income = merged.nlargest(10, 'income_median')[['state', 'district_pop', 'population', 'income_median', 'expenditure_mean', 'max_affordable_loan']]
print(top_income.to_string())

print("\n=== BOTTOM 10 DISTRICTS BY MEDIAN INCOME ===")
bot_income = merged.nsmallest(10, 'income_median')[['state', 'district_pop', 'population', 'income_median', 'expenditure_mean', 'max_affordable_loan']]
print(bot_income.to_string())

print("\n=== AFFORDABILITY GAP: MEDIAN HOUSE PRICE ESTIMATE VS AFFORDABLE LOAN ===")
# Estimate median house price from residential loan buckets
# Use the loan bucket distribution to infer typical loan amounts
# Bucket midpoints: 150k, 400k, 750k, 1.5M
# Weight by outstanding amounts
bucket_data = buckets.copy()
bucket_data['midpoint'] = bucket_data['purpose'].map({
    'residential_property_up_to_300k': 150000,
    'residential_property_300k_to_500k': 400000,
    'residential_property_500k_to_1m': 750000,
    'residential_property_above_1m': 1500000
})
weighted_avg_price = (bucket_data['midpoint'] * bucket_data['outstanding']).sum() / bucket_data['outstanding'].sum()
print(f"Weighted average residential loan size: RM {weighted_avg_price:,.0f}")

merged['affordability_ratio'] = merged['max_affordable_loan'] / weighted_avg_price
merged['affordability_gap'] = weighted_avg_price - merged['max_affordable_loan']

print("\n=== TOP 10 MOST AFFORDABLE DISTRICTS (ratio > 1) ===")
affordable = merged[merged['affordability_ratio'] >= 1].nlargest(10, 'affordability_ratio')[['state', 'district_pop', 'population', 'income_median', 'max_affordable_loan', 'affordability_ratio']]
print(affordable.to_string())

print("\n=== TOP 10 LEAST AFFORDABLE DISTRICTS ===")
unaffordable = merged[merged['affordability_ratio'] < 1].nsmallest(10, 'affordability_ratio')[['state', 'district_pop', 'population', 'income_median', 'max_affordable_loan', 'affordability_ratio', 'affordability_gap']]
print(unaffordable.to_string())

# Summary stats
print(f"\n=== SUMMARY ===")
print(f"Districts where median household CAN afford avg house (ratio >= 1): {(merged['affordability_ratio'] >= 1).sum()} / {len(merged)}")
print(f"Districts where median household CANNOT afford avg house: {(merged['affordability_ratio'] < 1).sum()} / {len(merged)}")
print(f"Median affordability ratio: {merged['affordability_ratio'].median():.2f}")
print(f"Mean affordability ratio: {merged['affordability_ratio'].mean():.2f}")

# Population-weighted
pop_weighted_afford = (merged['affordability_ratio'] * merged['population']).sum() / merged['population'].sum()
print(f"Population-weighted affordability ratio: {pop_weighted_afford:.2f}")

# State-level summary
state_summary = merged.groupby('state').agg(
    population=('population', 'sum'),
    income_median=('income_median', 'median'),
    expenditure_mean=('expenditure_mean', 'mean'),
    max_affordable_loan=('max_affordable_loan', 'median'),
    affordability_ratio=('affordability_ratio', 'median'),
    districts=('district_pop', 'count')
).sort_values('affordability_ratio', ascending=False)

print("\n=== STATE-LEVEL AFFORDABILITY (median) ===")
print(state_summary.to_string())

# Save merged data
merged.to_csv('C:/Users/10086185/The_Nations_Battery/housing_data/merged_analysis.csv', index=False)
print("\nSaved merged analysis to merged_analysis.csv")