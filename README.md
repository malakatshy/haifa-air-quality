# Haifa Bay Air Quality

**Question:** When is the air around Haifa Bay more polluted, and how does it relate to wind?

## Pipeline
Open-Meteo APIs → Python → PostgreSQL (Docker) → SQL → Streamlit

![Pollution over time](images/timeline.png)
![Pollution by wind speed](images/wind.png)

## First findings (one week of data, December 2026)
- NO₂ was lower when the wind was stronger.
- PM2.5 was higher when the wind was stronger. Dust is a possible reason, not yet tested.

## Limitations
Model estimates (CAMS, about 11 km grid), not station measurements. Correlation is not causation.

## How to run
Requires Docker and Python. Create a `.env` file with `DB_PASSWORD=your_password`, then (Windows):

```
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
docker compose up -d
.venv\Scripts\python fetch.py
.venv\Scripts\python load.py
.venv\Scripts\python weather.py
.venv\Scripts\python -m streamlit run app.py
```

Data: Open-Meteo.com and CAMS ENSEMBLE data provider.