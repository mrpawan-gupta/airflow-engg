#!/bin/bash

rm -rf /opt/urbanpiper/taskflow/airflow-webserver.pid
source /opt/urbanpiper/taskflow/venv/bin/activate
source /opt/urbanpiper/taskflow/ENV.sh
/opt/urbanpiper/taskflow/venv/bin/airflow webserver
