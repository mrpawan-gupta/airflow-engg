import json
import logging
from datetime import timedelta

import airflow
from airflow.exceptions import AirflowException
from airflow.operators.python import PythonOperator
from airflow.providers.amazon.aws.hooks.sqs import SQSHook

from common.utils import ingest_in_bulk, chunks
from event_log.es.doc import ExtRqstLogDoc


logger = logging.getLogger(__name__)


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
    max_active_runs=1,
    catchup=False
)


def sqs_to_es(**context):
    sqs_hook = SQSHook("aws_default")
    sqs_conn = sqs_hook.get_conn()
    queue_url = 'https://sqs.ap-south-1.amazonaws.com/699354287866/event-logger'
    processed_msgs = 0
    empty_msg = False

    while processed_msgs < 5001 and not empty_msg:
        msg_json_list = []
        msg_entities = {}

        for i in range(50):
            msgs = sqs_conn.receive_message(QueueUrl=queue_url,
                                            MaxNumberOfMessages=10, WaitTimeSeconds=5)
            msg_body_list = msgs.get("Messages", [])
            for msg in msg_body_list:
                try:
                    msg_body = msg["Body"]
                    msg_json = json.loads(msg_body)
                    msg_json_list.append(msg_json)
                    msg_entities[msg['MessageId']] = {'Id': msg['MessageId'],
                                                      'ReceiptHandle': msg['ReceiptHandle']}
                except Exception as ex:
                    logger.info(f"error parsing sqs json - {ex}")

            if len(msg_body_list) == 0:
                empty_msg = True
                break

        if len(msg_json_list) > 0:
            ingest_in_bulk(msg_json_list, ExtRqstLogDoc.get_doc)

        if len(msg_entities) > 0:
            for chunk in chunks(list(msg_entities.values()), size=10):
                result = sqs_conn.delete_message_batch(QueueUrl=queue_url, Entries=chunk)
                if 'Successful' not in result:
                    raise AirflowException("unable to delete sqs messages")


sqs_to_es_task = PythonOperator(
    task_id="etl_ext_rqst_event_log",
    provide_context=True,
    python_callable=sqs_to_es,
    dag=dag
)
