#!/bin/bash

echo "-e '$(echo $(cat extract_users.sql)//'%(filters)s'//'WHERE id > 1')'"
