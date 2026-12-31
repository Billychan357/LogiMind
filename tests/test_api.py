from fastapi.testclient import TestClient
from app.main import app
from app.services import warehouse_service,inventory_service,product_service
from app.models.warehouse import Warehouse
from app.models.product import Product
from app.schemas.inventory import InboundCreate

client = TestClient(app)

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status":"ok"}

def test_get_warehouse(session):
    warehouse_info = Warehouse(name="深圳",location_lat=22.542883,
                    location_lng=114.062996,capacity=2000)
    warehouse_service.create_warehouse(session,warehouse_info)
    warehouse_info = Warehouse(name="广州",location_lat=23.125178,
                    location_lng=113.280637,capacity=500)
    warehouse_service.create_warehouse(session,warehouse_info)
    session.commit()

    response = client.get("/warehouses/")
    assert response.status_code == 200
    assert len(response.json()) == 2

def test_inbound_api(session):
    warehouse_info = Warehouse(name="深圳",location_lat=22.542883,
                    location_lng=114.062996,capacity=2000)
    warehouse = warehouse_service.create_warehouse(session,warehouse_info)
    product_info = Product(sku="FOOD-001",name="每日坚果 100克",
                    category='food',safety_stock=50)
    product = product_service.create_product(session,product_info)
    session.commit()

    response = client.post("/inventory/inbound",json={
        'warehouse_id':warehouse.id,
        'product_id':product.id,
        'quantity':20,
        'slot_location':"A-02-05"
    })
    assert response.status_code == 201

def test_outbound_insufficient(session):
    warehouse_info = Warehouse(name="深圳",location_lat=22.542883,
                    location_lng=114.062996,capacity=2000)
    warehouse = warehouse_service.create_warehouse(session,warehouse_info)
    product_info = Product(sku="FOOD-001",name="每日坚果 100克",
                    category='food',safety_stock=50)
    product = product_service.create_product(session,product_info)
    session.commit()
    inbound_info = InboundCreate(warehouse_id=warehouse.id,product_id=product.id,
                        quantity=50,slot_location="A-01-01")
    inbound_record = inventory_service.inbound_product(session,inbound_info)   

    response = client.post("/inventory/outbound",json={
        'warehouse_id':warehouse.id,
        'product_id':product.id, 
        'quantity':3000
    })
    assert response.status_code == 400
    assert response.json()["detail"] == "库存不足"