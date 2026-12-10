import os, time, logging
from decimal import Decimal
from typing import Optional
from fastapi import FastAPI, HTTPException, Header
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field, model_validator
import psycopg
import jwt

logging.basicConfig(level=os.getenv("LOG_LEVEL","INFO"))
app=FastAPI(title="EnterpriseX Analytics & Finance Service",version="1.0.0")
# Allow the local Next.js frontend to call the analytics API from the browser.
# Authentication remains enforced by the report endpoint's bearer-token validation.
frontend_origins = [x.strip() for x in os.getenv("FRONTEND_ORIGINS", "http://localhost:3020,http://127.0.0.1:3020").split(",") if x.strip()]
app.add_middleware(
    CORSMiddleware,
    allow_origins=frontend_origins,
    allow_credentials=False,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["Authorization", "Content-Type"],
)
DB_SCHEMA = os.getenv("DB_SCHEMA", "enterprisex")
if not DB_SCHEMA.replace("_", "").isalnum():
    raise RuntimeError("Invalid DB_SCHEMA")
def connect():
    return psycopg.connect(os.environ["DATABASE_URL"], options=f"-c search_path={DB_SCHEMA},public")
class JournalLine(BaseModel):
    account_id: str
    debit: Decimal=Field(default=Decimal("0"),ge=0)
    credit: Decimal=Field(default=Decimal("0"),ge=0)
    @model_validator(mode="after")
    def one_side(self):
        if (self.debit>0)==(self.credit>0): raise ValueError("Each line must contain either debit or credit")
        return self
class JournalRequest(BaseModel):
    lines: list[JournalLine]=Field(min_length=2)
    @model_validator(mode="after")
    def balanced(self):
        if sum(x.debit for x in self.lines)!=sum(x.credit for x in self.lines): raise ValueError("Journal entry must balance")
        return self
class TaxRequest(BaseModel):
    taxable_amount: Decimal=Field(gt=0)
    rate: Decimal=Field(ge=0,le=1)
@app.get("/health")
def health():
    try:
        with connect() as c: c.execute("SELECT 1")
        return {"status":"ok","database":"ready"}
    except Exception:
        raise HTTPException(503,"Database unavailable")
@app.get("/ready")
def ready(): return health()
@app.post("/finance/validate-journal")
def validate_journal(payload: JournalRequest):
    return {"valid":True,"debits":str(sum(x.debit for x in payload.lines)),"credits":str(sum(x.credit for x in payload.lines))}
@app.post("/finance/tax")
def calculate_tax(payload: TaxRequest):
    tax=(payload.taxable_amount*payload.rate).quantize(Decimal("0.01"))
    return {"tax":str(tax),"total":str(payload.taxable_amount+tax),"rate":str(payload.rate),"basis":"caller-supplied configurable rate"}
@app.get("/reports/summary")
def summary(authorization: Optional[str]=Header(default=None)):
    if not authorization or not authorization.lower().startswith("bearer "):
        raise HTTPException(401,"Bearer token required")
    try: claims=jwt.decode(authorization.split(" ",1)[1],os.environ["JWT_SECRET"],algorithms=["HS256"])
    except Exception: raise HTTPException(401,"Invalid session")
    org=claims.get("org")
    if not org: raise HTTPException(403,"Organization scope missing")
    with connect() as c:
        row=c.execute("SELECT (SELECT COALESCE(sum(amount),0) FROM invoices WHERE organization_id=%s), (SELECT COALESCE(sum(quantity_delta),0) FROM stock_ledger WHERE organization_id=%s), (SELECT count(*) FROM purchase_orders WHERE organization_id=%s), (SELECT count(*) FROM sales_orders WHERE organization_id=%s)",(org,org,org,org)).fetchone()
    return {"metrics":{"invoice_value":str(row[0]),"net_stock_quantity":str(row[1]),"purchase_orders":row[2],"sales_orders":row[3]},"scope":"authenticated organization"}
class AssistantRequest(BaseModel):
    question: str=Field(min_length=3,max_length=1000)
    context: list[str]=Field(default_factory=list,max_length=8)
@app.post("/ai/assist")
def assist(payload: AssistantRequest):
    start=time.monotonic()
    return {"answer":"AI provider is configured for deterministic mock mode. Use the authenticated ERP assistant for organization-scoped summaries. No business action was performed.","provider":"mock","prompt_version":"v1","confidence":0.25,"evidence":[],"latency_ms":round((time.monotonic()-start)*1000),"generated_not_verified":True}
