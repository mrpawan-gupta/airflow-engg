from datetime import timedelta

import airflow

from dags.etl.base_etl import default_args, create_dag_tasks, template_search_path
from common.constants import ETL_TYPE_ORDERS, CH_TABLE_ORDERS


etl_info = {
    "create_filters": f"AND co.created >= %(last_created_etl_time)s",
    "update_filters": f"AND co.updated > %(last_updated_etl_time)s "
                      f"AND co.created < %(last_created_etl_time)s",
    "ch_table": CH_TABLE_ORDERS,
    "last_created_time_query": f"SELECT toDateTime(MAX(created), 'America/Los_Angeles') "
                               f"FROM {CH_TABLE_ORDERS}",
    "last_updated_time_query": f"SELECT toDateTime(MAX(updated), 'America/Los_Angeles') "
                               f"FROM {CH_TABLE_ORDERS} "
                               f"WHERE created < %(last_created_time)s",
    "batch_rotate_field": "co.id",
    "batch_rotate_param": "co_id",
    "mutable": True
}
dag_name = f"{ETL_TYPE_ORDERS}_etl"

dag = airflow.DAG(
    dag_name,
    schedule_interval=timedelta(minutes=10),
    dagrun_timeout=timedelta(minutes=15),
    template_searchpath=template_search_path,
    default_args=default_args,
)

create_dag_tasks(dag, ETL_TYPE_ORDERS, etl_info)
