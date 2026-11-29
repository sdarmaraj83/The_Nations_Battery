import requests
headers = {'Accept': 'application/vnd.BNM.API.v1+json'}

# Try different MSB tables
for table in ['1.1', '1.2', '1.3', '1.4']:
    for year in [2024, 2025, 2026]:
        url = f'https://api.bnm.gov.my/public/msb/{table}?year={year}'
        resp = requests.get(url, headers=headers, timeout=10)
        if resp.status_code == 200:
            data = resp.json()
            if 'data' in data and isinstance(data['data'], list) and len(data['data']) > 0:
                print(f'MSB {table} {year}: {len(data["data"])} rows')
                for d in data['data'][:5]:
                    print(f'  {d}')
                print()

# Try interest rates endpoint
url = 'https://api.bnm.gov.my/public/interest-rates?year=2026'
resp = requests.get(url, headers=headers, timeout=10)
print(f'Interest rates: Status {resp.status_code}')
if resp.status_code == 200:
    data = resp.json()
    print(f'Keys: {list(data.keys())}')
    if 'data' in data and isinstance(data['data'], list):
        for d in data['data'][:10]:
            print(f'  {d}')