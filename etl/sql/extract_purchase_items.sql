SELECT
    s.id,
    COALESCE(s.biz_id, "") AS biz_id,
    COALESCE(s.user_id, "") AS user_id,
    COALESCE(s.item_quantity, "") AS item_quantity,
    COALESCE(s.line_total, "") AS line_total,
    COALESCE(CONVERT_TZ(s.created, "America/Los_Angeles", "UTC"), "") AS created,
    COALESCE(s.reward_url, "") AS reward_url,
    COALESCE(s.sku_id, "") AS sku_id,
    COALESCE(s.pospurchase_id, "") AS pospurchase_id,
    COALESCE(p.userbiz_id, "") AS userbiz_id,
    COALESCE(l.biz_location_id, "") AS biz_location_id
FROM common_purchasesku s
LEFT JOIN common_pospurchase p
    ON s.pospurchase_id = p.id
LEFT JOIN common_bizlocation l
    ON p.biz_location_id = l.biz_location_id
WHERE p.biz_id IS NOT NULL
%(filters)s
ORDER BY s.id
%(limit)s
