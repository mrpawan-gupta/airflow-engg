from datetime import timedelta
import airflow

from common.operators.sqs_to_es import SQSToES
from common.constants import AWS_CONN_ID, VAR_EVENT_LOG_QUEUE_URL


default_args = {
    "owner": "event_log",
    "depends_on_past": False,
    "start_date": airflow.utils.dates.days_ago(2),
    "provide_context": True,
    "max_active_runs": 1,
    "catchup": False
}

dag = airflow.DAG(
    "ext_rqst_event_log",
    schedule_interval='*/2 * * * *',
    dagrun_timeout=timedelta(minutes=2),
    default_args=default_args,
    max_active_runs=2,
    catchup=False
)

sqs_to_es_task = SQSToES(
    task_id="event_log_ext_rqst",
    aws_conn_id=AWS_CONN_ID,
    queue_url_var=VAR_EVENT_LOG_QUEUE_URL,
    provide_context=True,
    dag=dag
)
