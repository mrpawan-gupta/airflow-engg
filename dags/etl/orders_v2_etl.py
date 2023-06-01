from datetime import timedelta

import airflow

from dags.etl.base_etl import default_args, create_dag_tasks, template_search_path
from common.constants import ETL_TYPE_ORDERS, CH_TABLE_ORDERS


etl_info = {
    "create_filters": f"""
                        AND co.created >= %(last_etl_time)s
                        AND co.created <= %(etl_start_time)s
                        AND co.id IN %(order_ids)s
                      """,
    "update_filters": f"""
                        AND co.created < %(last_etl_time)s
                        AND co.id IN %(order_ids)s
                      """,
    "ch_table": "default.orders_v3",
    "batch_rotate_field": "co.id",
    "batch_rotate_param": "co_id",
    "mutable": True
}
dag_name = f"orders_v2_etl"

dag = airflow.DAG(
    dag_name,
    schedule_interval='*/5 * * * *',
    dagrun_timeout=timedelta(minutes=30),
    template_searchpath=template_search_path,
    max_active_runs=1,
    default_args=default_args,
)

create_dag_tasks(dag, "orders_v2", etl_info)
