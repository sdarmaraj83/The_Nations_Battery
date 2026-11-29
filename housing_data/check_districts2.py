import pandas as pd
import datetime

pop = pd.read_parquet('C:/Users/10086185/The_Nations_Battery/housing_data/population_district.parquet')
hies = pd.read_parquet('C:/Users/10086185/The_Nations_Battery/housing_data/hies_district.parquet')

pop_2026 = pop[
    (pop['date'] == datetime.date(2026, 1, 1)) & 
    (pop['age'] == 'overall') & 
    (pop['ethnicity'] == 'overall') & 
    (pop['sex'] == 'both')
][['state', 'district', 'population']].copy()

hies_2024 = hies[hies['date'] == datetime.date(2024, 1, 1)][['state', 'district', 'income_mean', 'income_median', 'expenditure_mean', 'gini', 'poverty']].copy()

print("=== POPULATION DISTRICTS (sample) ===")
print(pop_2026['district'].unique()[:20])
print(f"\nTotal pop districts: {pop_2026['district'].nunique()}")
print(f"Total population 2026: {pop_2026['population'].sum() * 1000:,.0f}")

print("\n=== HIES DISTRICTS (sample) ===")
print(hies_2024['district'].unique()[:20])
print(f"\nTotal HIES districts: {hies_2024['district'].nunique()}")

print("\n=== POP STATES ===")
print(sorted(pop_2026['state'].unique()))

print("\n=== HIES STATES ===")
print(sorted(hies_2024['state'].unique()))

# Check for districts with same state but different names
print("\n=== POP districts in Johor ===")
print(sorted(pop_2026[pop_2026['state']=='Johor']['district'].unique()))

print("\n=== HIES districts in Johor ===")
print(sorted(hies_2024[hies_2024['state']=='Johor']['district'].unique()))