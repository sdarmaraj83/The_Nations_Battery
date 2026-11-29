import pandas as pd

pop = pd.read_parquet('C:/Users/10086185/The_Nations_Battery/housing_data/population_district.parquet')
hies = pd.read_parquet('C:/Users/10086185/The_Nations_Battery/housing_data/hies_district.parquet')

print("=== POP DATE TYPES ===")
print(pop['date'].head())
print(pop['date'].dtype)
print(pop['date'].unique()[:10])

print("\n=== HIES DATE TYPES ===")
print(hies['date'].head())
print(hies['date'].dtype)
print(hies['date'].unique()[:10])

# Check unique values for categorical columns
print("\n=== POP AGE UNIQUE ===")
print(pop['age'].unique()[:15])

print("\n=== POP ETHNICITY UNIQUE ===")
print(pop['ethnicity'].unique()[:15])

print("\n=== POP SEX UNIQUE ===")
print(pop['sex'].unique())

print("\n=== HIES STATE UNIQUE ===")
print(hies['state'].unique())