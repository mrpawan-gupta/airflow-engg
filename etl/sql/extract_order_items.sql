SELECT
    oi.id,
    COALESCE(oi.biz_item_id, "") AS biz_item_id,
    COALESCE(bi.merchant_ref_id, "") AS merchant_ref_id,
    COALESCE(oi.item_quantity, "") AS item_quantity,
    COALESCE(oi.item_total, "") AS item_total,
    COALESCE(oi.item_price, "") AS item_price,
    COALESCE(oi.srvc_tax_rate_applied, "") AS srvc_tax_rate_applied,
    COALESCE(oi.vat_rate_applied, "") AS vat_rate_applied,
    COALESCE(oi.discount, "") AS discount,
    COALESCE(oi.item_weight, "") AS item_weight,
    COALESCE(oi.total_charge, "") AS total_charge,
    COALESCE(oi.total_tax, "") AS total_tax,
    COALESCE(o.biz_id, "") AS biz_id,
    COALESCE(ub.id, "") AS userbiz_id,
    COALESCE(o.order_state, "") AS order_state,
    COALESCE(bic.id, "") AS category_id,
    COALESCE(o.order_channel, "") AS order_channel,
    COALESCE(o.biz_location_id, "") AS biz_location_id,
    COALESCE(bl.biz_location_nickname, "") AS biz_location_name,
    COALESCE(o.order_total, "") AS order_total,
    COALESCE(o.order_subtotal, "") AS order_subtotal,
    COALESCE(pl.platform_order_id, "") AS platform_order_id,
    COALESCE(bl.city, "") AS city,
    COALESCE(CONVERT_TZ(o.delivery_date, "America/Los_Angeles", "UTC"), "") AS delivery_date,
    COALESCE(o.payment_mode, "") AS payment_mode,
    COALESCE(o.fulfillment_mode, "") AS fulfillment_mode,
    COALESCE(o.coupon_text, "") AS coupon_text,
    COALESCE(CONVERT_TZ(o.created, "America/Los_Angeles", "UTC"), "") AS created,
    COALESCE(oi.order_id, "") AS order_id
FROM common_orderitem oi
LEFT JOIN common_order o
    ON oi.order_id = o.id
LEFT JOIN common_bizlocation bl
    ON o.biz_location_id=bl.biz_location_id
LEFT JOIN common_platformorder pl
    ON pl.order_id = o.id
LEFT JOIN common_userbiz ub
    ON (ub.user_id = o.user_id AND ub.biz_id = o.biz_id)
LEFT JOIN common_bizitem bi
    ON oi.biz_item_id = bi.id
LEFT JOIN common_bizitemcategory bic
    ON bic.id = bi.item_discrete_category_id
WHERE o.biz_id IS NOT NULL
%(filters)s
ORDER BY oi.id
%(limit)s
