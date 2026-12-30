from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status":"ok"}

def test_get_warehouse():
    response = client.get("/warehouses/")
    assert response.status_code == 200
    assert len(response.json()) == 3

def test_inbound_api():
    response = client.post("/inventory/inbound",json={
        'warehouse_id':1,
        'product_id':1,
        'quantity':20,
        'slot_location':"A-02-05"
    })
    assert response.status_code == 201

def test_outbound_insufficient():
    response = client.post("/inventory/outbound",json={
        'warehouse_id':1,
        'product_id':1,
        'quantity':3000
    })
    assert response.status_code == 400