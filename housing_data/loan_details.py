import pandas as pd
import datetime

loans = pd.read_parquet('C:/Users/10086185/The_Nations_Battery/housing_data/loans_purpose_monthly.parquet')
loans['date'] = pd.to_datetime(loans['date'])

# Get banking_system only for cleaner trends
banking = loans[loans['institution'] == 'banking_system']

# Residential property trends
res = banking[banking['purpose'] == 'residential_property'].sort_values('date')
print("=== RESIDENTIAL PROPERTY OUTSTANDING (banking_system) ===")
for _, row in res.tail(12).iterrows():
    print(f"  {row['date'].strftime('%Y-%m')}: RM {row['outstanding']/1e9:.2f}b")

# Applied, approved, disbursed
print("\n=== RESIDENTIAL PROPERTY FLOWS (latest 6 months) ===")
for _, row in res.tail(6).iterrows():
    print(f"  {row['date'].strftime('%Y-%m')}: Applied={row['applied']/1e9:.2f}b, Approved={row['approved']/1e9:.2f}b, Disbursed={row['disbursed']/1e9:.2f}b")

# Growth
first = res.iloc[0]['outstanding']
last = res.iloc[-1]['outstanding']
months = len(res)
cagr = (last/first)**(12/months) - 1
print(f"\nCAGR (Jul 2021 - Sep 2026): {cagr*100:.1f}%")

# Total loan growth
total = banking[banking['purpose'] == 'total'].sort_values('date')
first_t = total.iloc[0]['outstanding']
last_t = total.iloc[-1]['outstanding']
cagr_t = (last_t/first_t)**(12/len(total)) - 1
print(f"Total loans CAGR: {cagr_t*100:.1f}%")

# By institution type
print("\n=== LATEST OUTSTANDING BY INSTITUTION TYPE ===")
latest = loans[loans['date'] == loans['date'].max()]
for inst in latest['institution'].unique():
    inst_data = latest[latest['institution'] == inst]
    total_inst = inst_data[inst_data['purpose'] == 'total']['outstanding'].values[0]
    res_inst = inst_data[inst_data['purpose'] == 'residential_property']['outstanding'].values[0]
    print(f"  {inst}: Total={total_inst/1e9:.2f}b, Residential={res_inst/1e9:.2f}b, Share={res_inst/total_inst*100:.1f}%")

# Household loan by purpose (table 1.19.6)
# Check if there's household-specific data
print("\n=== PURPOSE LEVELS ===")
print(latest[['purpose', 'purpose_level']].drop_duplicates().sort_values('purpose_level').to_string())