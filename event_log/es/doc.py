import logging
import json
from datetime import datetime

from elasticsearch_dsl import (Document, Date, Keyword, Integer)

from common.utils import get_sha256_hash


logger = logging.getLogger(__name__)


class ExtRqstLogDoc(Document):
    created = Date()
    biz_id = Integer()
    rqst_url = Keyword()
    rqst_body = Keyword()
    purpose = Keyword()
    purpose_id = Keyword()
    resp_status_code = Keyword()
    resp_body = Keyword()
    elapsed_time = Integer()

    class Index:
        name = 'ext_rqst_log'
        settings = {
            "number_of_shards": 5,
            "number_of_replicas": 0,
            "index.refresh_interval": "30s"
        }

    @staticmethod
    def get_doc(data: json) -> Document:
        id_hash = ExtRqstLogDoc.get_id(json.dumps(data))

        return ExtRqstLogDoc(
            meta={"id": id_hash},
            created=datetime.strptime(data["created"], "%Y-%m-%d %H:%M:%S"),
            biz_id=data["biz_id"],
            rqst_url=data["rqst_url"],
            rqst_body=data["rqst_body"],
            purpose=data["purpose"],
            purpose_id=data["purpose_id"],
            resp_status_code=data["resp_status_code"],
            resp_body=data["resp_body"],
            elapsed_time=data["elapsed_time"]
        )

    @staticmethod
    def get_id(msg: str) -> str:
        return get_sha256_hash(msg)
