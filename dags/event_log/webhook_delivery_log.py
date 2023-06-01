from datetime import timedelta
import airflow

from common.operators.sqs_to_es import SQSToES
from common.constants import (
    AWS_CONN_ID, VAR_WEBHOOK_DELIVERY_QUEUE_URL, VAR_STAGING_WEBHOOK_DELIVERY_QUEUE_URL,
    VAR_POS_INT_WEBHOOK_DELIVERY_QUEUE_URL
)
from event_log.es.doc import WebhookDeliveryDoc, PosIntWebhookDeliveryDoc, StagingWebhookDeliveryDoc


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
    dagrun_timeout=timedelta(minutes=30),
    default_args=default_args,
    max_active_runs=20,
    catchup=False
)

sqs_to_es_task = SQSToES(
    task_id="event_log_webhook_delivery",
    aws_conn_id=AWS_CONN_ID,
    queue_url_var=VAR_WEBHOOK_DELIVERY_QUEUE_URL,
    es_doc_class=WebhookDeliveryDoc,
    dag=dag
)

pos_int_dag = airflow.DAG(
    "pos_int_webhook_delivery_event_log",
    schedule_interval='*/1 * * * *',
    dagrun_timeout=timedelta(minutes=15),
    default_args=default_args,
    max_active_runs=3,
    catchup=False
)

pos_int_sqs_to_es_task = SQSToES(
    task_id="pos_int_event_log_webhook_delivery",
    aws_conn_id=AWS_CONN_ID,
    queue_url_var=VAR_POS_INT_WEBHOOK_DELIVERY_QUEUE_URL,
    es_doc_class=PosIntWebhookDeliveryDoc,
    dag=pos_int_dag
)

staging_dag = airflow.DAG(
    "staging_webhook_delivery_event_log",
    schedule_interval='*/1 * * * *',
    dagrun_timeout=timedelta(minutes=15),
    default_args=default_args,
    max_active_runs=3,
    catchup=False
)

staging_sqs_to_es_task = SQSToES(
    task_id="staging_event_log_webhook_delivery",
    aws_conn_id=AWS_CONN_ID,
    queue_url_var=VAR_STAGING_WEBHOOK_DELIVERY_QUEUE_URL,
    es_doc_class=StagingWebhookDeliveryDoc,
    dag=staging_dag
)