# Airflow scheduler integration

This folder contains Docker Compose and DAG configuration for running the ETL pipeline with Apache Airflow.

**Simplified setup**: Uses SQLite (file-based) instead of PostgreSQL, so no separate database container is needed.

## Setup

1. Edit `airflow/.env` and set your OpenWeather API key:

```bash
OPENWEATHER_API_KEY=your_actual_key_here
CITIES=London,New York,Tokyo,Sydney
```

2. Start Airflow initialization:

```bash
docker compose up airflow-init
```

3. Start Airflow services:

```bash
docker compose up
```

4. Visit the Airflow UI at `http://localhost:8080` with username `admin` and password `admin`.

## Notes

- The DAG is in `dags/weather_pipeline_dag.py` and runs every day.
- It calls `python main.py` from the project root.
- Airflow metadata is stored in `airflow.db` (SQLite file).
- Your pipeline data (raw JSON, processed CSVs, reports) is saved to `data/` directories as before.
- No external database or Redis required!

## To stop

```bash
docker compose down
```
