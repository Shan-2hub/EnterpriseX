# EnterpriseX on Render with shared existing resources

This deployment deliberately reuses the existing Render Postgres and Key Value services without changing either resource.

## PostgreSQL isolation
- Set `DATABASE_URL` on both API and Analytics to the **Internal Database URL** of the existing Postgres service.
- Set `DB_SCHEMA=enterprisex` on both services.
- API startup creates only the `enterprisex` schema if it does not exist, then runs the EnterpriseX migration with `search_path=enterprisex,public`.
- Analytics uses the same schema search path. Existing `public` tables/data are not migrated, dropped, or modified by the EnterpriseX migration.
- The Render database user must have permission to create schemas. Verify this before first deploy.

## Redis
- Set `REDIS_URL` to the existing Key Value service's **Internal URL** only if/when Redis is actually used.
- Current EnterpriseX application code does not issue Redis commands, so it will not write to the shared Redis instance. Do not run FLUSHDB/FLUSHALL or configure eviction/persistence changes.

## Services
Create three Render Docker web services from branch `main`, repository root as Docker context:
- API: Dockerfile `Dockerfile.api`, port `4000`
- Analytics: Dockerfile `Dockerfile.analytics`, port `8020`
- Web: Dockerfile `Dockerfile.web`, port `3000`

Required env vars:
- API: `DATABASE_URL`, `DB_SCHEMA=enterprisex`, `JWT_SECRET` (same value as Analytics), `PORT=4000`, `AI_PROVIDER=mock`, `REDIS_URL` (optional; currently unused)
- Analytics: `DATABASE_URL`, `DB_SCHEMA=enterprisex`, `JWT_SECRET` (same as API), `PORT=8020`, `FRONTEND_ORIGINS` set to the exact deployed frontend URL
- Web: `NEXT_PUBLIC_API_URL=https://<API-SERVICE>.onrender.com/api/v1`, `NEXT_PUBLIC_ANALYTICS_URL=https://<ANALYTICS-SERVICE>.onrender.com`

Set `NEXT_PUBLIC_*` before the Web service's build because Next.js embeds them into the browser bundle. Do not commit `.env` or paste database/Redis URLs or JWT secrets into GitHub.

## Important limitations
The existing free Postgres resource has an expiry date shown in Render. Confirm its renewal/retention before relying on it for production. The existing Redis service has persistence disabled and an eviction policy; it is unsuitable as the only store for critical data. This app currently uses PostgreSQL as its source of truth.
