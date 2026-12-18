# Changelog

## [19.0.1.0.0] - 2026-12-11
### Added
- Initial production-ready scaffolding for all 21 `nexus_*` Odoo 19 modules.
- Multi-company security rules, RBAC groups, sequences, QWeb PDF reports, wizards, and post-install test suites.
- Docker Compose stack (Odoo 19, PostgreSQL 16, Redis 7, Nginx TLS), backup scripts, and GitHub Actions CI.

Copy-Item .env.example .env

docker compose up -d --build

docker compose ps
docker compose logs -f web

http://localhost:8069

docker compose exec web odoo -d nexus_prod -i base --stop-after-init

docker compose exec web odoo -d nexus_prod -i nexus_core,nexus_organization,nexus_crm,nexus_sales,nexus_purchase,nexus_inventory,nexus_accounting,nexus_pos,nexus_manufacturing,nexus_hr,nexus_project,nexus_quality_maintenance --stop-after-init

docker compose restart web

http://localhost:8069/web/login

docker compose down

docker compose up -d

docker compose down -v