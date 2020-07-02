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
                 batch_rotate_param=None,
                 batch_size=None,
                 mutable=False,
                 for_update=False,
                 *args, **kwargs):

        super().__init__(*args, **kwargs)

        self.mysql_conn_id = mysql_conn_id
        self.sql = sql
        self.clickhouse_conn_id = clickhouse_conn_id
        self.clickhouse_table = clickhouse_table
        self.parameters = parameters
        self.filters = filters
        self.limit = limit
        self.batch_rotate_field = batch_rotate_field
        self.batch_rotate_param = batch_rotate_param
        self.batch_size = batch_size
        self.mutable = mutable
        self.for_update = for_update

    def get_cleaned_records(self, hook, max_id=None):
        sql = self.sql.format(filters=self.filters, limit=self.limit)
        new_parameters = self.parameters.copy()

        if self.batch_rotate_field is not None:
            if self.batch_rotate_param is None:
                raise ValueError("With batch_rotate_field, batch_rotate_param must be passed")

            if max_id is not None:
                new_parameters.update({self.batch_rotate_param: max_id})
                filters = f"{self.filters} AND {self.batch_rotate_field} > %({self.batch_rotate_param})s"
                sql = self.sql.format(filters=filters, limit=self.limit)

        records = hook.get_records(sql, parameters=new_parameters)

        min_id = 0
        max_id = 0
        if len(records):
            min_id = records[0][0]
            max_id = records[-1][0]

        if self.mutable:
            cleaned_records = []

            for r in records:
                if self.for_update:
                    neg_entry = [i for i in r]
                    neg_entry.insert(0, -1)
                    cleaned_records.append(neg_entry)

                pos_entry = [i for i in r]
                pos_entry.insert(0, 1)
                cleaned_records.append(pos_entry)

            records = cleaned_records

        return records, min_id, max_id

    @staticmethod
    def stringify_insert_values(records):
        result = ""

        count = 0
        for rec in records:
            row = str(tuple([str(entry).replace("'", '"') for entry in rec]))

            if count > 0:
                row = f" {row}"

            result += row

            count += 1

        return result

    def process_in_batch(self, mysql_hook, ch_hook):
        max_id = None

        while True:
            records, min_id, max_id = self.get_cleaned_records(mysql_hook, max_id=max_id)

            records_len = len(records)

            if records_len > 0:
                insert_values = self.stringify_insert_values(records)
                query = f"INSERT INTO {self.clickhouse_table} VALUES {insert_values}"
                ch_hook.run(query)

            else:
                break

            if len(records) < (self.batch_size * 2 if self.for_update else self.batch_size):
                break

    def execute(self, context):
        mysql_hook = MySqlHook(self.mysql_conn_id)
        ch_hook = ClickHouseHook(self.clickhouse_conn_id)

        if self.batch_rotate_field is not None:
            self.process_in_batch(mysql_hook, ch_hook)
        else:
            records, _, _ = self.get_cleaned_records(mysql_hook)
            insert_values = self.stringify_insert_values(records)
            query = f"INSERT INTO {self.clickhouse_table} VALUES {insert_values}"
            ch_hook.run(query)
