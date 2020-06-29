from datetime import timedelta

import airflow
from airflow.models import Variable

from common.operators.mysql_to_ch import MySQLToClickHouseOperator
from common.constants import (
    MYSQL_CONN_ID, ETL_TYPE_USERS, CH_TABLE_USERS,
    CH_CONN_ID
)


args = {
    "owner": "etl",
    "depends_on_past": False,
    "start_date": airflow.utils.dates.days_ago(2),
    "provide_context": True,
    "max_active_runs": 1
}

template_search_path = Variable.get("etl_sql_path")

dag = airflow.DAG(
    'users_etl',
    schedule_interval=timedelta(minutes=10),
    dagrun_timeout=timedelta(minutes=15),
    template_searchpath=template_search_path,
    default_args=args,
)

mysql_to_ch = MySQLToClickHouseOperator(
    task_id='users_mysql_to_clickhouse',
    mysql_conn_id=MYSQL_CONN_ID,
    mysql_query=f"extract_{ETL_TYPE_USERS}.sql",
    clickhouse_conn_id=CH_CONN_ID,
    clickhouse_table=CH_TABLE_USERS,
    dag=dag
)
