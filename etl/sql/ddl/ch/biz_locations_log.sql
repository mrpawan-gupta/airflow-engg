CREATE TABLE IF NOT EXISTS default.biz_locations(
  id                                UInt64,
  merchant_ref_id                   Nullable(String),
  biz_name                          Nullable(String),
  biz_location_name                 Nullable(String),
  address                           Nullable(String),
  city                              Nullable(String),
  contact_phone                     Nullable(String),
  latitude                          Nullable(Float64),
  longitude                         Nullable(Float64),
  order_delivery_radius             Nullable(Float64),
  is_enabled_for_ordering           Nullable(Float64),
  ordering_disabled_temporary       Nullable(Float64),
  payment_gateway                   Nullable(String),
  primary_contact_phone             Nullable(String),
  primary_contact_email             Nullable(String),
  biz_id                            Nullable(UInt64),
  is_active                         Nullable(UInt8),
  created                           Nullable(DateTime),
  sort_order                        Nullable(Float64),
  min_order_total                   Nullable(Float64),
  min_order_delivery_time           Nullable(Float64),
  min_order_pickup_time             Nullable(Float64),
  last_inventory_update             Nullable(DateTime)
)
ENGINE = MergeTree ORDER BY (biz_id, id)
SETTINGS storage_policy='ebs_gp2_1_primary';
