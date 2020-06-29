from datetime import timedelta

import airflow
from airflow.models import Variable

from common.operators.mysql_to_ch import MySQLToClickHouseOperator
from common.constants import (
    MYSQL_CONN_ID, ETL_TYPE_USERS, CH_TABLE_USERS,
    CH_CONN_ID, ETL_BATCH_SIZE, VAR_ETL_SQL_PATH,
    VAR_LAST_ETL_TIME
)
from common.utils import get_ch_last_etl_time_from_table as get_last_etl_time


args = {
    "owner": "etl",
    "depends_on_past": False,
    "start_date": airflow.utils.dates.days_ago(2),
    "provide_context": True,
    "max_active_runs": 1
}

template_search_path = Variable.get(VAR_ETL_SQL_PATH)
last_etl_time = Variable.get(VAR_LAST_ETL_TIME, defaultValue=get_last_etl_time(f"SELECT MAX(updated) FROM {CH_TABLE_USERS}")

dag = airflow.DAG(
    'users_etl',
    schedule_interval=timedelta(minutes=10),
    dagrun_timeout=timedelta(minutes=15),
    template_searchpath=template_search_path,
    default_args=args,
)

config = {
    ETL_TYPE_USERS: {
        "filters": f"AND ub.updated >= %(last_etl_time)s AND ub.id > %(ub_id)s",
        "batch_rotate_field": "ub_id",
        "ch_table": CH_TABLE_USERS,
        "last_etl_time": last_etl_time or get_last_etl_time(f"SELECT MAX(updated) FROM {CH_TABLE_USERS}")
    }
}

mysql_to_ch = MySQLToClickHouseOperator(
    task_id='users_mysql_to_clickhouse',
    mysql_conn_id=MYSQL_CONN_ID,
    sql=f"extract_{ETL_TYPE_USERS}.sql",
    clickhouse_conn_id=CH_CONN_ID,
    clickhouse_table=CH_TABLE_USERS,
    filters=f"AND ub.updated >= %(last_etl_time)s AND ub.id > %(ub_id)s",
    limit=f"LIMIT {ETL_BATCH_SIZE}",
    parameters={"last_etl_time": last_etl_time},
    batch_rotate_field="ub_id",
    batch_size=ETL_BATCH_SIZE,
    is_collapsing_mt=True,
    dag=dag
)
