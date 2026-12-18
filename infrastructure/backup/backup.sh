#!/usr/bin/env bash
set -euo pipefail

TIMESTAMP=$(date +"%Y%m%d_%H%M%S")
BACKUP_DIR="/backups"
DB_NAME="${POSTGRES_DB:-nexus_prod}"

mkdir -p "${BACKUP_DIR}"
pg_dump -U "${POSTGRES_USER:-nexus_odoo}" -Fc "${DB_NAME}" > "${BACKUP_DIR}/${DB_NAME}_${TIMESTAMP}.dump"
find "${BACKUP_DIR}" -type f -name "*.dump" -mtime +14 -delete
echo "Backup completed: ${DB_NAME}_${TIMESTAMP}.dump"
