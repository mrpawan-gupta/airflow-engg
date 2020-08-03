from datetime import timedelta

import airflow

from dags.etl.base_etl import default_args, create_dag_tasks, template_search_path
from common.constants import ETL_TYPE_USERS, CH_TABLE_USERS

etl_info = {
    "create_filters": f"AND ub.created >= %(last_etl_time)s AND ub.created < %(etl_start_time)s",
    "update_filters": f"""AND ub.id IN (
                            SELECT DISTINCT(id) AS id
                            FROM (SELECT id FROM common_userbiz
                                  WHERE updated >= %(last_etl_time)s AND created <= %(last_etl_time)s
                                  UNION
                                  SELECT userbiz_id AS id FROM common_userbizprofile
                                  WHERE updated >= %(last_etl_time)s AND created <= %(last_etl_time)s
                            ) AS fs ORDER BY fs.id)
                      """,
    "ch_table": CH_TABLE_USERS,
    "last_etl_time_query": f"SELECT toDateTime(MAX(created), 'America/Los_Angeles') "
                           f"FROM {CH_TABLE_USERS}",
    "batch_rotate_field": "ub.id",
    "batch_rotate_param": "ub_id",
    "mutable": True
}
dag_name = f"{ETL_TYPE_USERS}_etl"

dag = airflow.DAG(
    dag_name,
    schedule_interval=timedelta(minutes=10),
    dagrun_timeout=timedelta(minutes=15),
    template_searchpath=template_search_path,
    default_args=default_args,
)

create_dag_tasks(dag, ETL_TYPE_USERS, etl_info)
