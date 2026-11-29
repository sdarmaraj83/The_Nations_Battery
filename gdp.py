import pandas as pd
url='https://storage.dosm.gov.my/gdp/gdp_state_real_supply.csv'
df=pd.read_csv(url)
print(df['sector'].unique())
print(df['date'].max())
print(df['state'].unique())
