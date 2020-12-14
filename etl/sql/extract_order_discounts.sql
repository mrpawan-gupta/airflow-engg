SELECT
    od.id,
    COALESCE(od.title, "") AS title,
    COALESCE(od.value, "") AS value,
    COALESCE(od.rate_applied, "") AS rate_applied,
    COALESCE(od.code, "") AS code,
    COALESCE(od.coupon_id, "") AS coupon_id,
    COALESCE(od.is_merchant_discount, "") AS is_merchant_discount,

    COALESCE(o.biz_id, "") AS biz_id,
    COALESCE(o.user_id, "") AS user_id,
    COALESCE(ub.id, "") AS userbiz_id,
    COALESCE(o.created, "") AS created,

    COALESCE(o.id, "") AS order_id,
    COALESCE(o.merchant_ref_id, "") AS order_merchant_ref_id,
    COALESCE(o.order_channel, "") AS order_channel,
    COALESCE(o.order_state, "") AS order_state,
    COALESCE(o.biz_location_id, "") AS biz_location_id,
    COALESCE(bl.biz_location_nickname, "") AS biz_location_name,
    COALESCE(bl.city, "") AS city,
    COALESCE(o.order_total, "") AS order_total,
    COALESCE(o.order_subtotal, "") AS order_subtotal,
    COALESCE(o.discount, 0.0) AS order_total_discount,
    COALESCE(pl.platform_order_id, "") AS platform_order_id,
    COALESCE(o.delivery_date, "") AS delivery_date,
    COALESCE(o.payment_mode, "") AS payment_mode,
    COALESCE(o.fulfillment_mode, "") AS fulfillment_mode,
    COALESCE(o.coupon_text, "") AS order_coupon_text,

    COALESCE(od.item_id, "") AS p_ila_id

FROM common_orderdiscountdetails od
LEFT JOIN common_order o
    ON od.order_id = o.id
LEFT JOIN common_bizlocation bl
    ON o.biz_location_id=bl.biz_location_id
LEFT JOIN common_platformorder pl
    ON pl.order_id = o.id
LEFT JOIN common_userbiz ub
    ON (ub.user_id = o.user_id AND ub.biz_id = o.biz_id)
WHERE o.biz_id IS NOT NULL
{filters}
ORDER BY od.id
{limit}
