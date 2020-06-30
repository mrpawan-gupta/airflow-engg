import airflow
from airflow.models import Variable

from common.operators.mysql_to_ch import MySQLToClickHouseOperator
from common.constants import (
    MYSQL_CONN_ID, CH_TABLE_USERS, CH_CONN_ID, ETL_BATCH_SIZE,
    VAR_ETL_SQL_PATH,
)
from common.utils import get_timestamp_from_ch


default_args = {
    "owner": "etl",
    "depends_on_past": False,
    "start_date": airflow.utils.dates.days_ago(2),
    "provide_context": True,
    "max_active_runs": 1,
    "catchup": False
}

template_search_path = Variable.get(VAR_ETL_SQL_PATH)


def create_dag_tasks(dag, etl_type, etl_info):
    create_parameters = {}
    update_parameters = {}

    if "last_created_time_query" in etl_info:
        last_created_time = get_timestamp_from_ch(etl_info["last_created_time_query"])
        create_parameters["last_created_etl_time"] = last_created_time
        update_parameters["last_created_etl_time"] = last_created_time

    if "last_updated_time_query" in etl_info:
        last_updated_time = get_timestamp_from_ch(etl_info["last_updated_time_query"],
                                                  parameters={"last_created_time": last_created_time})
        update_parameters["last_updated_etl_time"] = last_updated_time

    create_mysql_to_ch = MySQLToClickHouseOperator(
        task_id=f'{etl_type}_create_mysql_to_ch',
        mysql_conn_id=MYSQL_CONN_ID,
        sql=f"extract_{etl_type}.sql",
        clickhouse_conn_id=CH_CONN_ID,
        clickhouse_table=CH_TABLE_USERS,
        filters=etl_info["create_filters"],
        limit=f"LIMIT {ETL_BATCH_SIZE}",
        parameters=create_parameters,
        batch_rotate_field=etl_info["batch_rotate_field"],
        batch_rotate_param=etl_info["batch_rotate_param"],
        batch_size=ETL_BATCH_SIZE,
        mutable=etl_info.get("mutable", False),
        for_update=False,
        dag=dag
    )

    if etl_info.get("mutable", False):

        update_mysql_to_ch = MySQLToClickHouseOperator(
            task_id=f'{etl_type}_update_mysql_to_ch',
            mysql_conn_id=MYSQL_CONN_ID,
            sql=f"extract_{etl_type}.sql",
            clickhouse_conn_id=CH_CONN_ID,
            clickhouse_table=CH_TABLE_USERS,
            filters=etl_info["update_filters"],
            limit=f"LIMIT {ETL_BATCH_SIZE}",
            parameters=update_parameters,
            batch_rotate_field=etl_info["batch_rotate_field"],
            batch_rotate_param=etl_info["batch_rotate_param"],
            batch_size=ETL_BATCH_SIZE,
            mutable=etl_info.get("mutable", False),
            for_update=True,
            dag=dag
        )

        create_mysql_to_ch >> update_mysql_to_ch
