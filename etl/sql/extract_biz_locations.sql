SELECT
    bl.biz_location_id AS id,
    COALESCE(bl.merchant_biz_location_id, "") AS merchant_ref_id,
    COALESCE(b.biz_name, "") AS biz_name,
    COALESCE(bl.biz_location_nickname) AS biz_location_name,
    COALESCE(bl.biz_address, "") AS address,
    COALESCE(bl.city, "") AS city,
    COALESCE(bl.contact_phone, "") AS contact_phone,
    COALESCE(bl.loc_latitude, "") AS latitude,
    COALESCE(bl.loc_longitude, "") as longitude,
    COALESCE(bl.order_delivery_radius, "") AS order_delivery_radius,
    COALESCE(bl.is_enabled_for_ordering, "") AS is_enabled_for_ordering,
    COALESCE(bl.ordering_disabled_temporary, "") AS ordering_disabled_temporary,
    COALESCE(bl.payment_gateway, "") AS payment_gateway,
    COALESCE(bl.primary_contact_phone, "") AS primary_contact_phone,
    COALESCE(bl.primary_contact_email, "") AS primary_contact_email,
    bl.biz_id,
    COALESCE(bl.is_active, 0) AS is_active,
    COALESCE(CONVERT_TZ(bl.created, "America/Los_Angeles", "UTC"), "") AS created ,
    COALESCE(bl.sort_order, "") AS sort_order,
    COALESCE(bl.min_order_total, "") AS min_order_total,
    COALESCE(bl.minimum_order_delivery_time, "") AS min_order_delivery_time,
    COALESCE(bl.minimum_order_pickup_time, "") AS min_order_pickup_time,
    COALESCE(CONVERT_TZ(bl.last_inventory_update, "America/Los_Angeles", "UTC"), "") AS last_inventory_update
FROM common_bizlocation bl
LEFT JOIN common_biz as b on b.biz_id = bl.biz_id
WHERE bl.biz_id IS NOT NULL
%(filters)s
ORDER BY bl.biz_location_id
%(limit)s
