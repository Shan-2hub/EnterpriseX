# EnterpriseX — Integrated Finance, Procurement, Inventory & Sales ERP

A modular educational ERP implementation aligned to the EnterpriseX Project Assessment.
Local ports: Web 3020, Express API 4020, FastAPI 8020, PostgreSQL 5450, Redis 6400.

## Run
1. Install Docker Desktop and start it.
2. Copy `.env` configuration by creating a local `.env` file (see required variables below).
3. Run `docker compose up --build`.
4. Open http://localhost:3020 and create an account using Sign up.
5. API docs: http://localhost:8020/docs and http://localhost:4020/api-docs.

Required environment variables (set your own secure values; do not commit `.env`):
- `DATABASE_URL` — PostgreSQL connection string
- `REDIS_URL` — Redis connection string
- `JWT_SECRET` — random secret of at least 32 characters
- `FASTAPI_URL` — http://analytics:8020
- `AI_PROVIDER` — `mock` or `openai-compatible`
- `AI_BASE_URL`, `AI_API_KEY`, `AI_MODEL` — required only for hosted provider

The compose file supplies container-specific connection values. For local non-Docker runs, configure the same variables for your host ports.

## Services and ownership
- Next.js: responsive ERP interface, authentication screens, module navigation.
- Express: authoritative business API, authentication/RBAC, PostgreSQL transactions, audit log, OpenAPI.
- FastAPI: finance validation, reporting, AI retrieval/assistant endpoint.
- PostgreSQL: authoritative records and migrations.
- Redis: health-checked cache/job dependency.

## Included business workflows
Vendor and chart-of-account management; purchase orders; goods receipts and stock ledger; sales orders; invoices; payments; approvals; audit events; purchase-to-pay posting with transaction rollback; reporting; finance validation/export; AI assistant with deterministic mock fallback.

## Tests
`docker compose exec api npm test`
`docker compose exec analytics pytest -q`
`cd web && npm test` (or run tests in its container after dependencies install).

## Assessment evidence
See `docs/ASSESSMENTS.md`, `docs/ARCHITECTURE.md`, `docs/INCIDENT-REPORT-TEMPLATE.md`.
This is a working assessment foundation, not a claim of production certification. Email, document storage, vendor external API, hosting DNS/TLS, real backups, monitoring integrations and GitHub branch protection require credentials/infrastructure and are documented as integration boundaries rather than falsely represented as live integrations.
