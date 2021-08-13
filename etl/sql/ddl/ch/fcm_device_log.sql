CREATE TABLE IF NOT EXISTS default.fcm_device_log(
  id                    UInt64,
  biz_id                UInt64,
  user_id               Nullable(UInt64),
  userbiz_id            Nullable(UInt64),
  registration_id       Nullable(String),
  device_id             Nullable(String),
  channel               Nullable(String),
  active                Nullable(UInt8),
  reason_inactive       Nullable(String),
  created               DateTime,
  updated               Nullable(DateTime)
) ENGINE = MergeTree ORDER BY (biz_id, id)
SETTINGS storage_policy='ebs_gp2_1_primary';