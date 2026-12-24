-- PM2.5 and NO2 by wind speed (km/h), past hours only
SELECT CASE WHEN w.wind_speed < 10 THEN '1. weak'
            WHEN w.wind_speed < 20 THEN '2. medium'
            ELSE '3. strong' END AS wind,
       COUNT(*) AS hours,
       ROUND(AVG(a.pm2_5)::numeric, 1) AS avg_pm25,
       ROUND(AVG(a.nitrogen_dioxide)::numeric, 1) AS avg_no2
FROM air_quality a
JOIN weather w ON a.time = w.time
WHERE NOT a.is_forecast
GROUP BY wind
ORDER BY wind;