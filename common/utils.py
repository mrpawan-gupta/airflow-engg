from datetime import datetime, timedelta

from airflow.hooks.clickhouse_hook import ClickHouseHook

from common.constants import CH_CONN_ID


def get_ch_last_etl_time_from_table(query):
    ch_hook = ClickHouseHook(CH_CONN_ID)
    records = ch_hook.get_records(query)
    if len(records):
        return records[0]
    else:
        return datetime.now() - timedelta(minutes=20)
