from datetime import datetime, timedelta

from airflow import DAG
from airflow.operators.bash import BashOperator

default_args = {"retries": 1, "retry_delay": timedelta(minutes=1)}

with DAG(
    dag_id="sales_pipeline",
    start_date=datetime(2026, 1, 1),
    schedule_interval="*/10 * * * *",
    catchup=False,
    default_args=default_args,
) as dag:

    load_raw = BashOperator(
        task_id="load_kafka_to_warehouse",
        bash_command="python /opt/airflow/consumer/consumer.py",
    )

    run_dbt = BashOperator(
        task_id="run_dbt_models",
        bash_command="cd /opt/airflow/dbt && dbt run --profiles-dir .",
    )

    load_raw >> run_dbt
