import datetime
import pytz
import airflow
from airflow.models import Variable
from airflow.operators.python_operator import PythonOperator

from common.operators.mysql_to_ch import MySQLToClickHouseOperator
from common.constants import (
    MYSQL_CONN_ID, CH_CONN_ID, ETL_BATCH_SIZE,
    VAR_ETL_SQL_PATH, VAR_LAST_ETL_TIME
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

    def setup(**context):
        parameters = {}
        etl_start_time = datetime.datetime.utcnow()

        try:
            last_created_time_str = Variable.get(f"{etl_type}_{VAR_LAST_ETL_TIME}")
        except KeyError:
            last_created_time_str = Variable.get(VAR_LAST_ETL_TIME)
        last_created_time = datetime.datetime.strptime(last_created_time_str, '%Y-%m-%d %H:%M:%S')

        parameters["last_etl_time"] = last_created_time.astimezone(pytz.utc)\
                                                       .astimezone(pytz.timezone('America/Los_Angeles'))\
                                                       .replace(tzinfo=None)
        parameters['etl_start_time'] = etl_start_time.astimezone(pytz.utc)\
                                                     .astimezone(pytz.timezone('America/Los_Angeles'))\
                                                     .replace(tzinfo=None)
        return {"parameters": parameters, "etl_start_time": etl_start_time}

    setup_task = PythonOperator(
        task_id='setup_task',
        python_callable=setup,
        provide_context=True,
        dag=dag
    )

    create_mysql_to_ch = MySQLToClickHouseOperator(
        task_id=f'{etl_type}_create_mysql_to_ch',
        mysql_conn_id=MYSQL_CONN_ID,
        sql=f"extract_{etl_type}.sql",
        ch_conn_id=CH_CONN_ID,
        ch_table=etl_info['ch_table'],
        filters=etl_info["create_filters"],
        limit=f"LIMIT {ETL_BATCH_SIZE}",
        batch_rotate_field=etl_info["batch_rotate_field"],
        batch_rotate_param=etl_info["batch_rotate_param"],
        batch_size=ETL_BATCH_SIZE,
        mutable=etl_info.get("mutable", False),
        for_update=False,
        provide_context=True,
        dag=dag
    )

    store_meta = PythonOperator(
        task_id=f'{etl_type}_store_meta',
        provide_context=True,
        python_callable=lambda **context: Variable.set(f"{etl_type}_{VAR_LAST_ETL_TIME}",
                                                       context['ti'].xcom_pull(task_ids='setup_task')[
                                                           'etl_start_time'].strftime("%Y-%m-%d %H:%M:%S")),
        dag=dag
    )

    if etl_info.get("mutable", False) and etl_info.get("allow_update", True):

        update_mysql_to_ch = MySQLToClickHouseOperator(
            task_id=f'{etl_type}_update_mysql_to_ch',
            mysql_conn_id=MYSQL_CONN_ID,
            sql=f"extract_{etl_type}.sql",
            ch_conn_id=CH_CONN_ID,
            ch_table=etl_info['ch_table'],
            filters=etl_info["update_filters"],
            limit=f"LIMIT {ETL_BATCH_SIZE}",
            parameters=parameters,
            batch_rotate_field=etl_info["batch_rotate_field"],
            batch_rotate_param=etl_info["batch_rotate_param"],
            batch_size=ETL_BATCH_SIZE,
            mutable=etl_info.get("mutable", False),
            for_update=True,
            dag=dag
        )

        setup_task >> create_mysql_to_ch >> update_mysql_to_ch >> store_meta

    else:
        setup_task >> create_mysql_to_ch >> store_meta
