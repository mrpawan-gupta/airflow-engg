#!/bin/bash

TYPE=$1

PROJECT_ROOT=$PROJECT_ROOT
CH_SERVER_IP=$CH_SERVER_IP
CH_SERVER_STORAGE=$CH_SERVER_STORAGE

if [[ ! $TYPE =~ ^(users|orders|order_items|biz_locations|ext_rqst_log|feedback|purchase_items|purchases|wallet_txn|points_txn|order_discounts|fcm_device)$ ]]; then
    echo "Unknown script type"
    exit 1;
fi

LOG_TABLE_SQL="$(echo $TYPE)_log.sql"
MAIN_TABLE_SQL="$TYPE.sql"

scp -o StrictHostKeyChecking=no \
    "$PROJECT_ROOT/ENV.sh" \
    ubuntu@$CH_SERVER_IP:$CH_SERVER_STORAGE > /dev/null

scp -o StrictHostKeyChecking=no \
    "$PROJECT_ROOT/etl/sql/ddl/ch/$LOG_TABLE_SQL" \
    ubuntu@$CH_SERVER_IP:$CH_SERVER_STORAGE > /dev/null

scp -o StrictHostKeyChecking=no \
    "$PROJECT_ROOT/etl/sql/ddl/ch/$MAIN_TABLE_SQL" \
    ubuntu@$CH_SERVER_IP:$CH_SERVER_STORAGE > /dev/null

scp -o StrictHostKeyChecking=no \
    "$PROJECT_ROOT/etl/scripts/ingest_ch.sh" \
    ubuntu@$CH_SERVER_IP:$CH_SERVER_STORAGE > /dev/null
