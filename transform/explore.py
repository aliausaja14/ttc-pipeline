import duckdb
import pandas as pd
from pathlib import Path


con = duckdb.connect("data/ttc.duckdb")

con.sql(
    "INSTALL excel;"
    "LOAD excel;"
)

csv_path = "data/raw/TTC Subway Delay Data since 2025.csv"
path_2018 = "data/raw/ttc-subway-delay-data-2018.xlsx"
path_2014_17q1 = "data/raw/ttc-subway-delay-jan-2014-april-2017.xlsx"
path_17_q2_q3 = "data/raw/ttc-subway-delay-may-december-2017.xlsx"
path_2019 = "data/raw/ttc-subway-delay-data-2019.xlsx"
path_2020 = "data/raw/ttc-subway-delay-data-2020.xlsx"
path_2021 = "data/raw/ttc-subway-delay-data-2021.xlsx"
path_2022 = "data/raw/ttc-subway-delay-data-2022.xlsx"
path_2023 = "data/raw/ttc-subway-delay-data-2023.xlsx"
path_2024 = "data/raw/ttc-subway-delay-data-2024.xlsx"

# 2025 QUERIES #######################
# print(con.sql(f"DESCRIBE SELECT * FROM read_csv('{csv_path}', delim=',', header=true)"))
# print(con.sql(f"SELECT Station, COUNT(*) FROM read_csv('{csv_path}', delim=',', header=true) WHERE Bound IS NULL GROUP BY Station ORDER BY COUNT(*) DESC LIMIT 10"))
#print(con.sql(f"SELECT Code, COUNT(*) AS null_bound_count FROM read_csv('{csv_path}', delim=',', header=true) WHERE Bound IS NULL GROUP BY Code ORDER BY COUNT(*) DESC LIMIT 10"))
#print(
    #con.sql(
        #f'SELECT 1.0 * SUM(CASE WHEN "Min Delay" = 0 THEN 1 ELSE 0 END) / COUNT(*) AS pct_zero_delay '
        #f"FROM read_csv('{csv_path}', delim=',', header=true)"
    #)
#)

# 2018 QUERIES ###################
# print(con.sql(f"DESCRIBE SELECT * FROM read_xlsx('{path_2018}')"))

for file in Path("data/raw").glob("*.xlsx"):
    if file.name.startswith('~$'):
        continue 
    file_sheets = pd.ExcelFile(file).sheet_names
    print(f"name: {file.name}   {file_sheets} and length: {len(file_sheets)}")






