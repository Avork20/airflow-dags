from datetime import timedelta
from airflow.utils.dates import days_ago
from airflow.decorators import dag, task

default_args = {
    "owner": "aleksandr-rybalchenko-may4988",
    "retries": 1,
    "retry_delay": timedelta(minutes=5),
}

@dag(
    dag_id="aleksandr-rybalchenko-may4988_3",
    default_args=default_args,
    description="DAG, version 3",
    schedule_interval="@daily",
    start_date=days_ago(2),
    catchup=False,
    tags=["test"],
)

def my_workflow():
    @task
    def push_xcom():
        return "Hello from DAG 3"
    push_xcom()

dag = my_workflow()

