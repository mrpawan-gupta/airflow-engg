CREATE TABLE IF NOT EXISTS default.users
ENGINE = CollapsingMergeTree(sign)
ORDER BY (biz_id, id)
PARTITION BY toYYYYMM(created)
SETTINGS storage_policy = 'ebs_gp2_1_primary'
AS SELECT
    toInt8(1) AS sign,
    id, biz_id, user_id, username,
    first_name, last_name, date_joined,
    created, current_level,
    biz_specific_sequence_number,
    transactional_emails_enabled,
    promo_emails_enabled,
    is_staff, is_active, signup_channel,
    email_notifications, sms_notifications,
    email_activation_key, phone_validation_key,
    email, phone, is_developer, phone_validated,
    email_validated, birthdate, gender, timezone,
    anniversary, current_city, current_balance,
    current_points, pending_points, address,
    is_superuser, signup_location_id, last_login,
    updated
FROM default.users_log;
