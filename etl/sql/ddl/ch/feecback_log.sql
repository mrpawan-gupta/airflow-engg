CREATE TABLE IF NOT EXISTS default.feedback_log(
  id                    UInt64,
  rating                Nullable(UInt8),
  comments              Nullable(String),
  created               Nullable(DateTime),
  object_id             Nullable(UInt64),
  biz_id                UInt64,
  content_type_id       Nullable(UInt64),
  user_id               Nullable(UInt64),
  choice_text           Nullable(String),
  feedback_type         Nullable(String),
  userbiz_id            Nullable(UInt64)
) ENGINE = MergeTree ORDER BY (biz_id, id)
SETTINGS storage_policy='ebs_gp2_2_primary';
