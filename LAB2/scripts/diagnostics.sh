#!/bin/sh
set -eu
PROJECT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
cd "$PROJECT_DIR"
printf 'System: '
uname -sr
python3 --version
printf 'Django: '
../tihonov_service_desk_env/bin/python -m django --version
psql --version
pg_lsclusters
./scripts/manage.sh showmigrations tickets
./scripts/manage.sh shell -c "from django.db import connection; from tickets.models import Ticket; print('Database backend:', connection.vendor); print('Ticket count:', Ticket.objects.count())"
