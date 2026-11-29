import requests
headers = {'Accept': 'application/vnd.BNM.API.v1+json'}

# Try the decisions endpoint
url = 'https://api.bnm.gov.my/public/opr/decisions'
resp = requests.get(url, headers=headers, timeout=10)
print(f'Decisions endpoint: Status {resp.status_code}')
if resp.status_code == 200:
    data = resp.json()
    print(f'Keys: {list(data.keys())}')
    if 'data' in data:
        if isinstance(data['data'], list):
            for d in data['data']:
                print(f'  {d}')
        else:
            print(f'  Data: {data["data"]}')

# Try monthly statistical bulletin for OPR history
url = 'https://api.bnm.gov.my/public/msb/1.3?year=2026'
resp = requests.get(url, headers=headers, timeout=10)
print(f'\nMSB 1.3 2026: Status {resp.status_code}')
if resp.status_code == 200:
    data = resp.json()
    print(f'Keys: {list(data.keys())}')
    if 'data' in data and isinstance(data['data'], list):
        for d in data['data'][:20]:
            print(f'  {d}')