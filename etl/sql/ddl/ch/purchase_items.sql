CREATE TABLE IF NOT EXISTS default.purchase_items
ENGINE = MergeTree
ORDER BY (biz_id, id)
PARTITION BY toYYYYMM(created)
SETTINGS storage_policy = 'ebs_gp2_2_primary'
AS SELECT * FROM default.purchase_items_log;
