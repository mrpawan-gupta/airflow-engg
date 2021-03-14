import json
import logging
from datetime import timedelta

import airflow
from airflow.exceptions import AirflowException
from airflow.operators.python import PythonOperator
from airflow.providers.amazon.aws.hooks.sqs import SQSHook

from common.utils import ingest_in_bulk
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
    schedule_interval='*/7 * * * *',
    dagrun_timeout=timedelta(minutes=5),
    default_args=default_args,
)


def sqs_to_es(**context):
    sqs_hook = SQSHook("aws_default")
    sqs_conn = sqs_hook.get_conn()
    queue_url = 'https://sqs.ap-south-1.amazonaws.com/699354287866/event-logger'
    processed_msgs = 0
    empty_msg = False

    while processed_msgs < 5001 or not empty_msg:
        msgs_json = []
        for i in range(50):
            msgs = sqs_conn.receive_message(QueueUrl=queue_url,
                                            MaxNumberOfMessages=10, WaitTimeSeconds=5)
            if "Messages" in msgs and msgs["Messages"]:
                for msg in msgs["Messages"]:
                    msg_entities = []
                    try:
                        msg_body = msg["Body"]
                        msg_json = json.loads(msg_body)
                        msgs_json.append(msg_json)
                        msg_entities.append(
                            {'Id': msg['MessageId'],
                             'ReceiptHandle': msg['ReceiptHandle']}
                        )

                    except Exception as ex:
                        logger.info(f"error parsing sqs json - {ex}")

                    if len(msg_entities) > 0:
                        result = sqs_conn.delete_message_batch(QueueUrl=queue_url, Entries=msg_entities)
                        if 'Successful' in result:
                            raise AirflowException("unable to delete sqs messages")
            else:
                empty_msg = True
                break

        ingest_in_bulk(msgs_json, ExtRqstLogDoc.get_doc)


sqs_to_es_task = PythonOperator(
    task_id="etl_ext_rqst_event_log",
    provide_context=True,
    python_callable=sqs_to_es,
    dag=dag
)
