from datetime import timedelta

import airflow

from dags.etl.base_etl import default_args, create_dag_tasks, template_search_path


etl_info = {
    "create_filters": f"AND lpa.created >= %(last_etl_time)s AND lpa.created <= %(etl_start_time)s",
    "update_filters": f"""
                        AND lpa.updated >= %(last_etl_time)s
                        AND lpa.created < %(last_etl_time)s
                      """,
    "ch_table": "platform_location",
    "batch_rotate_field": "lpa.id",
    "batch_rotate_param": "lpa_id",
    "mutable": True
}
dag_name = f"platform_location_etl"

dag = airflow.DAG(
    dag_name,
    schedule_interval='0 */1 * * *',
    dagrun_timeout=timedelta(minutes=15),
    template_searchpath=template_search_path,
    max_active_runs=1,
    catchup=False,
    default_args=default_args,
)

create_dag_tasks(dag, "platform_location", etl_info)
