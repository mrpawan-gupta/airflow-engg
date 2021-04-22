CREATE TABLE default.es_externalsystemrequestlog(
    id                          String,
    created                     DateTime,
    request_url                 Nullable(String),
    purpose                     Nullable(String),
    purpose_id                  Nullable(String),
    response_status_code        Nullable(UInt8),
    biz_id                      UInt64,
    biz_name                    Nullable(String),
    elapsed_time                Nullable(Float64),
    attempt                     Nullable(Int8)
)
ENGINE = ReplacingMergeTree
ORDER BY (biz_id, id)
PARTITION BY toYYYYMM(created)
SETTINGS storage_policy='ebs_gp2_2_primary';
