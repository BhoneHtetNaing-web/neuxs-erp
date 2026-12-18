# NEXUS-ERP-19
280094 or 34
018380265
Enterprise Resource Planning Suite built on **Odoo 19.0** with modular architecture, Docker production deployment, Nginx reverse proxy, automated PostgreSQL backups, and CI pipelines.

## Modules Included (22 Addons)
- **Foundation**: `nexus_core`, `nexus_organization`
- **Operations**: `nexus_hr`, `nexus_crm`, `nexus_sales`, `nexus_purchase`, `nexus_inventory`, `nexus_accounting`, `nexus_pos`, `nexus_manufacturing`, `nexus_project`, `nexus_helpdesk`
- **Enablement & Intelligence**: `nexus_training`, `nexus_documents`, `nexus_communication`, `nexus_website`, `nexus_api`, `nexus_automation`, `nexus_analytics`, `nexus_compliance`, `nexus_mobile`
- **Quality & Maintenance**: `nexus_quality_maintenance`

## Implemented ERP surfaces
- Native CRM leads support follow-up tracking and CRM-to-quotation creation.
- Native Sales and Purchase orders support Nexus approval states.
- Native Inventory, Accounting, POS, Manufacturing, HR, and Project models include Nexus operational fields.
- Nexus Quality & Maintenance provides inspections, alerts, equipment, and preventive-maintenance records.
- Odoo native accounting remains the source of invoices, journal entries, P&L, and Balance Sheet reports.

## Quick Start
```bash
cp .env.example .env
docker compose up -d --build
```
