CREATE TABLE IF NOT EXISTS default.biz_locations
ENGINE = CollapsingMergeTree(sign)
ORDER BY (biz_id, id)
PARTITION BY toYYYYMM(created)
SETTINGS storage_policy = 'ebs_gp2_1_primary'
AS SELECT
    toInt8(1) AS sign,
    id, merchant_ref_id, biz_name, biz_location_name,
    address, city, contact_phone, latitude, longitude,
    order_delivery_radius, is_enabled_for_ordering,
    ordering_disabled_temporary, payment_gateway,
    primary_contact_phone, primary_contact_email,
    biz_id, is_active, created, sort_order, min_order_total,
    min_order_delivery_time, min_order_pickup_time,
    last_inventory_update
FROM default.biz_locations_log;
