import requests
import pandas as pd

url = "https://air-quality-api.open-meteo.com/v1/air-quality"
params = {
    "latitude": 32.80,
    "longitude": 35.05,
    "hourly": "pm10,pm2_5,nitrogen_dioxide",
    "past_days": 7,
    "timezone": "Asia/Jerusalem",
    "timezone": "GMT",
}
response = requests.get(url, params=params, timeout=30)
response.raise_for_status()

df = pd.DataFrame(response.json()["hourly"])
df["time"] = pd.to_datetime(df["time"])
now = pd.Timestamp.now(tz="UTC").tz_localize(None) 
df["is_forecast"] = df["time"] > now
df.to_csv("air_quality.csv", index=False)
print(df.head())