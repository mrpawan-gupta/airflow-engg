from datetime import timedelta

import airflow

from dags.etl.base_etl import default_args, create_dag_tasks, template_search_path
from common.constants import ETL_TYPE_ORDER_ITEMS, CH_TABLE_ORDER_ITEMS


etl_info = {
    "create_filters": f"AND o.created >= %(last_etl_time)s AND o.created < %(etl_start_time)s",
    "ch_table": CH_TABLE_ORDER_ITEMS,
    "last_etl_time_query": f"SELECT toDateTime(MAX(created), 'America/Los_Angeles') "
                           f"FROM {CH_TABLE_ORDER_ITEMS}",
    "batch_rotate_field": "oi.id",
    "batch_rotate_param": "oi_id",
    "mutable": False
}
dag_name = f"{ETL_TYPE_ORDER_ITEMS}_etl"

dag = airflow.DAG(
    dag_name,
    schedule_interval=timedelta(minutes=10),
    dagrun_timeout=timedelta(minutes=15),
    template_searchpath=template_search_path,
    default_args=default_args,
)

create_dag_tasks(dag, ETL_TYPE_ORDER_ITEMS, etl_info)
