# EnterpriseX architecture

```mermaid
flowchart LR
 Browser[Next.js / TypeScript :3020] -->|JWT REST| API[Express :4020]
 API --> DB[(PostgreSQL :5450)]
 API --> Redis[(Redis :6400)]
 Browser -->|JWT scoped reports| Py[FastAPI :8020]
 Py --> DB
 API --> Audit[Audit events]
 API --> AI[Bounded deterministic assistant]
```

## Ownership
Express owns authentication, organizations, users, vendors, accounts, orders, receipts, stock ledger, invoices, payments, approvals and audit events. PostgreSQL is authoritative. FastAPI owns computation/reporting behavior, not duplicate ERP entities. Redis is a cache/job dependency and is not a source of truth.

## Purchase-to-pay sequence
1. Authenticated procurement/finance user submits vendor, PO reference, amount, received quantity, unit cost and invoice reference.
2. Express validates input and checks amount = quantity × unit cost.
3. One PostgreSQL transaction creates approved PO, goods receipt, stock movement, invoice and audit event.
4. Any constraint, duplicate reference or insert failure rolls back every write.
5. API returns committed record identifiers only after commit.

## Security boundaries
JWT is signed server-side; passwords are bcrypt-hashed. Every business query filters by organization ID from the signed token. Role checks run in Express. Secrets are environment variables. AI has no write-capable tools. Reports require a valid bearer token and derive tenant scope from JWT claims.

## Known limitations
This is an educational assessment implementation. It does not assert regulatory compliance, real payment processing, real vendor/email/document integrations, production TLS, managed backups, full observability or external deployment. Use synthetic data only.
