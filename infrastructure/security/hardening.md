# Production Security Hardening Checklist

1. **Database Isolation**: Disable `list_db = False` and set `dbfilter` in `production.conf`.
2. **Master Password**: Store hashed PBKDF2-SHA512 `admin_passwd` only in secrets manager.
3. **Network Perimeter**: Expose only ports `80` and `443` via Nginx; keep `8069`, `8072`, and `5432` internal to Docker networks.
4. **TLS Enforcement**: Enforce TLS 1.2/1.3 and HSTS headers.
5. **Audit Logging**: Enable `nexus_compliance` audit trails and PostgreSQL `pg_stat_statements`.
