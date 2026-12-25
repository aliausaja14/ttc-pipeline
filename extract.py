import requests
import json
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

manifest_path = folder / "_manifest.json"
if manifest_path.exists():
    manifest = json.loads(manifest_path.read_text())
else:
    manifest = {}

for res in included:
    # Datastore resources are generated as CSV,
    # even though the API labels them XLSX
    if res['url_type'] == 'datastore':
        extension = '.csv'
        version = res['datastore_cache_last_update']
    else:
        extension = '.xlsx'
        version = res['last_modified']

    filename = res['name'] + extension

    # Skip files that haven't changed since last run
    if manifest.get(res['id']) == version:
        print(f"Skipped {filename} (unchanged)")
        continue

    resp = requests.get(res['url'])
    (folder / filename).write_bytes(resp.content)
    print(f"Saved {filename} ({len(resp.content)} bytes)")

    # Note the version only after the file is safely saved
    manifest[res['id']] = version

# Save notes for next run (outside the loop)
manifest_path.write_text(json.dumps(manifest, indent=2))
