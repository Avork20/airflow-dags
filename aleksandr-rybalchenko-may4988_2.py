from datetime import timedelta
from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.utils.dates import days_ago

def push_xcom():
    return "Hello from DAG 2"

default_args = {
    "owner": "aleksandr-rybalchenko-may4988",
    "retries": 1,
    "retry_delay": timedelta(minutes=5),
}

with DAG(
    "aleksandr-rybalchenko-may4988_2",
    default_args=default_args,
    description="DAG, version 2",
    schedule_interval="@daily",
    start_date=days_ago(2),
    catchup=False,
    tags=["theory"],
) as dag:

    task = PythonOperator(
        task_id="push_xcom",
        python_callable=push_xcom
    )