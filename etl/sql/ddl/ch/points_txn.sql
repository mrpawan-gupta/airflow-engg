CREATE TABLE IF NOT EXISTS default.points_txn
ENGINE = MergeTree
ORDER BY (biz_id, id)
PARTITION BY toYYYYMM(created)
SETTINGS storage_policy = 'ebs_gp2_2_primary'
AS SELECT * FROM default.points_txn_log;
