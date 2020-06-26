export AIRFLOW_HOME="/opt/urbanpiper/taskflow"
export PYTHONPATH="${PYTHONPATH}:${AIRFLOW_HOME}"

export AF_MYSQL_HOST="localhost"
export AF_MYSQL_USER="airflow"
export AF_MYSQL_PASS="airflow"
export AF_MYSQL_PORT="3306"
export AF_MYSQL_DB="airflow"

export MYSQL_R_HOST="localhost"
export MYSQL_R_USER="root"
export MYSQL_R_PASS="Up123pU"
export MYSQL_R_DB="local"

export S3_BUCKET_PATH="s3://up-data/db-dumps/"
#export STORAGE_PATH="/mnt/storage1/etl/"
export STORAGE_PATH="/opt/urbanpiper/logs"

export AIRFLOW__CORE__FERNET_KEY="dummy-fernet-key"
export AIRFLOW__CORE__SQL_ALCHEMY_CONN="mysql://$AF_MYSQL_USER:$AF_MYSQL_PASS@$AF_MYSQL_HOST:$AF_MYSQL_PORT/$AF_MYSQL_DB"
