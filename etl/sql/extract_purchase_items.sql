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
    COALESCE((SELECT userbiz_id FROM common_pospurchase WHERE id=s.`pospurchase_id` LIMIT 1), "") AS userbiz_id,
    COALESCE((SELECT biz_location_id FROM common_pospurchase WHERE id=s.`pospurchase_id` LIMIT 1), "") AS biz_location_id
FROM common_purchasesku s
WHERE s.pospurchase_id IS NOT NULL
{filters}
ORDER BY s.id
{limit}
