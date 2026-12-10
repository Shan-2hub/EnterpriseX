from fastapi.testclient import TestClient
from app.main import app
client=TestClient(app)
def test_tax_calculation():
    r=client.post("/finance/tax",json={"taxable_amount":"100","rate":"0.18"})
    assert r.status_code==200 and r.json()["tax"]=="18.00"
def test_invalid_tax():
    assert client.post("/finance/tax",json={"taxable_amount":"-1","rate":"0.2"}).status_code==422
def test_journal_balanced():
    r=client.post("/finance/validate-journal",json={"lines":[{"account_id":"a","debit":"10"},{"account_id":"b","credit":"10"}]})
    assert r.status_code==200 and r.json()["valid"]
def test_journal_unbalanced():
    assert client.post("/finance/validate-journal",json={"lines":[{"account_id":"a","debit":"10"},{"account_id":"b","credit":"9"}]}).status_code==422
