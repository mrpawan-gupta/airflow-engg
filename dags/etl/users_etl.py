from .base_etl import create_dag
from common.constants import ETL_TYPE_USERS, CH_TABLE_USERS


etl_info = {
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
dag_name = f"{ETL_TYPE_USERS}_etl"
dag = create_dag(dag_name, ETL_TYPE_USERS, etl_info)
