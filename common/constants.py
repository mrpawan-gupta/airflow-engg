DAG_DEFAULT_ARGS = {
    "depends_on_past": False,
    "email": ["tohidur@urbanpiper.com"],
}

# Connection ids
MYSQL_CONN_ID = "mysql_default"
SSH_CH_SERVER_CONN_ID = "ssh_ch_server_conn"
S3_CONN_ID = "s3_conn"
CH_CONN_ID = "ch_default"


# ETL TYPES
ETL_TYPE_USERS = "users"

ETL_BATCH_SIZE = 2000

# CLICKHOUSE_TABLES
CH_TABLE_USERS = 'default.users'

# Variables
VAR_ETL_SQL_PATH = "etl_sql_path"
VAR_LAST_ETL_TIME = "last_etl_time"
