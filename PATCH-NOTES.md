# Patch notes — Vendor validation and Chart of Accounts

This update fixes the reported runtime defects without deleting or recreating the database volume.

1. Vendor optional fields (`email`, `phone`, `tax_id`) may be left blank. Vendor status defaults to `active`; name remains required.
2. Chart of Accounts list no longer orders by a non-existent timestamp. The migration also adds `accounts.created_at` for existing installations.
3. Added a Chart of Accounts creation form with account code, name and account type.
4. API continues to validate required fields and enforce finance/admin role permissions.

## Apply to an existing local project
Extract this updated ZIP over the existing project folder, keeping your existing `.env` file if you changed it.
Then run from the project directory:

```powershell
docker compose up -d --build api web
docker compose ps
docker compose logs --tail=80 api
```

The API startup runs the additive migration against the existing PostgreSQL volume. It does not drop tables or remove data. Do not run `docker compose down -v`.
Refresh http://localhost:3020.
