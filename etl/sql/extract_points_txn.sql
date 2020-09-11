SELECT
    pt.id,
    pt.biz_id,
    COALESCE(pt.customer_id, "") AS user_id,
    COALESCE(ub.id, "") AS userbiz_id,
    COALESCE(pt.facilitator_id, "") AS facilitator_id,
    COALESCE(pt.txn_type, "") AS type,
    COALESCE(pt.points, 0) AS points,
    pt.created,
    COALESCE(pt.location_id, "") AS biz_location_id,
    COALESCE(pt.event_id, "") AS event_id,
    COALESCE(pt.pid, "") AS pid,
    COALESCE(pt.expires_on, "0000-00-00 00:00:00") AS expires_on,
    COALESCE(pt.expired, 0) AS expired
FROM common_pointstransaction pt
LEFT JOIN common_userbiz ub ON pt.customer_id=ub.user_id AND pt.biz_id=ub.biz_id
WHERe pt.biz_id IS NOT NULL
{filters}
ORDER BY pt.id
{limit}
