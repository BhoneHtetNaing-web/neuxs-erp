#!/usr/bin/env bash
set -euo pipefail

DB_NAME="${1:-nexus_prod}"
MODULES="${2:-nexus_core,nexus_organization}"

echo "[NEXUS-ERP-19] Pulling latest containers and building image..."
docker compose build web

echo "[NEXUS-ERP-19] Running database module upgrade for: ${MODULES}"
docker compose run --rm web odoo -c /etc/odoo/odoo.conf -d "${DB_NAME}" -u "${MODULES}" --stop-after-init

echo "[NEXUS-ERP-19] Restarting services..."
docker compose up -d --remove-orphans

echo "[NEXUS-ERP-19] Deployment complete."
