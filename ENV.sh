export AIRFLOW_HOME="/opt/urbanpiper/taskflow"
export PYTHONPATH="${PYTHONPATH}:${AIRFLOW_HOME}"

export AIRFLOW__CORE__FERNET_KEY="dummy-fernet-key"

export AF_MYSQL_HOST="localhost"
export AF_MYSQL_USER="airflow"
export AF_MYSQL_PASS="airflow"
export AF_MYSQL_PORT="3306"

