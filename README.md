# Weather Data Quality Monitoring Platform

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![PySpark](https://img.shields.io/badge/PySpark-3.x-orange)
![Airflow](https://img.shields.io/badge/Airflow-2.10.3-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-latest-red)

## Overview

Environmental monitoring systems rely on accurate and timely weather data for operational awareness and decision-making. However, data collected from external APIs may contain missing values, duplicate records, inconsistent schemas, or unexpected anomalies that can negatively impact downstream analytics.

This project implements an end-to-end data engineering pipeline that ingests live weather data from the OpenWeather API, performs data quality validation using PySpark, generates automated quality reports, and provides monitoring capabilities through a Streamlit dashboard.

The pipeline supports both manual execution and automated orchestration using Apache Airflow.

---

## Problem Statement

Organizations that consume external weather data require mechanisms to ensure incoming data remains accurate, complete, and trustworthy.

This project addresses common data quality challenges by:

- Detecting missing values
- Identifying duplicate records
- Validating schema consistency
- Checking abnormal temperature and humidity readings
- Generating automated quality reports
- Monitoring pipeline execution and data quality trends

---

## System Architecture

```
OpenWeather API → Data Ingestion (requests) → Raw JSON Storage
                        ↓
                PySpark Transformation
                        ↓
          Data Validation Layer (quality checks)
                        ↓
            Report Generation + Processed Data
                        ↓
          Streamlit Dashboard + Pipeline Logs
                        
Optional: Apache Airflow Scheduler (Docker) for automation
```

---

## Technology Stack

| Category | Technology |
|----------|-----------|
| Programming Language | Python 3.10+ |
| Data Processing | PySpark, Pandas |
| Data Source | OpenWeather API |
| Workflow Orchestration | Apache Airflow 2.10.3 |
| Data Visualization | Streamlit |
| Logging | Python Logging |
| Container Orchestration | Docker, Docker Compose |
| Version Control | Git, GitHub |

---

## Key Features

### Automated Data Ingestion
- Retrieves live weather data from the OpenWeather API
- Supports multiple city locations
- Stores raw API responses as JSON snapshots
- Preserves historical records for auditing and analysis

### Data Transformation
- Processes nested JSON structures using PySpark
- Standardizes schema and data types
- Adds ingestion timestamps and metadata
- Produces analytics-ready datasets

### Data Quality Validation

Performs automated validation checks:
- **Missing values**: Detects null/NaN across all fields
- **Duplicates**: Identifies duplicate city-timestamp combinations
- **Temperature**: Validates range -90°C to +60°C
- **Humidity**: Validates range 0-100%
- **Schema**: Ensures consistent column structure
- **Data completeness**: Measures overall dataset completeness

### Quality Reporting
Generates quality reports containing:
- Total records processed
- Validation failures
- Missing value statistics
- Duplicate record counts
- Overall data quality score (0-100)

### Monitoring Dashboard
Interactive Streamlit dashboard providing:
- Latest weather observations
- Data quality metrics and KPIs
- Validation results
- Temperature trends by city
- Humidity trends by city
- Pipeline execution status

### Workflow Automation
Two execution methods:

**Manual Execution:**
```bash
python main.py
```

**Automated Execution (Airflow + Docker):**
- Scheduled daily pipeline runs
- Workflow monitoring and task dependencies
- Failure tracking and retry logic
- Historical execution logs

---

## Getting Started

### Prerequisites
- Python 3.10+
- OpenWeather API Key (free tier available)
- Docker Desktop (optional, for Airflow)

### Installation

1. **Clone the repository:**
```bash
git clone https://github.com/yuhan00000/weather-data-quality-monitoring-platform.git
cd weather-data-quality-monitoring-platform
```

2. **Create and activate virtual environment:**
```bash
python -m venv .venv

# Unix/Mac
source .venv/bin/activate

# Windows PowerShell
.venv\Scripts\Activate.ps1
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

4. **Verify installation:**
```bash
python -c "import pyspark; import streamlit; import pandas; print('✓ All dependencies installed')"
```

5. **Set environment variables:**
```bash
# Unix/Mac
export OPENWEATHER_API_KEY=your_api_key_here
export CITIES="London,New York,Tokyo,Sydney"

# Windows PowerShell
$env:OPENWEATHER_API_KEY = "your_api_key_here"
$env:CITIES = "London,New York,Tokyo,Sydney"
```

---

## Running the Project

### Option 1: Manual Execution (Recommended for Development)

```bash
python main.py
```

This will:
1. Fetch weather data for configured cities
2. Transform raw JSON with PySpark
3. Run validation checks
4. Generate quality reports in `data/reports/`
5. Save processed data to `data/processed/`

### Option 2: Launch Streamlit Dashboard

```bash
streamlit run src/dashboard/app.py
```

Opens interactive dashboard at `http://localhost:8501`

### Option 3: Run with Airflow (Docker)

Navigate to `airflow/` folder:

```bash
cd airflow

# Initialize database
docker compose up airflow-init

# Start all services
docker compose up -d

# Monitor containers
docker ps
```

**Access Airflow UI:**
- URL: `http://localhost:8080`
- Username: `admin`
- Password: `admin`

**Enable and trigger DAG:**
1. Click `weather_data_quality_pipeline` in DAG list
2. Toggle switch to enable DAG
3. Click "Trigger DAG" button
4. Monitor execution in Airflow UI
5. Check outputs in `data/processed/` and `data/reports/`

**Note:** Airflow only runs the ETL pipeline (`python main.py`). Dashboard must be run separately

---

## Screenshots

- **Streamlit Dashboard:** See `screenshots/dashboard.png`
- **Airflow DAG Execution:** See `screenshots/airflow_dag.png`
- **Quality Report Sample:** See `data/reports/` for CSV outputs