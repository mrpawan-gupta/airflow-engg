from datetime import timedelta

import airflow

from dags.etl.base_etl import default_args, create_dag_tasks, template_search_path
from common.constants import ETL_TYPE_PURCHASES, CH_TABLE_PURCHASES


etl_info = {
    "create_filters": f"AND p.created >= %(last_etl_time)s ANd p.created <= %(etl_start_time)s",
    "ch_table": CH_TABLE_PURCHASES,
    "batch_rotate_field": "p.id",
    "batch_rotate_param": "p_id",
    "mutable": False
}
dag_name = f"{ETL_TYPE_PURCHASES}_etl"

dag = airflow.DAG(
    dag_name,
    schedule_interval='*/10 * * * *',
    dagrun_timeout=timedelta(minutes=15),
    template_searchpath=template_search_path,
    max_active_runs=1,
    default_args=default_args,
)

create_dag_tasks(dag, ETL_TYPE_PURCHASES, etl_info)
