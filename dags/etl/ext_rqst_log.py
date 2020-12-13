from datetime import timedelta

import airflow

from dags.etl.base_etl import default_args, create_dag_tasks, template_search_path
from common.constants import ETL_TYPE_EXT_RQST_LOG, CH_TABLE_EXT_RQST_LOG

etl_info = {
    "create_filters": f"AND esl.created >= %(last_etl_time)s AND esl.created <= %(etl_start_time)s ",
    "ch_table": CH_TABLE_EXT_RQST_LOG,
    "batch_rotate_field": "esl.id",
    "batch_rotate_param": "esl_id",
    "mutable": False
}
dag_name = f"{ETL_TYPE_EXT_RQST_LOG}_etl"

dag = airflow.DAG(
    dag_name,
    schedule_interval='*/15 * * * *',
    dagrun_timeout=timedelta(minutes=14),
    template_searchpath=template_search_path,
    default_args=default_args,
)

create_dag_tasks(dag, ETL_TYPE_EXT_RQST_LOG, etl_info, batch_size=200)
