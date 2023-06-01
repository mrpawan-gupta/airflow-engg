from datetime import timedelta
import airflow

from common.operators.sqs_to_es import SQSToES
from common.constants import (
    AWS_CONN_ID, VAR_EVENT_LOG_QUEUE_URL,
    VAR_POS_INT_EVENT_LOG_QUEUE_URL,
    VAR_STAGING_EVENT_LOG_QUEUE_URL
)
from event_log.es.doc import ExtRqstLogDoc, StagingExtRqstLogDoc, PosIntExtRqstLogDoc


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
    schedule_interval='*/1 * * * *',
    dagrun_timeout=timedelta(minutes=30),
    default_args=default_args,
    max_active_runs=20,
    catchup=False
)

sqs_to_es_task = SQSToES(
    task_id="event_log_ext_rqst",
    aws_conn_id=AWS_CONN_ID,
    queue_url_var=VAR_EVENT_LOG_QUEUE_URL,
    es_doc_class=ExtRqstLogDoc,
    dag=dag
)

pos_int_dag = airflow.DAG(
    "pos_int_ext_rqst_event_log",
    schedule_interval='*/1 * * * *',
    dagrun_timeout=timedelta(minutes=15),
    default_args=default_args,
    max_active_runs=1,
    catchup=False
)

pos_int_sqs_to_es_task = SQSToES(
    task_id="pos_int_event_log_ext_rqst",
    aws_conn_id=AWS_CONN_ID,
    queue_url_var=VAR_POS_INT_EVENT_LOG_QUEUE_URL,
    es_doc_class=PosIntExtRqstLogDoc,
    dag=pos_int_dag
)

staging_dag = airflow.DAG(
    "staging_ext_rqst_event_log",
    schedule_interval='*/1 * * * *',
    dagrun_timeout=timedelta(minutes=15),
    default_args=default_args,
    max_active_runs=1,
    catchup=False
)

staging_sqs_to_es_task = SQSToES(
    task_id="staging_event_log_ext_rqst",
    aws_conn_id=AWS_CONN_ID,
    queue_url_var=VAR_STAGING_EVENT_LOG_QUEUE_URL,
    es_doc_class=StagingExtRqstLogDoc,
    dag=staging_dag
)
