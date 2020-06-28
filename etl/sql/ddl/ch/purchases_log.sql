CREATE TABLE IF NOT EXISTS default.purchases_log (
    id                          UInt64,
    userbiz_id                  Nullable(UInt64),
    facilitator_id              Nullable(UInt64),
    amount                      Nullable(Float64),
    created                     Nullable(DateTime),
    pos_mc_id                   Nullable(String),
    pos_operator_uname          Nullable(String),
    bill_dump                   Nullable(String),
    biz_id                      UInt64,
    biz_location_id             UInt64,
    discount                    Nullable(Float64),
    bill_number                 Nullable(String),
    city                        Nullable(String),
    latitude                    Nullable(Float64),
    longitude                   Nullable(Float64),
    address                     Nullable(String),
    merchant_ref_id             Nullable(String),
    location_name               Nullable(String)
)
ENGINE = MergeTree ORDER BY (biz_id, id)
SETTINGS storage_policy='ebs_gp2_2_primary';
