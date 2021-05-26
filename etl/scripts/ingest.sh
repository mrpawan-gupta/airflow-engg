#!/bin/bash

TYPE=$1

PROJECT_ROOT="$PROJECT_ROOT"
CH_SERVER_IP="$CH_SERVER_IP"
CH_SERVER_STORAGE="$CH_SERVER_STORAGE"

if [[ ! $TYPE =~ ^(users|orders|order_items|biz_locations|ext_rqst_log|feedback|purchase_items|purchases|wallet_txn|points_txn|order_discounts|fcm_device)$ ]]; then
    echo "Unknown script type"
    exit 1;
fi

"$PROJECT_ROOT/etl/scripts/copy_to_ch_server.sh" $TYPE

bash_script="source $CH_SERVER_STORAGE/ENV.sh
             && chmod +x $CH_SERVER_STORAGE/ingest_ch.sh
             && $CH_SERVER_STORAGE/ingest_ch.sh $TYPE\
                 >> $CH_SERVER_STORAGE/$TYPE-ingest-sh-$(date +'%Y-%m-%d').log 2>&1"

ssh -o StrictHostKeyChecking=no ubuntu@$CH_SERVER_IP $bash_script

