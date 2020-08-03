SELECT
    ub.id,
    ub.biz_id,
    ub.user_id,
    au.username,
    COALESCE(au.first_name, "") AS first_name,
    COALESCE(au.last_name, "") AS last_name,
    CONVERT_TZ(au.date_joined, "America/Los_Angeles", "UTC") AS date_joined,
    CONVERT_TZ(ub.created, "America/Los_Angeles", "UTC") AS created,
    COALESCE(ub.current_level, 0.0) AS current_level,
    COALESCE(ub.biz_specific_sequence_number, -1) AS biz_specific_sequence_number,
    COALESCE(ub.transactional_emails_enabled, 0) AS transactional_emails_enabled,
    COALESCE(ub.promo_emails_enabled, 1) AS promo_emails_enabled,
    ub.is_staff,
    ub.is_active,
    COALESCE(ub.signup_channel, "") AS signup_channel,
    COALESCE(ubp.email_notifications, 1) AS email_notifications,
    COALESCE(ubp.sms_notifications, 1) AS sms_notifications,
    COALESCE(ubp.email_activation_key, "") AS email_activation_key,
    COALESCE(ubp.phone_validation_key, "") AS phone_validation_key,
    COALESCE(ubp.email, "") AS email,
    COALESCE(ubp.phone, "") AS phone,
    COALESCE(ubp.is_developer, 0) AS is_developer,
    COALESCE(ubp.phone_validated, 0) AS phone_validated,
    COALESCE(ubp.email_validated, 0) AS email_validated,
    COALESCE(ubp.birthdate, "0000-00-00") AS birthdate,
    COALESCE(ubp.gender, "") AS gender,
    COALESCE(ubp.timezone, 0.0) AS timezone,
    COALESCE(ubp.anniversary, "0000-00-00") AS anniversary,
    COALESCE(ubp.current_city, "") AS current_city,
    COALESCE(ub.current_balance, 0.0) AS current_balance,
    COALESCE(ub.current_points, 0) AS current_points,
    COALESCE(ub.pending_points, 0) AS pending_points,
    COALESCE(ubp.address, "") AS address,
    COALESCE(au.is_superuser, 0) AS is_superuser,
    COALESCE(ub.signup_location_id, "") AS signup_location_id,
    CONVERT_TZ(au.last_login, "America/Los_Angeles", "UTC") AS last_login,
    CONVERT_TZ(ub.updated, "America/Los_Angeles", "UTC") AS updated
FROM common_userbiz ub
LEFT JOIN common_userbizprofile ubp on ub.id = ubp.userbiz_id
LEFT JOIN auth_user au on ub.user_id = au.id
WHERE ub.biz_id IS NOT NULL AND ub.user_id IS NOT NULL
{filters}
ORDER BY ub.id
{limit}
