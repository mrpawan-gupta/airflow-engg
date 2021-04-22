import logging
import datetime
from typing import List

from airflow.models import BaseOperator
from airflow.providers.mysql.hooks.mysql import MySqlHook
from airflow_clickhouse_plugin.hooks import ClickHouseHook

from elasticsearch_dsl import Search, Q
from ..utils import get_es_conn, stringify_ch_insert_values


logger = logging.getLogger(__name__)


class ElasticToClickHouseOperator(BaseOperator):
    ui_color = '#03ad1c'

    MAX_BATCH_SIZE = 5000

    def __init__(self,
                 es_index_pattern: str,
                 es_fields_ch_ordered: List,

                 ch_conn_id: str,
                 ch_table: str,

                 mysql_conn_id: str,
                 sql: str,

                 batch_size: int,
                 *args, **kwargs):

        super().__init__(*args, **kwargs)

        if batch_size > self.MAX_BATCH_SIZE:
            raise ValueError(f"Batch size can not be more than {self.MAX_BATCH_SIZE}")

        self.mysql_conn_id = mysql_conn_id
        self.mysql_hook = MySqlHook(mysql_conn_id)
        self.sql = sql

        self.ch_conn_id = ch_conn_id
        # self.ch_hook = ClickHouseHook(ch_conn_id)
        self.ch_table = ch_table

        self.es_conn = get_es_conn()
        self.es_index_pattern = es_index_pattern
        self.es_fields_ch_ordered = es_fields_ch_ordered

        self.batch_size = batch_size

    def get_cleaned_records(self, start_dt, end_dt, offset):
        s = Search(using=self.es_conn, index=self.es_index_pattern)
        s = s.filter('range', created={'gte': start_dt, 'lt': end_dt})
        s = s.sort('created')
        s = s.source(self.es_fields_ch_ordered)

        cleaned_records = []
        records_processed = 0
        while records_processed < self.batch_size:
            es_records = s[offset:offset+1000].execute()
            if len(es_records) == 0:
                break

            for r in es_records:
                tmp = [r.meta.id]
                r_dict = r.to_dict()
                tmp += [r_dict[k] for k in self.es_fields_ch_ordered]
                cleaned_records.append(tmp)

            records_processed += len(es_records)

        return cleaned_records, offset + records_processed

    def process(self, start_dt, end_dt):
        offset = 0
        while True:
            records, offset = self.get_cleaned_records(start_dt, end_dt,  offset=offset)
            if len(records) == 0:
                break
            insert_values = stringify_ch_insert_values(records)
            query = f"INSERT INTO {self.ch_table} VALUES {insert_values}"
            self.ch_hook.run(query)

    def execute(self, context):
        etl_meta = context['ti'].xcom_pull(task_ids='setup_task')
        parameters = etl_meta['parameters']
        start_dt = (parameters['last_etl_time'] - datetime.timedelta(minutes=1))\
            .replace(second=0, microsecond=0)
        end_dt = (parameters['etl_start_time'] - datetime.timedelta(minutes=1))\
            .replace(second=0, microsecond=0)
        self.process(start_dt, end_dt)
