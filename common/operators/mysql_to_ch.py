from airflow.models import BaseOperator
from airflow.hooks.mysql_hook import MySqlHook
from airflow.hooks.clickhouse_hook import ClickHouseHook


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

        if batch_size > self.MAX_BATCH_SIZE:
            raise ValueError(f"Batch size can not be more than {self.MAX_BATCH_SIZE}")

        self.mysql_conn_id = mysql_conn_id
        self.sql = sql
        self.ch_conn_id = ch_conn_id
        self.ch_table = ch_table
        self.parameters = parameters
        self.filters = filters
        self.limit = limit
        self.batch_rotate_field = batch_rotate_field
        self.batch_rotate_param = batch_rotate_param
        self.batch_size = batch_size
        self.mutable = mutable
        self.for_update = for_update

    def get_cleaned_records(self, mysql_hook, ch_hook, max_id=None):
        sql = self.sql.format(filters=self.filters, limit=self.limit)
        new_parameters = self.parameters.copy()

        if self.batch_rotate_field is not None:
            if self.batch_rotate_param is None:
                raise ValueError("With batch_rotate_field, batch_rotate_param must be passed")

            if max_id is not None:
                new_parameters.update({self.batch_rotate_param: max_id})
                filters = f"{self.filters} AND {self.batch_rotate_field} > %({self.batch_rotate_param})s"
                sql = self.sql.format(filters=filters, limit=self.limit)

        records = []
        mysql_records = mysql_hook.get_records(sql, parameters=new_parameters)

        min_id = 0
        max_id = 0
        if len(mysql_records):
            min_id = mysql_records[0][0]
            max_id = mysql_records[-1][0]

        if self.mutable:
            cleaned_records = []
            mysql_record_ids = str(tuple([int(rec[1]) for rec in mysql_records]))
            ch_records = ch_hook.get_records(f"SELECT * FROM {self.ch_table} "
                                             f"WHERE id IN {mysql_record_ids} "
                                             f"ORDER BY id, updated DESC")
            old_records = {}
            for ch_record in ch_records:
                # The first id will be sign as it's mutable, so second entry will be id
                ch_record_id = ch_record[1]
                if ch_record_id not in old_records:
                    old_records[ch_record_id] = ch_record

            for r in mysql_records:
                if self.for_update and r[1] in old_records:
                    neg_entry = [i for i in old_records[r[1]]]
                    neg_entry[0] = -1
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
            records, min_id, max_id = self.get_cleaned_records(mysql_hook, ch_hook, max_id=max_id)

            records_len = len(records)

            if records_len > 0:
                insert_values = self.stringify_insert_values(records)
                query = f"INSERT INTO {self.ch_table} VALUES {insert_values}"
                ch_hook.run(query)

            else:
                break

            if len(records) < (self.batch_size * 2 if self.for_update else self.batch_size):
                break

    def execute(self, context):
        mysql_hook = MySqlHook(self.mysql_conn_id)
        ch_hook = ClickHouseHook(self.ch_conn_id)

        if self.batch_rotate_field is not None:
            self.process_in_batch(mysql_hook, ch_hook)
        else:
            records, _, _ = self.get_cleaned_records(mysql_hook, ch_hook)
            insert_values = self.stringify_insert_values(records)
            query = f"INSERT INTO {self.ch_table} VALUES {insert_values}"
            ch_hook.run(query)
