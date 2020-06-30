from datetime import timedelta

import airflow
from airflow.models import Variable

from common.operators.mysql_to_ch import MySQLToClickHouseOperator
from common.constants import (
    MYSQL_CONN_ID, ETL_TYPE_USERS, CH_TABLE_USERS,
    CH_CONN_ID, ETL_BATCH_SIZE, VAR_ETL_SQL_PATH,
)
from common.utils import get_timestamp_from_ch


args = {
    "owner": "etl",
    "depends_on_past": False,
    "start_date": airflow.utils.dates.days_ago(2),
    "provide_context": True,
    "max_active_runs": 1
}

template_search_path = Variable.get(VAR_ETL_SQL_PATH)


etl_configs = {
    ETL_TYPE_USERS: {
        "create_filters": f"AND ub.created >= %(last_created_etl_time)s",
        "update_filters": f"AND ub.updated > %(last_updated_etl_time)s "
                          f"AND ub.created < %(last_created_etl_time)s",
        "ch_table": CH_TABLE_USERS,
        "last_created_time_query": f"SELECT MAX(created) FROM {CH_TABLE_USERS}",
        "last_updated_time_query": f"SELECT MAX(updated) FROM {CH_TABLE_USERS} "
                                   f"WHERE created < %(last_created_time)s",
        "batch_rotate_field": "ub.id",
        "batch_rotate_param": "ub_id",
        "mutable": True
    }
}

for etl_type, etl_info in etl_configs.items():
    dag_name = f'{etl_type}_etl'
    last_created_time = get_timestamp_from_ch(etl_info["last_created_time_query"])
    last_updated_time = get_timestamp_from_ch(etl_info["last_updated_time_query"],
                                              parameters={"last_created_time": last_created_time})

    dag = airflow.DAG(
        dag_name,
        schedule_interval=timedelta(minutes=10),
        dagrun_timeout=timedelta(minutes=15),
        template_searchpath=template_search_path,
        default_args=args,
    )

    create_mysql_to_ch = MySQLToClickHouseOperator(
        task_id=f'{etl_type}_create_mysql_to_ch',
        mysql_conn_id=MYSQL_CONN_ID,
        sql=f"extract_{etl_type}.sql",
        clickhouse_conn_id=CH_CONN_ID,
        clickhouse_table=CH_TABLE_USERS,
        filters=etl_info["create_filters"],
        limit=f"LIMIT {ETL_BATCH_SIZE}",
        parameters={
            "last_created_etl_time": last_created_time
        },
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
            parameters={
                "last_created_etl_time": last_created_time,
                "last_updated_etl_time": last_updated_time
            },
            batch_rotate_field=etl_info["batch_rotate_field"],
            batch_rotate_param=etl_info["batch_rotate_param"],
            batch_size=ETL_BATCH_SIZE,
            mutable=etl_info.get("mutable", False),
            for_update=True,
            dag=dag
        )

        create_mysql_to_ch >> update_mysql_to_ch

    globals()[dag_name] = dag

