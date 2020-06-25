#!/bin/bash

source /opt/urbanpiper/taskflow/venv/bin/activate
source /opt/urbanpiper/taskflow/ENV.sh
/opt/urbanpiper/taskflow/venv/bin/airflow celery worker

