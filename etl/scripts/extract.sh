#!/usr/bin/env bash

TYPE=$1
MAX_ID=$2

PROJECT_ROOT="$PROJECT_ROOT"
STORAGE_PATH=$STORAGE_PATH
S3_BUCKET_PATH=$S3_BUCKET_PATH
MYSQL_R_USER=$MYSQL_R_USER
MYSQL_R_HOST=$MYSQL_R_HOST
MYSQL_R_PASS=$MYSQL_R_PASS
MYSQL_R_DB=$MYSQL_R_DB
DATA_FILES_SUFFIX=$DATA_FILES_SUFFIX


if [[ ! $TYPE =~ ^(users|orders|order_items|biz_locations|ext_rqst_log|feedback|purchase_items|purchases|wallet_txn|points_txn|order_discounts|fcm_device)$ ]]; then
    echo "Unknown script type"
    exit 1;
fi

if [[ $TYPE = users ]]; then
    ALIAS="ub"
    TABLE="common_userbiz AS ub"
    ID_FIELD="ub.id"
elif [[ $TYPE = orders ]]; then
    ALIAS="co"
    TABLE="common_order AS co"
    ID_FIELD="co.id"
elif [[ $TYPE = order_items ]]; then
    ALIAS="oi"
    TABLE="common_orderitem AS oi"
    ID_FIELD="oi.id"
elif [[ $TYPE = ext_rqst_log ]]; then
    ALIAS="esl"
    TABLE="common_externalsystemrequestlog AS esl"
    ID_FIELD="esl.id"
elif [[ $TYPE = purchases ]]; then
    ALIAS="p"
    TABLE="common_pospurchase AS p"
    ID_FIELD="p.id"
elif [[ $TYPE = purchase_items ]]; then
    ALIAS="s"
    TABLE="common_purchasesku AS s"
    ID_FIELD="s.id"
elif [[ $TYPE = biz_locations ]]; then
    ALIAS="bl"
    TABLE="common_bizlocation AS bl"
    ID_FIELD="bl.biz_location_id"
elif [[ $TYPE = feedback ]]; then
    ALIAS="f"
    TABLE="common_feedbackv2 AS f"
    ID_FIELD="f.id"
elif [[ $TYPE = wallet_txn ]]; then
    ALIAS="p"
    TABLE="common_payment AS p"
    ID_FIELD="p.id"
elif [[ $TYPE = points_txn ]]; then
    ALIAS="pt"
    TABLE="common_pointstransaction AS pt"
    ID_FIELD="pt.id"
elif [[ $TYPE = order_discounts ]]; then
    ALIAS="od"
    TABLE="common_orderdiscountdetails AS od"
    ID_FIELD="od.id"
elif [[ $TYPE = fcm_device ]]; then
    ALIAS="d"
    TABLE="push_notifications_fcmdevice AS d"
    ID_FIELD="d.id"
fi

LOG_FILE="/opt/urbanpiper/logs/extract/extract-$TYPE-$(date '+%Y-%m-%d').log"

TOTAL_MAX_ID=`mysql -N -u "$MYSQL_R_USER" -h "$MYSQL_R_HOST" --password="$MYSQL_R_PASS" $MYSQL_R_DB \
                -e "select max($ID_FIELD) from $TABLE"`

if [ ! $MAX_ID ]; then
  echo "No max id getting min id from DB."
  MAX_ID=`mysql -N -u "$MYSQL_R_USER" -h "$MYSQL_R_HOST" --password="$MYSQL_R_PASS" $MYSQL_R_DB \
                  -e "select min($ID_FIELD) from $TABLE"`
else
  echo "Max ID passed - $MAX_ID"
fi

LIMIT=30000
ENTRY_PER_FILE=10000000
SEQ_COUNT=$(($ENTRY_PER_FILE / $LIMIT))

METADATA_FILE="$STORAGE_PATH/$TYPE$DATA_FILES_SUFFIX"

echo "Extract $TYPE data" >> $LOG_FILE
echo "================================" >> $LOG_FILE

echo "TOTAL_MAX_ID - $TOTAL_MAX_ID" >> $LOG_FILE
echo "Current MAX ID $MAX_ID" >> $LOG_FILE
echo "LIMIT - $LIMIT" >> $LOG_FILE

COUNT=0
while [[ $MAX_ID -lt $TOTAL_MAX_ID ]]
do
    FILENAME_MIN_ID=$MAX_ID
    FILENAME="$TYPE-$COUNT.tsv"
    echo "Starting - $FILENAME" >> $LOG_FILE
    echo "Max ID - $MAX_ID" >> $LOG_FILE

    for j in `seq 1 $SEQ_COUNT`; do
        SQL=$(sed -e "s/{filters}/AND $ID_FIELD > $MAX_ID/g" \
                  -e "s/{limit}/LIMIT $LIMIT/g" \
                  <<< $(cat "$PROJECT_ROOT/etl/sql/extract_$(echo $TYPE).sql"))

        mysql -N -u $MYSQL_R_USER -h $MYSQL_R_HOST --password=$MYSQL_R_PASS $MYSQL_R_DB -e "$SQL" \
            >> "$STORAGE_PATH/$FILENAME"

        OLD_MAX_ID=$MAX_ID
        MAX_ID=`mysql -N -u "$MYSQL_R_USER" -h "$MYSQL_R_HOST" --password="$MYSQL_R_PASS" $MYSQL_R_DB \
                    -e "SELECT MAX($ID_FIELD)\
                        FROM (\
                            SELECT * FROM $TABLE\
                            WHERE $ID_FIELD > $MAX_ID\
                            ORDER BY $ID_FIELD \
                            LIMIT $LIMIT\
                        ) as $ALIAS;"`

        FILENAME_MAX_ID=$MAX_ID
        if [[ $MAX_ID -eq NULL ]]; then
            FILENAME_MAX_ID=$OLD_MAX_ID
            MAX_ID=$TOTAL_MAX_ID
            break;
        fi
        echo "New Max Id - $MAX_ID" >> $LOG_FILE
    done

    echo "Compressing file - $FILENAME"
    gzip "$STORAGE_PATH/$FILENAME"
    mv "$STORAGE_PATH/$FILENAME.gz" "$STORAGE_PATH/$TYPE-$COUNT-$FILENAME_MIN_ID-$FILENAME_MAX_ID.tsv.gz"
    echo "$TYPE-$COUNT-$FILENAME_MIN_ID-$FILENAME_MAX_ID.tsv.gz" >> "$STORAGE_PATH/$TYPE$DATA_FILES_SUFFIX"

    COUNT=$(($COUNT + 1))
done

for f in `cat "$STORAGE_PATH/$TYPE$DATA_FILES_SUFFIX"`; do
    aws s3 cp "$STORAGE_PATH/$f" "$S3_BUCKET_PATH/" >> $LOG_FILE
    rm -rf "$STORAGE_PATH/$f"
done

 aws s3 cp "$STORAGE_PATH/$TYPE$DATA_FILES_SUFFIX" "$S3_BUCKET_PATH/" >> $LOG_FILE
# rm -rf "$STORAGE_PATH/$TYPE$DATA_FILES_SUFFIX"

# Find maximum number - aws s3 ls s3://up-data/db-dumps/ | grep -i "ch_common_order-" | grep -v NULL | awk '{print $4}' | cut -d'-' -f 2 | sort -n | sed -n '$s/^//p'
# split gz in small chunk - gunzip -c users-0-4-10095940.tsv.gz | split -d -l 30000 - test.tsv.gz.part
