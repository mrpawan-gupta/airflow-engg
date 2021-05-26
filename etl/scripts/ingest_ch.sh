#!/bin/bash

TYPE=$1

PROJECT_ROOT="$PROJECT_ROOT"
CH_SERVER_IP="$CH_SERVER_IP"
CH_SERVER_STORAGE="$CH_SERVER_STORAGE"
CH_PASS="$CH_PASS"
S3_BUCKET_PATH="$S3_BUCKET_PATH"
DATA_FILES_SUFFIX="$DATA_FILES_SUFFIX"

if [[ ! "$TYPE" =~ ^(users|orders|order_items|biz_locations|ext_rqst_log|feedback|purchase_items|purchases|wallet_txn|points_txn|order_discounts|fcm_device)$ ]]; then
    echo "Unknown script type"
    exit 1;
fi

DATA_FILES="$TYPE$DATA_FILES_SUFFIX"
DDL_QUERY=$(cat "$CH_SERVER_STORAGE/$(echo $TYPE)_log.sql")
if [[ "$TYPE" = ext_rqst_log ]]; then
    LOG_QUERY="INSERT INTO default.externalsystemrequestlog_log FORMAT TSV"
else
    LOG_QUERY="INSERT INTO default.$(echo $TYPE)_log FORMAT TSV"
fi
INGEST_QUERY=$(cat "$CH_SERVER_STORAGE/$TYPE.sql")

cd $CH_SERVER_STORAGE
aws s3 cp "$S3_BUCKET_PATH/$DATA_FILES" ./
clickhouse-client --host=0.0.0.0 --password="$CH_PASS" --query="$DDL_QUERY"

for FILENAME in `cat $DATA_FILES`; do
    echo "Processing $FILENAME"

    if [[ ! -f "./$FILENAME" ]]; then
        aws s3 cp "$S3_BUCKET_PATH/$FILENAME" ./
    fi;

    echo "Starting ingest"
    gunzip -c $FILENAME |
        clickhouse-client \
            --input_format_tsv_empty_as_default=1 \
            --max_insert_block_size=1024 \
            --host=0.0.0.0 \
            --password="$CH_PASS" \
            --query="$LOG_QUERY"

    echo "Done processing $FILENAME"
done

echo "Ingesting to main table"
clickhouse-client --max_insert_block_size=1024 \
    --host=0.0.0.0 --password="$CH_PASS" \
    --query="$INGEST_QUERY"
