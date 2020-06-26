#!/usr/bin/env bash

LOG_FILE="/opt/urbanpiper/logs/extract-users-$(date '+%Y-%m-%d').log"
STORAGE_PATH=$(echo $STORAGE_PATH)
S3_BUCKET_PATH=$(echo $S3_BUCKET_PATH)
MYSQL_R_USER=$(echo $MYSQL_R_USER)
MYSQL_R_HOST=$(echo $MYSQL_R_HOST)
MYSQL_R_PASS=$(echo $MYSQL_R_PASS)
MYSQL_R_DB=$(echo $MYSQL_R_DB)

TOTAL_MAX_ID=`mysql -N -u "$MYSQL_R_USER" -h "$MYSQL_R_HOST" --password="$MYSQL_R_PASS" $MYSQL_R_DB \
                -e "select max(id) from common_userbiz"`

MAX_ID=`mysql -N -u "$MYSQL_R_USER" -h "$MYSQL_R_HOST" --password="$MYSQL_R_PASS" $MYSQL_R_DB \
                -e "select min(id) from common_userbiz"`

LIMIT=30000
ENTRY_PER_FILE=10000000
SEQ_COUNT=$(($ENTRY_PER_FILE / $LIMIT))

METADATA_FILE="$STORAGE_PATH/users_data_files.txt"
echo "" > $METADATA_FILE

echo "Extract Order data" >> $LOG_FILE
echo "================================" >> $LOG_FILE

echo "TOTAL_MAX_ID - $TOTAL_MAX_ID" >> $LOG_FILE
echo "Current MAX ID $MAX_ID" >> $LOG_FILE
echo "LIMIT - $LIMIT" >> $LOG_FILE

COUNT=0
while [[ $MAX_ID -lt $TOTAL_MAX_ID ]]
do
    FILENAME_MIN_ID=$MAX_ID
    FILENAME="users-$COUNT.tsv"
    echo "Starting - $FILENAME" >> $LOG_FILE
    echo "Max ID - $MAX_ID" >> $LOG_FILE

    for j in `seq 1 $SEQ_COUNT`; do
        SQL=$(sed -e "s/\%(filters)s/WHERE ub.id > $MAX_ID/g" \
                  -e "s/\%(limit)s/LIMIT $LIMIT/g" \
                  <<< $(cat ../../../../sql/extract_users.sql))
        mysql -N -u $MYSQL_R_USER -h $MYSQL_R_HOST --password=$MYSQL_R_PASS $MYSQL_R_DB -e "$SQL" \
            >> "$STORAGE_PATH/$FILENAME"

        OLD_MAX_ID=$MAX_ID
        MAX_ID=`mysql -N -u "$MYSQL_R_USER" -h "$MYSQL_R_HOST" --password="$MYSQL_R_PASS" $MYSQL_R_DB \
                    -e "SELECT MAX(id)\
                        FROM (\
                            SELECT * FROM common_userbiz\
                            WHERE id > $MAX_ID\
                            ORDER BY id limit $LIMIT\
                        ) as fs;"`
        echo $MAX_ID
        FILENAME_MAX_ID=$MAX_ID
        if [ ! -n $MAX_ID ]; then
            echo "not null"
        else
            FILENAME_MAX_ID=$OLD_MAX_ID
            break;
        fi
        echo "New Max Id - MAX_ID" >> $LOG_FILE
    done

    echo "Compressing file - $FILENAME"
    gzip "$STORAGE_PATH/$FILENAME"
    mv "$STORAGE_PATH/$FILENAME.gz" "$STORAGE_PATH/$FILENAME-$COUNT-$FILENAME_MIN_ID-$FILENAME_MAX_ID.tsv.gz"
    echo "$FILENAME-$COUNT-$FILENAME_MIN_ID-$FILENAME_MAX_ID.tsv.gz" >> "$STORAGE_PATH/users_data_files.txt"

    COUNT=$(($COUNT + 1))
done

for f in `cat "$STORAGE_PATH/users_data_files.txt"`; do
    aws s3 cp "$STORAGE_PATH/$f" $S3_BUCKET_PATH
done
aws s3 cp "$STORAGE_PATH/users_data_files.txt" $S3_BUCKET_PATH

rm -rf "$STORAGE_PATH/users_data_files.txt"
rm -rf "$STORAGE_PATH/users-*"

# Find maximum number - aws s3 ls s3://up-data/db-dumps/ | grep -i "ch_common_order-" | grep -v NULL | awk '{print $4}' | cut -d'-' -f 2 | sort -n | sed -n '$s/^//p'
