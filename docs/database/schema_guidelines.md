# Database & Indexing Guidelines

- Always index foreign keys (`index=True`) on high-volume models.
- Enforce multi-company `ir.rule` domain filters across all `nexus_*` models.
