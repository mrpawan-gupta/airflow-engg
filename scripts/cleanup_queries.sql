SELECT
TABLE_NAME, TABLE_ROWS
from information_schema.`TABLES`
where TABLE_SCHEMA='airflow'
order by 2 desc;

USE airflow;

TRUNCATE log;

TRUNCATE task_reschedule;

TRUNCATE celery_taskmeta;

TRUNCATE job;

TRUNCATE dag_run; -- heavy

TRUNCATE task_fail;

TRUNCATE rendered_task_instance_fields;

TRUNCATE xcom;

DELETE FROM task_instance; -- heavy

SELECT
TABLE_NAME, TABLE_ROWS
from information_schema.`TABLES`
where TABLE_SCHEMA='airflow'
order by 2 desc;
