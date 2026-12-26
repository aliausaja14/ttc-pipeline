import duckdb
import pandas as pd
from pathlib import Path

con = duckdb.connect("data/ttc.duckdb")

files_frames = []
for file in Path("data/raw").glob("*.xlsx"):
    if file.name.startswith('~$'):
        continue 
    file_sheets = pd.ExcelFile(file).sheet_names
    for sheet in file_sheets:
        df = pd.read_excel(file, sheet_name=sheet, dtype=str)
        df["source_file"] = file.name
        df["source_sheet"] = sheet
        files_frames.append(df)

df = pd.read_csv("data/raw/TTC Subway Delay Data since 2025.csv", dtype=str)
df["source_file"] = "TTC Subway Delay Data since 2025.csv"
df["source_sheet"] = "TTC Subway Delay Data since 2025"
df = df.drop(columns = ["_id"])
files_frames.append(df)

combined = pd.concat(files_frames, ignore_index=True)
con.sql("CREATE OR REPLACE TABLE raw_delays AS SELECT * FROM combined")
# print(con.sql("SELECT COUNT(*) FROM raw_delays"))
# print(con.sql("SELECT source_file, COUNT(*) FROM raw_delays GROUP BY source_file ORDER BY source_file DESC"))
print(con.sql("DESCRIBE SELECT * FROM raw_delays"))
