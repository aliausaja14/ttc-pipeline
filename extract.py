import requests
from pathlib import Path

# 1. Get dataset metadata from the Toronto Open Data API
API_URL = "https://ckan0.cf.opendata.inter.prod-toronto.ca/api/3/action/package_show?id=ttc-subway-delay-data"
resp = requests.get(API_URL)
resources = resp.json()['result']['resources']
print(f"Found {len(resources)} resources")

# 2. Keep only the XLSX data files we need
skip_names = ['ttc-subway-delay-codes', 'ttc-subway-delay-data-readme']
included = []
for res in resources:
    if res['format'] == 'XLSX' and res['name'] not in skip_names:
        included.append(res)
print(f"Keeping {len(included)} resources")

# 3. Download each file into the raw layer
folder = Path("data/raw")
folder.mkdir(parents=True, exist_ok=True)

for res in included:
    resp = requests.get(res['url'])

    # Datastore resources are generated as CSV,
    # even though the API labels them XLSX
    if res['url_type'] == 'datastore':
        extension = '.csv'
    else:
        extension = '.xlsx'

    filename = res['name'] + extension
    (folder / filename).write_bytes(resp.content)
    print(f"Saved {filename} ({len(resp.content)} bytes)")