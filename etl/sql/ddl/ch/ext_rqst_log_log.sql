CREATE TABLE default.externalsystemrequestlog_log(
    id                          UInt64,
    created                     DateTime,
    request_url                 Nullable(String),
    request_body                Nullable(String),
    purpose                     Nullable(String),
    purpose_id                  Nullable(UInt64),
    response_status_code        Nullable(UInt8),
    response_body               Nullable(String),
    biz_id                      UInt64,
    elapsed_time                Nullable(Float64),
    golive_dt                   Nullable(DateTime),
    partner_name                Nullable(String),
    partner_id                  Nullable(UInt64)
) ENGINE = MergeTree ORDER BY (biz_id, id)
SETTINGS storage_policy='ebs_gp2_2_primary';
