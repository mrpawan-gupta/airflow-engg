CREATE TABLE IF NOT EXISTS default.order_items
ENGINE = MergeTree
ORDER BY (biz_id, id)
PARTITION BY toYYYYMM(created)
SETTINGS storage_policy = 'ebs_gp2_1_primary'
AS SELECT * FROM default.order_items_log;
