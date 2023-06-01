import codecs
import json
import logging
from datetime import timedelta

from airflow.exceptions import AirflowException
from airflow.models import BaseOperator, Variable
from airflow.providers.amazon.aws.hooks.sqs import SQSHook

from common.utils import ingest_in_bulk, chunks, decompress_str


logger = logging.getLogger(__name__)


class SQSToES(BaseOperator):
    ui_color = '#cd0f1'

    def __init__(self,
                 aws_conn_id,
                 queue_url_var,
                 es_doc_class,
                 *args, **kwargs):

        super().__init__(*args, **kwargs)

        self.aws_conn_id = aws_conn_id
        self.queue_url = Variable.get(queue_url_var)
        self.es_doc_class = es_doc_class

    def execute(self, context):
        sqs_hook = SQSHook(self.aws_conn_id)
        sqs_conn = sqs_hook.get_conn()

        processed_msgs = 0
        empty_check = 0
        empty_check_max = 3

        while processed_msgs < 60001 and empty_check < empty_check_max:
            msg_to_index = {}
            msg_entities = {}

            for i in range(40):
                sqs_msg_resp = sqs_conn.receive_message(QueueUrl=self.queue_url,
                                                        MaxNumberOfMessages=10,
                                                        WaitTimeSeconds=5)
                msgs = sqs_msg_resp.get("Messages", [])
                for msg in msgs:
                    try:
                        msg_id = msg['MessageId']
                        receipt_handle = msg['ReceiptHandle']
                        msg_body = json.loads(decompress_str(msg["Body"]))
                        msg_to_index[msg_id] = msg_body
                        msg_entities[msg_id] = {'Id': msg_id, 'ReceiptHandle': receipt_handle}
                    except KeyError as ex:
                        logger.error(f"ex_sqs_queue_process_error: {str(ex)}, msg: {msg}")

                if len(msgs) <= 2:
                    if empty_check < empty_check_max:
                        empty_check += 1
                        continue
                    else:
                        break
                else:
                    if empty_check > 0:
                        empty_check = 0

            if len(msg_to_index) > 0:
                ingest_in_bulk(msg_to_index.values(), self.es_doc_class.get_doc)

            if len(msg_entities) > 0:
                for chunk in chunks(list(msg_entities.values()), size=10):
                    result = sqs_conn.delete_message_batch(QueueUrl=self.queue_url, Entries=chunk)
                    if 'Successful' not in result:
                        raise AirflowException("unable to delete sqs messages")

            processed_msgs += len(msg_entities)
            logger.info(f"processed_msgs: {processed_msgs}")
