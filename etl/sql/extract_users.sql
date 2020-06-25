SELECT
    ub.id as userbiz_id, ub.biz_id, ub.user_id, au.username,
    au.first_name, au.last_name, au.date_joined,
    ub.created, ub.current_level,
    ub.biz_specific_sequence_number, ub.transactional_emails_enabled,
    ub.promo_emails_enabled, ub.is_staff, ub.is_active,
    ub.signup_channel, ubp.email_notifications, ubp.sms_notifications,
    ubp.email_activation_key, ubp.phone_validation_key, ubp.email, ubp.phone,
    ubp.is_developer, ubp.phone_validated, ubp.email_validated,
    ubp.birthdate, ubp.gender, ubp.timezone, ubp.anniversary,
    ubp.current_city, ub.current_balance, ub.current_points,
    ubp.address, ub.pending_points, au.is_superuser, au.last_login, ub.updated
FROM common_userbiz ub
JOIN common_userbizprofile ubp on ub.id = ubp.userbiz_id
JOIN auth_user au on ub.user_id = au.id
{filters}
GROUP BY ub.id {limit}
ORDER BY ub.id;
