SELECT
    esl.id,
    COALESCE(CONVERT_TZ(esl.created, "America/Los_Angeles", "UTC"), "") AS created,
    COALESCE(esl.request_url, "") AS request_url,
    COALESCE(esl.request_body, "") AS request_body,
    COALESCE(esl.purpose, "") AS purpose,
    COALESCE(esl.purpose_id, "") AS purpose_id,
    COALESCE(esl.response_status_code, "") AS response_status_code,
    COALESCE(esl.response_body, "") AS response_body,
    COALESCE(esl.biz_id, "") AS biz_id,
    COALESCE(esl.elapsed_time, "") AS elapsed_time,
    CASE WHEN request_body LIKE 'Attempt: %%' THEN
        SUBSTRING(request_body, 10, 1)
    ELSE
        0
    END AS attempt,
    COALESCE((
        SELECT
            CONVERT_TZ(golive_dt, "America/Los_Angeles", "UTC")
        FROM common_partnerbiz
        WHERE biz_id = esl.biz_id
        LIMIT 1), "") AS golive_dt,
    COALESCE((
        SELECT
            partner_id FROM common_partnerbiz
        WHERE
            biz_id = esl.biz_id
        LIMIT 1), "") AS partner_id
FROM
    common_externalsystemrequestlog esl
WHERE esl.biz_id IS NOT NULL
{filters}
{limit}
