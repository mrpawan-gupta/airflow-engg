from airflow.models import BaseOperator
from airflow.hooks.mysql_hook import MySqlHook
from airflow.hooks.clickhouse_hook import ClickHouseHook


class MySQLToClickHouseOperator(BaseOperator):
    template_fields = ('sql',)
    template_ext = ('.sql',)
    ui_color = '#ededfd'

    def __init__(self,
                 mysql_conn_id,
                 mysql_query,
                 clickhouse_conn_id,
                 clickhouse_table,
                 *args, **kwargs):

        super().__init__(*args, **kwargs)

        self.mysql_conn_id = mysql_conn_id
        self.mysql_query = mysql_query
        self.clickhouse_conn_id = clickhouse_conn_id
        self.clickhouse_table = clickhouse_table

    def execute(self, context):
        mysql_hook = MySqlHook(self.mysql_conn_id)
        ch_hook = ClickHouseHook(self.clickhouse_conn_id)

        records = mysql_hook.get_records(self.mysql_query)

        print(context)
        print(self.mysql_conn_id)
        print(self.mysql_query)
        print(self.clickhouse_conn_id)
        print(self.clickhouse_table)
