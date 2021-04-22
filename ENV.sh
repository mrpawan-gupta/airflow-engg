# export LDFLAGS=-L/usr/local/opt/openssl/lib
export PROJECT_ROOT="/opt/urbanpiper/taskflow/"
export PYTHONPATH="${PYTHONPATH}:${PROJECT_ROOT}"

export AF_MYSQL_HOST="localhost"
export AF_MYSQL_USER="root"
export AF_MYSQL_PASS="Up123pU"
export AF_MYSQL_PORT="3306"
export AF_MYSQL_DB="airflow"

export MYSQL_R_HOST="localhost"
export MYSQL_R_USER="root"
export MYSQL_R_PASS="Up123pU"
export MYSQL_R_DB="local"

export S3_BUCKET_PATH="s3://dummy/db-dumps"
export STORAGE_PATH="/opt/urbanpiper/storage"
export DATA_FILES_SUFFIX="-data-files.txt"

export CH_SERVER_STORAGE="/mnt/ebs_gp2_2/etl"
export CH_SERVER_IP="54.169.103.206"
export CH_USER="default"
export CH_PASS="Up123pU"


### Airflow
export AIRFLOW_HOME="$PROJECT_ROOT"

# Connection
export AIRFLOW__CORE__FERNET_KEY="SXiW9KzOpzumgkce8FzhXiMhkcOGCAJp_vLq4phZICQ="
export AIRFLOW__CORE__SQL_ALCHEMY_CONN="mysql://$AF_MYSQL_USER:$AF_MYSQL_PASS@$AF_MYSQL_HOST:$AF_MYSQL_PORT/$AF_MYSQL_DB"
export AIRFLOW_CONN_CH_DEFAULT="clickhouse://$CH_USER:$CH_PASS@$CH_SERVER_IP:9000/default"
export AIRFLOW_VAR_ES_CONN="http://localhost:9200"

# DAG AND Log folder location
export AIRFLOW__CORE__DAGS_FOLDER="$AIRFLOW_HOME/dags"
export AIRFLOW__CORE__PLUGINS_FOLDER="$AIRFLOW_HOME/plugins"
export AIRFLOW__LOGGING__BASE_LOG_FOLDER="$AIRFLOW_HOME/logs"
export AIRFLOW__LOGGING__DAG_PROCESSOR_MANAGER_LOG_LOCATION="$AIRFLOW_HOME/logs/dag_processor_manager/dag_processor_manager.log"
export AIRFLOW__LOGGING__CHILD_PROCESS_LOG_DIRECTORY="$AIRFLOW_HOME/logs/scheduler"

# Web
export AIRFLOW__WEBSERVER__AUTH_BACKEND="airflow.contrib.auth.backends.google_auth"

# Google Auth
export IS_GOOGLE_AUTH="False"
export GOOGLE_KEY="google_client_id"
export GOOGLE_SECRET_KEY="google_client_secret"

# Celery
export AIRFLOW__CELERY__BROKER_URL="amqp://urbanpiper:urbanpiper@localhost:5672/uphost"
export AIRFLOW__CELERY__RESULT_BACKEND="db+mysql://$AF_MYSQL_USER:$AF_MYSQL_PASS@$AF_MYSQL_HOST:$AF_MYSQL_PORT/$AF_MYSQL_DB"

# Elasticsearch
export AIRFLOW__ELASTICSEARCH__HOST="http://localhost:9200"
