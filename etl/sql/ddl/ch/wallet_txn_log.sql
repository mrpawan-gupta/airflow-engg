CREATE TABLE IF NOT EXISTS default.wallet_txn_log (
    id                          UInt64,
    biz_id                      UInt64,
    user_id                     Nullable(UInt64),
    userbiz_id                  Nullable(UInt64),
    facilitator_id              Nullable(UInt64),
    amount                      Nullable(Float64),
    currency                    Nullable(String),
    txn_id                      Nullable(String),
    type                        Nullable(String),
    source                      Nullable(String),
    biz_location_id             Nullable(UInt64),
    bill_number                 Nullable(String),
    created                     DateTime
)
ENGINE = MergeTree ORDER BY (biz_id, id)
SETTINGS storage_policy='ebs_gp2_2_primary';
