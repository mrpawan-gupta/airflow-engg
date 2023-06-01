import time
import codecs
import logging
from datetime import datetime, timedelta, date
import decimal
from hashlib import md5
from itertools import islice

from airflow.models import Variable
from airflow_clickhouse_plugin.hooks import ClickHouseHook
from elasticsearch.helpers import bulk
from elasticsearch_dsl import connections

from common.constants import CH_CONN_ID, VAR_ES_CONN


logger = logging.getLogger(__name__)


def chunks(l, size=25):
    for i in range(0, len(l), size):
        yield l[i:i + size]


def compress_str(data):
    return codecs.decode(
        codecs.encode(
            codecs.encode(bytes(data), "zip"),
            "base64"
        ),
        "utf8"
    )


def decompress_str(data):
    return codecs.decode(
        codecs.decode(
            codecs.encode(data, 'utf8'),
            'base64'
        ),
        'zip'
    )


def get_timestamp_from_ch(query, parameters=None):
    parameters = parameters or {}

    ch_hook = ClickHouseHook(CH_CONN_ID)
    records = ch_hook.get_records(query, parameters=parameters)

    val = records[0][0]
    if int(val.strftime("%s")) == 0:
        return datetime.now() - timedelta(minutes=20)

    return val


def stringify_ch_insert_values(records):
    result = ""

    count = 0
    for rec in records:
        row = []
        for entry in rec:
            val = entry
            if isinstance(entry, (datetime, date)):
                val = str(entry)
            if isinstance(entry, str):
                val = entry.replace('"', '').replace("'", "")
            if isinstance(entry, decimal.Decimal):
                val = float(entry)

            row.append(val)

        row = str(tuple(row))

        if count > 0:
            row = f" {row}"

        result += row

        count += 1

    return result


es_conn = None


def get_es_conn():
    global es_conn
    conn_str = Variable.get(VAR_ES_CONN)
    if es_conn is None:
        es_conn = connections.create_connection(hosts=[conn_str],
                                                timeout=30, max_retries=3)
    return es_conn


def is_es_up() -> bool:
    _es_conn = get_es_conn()
    return _es_conn.cluster.health().get('status', False)


def get_md5_hash(msg: str) -> str:
    return md5(msg.encode("utf-8")).hexdigest()


def ingest_in_bulk(data, get_doc):
    result = []
    for obj in data:
        try:
            doc_dict = get_doc(obj).to_dict(include_meta=True)
            result.append(doc_dict)
        except Exception as ex:
            logger.info(f"err_doc_dict_fetch, error={str(ex)}, obj={obj}")

    s_time = datetime.utcnow()
    logger.info(f"processing_bulk_ingest, rqst_strt_time={s_time}")
    bulk(get_es_conn(), result, chunk_size=500)
    logger.info(f"processing_bulk_done, time_taken={(datetime.utcnow() - s_time).total_seconds()}")
    time.sleep(1)
