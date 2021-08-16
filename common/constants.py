# Connection ids
CH_CONN_ID = "ch_default"
MYSQL_CONN_ID = "mysql_default"
S3_CONN_ID = "s3_conn"
SSH_CH_SERVER_CONN_ID = "ssh_ch_server_conn"
AWS_CONN_ID = "aws_default"

# Temporary! Connection maintained as var
VAR_ES_CONN = "es_conn"


# VARIABLES
VAR_ETL_SQL_PATH = "etl_sql_path"
VAR_LAST_ETL_TIME = 'last_etl_time'

VAR_EVENT_LOG_QUEUE_URL = "event_log_queue_url"
VAR_EVENT_LOG_DL_QUEUE_URL = "event_log_dl_queue_url"
VAR_POS_INT_EVENT_LOG_QUEUE_URL = "pos_int_event_log_queue_url"
VAR_STAGING_EVENT_LOG_QUEUE_URL = "staging_event_log_queue_url"

VAR_WEBHOOK_DELIVERY_QUEUE_URL = "webhook_delivery_event_log_queue_url"
VAR_WEBHOOK_DELIVERY_DL_QUEUE_URL = "webhook_delivery_event_log_dl_queue_url"
VAR_POS_INT_WEBHOOK_DELIVERY_QUEUE_URL = "pos_int_webhook_delivery_event_log_queue_url"
VAR_STAGING_WEBHOOK_DELIVERY_QUEUE_URL = "staging_webhook_delivery_event_log_queue_url"


# ETL
ETL_BATCH_SIZE = 3000

# ETL TYPES
ETL_TYPE_BIZ_LOCATIONS = "biz_locations"
ETL_TYPE_EXT_RQST_LOG = "ext_rqst_log"
ETL_TYPE_ES_EXT_RQST_LOG = "es_ext_rqst_log"
ETL_TYPE_FEEDBACK = "feedback"
ETL_TYPE_ORDER_ITEMS = "order_items"
ETL_TYPE_ORDERS = "orders"
ETL_TYPE_ORDER_DISCOUNTS = 'order_discounts'
ETL_TYPE_PURCHASES = "purchases"
ETL_TYPE_PURCHASE_ITEMS = "purchase_items"
ETL_TYPE_USERS = "users"
ETL_TYPE_WALLET_TXN = "wallet_txn"
ETL_TYPE_POINTS_TXN = "points_txn"
ETL_TYPE_FCM_DEVICE = "fcm_device"


# Click House Tables
CH_TABLE_BIZ_LOCATIONS = 'default.biz_locations'
CH_TABLE_EXT_RQST_LOG = 'default.externalsystemrequestlog'
CH_TABLE_EXT_RQST_LOG_ES = 'default.es_externalsystemrequestlog'
CH_TABLE_FEEDBACK = 'default.feedback'
CH_TABLE_ORDER_ITEMS = 'default.order_items'
CH_TABLE_ORDERS = 'default.orders'
CH_TABLE_ORDER_DISCOUNTS = 'default.order_discounts'
CH_TABLE_PURCHASES = 'default.purchases'
CH_TABLE_PURCHASE_ITEMS = 'default.purchase_items'
CH_TABLE_USERS = 'default.users'
CH_TABLE_WALLET_TXN = 'default.wallet_txn'
CH_TABLE_POINTS_TXN = 'default.points_txn'
CH_TABLE_FCM_DEVICE = 'default.fcm_device'
