import pytest

from fastapi.testclient import TestClient

from app.main import app
from app.models.warehouse import Warehouse
from app.models.product import Product
from app.services import warehouse_service,product_service
from app.redis_utils import PERSONAL_LIMIT,GLOBAL_LIMIT,check_rate_limit,ALERTS_CACHE_KEY

client = TestClient(app)

def test_rate_limit_global(fake_redis):
    for _ in range(GLOBAL_LIMIT):
        check_rate_limit("filler")
    response = client.post("/agent/",json={"message":"你好"})
    assert response.status_code == 429
    assert response.json()["detail"] == "今日额度已经用完了,请明天再来"

def test_rate_limit_ip(fake_redis):
    for _ in range(PERSONAL_LIMIT):
        assert check_rate_limit("12.1.2.3") is False
    assert check_rate_limit("12.1.2.3") is True

def test_deactivate_key(fake_redis,session):
    warehouse_info = Warehouse(name="深圳",location_lat=22.542883,
                    location_lng=114.062996,capacity=2000)
    warehouse = warehouse_service.create_warehouse(session,warehouse_info)
    product_info = Product(sku="FOOD-001",name="每日坚果 100克",
                    category='food',safety_stock=50)
    product = product_service.create_product(session,product_info)
    session.commit()

    client.post("/inventory/inbound",json={
        'warehouse_id':warehouse.id,
        'product_id':product.id,
        'quantity':20,
        'slot_location':"A-02-05"
    })

    client.get("/inventory/alerts")
    assert fake_redis.get(ALERTS_CACHE_KEY) is not None

    client.post("/inventory/inbound",json={
        'warehouse_id':warehouse.id,
        'product_id':product.id,
        'quantity':50,
        'slot_location':"A-02-05"
    })
    assert fake_redis.get(ALERTS_CACHE_KEY) is None

def test_negative_cache(fake_redis,session):
    response = client.get("/inventory/alerts")
    assert response.status_code == 200
    assert fake_redis.get(ALERTS_CACHE_KEY) == "[]"



