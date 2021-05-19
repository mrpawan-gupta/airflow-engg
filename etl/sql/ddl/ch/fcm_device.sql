CREATE TABLE IF NOT EXISTS default.fcm_device
ENGINE = CollapsingMergeTree(sign)
ORDER BY (biz_id, id)
PARTITION BY toYYYYMM(created)
SETTINGS storage_policy = 'ebs_gp2_1_primary'
AS SELECT
    toInt8(1) AS sign,
    id, biz_id, user_id, userbiz_id,
    registration_id, device_id, channel, active,
    reason_inactive, created, updated
FROM default.fcm_device_log;
