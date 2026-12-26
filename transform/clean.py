import duckdb
import pandas as pd
from pathlib import Path

con = duckdb.connect("data/ttc.duckdb")
#print(con.sql("""SELECT "Date", "Time", "Min Delay", "Min Gap", "Vehicle" FROM raw_delays WHERE source_file = 'TTC Subway Delay Data since 2025.csv' LIMIT 3"""))
#print(con.sql("""SELECT "Date", "Time", "Min Delay", "Min Gap", "Vehicle" FROM raw_delays WHERE source_file = 'ttc-subway-delay-data-2018.xlsx' LIMIT 3"""))
#print(con.sql("""SELECT "Date", "Time", "Min Delay", "Min Gap", "Vehicle" FROM raw_delays WHERE source_file = 'ttc-subway-delay-jan-2014-april-2017.xlsx' LIMIT 3"""))

con.sql(
    """
    CREATE OR REPLACE TABLE stg_delays AS
        WITH converted AS (
            SELECT 
                TRY_CAST(LEFT("Date", 10) AS DATE) AS delay_date,
                TRY_CAST("Time" AS TIME) AS delay_time,
                "Day" AS day_of_week,
                "Station" AS station,
                "Code" AS code,
                TRY_CAST("Min Delay" AS INTEGER) AS min_delay,
                TRY_CAST("Min Gap" AS INTEGER) AS min_gap,
                "Bound" AS bound,
                "Line" AS line,
                NULLIF(TRY_CAST("Vehicle" AS INTEGER),0) AS vehicle,
                source_file,
                source_sheet        
            FROM raw_delays
        )
        SELECT 
            *,
            delay_date + delay_time AS delay_timestamp  
        FROM converted
    """
)
# print(
#     con.sql("""
#             SELECT 
#                 COUNT(*) - COUNT("Date") AS date_nulls,
#                 COUNT(*) - COUNT("Time") AS time_nulls,
#                 COUNT(*) - COUNT("Min Delay") AS min_delay_null,
#                 COUNT(*) - COUNT("Min Gap") AS min_gap_null,
#                 COUNT(*) - COUNT("Bound") AS bound_nulls
#             FROM raw_delays
#             """))

# print(
#     con.sql("""
#             SELECT 
#                 COUNT(*) - COUNT(delay_date) AS date_nulls,
#                 COUNT(*) - COUNT(delay_time) AS time_nulls,
#                 COUNT(*) - COUNT(min_delay) AS min_delay_null,
#                 COUNT(*) - COUNT(min_gap) AS min_gap_null,
#                 COUNT(*) - COUNT(vehicle) AS vehicle_nulls
#             FROM stg_delays
#             """))

print(con.sql("SELECT delay_date,delay_time,delay_timestamp FROM stg_delays LIMIT 3"))