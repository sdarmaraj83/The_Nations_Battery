import pandas as pd
gdp=pd.read_csv('https://storage.dosm.gov.my/gdp/gdp_state_real_supply.csv')
gdp=gdp[(gdp.series=='abs')&(gdp.date=='2025-01-01')&(gdp.sector=='p5')]
pop=pd.read_csv(r'C:\Users\10086185\The_Nations_Battery\data\population_state.csv')
pop=pop[(pop.sex=='both')&(pop.age=='overall')&(pop.ethnicity=='overall')&(pop.date=='2026-01-01')]
m=gdp.merge(pop,on='state')
m['gdp_per_capita']=m['value']*1e6/m['population']/1000
print(m[['state','value','population','gdp_per_capita']].sort_values('gdp_per_capita',ascending=False).to_string(index=False))
print('Total services GDP', m['value'].sum())
