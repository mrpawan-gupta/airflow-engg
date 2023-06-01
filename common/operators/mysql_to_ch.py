import datetime
import decimal
import logging

from airflow.models import BaseOperator
from airflow.providers.mysql.hooks.mysql import MySqlHook
from airflow_clickhouse_plugin.hooks import ClickHouseHook

from ..utils import stringify_ch_insert_values, chunks

logging.basicConfig()
logger = logging.getLogger(__name__)


class MySQLToClickHouseOperator(BaseOperator):
    template_fields = ('sql',)
    template_ext = ('.sql',)
    ui_color = '#ededfd'

    MAX_BATCH_SIZE = 3000

    def __init__(self,
                 mysql_conn_id,
                 sql,
                 ch_conn_id,
                 ch_table,
                 filters="",
                 limit="",
                 batch_rotate_field=None,
                 batch_rotate_param=None,
                 batch_size=None,
                 mutable=False,
                 for_update=False,
                 *args, **kwargs):

        super().__init__(*args, **kwargs)

        if batch_size > self.MAX_BATCH_SIZE:
            raise ValueError(f"Batch size can not be more than {self.MAX_BATCH_SIZE}")

        self.mysql_conn_id = mysql_conn_id
        self.sql = sql
        self.ch_conn_id = ch_conn_id
        self.ch_table = ch_table
        self.filters = filters
        self.limit = limit
        self.batch_rotate_field = batch_rotate_field
        self.batch_rotate_param = batch_rotate_param
        self.batch_size = batch_size
        self.mutable = mutable
        self.for_update = for_update

    def clean_update_records(self, new_records, old_records):
        for i, v in enumerate(new_records):
            if v is None or (isinstance(v, str) and len(v.strip()) == 0):
                new_records[i] = old_records[i]

    def get_cleaned_records(self, mysql_hook, ch_hook, parameters, max_id=None, osu_chunk=None):
        sql = self.sql.format(filters=self.filters, limit=self.limit)
        new_parameters = parameters.copy()
        if osu_chunk is not None:
            new_parameters["order_ids"] = [i[0] for i in osu_chunk]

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

        if self.mutable:
            cleaned_records = []
            old_records = {}
            if self.for_update:
                mysql_record_ids = str(tuple([int(rec[0]) for rec in mysql_records]))
                ch_records = ch_hook.get_records(f"SELECT * FROM {self.ch_table} "
                                                 f"WHERE id IN {mysql_record_ids} "
                                                 f"ORDER BY id, updated DESC")
                for ch_record in ch_records:
                    # The first id will be sign as it's mutable, so second entry will be id
                    ch_record_id = ch_record[1]

                    cleaned_ch_record = []
                    for e in ch_record:
                        if isinstance(e, bytes):
                            e = "".join(map(chr, e))
                        cleaned_ch_record.append(e)

                    if ch_record_id not in old_records:
                        old_records[ch_record_id] = cleaned_ch_record

            for r in mysql_records:
                if self.for_update and r[0] in old_records:
                    update_record = [i for i in old_records[r[0]][1:]]
                    self.clean_update_records(update_record, [i for i in r])
                    neg_entry = update_record
                    neg_entry.insert(0, -1)
                    cleaned_records.append(neg_entry)

                pos_entry = [i for i in r]
                pos_entry.insert(0, 1)
                cleaned_records.append(pos_entry)

            records = cleaned_records
        else:
            records = mysql_records

        return records, min_id, max_id

    def process_in_batch(self, mysql_hook, ch_hook, parameters, osu_chunk=None):
        max_id = None

        while True:
            records, min_id, max_id = self.get_cleaned_records(mysql_hook, ch_hook, parameters,
                                                               max_id=max_id, osu_chunk=osu_chunk)
            records_len = len(records)
            if records_len > 0:
                insert_values = stringify_ch_insert_values(records)
                query = f"INSERT INTO {self.ch_table} VALUES {insert_values}"
                ch_hook.run(query)

            else:
                break

            if len(records) < (self.batch_size * 2 if self.for_update else self.batch_size):
                break

    def execute(self, context):
        mysql_hook = MySqlHook(self.mysql_conn_id)
        ch_hook = ClickHouseHook(self.ch_conn_id)
        etl_meta = context['ti'].xcom_pull(task_ids='setup_task')
        if etl_meta:
            parameters = etl_meta['parameters']
        else:
            parameters = {}

        if self.batch_rotate_field is not None:
            if "common_order co" in self.sql:
                if self.for_update:
                    osu_query = """
                        SELECT DISTINCT(order_id) AS order_id
                        FROM common_orderstatusupdate
                        WHERE created >= %(last_etl_time)s
                        ORDER BY order_id
                    """
                    osu_records = mysql_hook.get_records(osu_query, parameters=parameters)
                    for chunk in chunks(osu_records, size=3000):
                        self.process_in_batch(mysql_hook, ch_hook, parameters, osu_chunk=chunk)
                else:
                    order_create_query = """
                        SELECT id
                        FROM common_order
                        WHERE created >= %(last_etl_time)s
                        AND co.created <= %(etl_start_time)s
                    """
                    last_etl_time = parameters["last_etl_time"]
                    etl_start_time = parameters["etl_start_time"]
                    if abs((etl_start_time - last_etl_time).total_seconds()) > 600:
                        new_last_etl_time = last_etl_time
                        new_etl_start_time = new_last_etl_time + datetime.timedelta(minutes=10)
                        while new_etl_start_time < etl_start_time:
                            parameters["last_etl_time"] = new_last_etl_time
                            parameters["etl_start_time"] = new_etl_start_time

                            new_ids = mysql_hook.get_records(order_create_query, parameters=parameters)
                            for chunk in chunks(new_ids, size=3000):
                                self.process_in_batch(mysql_hook, ch_hook, parameters, osu_chunk=chunk)

                            new_last_etl_time = new_etl_start_time
                            new_etl_start_time = new_last_etl_time + datetime.timedelta(minutes=10)

                        parameters["etl_start_time"] = etl_start_time
                        parameters["last_etl_time"] = parameters["last_etl_time"]
                    else:
                        new_ids = mysql_hook.get_records(order_create_query, parameters=parameters)
                        for chunk in chunks(new_ids, size=3000):
                            self.process_in_batch(mysql_hook, ch_hook, parameters, osu_chunk=chunk)
            else:
                self.process_in_batch(mysql_hook, ch_hook, parameters)
        else:
            records, _, _ = self.get_cleaned_records(mysql_hook, ch_hook, parameters)

            if len(records):
                insert_values = stringify_ch_insert_values(records)
                query = f"INSERT INTO {self.ch_table} VALUES {insert_values}"
                ch_hook.run(query)
