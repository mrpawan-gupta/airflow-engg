from datetime import timedelta

import airflow

from dags.etl.base_etl import default_args, create_dag_tasks, template_search_path
from common.constants import ETL_TYPE_BIZ_LOCATIONS, CH_TABLE_BIZ_LOCATIONS

etl_info = {
    "create_filters": f"AND bl.created >= %(last_etl_time)s AND bl.created <= %(etl_start_time)s",
    # "update_filters": f"AND bl.updated >= %(last_etl_time)s "
    #                   f"AND bl.created < %(last_etl_time)s",
    "ch_table": CH_TABLE_BIZ_LOCATIONS,
    "last_etl_time_query": f"SELECT toDateTime(MAX(created), 'America/Los_Angeles') "
                           f"FROM {CH_TABLE_BIZ_LOCATIONS}",
    "batch_rotate_field": "bl.biz_location_id",
    "batch_rotate_param": "bl_id",
    "mutable": True,
    "allow_update": False
}

dag_name = f"{ETL_TYPE_BIZ_LOCATIONS}_etl"

dag = airflow.DAG(
    dag_name,
    schedule_interval='*/10 * * * *',
    dagrun_timeout=timedelta(minutes=7),
    template_searchpath=template_search_path,
    default_args=default_args,
)

create_dag_tasks(dag, ETL_TYPE_BIZ_LOCATIONS, etl_info)
