#!/bin/sh
set -eu
PROJECT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
set -a
. "$PROJECT_DIR/.env"
set +a
export PGPASSWORD="$DB_PASSWORD"
exec psql -h "$DB_HOST" -p "$DB_PORT" -U "$DB_USER" -d "$DB_NAME" -P pager=off -c 'SELECT id, title, priority, status FROM tickets_ticket ORDER BY id;'
