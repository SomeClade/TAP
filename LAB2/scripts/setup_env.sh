#!/bin/sh
set -eu
PROJECT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
VENV_DIR="$PROJECT_DIR/../tihonov_service_desk_env"
python3 -m venv "$VENV_DIR"
"$VENV_DIR/bin/python" -m pip install -r "$PROJECT_DIR/requirements.lock.txt"
printf 'Virtual environment: %s\n' "$VENV_DIR"
