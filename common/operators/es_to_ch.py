import datetime
import decimal

from airflow.models import BaseOperator
from airflow_clickhouse_plugin.hooks import ClickHouseHook

from elasticsearch_dsl import Search, Q
from ..utils import get_es_conn


class ESToCHOperator(BaseOperator):
    ui_color = '#39de01d'

    MAX_BATCH_SIZE = 5000

    def __init__(self,
                 ch_conn_id,
                 ch_table,
                 filters=None,
                 batch_rotate_field=None,
                 batch_rotate_param=None,
                 batch_size=None,
                 mutable=False,
                 for_update=False,
                 *args, **kwargs):

        super().__init__(*args, **kwargs)

        if batch_size > self.MAX_BATCH_SIZE:
            raise ValueError(f"Batch size can not be more than {self.MAX_BATCH_SIZE}")

        self.ch_conn_id = ch_conn_id
        self.ch_table = ch_table
        self.ch_hook = ClickHouseHook(ch_conn_id)

        self.filters = filters
        self.batch_rotate_field = batch_rotate_field
        self.batch_rotate_param = batch_rotate_param
        self.batch_size = batch_size
        self.mutable = mutable
        self.for_update = for_update

    def get_cleaned_records(self, mysql_hook, ch_hook, parameters, max_id=None):
        sql = self.sql.format(filters=self.filters, limit=self.limit)
        new_parameters = parameters.copy()

        if self.batch_rotate_field is not None:
            if self.batch_rotate_param is None:
                raise ValueError("With batch_rotate_field, batch_rotate_param must be passed")

            if max_id is not None:
                new_parameters.update({self.batch_rotate_param: max_id})
                filters = f"{self.filters} AND {self.batch_rotate_field} > %({self.batch_rotate_param})s"
                sql = self.sql.format(filters=filters, limit=self.limit)

        mysql_records = mysql_hook.get_records(sql, parameters=new_parameters)

        min_id = 0
        max_id = 0
        if len(mysql_records):
            min_id = mysql_records[0][0]
            max_id = mysql_records[-1][0]
        else:
            return mysql_records, min_id, max_id
        records = mysql_records

        return records, min_id, max_id

    @staticmethod
    def stringify_insert_values(records):
        result = ""

        count = 0
        for rec in records:
            row = []
            for entry in rec:
                val = entry
                if isinstance(entry, (datetime.datetime, datetime.date)):
                    val = str(entry)
                if isinstance(entry, str):
                    val = entry.replace('"', '').replace("'", "")
                if isinstance(entry, decimal.Decimal):
                    val = float(entry)

                row.append(val)

            row = str(tuple(row))

            if count > 0:
                row = f" {row}"

            result += row

            count += 1

        return result

    def process(self, parameters):
        while True:
            records, min_id, max_id = self.get_cleaned_records(parameters)

            records_len = len(records)

            if records_len > 0:
                insert_values = self.stringify_insert_values(records)
                query = f"INSERT INTO {self.ch_table} VALUES {insert_values}"
                self.ch_hook.run(query)
            else:
                break

            if len(records) < self.batch_size:
                break

    def execute(self, context):
        etl_meta = context['ti'].xcom_pull(task_ids='setup_task')
        parameters = etl_meta['parameters']
        self.process(parameters=parameters)
