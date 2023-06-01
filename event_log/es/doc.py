import logging
import json
from datetime import datetime, timedelta

from elasticsearch_dsl import (Document, Date, Keyword, Integer, Float, Text)

from common.utils import get_md5_hash


logger = logging.getLogger(__name__)


class ExtRqstLogDoc(Document):
    created = Date()
    biz_id = Integer()
    biz_name = Keyword()
    request_url = Keyword()
    request_body = Text()
    purpose = Keyword()
    purpose_id = Keyword()
    response_status_code = Integer()
    response_body = Text()
    elapsed_time = Float()
    attempt = Integer()

    class Index:
        name = f'ext_rqst_log-{(datetime.now() - timedelta(days=datetime.now().weekday())).date()}-3'
        settings = {
            "number_of_shards": 5,
            "number_of_replicas": 1,
            "index.refresh_interval": "30s"
        }

    @staticmethod
    def get_doc(data: json) -> Document:
        id_hash = ExtRqstLogDoc.get_id(json.dumps(data))

        return ExtRqstLogDoc(
            meta={"id": id_hash},
            created=datetime.strptime(data["created"], "%Y-%m-%d %H:%M:%S"),
            biz_id=data["biz_id"],
            biz_name=data.get("biz_name", "NA"),
            request_url=data.get("request_url", ""),
            request_body=data.get("request_body", ""),
            purpose=data["purpose"],
            purpose_id=data["purpose_id"],
            response_status_code=data.get("response_status_code", ""),
            response_body=data.get("response_body", ""),
            elapsed_time=data["elapsed_time"],
            attempt=data.get("attempt", 0)
        )

    @staticmethod
    def get_id(msg: str) -> str:
        return get_md5_hash(msg)


class PosIntExtRqstLogDoc(ExtRqstLogDoc):
    class Index:
        name = f'pos_int_ext_rqst_log-{(datetime.now() - timedelta(days=datetime.now().weekday())).date()}'
        settings = ExtRqstLogDoc.Index.settings

    @staticmethod
    def get_doc(data: json) -> Document:
        obj = ExtRqstLogDoc.get_doc(data)
        id_hash = obj.meta.id
        obj_payload = obj.to_dict()
        obj_payload.update({"meta": {"id": id_hash}})
        return PosIntExtRqstLogDoc(**obj_payload)


class StagingExtRqstLogDoc(ExtRqstLogDoc):
    class Index:
        name = f'staging_ext_rqst_log-{(datetime.now() - timedelta(days=datetime.now().weekday())).date()}'
        settings = ExtRqstLogDoc.Index.settings

    @staticmethod
    def get_doc(data: json) -> Document:
        obj = ExtRqstLogDoc.get_doc(data)
        id_hash = obj.meta.id
        obj_payload = obj.to_dict()
        obj_payload.update({"meta": {"id": id_hash}})
        return StagingExtRqstLogDoc(**obj_payload)


class WebhookDeliveryDoc(Document):
    delivery_id = Keyword()
    webhook_id = Integer()
    created = Date()
    biz_id = Integer()
    biz_name = Keyword()
    request_url = Keyword()
    request_body = Text()
    response_status_code = Integer()
    response_body = Text()
    headers = Text()
    warnings = Text()
    attempt = Integer()
    content_type_id = Integer()
    related_object_id = Integer()
    related_object_class = Keyword()
    elapsed_time = Float()

    class Index:
        # name = f'webhook_delivery_log-{(datetime.now() - timedelta(days=datetime.now().weekday())).date()}'
        name = f'webhook_delivery_log-{datetime.now().date()}-2'
        settings = {
            "number_of_shards": 5,
            "number_of_replicas": 1,
            "index.refresh_interval": "30s"
        }

    @staticmethod
    def get_doc(data: json) -> Document:
        id_hash = WebhookDeliveryDoc.get_id(json.dumps(data))

        return WebhookDeliveryDoc(
            meta={"id": id_hash},
            delivery_id=data["delivery_id"],
            webhook_id=data["webhook_id"],
            created=datetime.strptime(data["created"], "%Y-%m-%d %H:%M:%S"),
            biz_id=data["biz_id"],
            biz_name=data.get("biz_name", "NA"),
            request_url=data.get("request_url", ""),
            request_body=data.get("request_body", ""),
            response_status_code=data.get("response_status_code", ""),
            response_body=data.get("response_body", ""),
            headers=data.get("headers", ""),
            warnings=data.get("warnings", ""),
            attempt=data.get("attempt", 0),
            content_type_id=data.get("content_type_id", -1),
            related_object_id=data.get("related_object_id", -1),
            related_object_class=data.get("related_object_class", "NA"),
            elapsed_time=data["elapsed_time"],
        )

    @staticmethod
    def get_id(msg: str) -> str:
        return get_md5_hash(msg)


class PosIntWebhookDeliveryDoc(WebhookDeliveryDoc):
    class Index:
        name = f'pos_int_webhook_delivery_log-{(datetime.now() - timedelta(days=datetime.now().weekday())).date()}'
        settings = WebhookDeliveryDoc.Index.settings

    @staticmethod
    def get_doc(data: json) -> Document:
        obj = WebhookDeliveryDoc.get_doc(data)
        id_hash = obj.meta.id
        obj_payload = obj.to_dict()
        obj_payload.update({"meta": {"id": id_hash}})
        return PosIntWebhookDeliveryDoc(**obj_payload)


class StagingWebhookDeliveryDoc(WebhookDeliveryDoc):
    class Index:
        name = f'staging_webhook_delivery_log-{(datetime.now() - timedelta(days=datetime.now().weekday())).date()}'
        settings = WebhookDeliveryDoc.Index.settings

    @staticmethod
    def get_doc(data: json) -> Document:
        obj = WebhookDeliveryDoc.get_doc(data)
        id_hash = obj.meta.id
        obj_payload = obj.to_dict()
        obj_payload.update({"meta": {"id": id_hash}})
        return StagingWebhookDeliveryDoc(**obj_payload)
