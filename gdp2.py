import pandas as pd
url='https://storage.dosm.gov.my/gdp/gdp_state_real_supply.csv'
df=pd.read_csv(url)
df=df[(df.series=='abs')&(df.date=='2025-01-01')]
print(df.groupby('sector')['value'].sum())
