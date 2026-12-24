import os
import pandas as pd
import psycopg
import streamlit as st
from dotenv import load_dotenv

load_dotenv()

query = """
SELECT a.time, a.pm2_5, a.nitrogen_dioxide, w.wind_speed
FROM air_quality a
JOIN weather w ON a.time = w.time
WHERE NOT a.is_forecast
ORDER BY a.time
"""

with psycopg.connect(f"host=127.0.0.1 port=5433 dbname=air_quality user=air password={os.environ['DB_PASSWORD']}") as conn:
    cur = conn.execute(query)
    df = pd.DataFrame(cur.fetchall(), columns=[c.name for c in cur.description])

df["time"] = pd.to_datetime(df["time"], utc=True).dt.tz_convert("Asia/Jerusalem")

st.title("Haifa Bay Air Quality")
st.caption("Model estimates from Open-Meteo / CAMS, not station measurements")

st.subheader("Pollution over time (µg/m³)")
st.line_chart(df, x="time", y=["pm2_5", "nitrogen_dioxide"])

st.subheader("Average pollution by wind speed (km/h)")
df["wind"] = pd.cut(df["wind_speed"], [0, 10, 20, 999], right=False,
                    labels=["1. weak", "2. medium", "3. strong"])
by_wind = df.groupby("wind", observed=False)[["pm2_5", "nitrogen_dioxide"]].mean()
st.bar_chart(by_wind, stack=False)