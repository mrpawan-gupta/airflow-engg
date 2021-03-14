export PROJECT_ROOT="/Users/tohidurrahaman/work/up/taskflow"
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

export CH_PASS="localhost"
export CH_USER="default"
export CH_PASS="Up123pU"


### Airflow
export AIRFLOW_HOME="$PROJECT_ROOT"

# Connection
export AIRFLOW__CORE__FERNET_KEY="SXiW9KzOpzumgkce8FzhXiMhkcOGCAJp_vLq4phZICQ="
export AIRFLOW__CORE__SQL_ALCHEMY_CONN="mysql://$AF_MYSQL_USER:$AF_MYSQL_PASS@$AF_MYSQL_HOST:$AF_MYSQL_PORT/$AF_MYSQL_DB"
export AIRFLOW_CONN_CH_DEFAULT="clickhouse://$CH_USER:$CH_PASS@$CH_SERVER_IP:9000/default"

# Web
export AIRFLOW__WEBSERVER__AUTH_BACKEND="airflow.contrib.auth.backends.google_auth"

# Google Auth
export AIRFLOW__GOOGLE__CLIENT_ID="google_client_id"
export AIRFLOW__GOOGLE__CLIENT_SECRET="google_client_secret"
export AIRFLOW__GOOGLE__OAUTH_CALLBACK_ROUTE="/oauth2/callback"
export AIRFLOW__GOOGLE__DOMAIN="example.com"
