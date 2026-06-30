#!/usr/bin/env sh
set -eu

ROOT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
cd "$ROOT_DIR"

printf "This will stop containers and delete named volumes. Type RESET to continue: "
read -r CONFIRM

if [ "$CONFIRM" != "RESET" ]; then
    echo "Cancelled."
    exit 1
fi

docker compose down -v --remove-orphans

