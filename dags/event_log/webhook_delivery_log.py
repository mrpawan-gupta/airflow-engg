from datetime import timedelta
import airflow

from common.operators.sqs_to_es import SQSToES
from common.constants import (
    AWS_CONN_ID, VAR_WEBHOOK_DELIVERY_QUEUE_URL
)
from event_log.es.doc import WebhookDeliveryDoc


default_args = {
    "owner": "event_log",
    "depends_on_past": False,
    "start_date": airflow.utils.dates.days_ago(2),
    "provide_context": True,
    "max_active_runs": 1,
    "catchup": False
}

dag = airflow.DAG(
    "webhook_delivery_event_log",
    schedule_interval='*/1 * * * *',
    dagrun_timeout=timedelta(minutes=15),
    default_args=default_args,
    max_active_runs=3,
    catchup=False
)

sqs_to_es_task = SQSToES(
    task_id="event_log_ext_rqst",
    aws_conn_id=AWS_CONN_ID,
    queue_url_var=VAR_WEBHOOK_DELIVERY_QUEUE_URL,
    es_doc_class=WebhookDeliveryDoc,
    dag=dag
)
