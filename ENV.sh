export AIRFLOW_HOME="/opt/urbanpiper/taskflow"
export PYTHONPATH="${PYTHONPATH}:${AIRFLOW_HOME}"

export AF_MYSQL_HOST="localhost"
export AF_MYSQL_USER="airflow"
export AF_MYSQL_PASS="airflow"
export AF_MYSQL_PORT="3306"
export AF_MYSQL_DB="airflow"

export AIRFLOW__CORE__FERNET_KEY="dummy-fernet-key"
export AIRFLOW__CORE__SQL_ALCHEMY_CONN="mysql://$AF_MYSQL_USER:$AF_MYSQL_PASS@$AF_MYSQL_HOST:$AF_MYSQL_PORT/$AF_MYSQL_DB"
