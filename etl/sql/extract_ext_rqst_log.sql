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
    COALESCE(CONVERT_TZ(ptnrb.golive_dt, "America/Los_Angeles", "UTC"), "") AS golive_dt,
    COALESCE(ptnr.name, "") AS partner_name,
    COALESCE(ptnr.id, "") AS partner_id
FROM common_externalsystemrequestlog esl
LEFT JOIN common_partnerbiz ptnrb ON esl.biz_id=ptnrb.biz_id
LEFT JOIN common_partner ptnr ON ptnrb.partner_id=ptnr.id
WHERE esl.biz_id IS NOT NULL
{filters}
ORDER BY esl.id
{limit}
