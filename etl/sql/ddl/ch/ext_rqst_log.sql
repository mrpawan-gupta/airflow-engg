CREATE TABLE default.externalsystemrequestlog
ENGINE = MergeTree
ORDER BY (biz_id, id)
PARTITION BY toYYYYMM(created)
SETTINGS storage_policy = 'ebs_gp2_2_primary'
AS SELECT
   id, created, request_url, request_body,
   purpose, purpose_id, response_status_code,
   response_body, biz_id, elapsed_time,
   attempt, golive_dt, partner_id
FROM default.externalsystemrequestlog_log;
