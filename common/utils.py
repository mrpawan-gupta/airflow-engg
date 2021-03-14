from datetime import datetime, timedelta

from airflow_clickhouse_plugin.hooks import ClickHouseHook

from common.constants import CH_CONN_ID


def get_timestamp_from_ch(query, parameters=None):
    parameters = parameters or {}

    ch_hook = ClickHouseHook(CH_CONN_ID)
    records = ch_hook.get_records(query, parameters=parameters)

    val = records[0][0]
    if int(val.strftime("%s")) == 0:
        return datetime.now() - timedelta(minutes=20)

    return val
