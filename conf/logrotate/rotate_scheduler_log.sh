#!/bin/bash

tod=$(date -d "$date -3 days" +%Y-%m-%d)
rm -rf /opt/urbanpiper/taskflow/logs/scheduler/$tod
