# TTC Subway Delay Data Pipeline 🚇
**Status: In progress**

## What it does
An automated pipeline that uses TTC subway delay data (2014–present) from the Toronto Open Data API and saves the raw data locally. Next, it will clean the data into a database, so analysts can study data without requiring prep work.

## Pipeline status
- [x] Extract: pull dataset metadata from Toronto Open Data API
- [x] Filter resources (19 → 11)
- [x] Download to raw layer
- [ ] Incremental loading
- [ ] Clean & model data (DuckDB + dbt)
- [ ] Automate with GitHub Actions

## Data quirks found
(2–3 bullets: the mislabeled XLSX/CSV files, the empty
last_modified field, the duplicate formats)

## How to run
pip install -r requirements.txt
python extract/extract.py

Used Code Descriptions as the single source for delay codes; it's newer and more complete