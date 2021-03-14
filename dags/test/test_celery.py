import time
from datetime import timedelta
import logging

import airflow
from airflow.operators.python import PythonOperator

logger = logging.getLogger(__name__)


default_args = {
    "owner": "test",
    "depends_on_past": False,
    "start_date": airflow.utils.dates.days_ago(2),
    "provide_context": True,
    "max_active_runs": 1,
    "catchup": False
}


dag = airflow.DAG(
    "test_celery",
    schedule_interval='*/15 * * * *',
    dagrun_timeout=timedelta(minutes=12),
    default_args=default_args,
)


def start(**context):
    logger.info("setting up")


setup_task = PythonOperator(
    task_id='setup_task',
    python_callable=start,
    provide_context=True,
    dag=dag
)


def test_func1(**context):
    for i in range(20):
        time.sleep(i)
        logger.info(f"{i} sec passed on func 1")


func1_task = PythonOperator(
    task_id='func1',
    python_callable=test_func1,
    provide_context=True,
    dag=dag
)


def test_func2(**context):
    for i in range(30):
        time.sleep(i)
        logger.info(f"{i} sec passed on func 2")


func2_task = PythonOperator(
    task_id='func2',
    python_callable=test_func2,
    provide_context=True,
    dag=dag
)

setup_task >> func1_task
setup_task >> func2_task
