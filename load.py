import pandas as pd
import psycopg
import os
from dotenv import load_dotenv
load_dotenv()

df = pd.read_csv("air_quality.csv", parse_dates=["time"])
df["time"] = df["time"].dt.tz_localize("UTC")
df = df.astype(object).where(df.notna(), None)  
create_table = """
CREATE TABLE IF NOT EXISTS air_quality (
    time TIMESTAMPTZ PRIMARY KEY,
    pm10 REAL,
    pm2_5 REAL,
    nitrogen_dioxide REAL,
    is_forecast BOOLEAN NOT NULL
)
"""

upsert = """
INSERT INTO air_quality (time, pm10, pm2_5, nitrogen_dioxide, is_forecast)
VALUES (%s, %s, %s, %s, %s)
ON CONFLICT (time) DO UPDATE SET
    pm10 = EXCLUDED.pm10,
    pm2_5 = EXCLUDED.pm2_5,
    nitrogen_dioxide = EXCLUDED.nitrogen_dioxide,
    is_forecast = EXCLUDED.is_forecast
"""

columns = ["time", "pm10", "pm2_5", "nitrogen_dioxide", "is_forecast"]
rows = list(df[columns].itertuples(index=False, name=None))

with psycopg.connect(f"host=127.0.0.1 port=5433 dbname=air_quality user=air password={os.environ['DB_PASSWORD']}") as conn:
    with conn.cursor() as cur:
        cur.execute(create_table)
        cur.executemany(upsert, rows)
        cur.execute("SELECT COUNT(*) FROM air_quality")
        print("Rows in table:", cur.fetchone()[0])