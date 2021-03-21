import logging
import json
from datetime import datetime

from elasticsearch_dsl import (Document, Date, Keyword, Integer, Float, Text)

from common.utils import get_sha256_hash


logger = logging.getLogger(__name__)


class ExtRqstLogDoc(Document):
    created = Date()
    biz_id = Integer()
    request_url = Keyword()
    request_body = Text()
    purpose = Keyword()
    purpose_id = Keyword()
    response_status_code = Integer()
    response_body = Text()
    elapsed_time = Float()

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
            request_url=data.get("request_url", ""),
            request_body=data.get("request_body", ""),
            purpose=data["purpose"],
            purpose_id=data["purpose_id"],
            response_status_code=data.get("response_status_code", ""),
            response_body=data.get("response_body", ""),
            elapsed_time=data["elapsed_time"]
        )

    @staticmethod
    def get_id(msg: str) -> str:
        return get_sha256_hash(msg)
