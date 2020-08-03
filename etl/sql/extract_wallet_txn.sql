SELECT
    p.id,
    p.biz_id,
    COALESCE(p.user_id, "") AS user_id,
    COALESCE(ub.id, "") AS userbiz_id,
    COALESCE(p.facilitator_id, "") AS facilitator_id,
    COALESCE(p.payment_amount, 0.0) AS payment_amount,
    COALESCE(p.payment_currency, "") AS payment_currency,
    COALESCE(p.transaction_id, "") AS transaction_id,
    COALESCE(p.payment_type, "") AS payment_type,
    COALESCE(p.payment_src, "") AS payment_src,
    COALESCE(p.biz_location_id, "") AS biz_location_id,
    COALESCE(p.bill_number, "") AS bill_number,
    CONVERT_TZ(p.created,  "America/Los_Angeles", "UTC") AS created
FROM common_payment p
LEFT JOIN common_userbiz ub on p.user_id=ub.user_id AND p.biz_id = ub.biz_id
WHERE p.biz_id IS NOT NULL
{filters}
ORDER BY p.id
{limit}
