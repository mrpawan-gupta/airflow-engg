 SELECT
    f.id,
    COALESCE(f.rating, "") AS rating,
    COALESCE(f.comments, "") AS comments,
    COALESCE(CONVERT_TZ(f.created, "America/Los_Angeles", "UTC"), "") AS created,
    COALESCE(f.object_id, "") AS object_id,
    f.biz_id,
    COALESCE(f.content_type_id, "") AS content_type_id,
    COALESCE(f.user_id, "") AS user_id,
    COALESCE(f.choice_text, "") AS choice_text,
    COALESCE(f.feedback_type, "") AS feedback_type,
    COALESCE(ub.id, "") AS userbiz_id
FROM common_feedbackv2 f
LEFT JOIN common_userbiz ub
    ON (f.user_id = ub.user_id AND f.biz_id = ub.biz_id)
WHERE f.biz_id IS NOT NULL
%(filters)s
ORDER BY f.id
%(limit)s
