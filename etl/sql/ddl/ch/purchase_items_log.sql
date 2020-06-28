CREATE TABLE IF NOT EXISTS default.purchase_items_log (
  id                    UInt64,
  biz_id                UInt64,
  user_id               Nullable(UInt64),
  item_quantity         Nullable(Float64),
  line_total            Nullable(Float64),
  created               Nullable(DateTime),
  reward_url            Nullable(String),
  sku_id                Nullable(UInt64),
  pospurchase_id        Nullable(UInt64),
  userbiz_id            Nullable(UInt64),
  biz_location_id       Nullable(UInt64)
) ENGINE = MergeTree ORDER BY (biz_id, id)
SETTINGS storage_policy='ebs_gp2_2_primary';
