from .base_etl import create_dag
from common.constants import ETL_TYPE_ORDERS, CH_TABLE_ORDERS


etl_info = {
    "create_filters": f"AND ub.created >= %(last_created_etl_time)s",
    "update_filters": f"AND ub.updated > %(last_updated_etl_time)s "
                      f"AND ub.created < %(last_created_etl_time)s",
    "ch_table": CH_TABLE_ORDERS,
    "last_created_time_query": f"SELECT MAX(created) FROM {CH_TABLE_ORDERS}",
    "last_updated_time_query": f"SELECT MAX(updated) FROM {CH_TABLE_ORDERS} "
                               f"WHERE created < %(last_created_time)s",
    "batch_rotate_field": "co.id",
    "batch_rotate_param": "co_id",
    "mutable": True
}
dag_name = f"{ETL_TYPE_ORDERS}_etl"
dag = create_dag(dag_name, ETL_TYPE_ORDERS, etl_info)
