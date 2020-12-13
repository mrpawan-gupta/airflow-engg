CREATE TABLE IF NOT EXISTS default.order_discounts_log(
  id                        UInt64,
  title                     Nullable(String),
  value                     Nullable(Float64),
  rate_applied              Nullable(Float64),
  code                      Nullable(String),
  coupon_id                 Nullable(UInt16),
  is_merchant_discount      Nullable(UInt8),

  biz_id                    UInt64,
  user_id                   Nullable(UInt64),
  userbiz_id                Nullable(UInt64),
  created                   DateTime,

  order_id                  UInt64,
  order_merchant_ref_id     Nullable(String),
  order_channel             Nullable(String),
  order_state               Nullable(String),
  biz_location_id           Nullable(UInt64),
  biz_location_name         Nullable(String),
  city                      Nullable(String),
  order_total               Nullable(Float64),
  order_subtotal            Nullable(Float64),
  order_total_discount      Nullable(Float64),
  platform_order_id         Nullable(String),
  delivery_date             Nullable(DateTime),
  payment_mode              Nullable(String),
  fulfillment_mode          Nullable(String),
  order_coupon_text         Nullable(String),
  p_ila_id                  Nullable(UInt64)
) ENGINE=MergeTree ORDER BY (biz_id, id)
SETTINGS storage_policy='ebs_gp2_1_primary';
