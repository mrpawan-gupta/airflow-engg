from airflow.models import BaseOperator
from airflow.hooks.mysql_hook import MySqlHook


class MySQLTOS3Operator(BaseOperator):
    template_fields = ('sql',)
    template_ext = ('.sql',)
    ui_color = '#ededed'

    def __init__(self, mysql_conn_id, sql, *args, **kwargs):

        super().__init__(*args, **kwargs)

        self.mysql_conn_id = mysql_conn_id
        self.sql = sql

    def execute(self, context):
        mysql_hook = MySqlHook(self.mysql_conn_id)
        data = self.get_data(mysql_hook)

    def get_data(self, mysql_hook):
        return 1
