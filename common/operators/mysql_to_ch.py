from airflow.models import BaseOperator
from airflow.hooks.mysql_hook import MySqlHook
from airflow.hooks.clickhouse_hook import ClickHouseHook


class MySQLToClickHouseOperator(BaseOperator):
    template_fields = ('sql',)
    template_ext = ('.sql',)
    ui_color = '#ededfd'

    def __init__(self,
                 mysql_conn_id,
                 sql,
                 clickhouse_conn_id,
                 clickhouse_table,
                 parameters={},
                 filters="",
                 limit="",
                 batch_rotate_field=None,
                 batch_size=None,
                 is_collapsing_mt=False,
                 *args, **kwargs):

        super().__init__(*args, **kwargs)

        self.mysql_conn_id = mysql_conn_id
        self.sql = sql
        self.clickhouse_conn_id = clickhouse_conn_id
        self.clickhouse_table = clickhouse_table
        self.parameters = parameters
        self.filters = filters
        self.limit = limit
        self.batch_rotate_field = batch_rotate_field,
        self.batch_size = batch_size
        self.is_collapsing_mt = is_collapsing_mt

    def get_cleaned_records(self, hook, sql, parameters, max_id=None):
        if self.batch_rotate_field is not None:
            if max_id is not None:
                raise ValueError("With batch_rotate_field, max_id must be passed")
            new_parameters = parameters.update({self.batch_rotate_field: max_id})
        else:
            new_parameters = parameters

        records = hook.get_records(sql, parameters=new_parameters)

        min_id = 0
        max_id = 0
        if len(records):
            min_id = records[0][0]
            max_id = records[-1][0]

        if self.is_collapsing_mt:
            cleaned_records = []

            for r in records:
                neg_entry = r[:]
                neg_entry.insert(0, -1)
                cleaned_records.append(neg_entry)

                pos_entry = r[:]
                pos_entry.insert(0, 1)
                cleaned_records.append(pos_entry)

            records = cleaned_records

        return records, min_id, max_id

    def process_in_batch(self, mysql_hook, ch_hook, sql):
        max_id_res = ch_hook.get_records(f"SELECT MAX(id) FROM {self.clickhouse_table};")
        max_id = max_id_res[0] if len(max_id_res) else 0

        while True:
            records, min_id, max_id = self.get_cleaned_records(mysql_hook, sql, max_id)

            records_len = len(records)

            if records_len > 0:
                pass
                # ch_hook.run(f"INSERT INTO {self.clickhouse_table} VALUES", records)
            else:
                break

            if len(records) < self.batch_size:
                break

    def execute(self, context):
        mysql_hook = MySqlHook(self.mysql_conn_id)
        ch_hook = ClickHouseHook(self.clickhouse_conn_id)
        sql = self.sql.format(filters=self.filters, limit=self.limit)

        if self.batch_rotate_field is not None:
            self.process_in_batch(mysql_hook, ch_hook, sql)
        else:
            records, _, _ = self.get_cleaned_records(mysql_hook, sql, self.parameters)
            # ch_hook.run(f"INSERT INTO {self.clickhouse_table} VALUES", records)
