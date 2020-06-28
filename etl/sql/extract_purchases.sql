SELECT
    p.id,
    COALESCE(p.userbiz_id, "") AS userbiz_id,
    COALESCE(p.facilitator_id, "") AS facilitator_id,
    COALESCE(p.amount, "") AS amount,
    COALESCE(CONVERT_TZ(p.created, "America/Los_Angeles", "UTC"), "") AS created,
    COALESCE(p.pos_mc_id, "") AS pos_mc_id,
    COALESCE(p.pos_operator_uname, "") AS pos_operator_uname,
    COALESCE(p.bill_dump, "") AS bill_dump,
    COALESCE(p.biz_id, "") AS biz_id,
    COALESCE(p.biz_location_id, "") AS biz_location_id,
    COALESCE(p.discount, "") AS discount,
    COALESCE(p.bill_number, "") AS bill_number,
    COALESCE(l.biz_location_nickname, "") AS biz_location_name,
    COALESCE(l.loc_latitude, "") AS latitude,
    COALESCE(l.loc_longitude, "") AS longitude,
    COALESCE(l.merchant_biz_location_id, "") AS merchant_ref_id,
    COALESCE(l.biz_address, "") AS address,
    COALESCE(l.city, "") AS city
FROM common_pospurchase p
LEFT JOIN common_bizlocation l
    ON p.biz_location_id = l.biz_location_id
WHERE p.biz_id IS NOT NULL
%(filters)s
ORDER BY p.id
%(limit)s
