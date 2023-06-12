CREATE TABLE IF NOT EXISTS default.orders
ENGINE = CollapsingMergeTree(sign)
ORDER BY (biz_id, id)
PARTITION BY toYYYYMM(created)
SETTINGS storage_policy = 'ebs_gp2_1_primary'
AS SELECT
    toInt8(1) AS sign,
    id, acknowledged_at, address_lat, address_lng, biz_id,
    biz_location_id, biz_location_name, biz_platform_id,
    cancelled_at, city, completed_at, confirmed_at,
    coupon_id, coupon_text, created,
    declined_by_delivery_partner_at,
    delivery_address, delivery_address_ref_id, delivery_charge,
    delivery_date, discount, dispatched_at, driver_assigned_at,
    driver_reached_shop_at, expired_at, food_ready_at,
    fulfillment_mode, item_level_total_charges,
    item_level_total_taxes, item_total_tax, merchant_ref_id,
    modified_at, modified_from, order_channel, order_level_total_charges,
    order_level_total_taxes, order_state, order_subtotal, order_total,
    packaging_charge, payment_mode, phone, placed_at, platform_order_id,
    reward_id, tax_rate, time_slot_end, time_slot_start, total_charges,
    total_taxes, total_weight, transaction_id, updated, user_id,
    userbiz_id, wallet_credit_applied, merchant_discount, aggr_discount,
    item_aggr_tax, order_aggr_tax, merchant_total, merchant_tax
FROM default.orders_log;
