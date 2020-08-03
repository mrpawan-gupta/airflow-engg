from datetime import timedelta

import airflow

from dags.etl.base_etl import default_args, create_dag_tasks, template_search_path
from common.constants import ETL_TYPE_POINTS_TXN, CH_TABLE_POINTS_TXN

etl_info = {
    "create_filters": f"AND pt.created >= %(last_etl_time)s AND pt.created < %(etl_start_time)s",
    "ch_table": CH_TABLE_POINTS_TXN,
    "last_etl_time_query": f"SELECT toDateTime(MAX(created), 'America/Los_Angeles') "
                           f"FROM {CH_TABLE_POINTS_TXN}",
    "batch_rotate_field": "pt.id",
    "batch_rotate_param": "pt_id",
}
dag_name = f"{ETL_TYPE_POINTS_TXN}_etl"

dag = airflow.DAG(
    dag_name,
    schedule_interval=timedelta(minutes=10),
    dagrun_timeout=timedelta(minutes=15),
    template_searchpath=template_search_path,
    default_args=default_args,
)

create_dag_tasks(dag, ETL_TYPE_POINTS_TXN, etl_info)
