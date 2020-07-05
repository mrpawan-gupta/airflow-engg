SELECT
    co.id,
    COALESCE(
        (SELECT CONVERT_TZ(created, "America/Los_Angeles", "UTC") AS "created"
         FROM common_orderstatusupdate
         WHERE order_id=co.id AND order_state="Acknowledged"
         ORDER BY id DESC LIMIT 1), "0000-00-00 00:00:00"
    ) AS acknowledged_at,
    COALESCE(co.address_lat, 0.0) AS address_lat,
    COALESCE(co.address_lng, 0.0) AS address_lng,
    COALESCE(co.biz_id, 0) as biz_id,
    COALESCE(co.biz_location_id, "") AS "biz_location_id",
    COALESCE(bl.biz_location_nickname, "") AS biz_location_name,
    COALESCE(pl.biz_platform_id, "") AS biz_platform_id,
    COALESCE(
        (SELECT CONVERT_TZ(created, "America/Los_Angeles", "UTC") AS "created"
         FROM common_orderstatusupdate
         WHERE order_id=co.id
         AND order_state="Cancelled" ORDER BY id DESC LIMIT 1), "0000-00-00 00:00:00"
    ) AS cancelled_at,
    COALESCE(bl.city, "") AS city,
    COALESCE(
        (SELECT CONVERT_TZ(created, "America/Los_Angeles", "UTC") AS "created"
         FROM common_orderstatusupdate
         WHERE order_id=co.id
         AND order_state="Completed" ORDER BY id DESC LIMIT 1), "0000-00-00 00:00:00"
    ) AS completed_at,
    COALESCE(
        (SELECT CONVERT_TZ(created, "America/Los_Angeles", "UTC") AS "created"
        FROM common_orderstatusupdate
        WHERE order_id=co.id AND order_state="Confirmed"
        ORDER BY id DESC LIMIT 1), "0000-00-00 00:00:00"
    ) AS confirmed_at,
    COALESCE(co.coupon_id, "0") AS coupon_id,
    COALESCE(co.coupon_text, "") AS coupon_text,
    CONVERT_TZ(co.created, "America/Los_Angeles", "UTC") AS created,
    COALESCE(
        (SELECT CONVERT_TZ(created, "America/Los_Angeles", "UTC") AS "created"
         FROM common_orderstatusupdate
         WHERE order_id=co.id AND order_state="Declined by delivery partner"
         ORDER BY id DESC LIMIT 1), "0000-00-00 00:00:00"
    ) AS declined_by_delivery_partner_at,
    COALESCE(co.delivery_address, "") AS delivery_address,
    COALESCE(co.delivery_address_ref_id,  "") AS delivery_address_ref_id,
    COALESCE(co.delivery_charge, 0.0) AS delivery_charge,
    COALESCE(CONVERT_TZ(co.delivery_date, "America/Los_Angeles", "UTC"), "0000-00-00 00:00:00") AS delivery_date,
    COALESCE(co.discount, 0.0) AS discount,
    COALESCE(
        (SELECT CONVERT_TZ(created, "America/Los_Angeles", "UTC") AS "created"
         FROM common_orderstatusupdate
         WHERE order_id=co.id
         AND order_state="Dispatched" ORDER BY id DESC LIMIT 1), "0000-00-00 00:00:00"
    ) AS dispatched_at,
    COALESCE(
        (SELECT CONVERT_TZ(created, "America/Los_Angeles", "UTC") AS "created"
         FROM common_orderstatusupdate
         WHERE order_id=co.id AND order_state="Driver assigned"
         ORDER BY id DESC LIMIT 1), "0000-00-00 00:00:00"
    ) AS driver_assigned_at,
    COALESCE(
        (SELECT CONVERT_TZ(created, "America/Los_Angeles", "UTC") AS "created"
         FROM common_orderstatusupdate
         WHERE order_id=co.id
         AND order_state="Driver reached shop" ORDER BY id DESC LIMIT 1), "0000-00-00 00:00:00"
    ) AS driver_reached_shop_at,
    COALESCE(
        (SELECT CONVERT_TZ(created, "America/Los_Angeles", "UTC") AS "created"
         FROM common_orderstatusupdate
         WHERE order_id=co.id AND order_state="Expired"
         ORDER BY id DESC LIMIT 1), "0000-00-00 00:00:00"
    ) AS expired_at,
    COALESCE(
        (SELECT CONVERT_TZ(created, "America/Los_Angeles", "UTC") AS "created"
         FROM common_orderstatusupdate
         WHERE order_id=co.id AND order_state="Food Ready"
         ORDER BY id DESC LIMIT 1), "0000-00-00 00:00:00"
    ) AS food_ready_at,
    COALESCE(co.fulfillment_mode, "") AS fulfillment_mode,
    COALESCE(co.item_level_total_charges, 0.0) AS item_level_total_charges,
    COALESCE(co.item_level_total_taxes, 0.0) AS item_level_total_taxes,
    COALESCE(co.item_total_tax, 0.0) AS item_total_tax,
    COALESCE(co.merchant_ref_id, "") AS merchant_ref_id,
    COALESCE(
        (SELECT CONVERT_TZ(created, "America/Los_Angeles", "UTC") AS "created"
         FROM common_orderstatusupdate
         WHERE order_id=co.id AND order_state="Modified"
         ORDER BY id DESC LIMIT 1), "0000-00-00 00:00:00"
    ) AS modified_at,
    COALESCE(co.modified_from, "") AS modified_from,
    COALESCE(co.order_channel, "") AS order_channel,
    COALESCE(co.order_level_total_charges, 0.0) AS order_level_total_charges,
    COALESCE(co.order_level_total_taxes, 0.0) AS order_level_total_taxes,
    COALESCE(co.order_state, "") AS order_state,
    COALESCE(co.order_subtotal, 0.0) AS order_subtotal,
    COALESCE(co.order_total, 0.0) AS order_total,
    COALESCE(co.packaging_charge, 0.0) AS packaging_charge,
    COALESCE(co.payment_mode, "") AS payment_mode,
    COALESCE(co.phone, "") AS phone,
    COALESCE(
        (SELECT
         CONVERT_TZ(created, "America/Los_Angeles", "UTC") AS "created"
         FROM common_orderstatusupdate
         WHERE order_id=co.id AND order_state="Placed" ORDER BY id DESC LIMIT 1), "0000-00-00 00:00:00"
    ) AS placed_at,
    COALESCE(pl.platform_order_id, "") AS platform_order_id,
    COALESCE(rw.reward_id, "") AS reward_id,
    COALESCE(co.tax_rate, 0.0) AS tax_rate,
    COALESCE(co.time_slot_end, "") AS time_slot_end,
    COALESCE(co.time_slot_start, "") AS time_slot_start,
    COALESCE(co.total_charges, 0.0) AS total_charges,
    COALESCE(co.total_taxes, 0.0) AS total_taxes,
    COALESCE(co.total_weight, 0.0) AS total_weight,
    COALESCE(co.transaction_id, "") AS transaction_id,
    COALESCE(CONVERT_TZ(co.updated, "America/Los_Angeles", "UTC"), "0000-00-00 00:00:00") AS updated,
    COALESCE(co.user_id, 0) AS user_id,
    COALESCE(ub.id, "") AS userbiz_id,
    COALESCE(co.wallet_credit_applied, 0.0) AS wallet_credit_applied
FROM common_order co
LEFT JOIN common_bizlocation bl ON co.biz_location_id=bl.biz_location_id
LEFT JOIN common_userbiz ub ON ub.biz_id=co.biz_id AND ub.user_id=co.user_id
LEFT JOIN common_redemptioncode rc ON co.coupon_id = rc.id
LEFT JOIN common_reward rw ON rc.reward_id = rw.reward_id
LEFT JOIN common_platformorder pl ON pl.order_id = co.id
WHERE co.biz_id IS NOT NULL
{filters}
{limit}
