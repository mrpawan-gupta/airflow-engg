from datetime import timedelta
import airflow

from common.operators.sqs_to_es import SQSToES
from common.constants import AWS_CONN_ID, VAR_WEBHOOK_DELIVERY_DL_QUEUE_URL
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
    "dlq_webhook_delivery_event_log",
    schedule_interval=None,
    dagrun_timeout=timedelta(minutes=60),
    default_args=default_args,
    max_active_runs=1,
    catchup=False
)

sqs_to_es_task = SQSToES(
    task_id="event_log_dlq_webhook_delivery",
    aws_conn_id=AWS_CONN_ID,
    queue_url_var=VAR_WEBHOOK_DELIVERY_DL_QUEUE_URL,
    es_doc_class=WebhookDeliveryDoc,
    dag=dag
)
