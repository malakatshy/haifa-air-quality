import requests
import psycopg
import os
from dotenv import load_dotenv
load_dotenv()

# 1. משיכה מה-API
params = {
    "latitude": 32.80,
    "longitude": 35.05,
    "hourly": "temperature_2m,wind_speed_10m,wind_direction_10m",
    "past_days": 7,
    "forecast_days": 5,
    "timezone": "GMT",
}
response = requests.get("https://api.open-meteo.com/v1/forecast", params=params, timeout=30)
response.raise_for_status()
h = response.json()["hourly"]

rows = list(zip(
    [t + "+00:00" for t in h["time"]],   # מסמנים שהזמן ב-UTC
    h["temperature_2m"], h["wind_speed_10m"], h["wind_direction_10m"],
))

# 2. טעינה למסד
with psycopg.connect(f"host=127.0.0.1 port=5433 dbname=air_quality user=air password={os.environ['DB_PASSWORD']}") as conn:
    with conn.cursor() as cur:
        cur.execute("""
            CREATE TABLE IF NOT EXISTS weather (
                time TIMESTAMPTZ PRIMARY KEY,
                temperature REAL,
                wind_speed REAL,
                wind_direction REAL
            )
        """)
        cur.executemany("""
            INSERT INTO weather VALUES (%s, %s, %s, %s)
            ON CONFLICT (time) DO UPDATE SET
                temperature = EXCLUDED.temperature,
                wind_speed = EXCLUDED.wind_speed,
                wind_direction = EXCLUDED.wind_direction
        """, rows)
        cur.execute("SELECT COUNT(*) FROM weather")
        print("Rows in table:", cur.fetchone()[0])