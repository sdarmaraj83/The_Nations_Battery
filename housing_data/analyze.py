import pandas as pd
import sys

# Load population data
pop = pd.read_parquet('C:/Users/10086185/The_Nations_Battery/housing_data/population_district.parquet')
print('=== POPULATION DISTRICT ===')
print(f'Shape: {pop.shape}')
print(f'Columns: {list(pop.columns)}')
print(f'Date range: {pop["date"].min()} to {pop["date"].max()}')
print(f'States: {pop["state"].nunique()}')
print(f'Districts: {pop["district"].nunique()}')
print()
print(pop.head(10).to_string())
print()
print(pop.dtypes)