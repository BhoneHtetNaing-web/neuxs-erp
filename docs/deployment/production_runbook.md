# Production Deployment Runbook

1. Copy `.env.example` to `.env` and populate production secrets.
2. Place SSL certificates in `deployment/ssl/`.
3. Run `./deployment/scripts/deploy.sh nexus_prod all`.
