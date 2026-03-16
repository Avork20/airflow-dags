from datetime import timedelta
from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.utils.dates import days_ago

default_args = {
    "owner": "aleksandr-rybalchenko-may4988",
    "retries": 1,
    "retry_delay": timedelta(minutes=5),
}

dag = DAG(
    "aleksandr-rybalchenko-may4988_1",
    default_args=default_args,
    schedule_interval="@daily",
    start_date=days_ago(2),
    catchup=False,
)

def push_xcom(**context):
    return "Hello from DAG 1"

task = PythonOperator(
    task_id="push_xcom",
    python_callable=push_xcom,
    dag=dag
)

