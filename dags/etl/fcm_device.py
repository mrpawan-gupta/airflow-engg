from datetime import timedelta

import airflow

from dags.etl.base_etl import default_args, create_dag_tasks, template_search_path
from common.constants import ETL_TYPE_FCM_DEVICE, CH_TABLE_FCM_DEVICE


etl_info = {
    "create_filters": f"AND d.created >= %(last_etl_time)s AND d.created <= %(etl_start_time)s",
    "update_filters": f"AND d.updated >= %(last_etl_time)s AND d.created <= %(last_etl_time)s",
    "ch_table": CH_TABLE_FCM_DEVICE,
    "batch_rotate_field": "d.id",
    "batch_rotate_param": "d_id",
    "mutable": True
}
dag_name = f"{ETL_TYPE_FCM_DEVICE}_etl"

dag = airflow.DAG(
    dag_name,
    schedule_interval='*/30 * * * *',
    dagrun_timeout=timedelta(minutes=10),
    template_searchpath=template_search_path,
    max_active_runs=1,
    default_args=default_args,
)

create_dag_tasks(dag, ETL_TYPE_FCM_DEVICE, etl_info)
