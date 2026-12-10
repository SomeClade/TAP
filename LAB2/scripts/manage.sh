#!/bin/sh
set -eu
PROJECT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
if [ -f "$PROJECT_DIR/.env" ]; then
    set -a
    . "$PROJECT_DIR/.env"
    set +a
fi
LAB2_VENV=${LAB2_VENV:-"$PROJECT_DIR/../tihonov_service_desk_env"}
cd "$PROJECT_DIR"
exec "$LAB2_VENV/bin/python" manage.py "$@"
