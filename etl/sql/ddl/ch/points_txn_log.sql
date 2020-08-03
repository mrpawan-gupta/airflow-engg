CREATE TABLE IF NOT EXISTS default.points_txn_log (
    id                          UInt64,
    biz_id                      UInt64,
    user_id                     Nullable(UInt64),
    userbiz_id                  Nullable(UInt64),
    facilitator_id              Nullable(UInt64),
    type                        Nullable(String),
    points                      Nullable(UInt64),
    created                     DateTime,
    biz_location_id             Nullable(UInt64),
    event_id                    Nullable(UInt64),
    pid                         Nullable(String),
    expired_on                  Nullable(DateTime),
    expired                     Nullable(UInt8)
)
ENGINE = MergeTree ORDER BY (biz_id, id)
SETTINGS storage_policy='ebs_gp2_2_primary';
