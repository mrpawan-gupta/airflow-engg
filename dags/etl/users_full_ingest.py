from datetime import datetime, timedelta

import airflow
from airflow.models import Variable

from common.operators.mysql_to_s3 import MySQLToS3Operator
from common.constants import CONN_MYSQL_PROD, CONN_S3, EXTRACT_USERS


args = {
    "owner": "etl",
    "depends_on_past": False,
    "start_date": airflow.utils.dates.days_ago(2),
    "provide_context": True,
    "max_active_runs": 1
}

template_search_path = Variable.get("etl_sql_path")

dag = airflow.DAG(
    'users_full_ingest',
    schedule_interval=None,
    dagrun_timeout=timedelta(minutes=15),
    template_searchpath=template_search_path,
    default_args=args,
    max_active_runs=1
)

mysql_to_s3 = MySQLToS3Operator(
    task_id='users_mysql_to_s3',
    mysql_conn_id=CONN_MYSQL_PROD,
    sql=EXTRACT_USERS,
    dag=dag
)
