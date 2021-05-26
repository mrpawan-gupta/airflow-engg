SELECT
    d.id,
    d.biz_id,
    COALESCE(d.user_id, "") AS user_id,
    COALESCE(d.userbiz_id, "") AS userbiz_id,
    COALESCE(d.registration_id, "") AS registration_id,
    COALESCE(d.device_id, "") AS device_id,
    COALESCE(d.channel, "") AS channel,
    d.active,
    COALESCE(d.reason_inactive, "") AS reason_inactive,
    COALESCE(d.created, "") AS created,
    COALESCE(d.updated, "") AS updated
FROM
    push_notifications_fcmdevice d
WHERE d.biz_id IS NOT NULL
{filters}
{limit}
