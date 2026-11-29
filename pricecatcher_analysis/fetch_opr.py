import requests
headers = {'Accept': 'application/vnd.BNM.API.v1+json'}
for year in [2023, 2024, 2025, 2026]:
    url = f'https://api.bnm.gov.my/public/opr?year={year}'
    resp = requests.get(url, headers=headers, timeout=10)
    print(f'Year {year}: Status {resp.status_code}')
    if resp.status_code == 200:
        data = resp.json()
        print(f'  Keys: {list(data.keys())}')
        if 'data' in data:
            print(f'  Data type: {type(data["data"])}')
            if isinstance(data['data'], list):
                for d in data['data']:
                    print(f'    {d}')
            else:
                print(f'  Data: {data["data"]}')