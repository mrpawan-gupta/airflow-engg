from datetime import timedelta

import airflow

from dags.etl.base_etl import default_args, create_dag_tasks, template_search_path
from common.constants import ETL_TYPE_BIZ_LOCATIONS, CH_TABLE_BIZ_LOCATIONS

etl_info = {
    "create_filters": f"AND bl.created >= %(last_created_etl_time)s",
    # "update_filters": f"AND bl.updated > %(last_updated_etl_time)s "
    #                   f"AND bl.created < %(last_created_etl_time)s",
    "ch_table": CH_TABLE_BIZ_LOCATIONS,
    "last_created_time_query": f"SELECT toDateTime(MAX(created), 'America/Los_Angeles') "
                               f"FROM {CH_TABLE_BIZ_LOCATIONS}",
    # "last_updated_time_query": f"SELECT MAX(updated) FROM {CH_TABLE_BIZ_LOCATIONS} "
    #                            f"WHERE created < %(last_created_time)s",
    "batch_rotate_field": "bl.id",
    "batch_rotate_param": "bl_id",
    "mutable": False
}
dag_name = f"{ETL_TYPE_BIZ_LOCATIONS}_etl"

dag = airflow.DAG(
    dag_name,
    schedule_interval=timedelta(minutes=10),
    dagrun_timeout=timedelta(minutes=15),
    template_searchpath=template_search_path,
    default_args=default_args,
)

create_dag_tasks(dag, ETL_TYPE_BIZ_LOCATIONS, etl_info)
