from datetime import datetime, timedelta

from airflow import DAG
from airflow.operators.bash import BashOperator

with DAG(
    dag_id='weather_data_quality_pipeline',
    start_date=datetime(2026, 1, 1),
    schedule_interval='@daily',
    catchup=False,
    default_args={
        'retries': 1,
        'retry_delay': timedelta(minutes=5),
    },
    tags=['weather', 'data-quality', 'etl'],
) as dag:

    run_pipeline = BashOperator(
        task_id='run_main_pipeline',
        bash_command='cd /opt/airflow && python main.py',
    )

    run_pipeline
