#!/usr/bin/env sh
set -eu

ROOT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
cd "$ROOT_DIR"

set -a
. "$ROOT_DIR/.env"
set +a

docker compose up -d db

echo "Waiting for PostgreSQL..."
until docker compose exec -T db pg_isready -U "$POSTGRES_USER" -d "$POSTGRES_DB" >/dev/null 2>&1; do
    sleep 1
done

docker compose run --rm odoo odoo -c /etc/odoo/odoo.conf -d "$ODOO_DEMO_DB" -u design_crm_demo --stop-after-init
