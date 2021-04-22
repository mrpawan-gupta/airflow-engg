from datetime import datetime, timedelta

import airflow
from airflow.models import Variable
from airflow.operators.python import PythonOperator

from dags.etl.base_etl import default_args
from common.constants import (
    CH_CONN_ID,
    ETL_TYPE_ES_EXT_RQST_LOG, CH_TABLE_EXT_RQST_LOG_ES, VAR_LAST_ETL_TIME
)
from common.operators.es_to_ch import ElasticToClickHouseOperator

dag_name = f"{ETL_TYPE_ES_EXT_RQST_LOG}_etl"

dag = airflow.DAG(
    dag_name,
    schedule_interval='*/5 * * * *',
    dagrun_timeout=timedelta(minutes=120),
    default_args=default_args,
)


def setup(**context):
    parameters = {}
    etl_start_time = datetime.utcnow()

    try:
        last_created_time_str = Variable.get(f"{ETL_TYPE_ES_EXT_RQST_LOG}_{VAR_LAST_ETL_TIME}")
    except KeyError:
        last_created_time_str = Variable.get(VAR_LAST_ETL_TIME)
    last_created_time = datetime.datetime.strptime(last_created_time_str, '%Y-%m-%d %H:%M:%S')

    parameters["last_etl_time"] = last_created_time
    parameters['etl_start_time'] = etl_start_time
    return {"parameters": parameters, "etl_start_time": etl_start_time}


setup_task = PythonOperator(
    task_id='setup_task',
    python_callable=setup,
    provide_context=True,
    dag=dag
)

create_es_to_ch = ElasticToClickHouseOperator(
    task_id=f"{ETL_TYPE_ES_EXT_RQST_LOG}_create_es_to_ch",
    es_index_pattern="ext_rqst_log*",
    es_fields_ch_ordered=["created", "request_url", "purpose", "purpose_id",
                          "response_status_code",
                          "biz_id", "biz_name", "elapsed_time", "attempt"],
    ch_conn_id=CH_CONN_ID,
    ch_table=CH_TABLE_EXT_RQST_LOG_ES,
    mysql_conn_id='mysql_default',
    sql='sql',
    batch_size=5000,
    dag=dag
)

store_meta = PythonOperator(
    task_id=f'{ETL_TYPE_ES_EXT_RQST_LOG}_store_meta',
    provide_context=True,
    python_callable=lambda **context: Variable.set(f"{ETL_TYPE_ES_EXT_RQST_LOG}_{VAR_LAST_ETL_TIME}",
                                                   context['ti'].xcom_pull(task_ids='setup_task')[
                                                       'etl_start_time'].strftime("%Y-%m-%d %H:%M:%S")),
    dag=dag
)

setup_task >> create_es_to_ch >> store_meta
