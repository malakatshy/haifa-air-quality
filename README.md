# Haifa Bay Air Quality

**Live dashboard:** https://haifa-air-quality.streamlit.app/

**Question:** When is the air around Haifa Bay more polluted, and how does it relate to wind?

## Pipeline
Open-Meteo APIs → Python → PostgreSQL (Neon) → SQL → Streamlit

- **Ingestion:** hourly air quality and weather data, stored in UTC.
- **Loading:** upsert on the timestamp, so reruns create no duplicates.
- **Automation:** GitHub Actions updates the database daily.
- **Analysis:** SQL joins pollution with wind data (see `analysis.sql`).
- **Local development:** PostgreSQL 17 with Docker Compose.

## Dashboard
Screenshots from the first week of data.

![Pollution over time](images/timeline.png)
![Pollution by wind speed](images/wind.png)

## First findings (one week of data, December 2026)
- NO₂ was lower when the wind was stronger.
- PM2.5 was higher when the wind was stronger. Dust is a possible reason, not yet tested.

## Limitations
- Model estimates (CAMS, about 11 km grid), not station measurements.
- One week is a small sample.
- Correlation is not causation.

## How to run locally (Windows)
Requires Python 3.12 and Docker Desktop.

Create a `.env` file:

```
DB_PASSWORD=your_password
DATABASE_URL=postgresql://air:your_password@127.0.0.1:5433/air_quality
```

Then run:

```
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
docker compose up -d
.venv\Scripts\python fetch.py
.venv\Scripts\python load.py
.venv\Scripts\python weather.py
.venv\Scripts\python -m streamlit run app.py
```

## Data
[Open-Meteo](https://open-meteo.com/) and CAMS ENSEMBLE data provider.