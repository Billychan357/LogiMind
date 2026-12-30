import pytest

from app.services import warehouse_service,product_service,inventory_service
from app.models.warehouse import Warehouse
from app.models.product import Product
from app.schemas.inventory import InboundCreate,OutboundCreate

def create_test_data(session):
    warehouse_info = Warehouse(name="深圳",location_lat=22.542883,
                    location_lng=114.062996,capacity=2000)
    warehouse = warehouse_service.create_warehouse(session,warehouse_info)
    product_info = Product(sku="FOOD-001",name="每日坚果 100克",
                    category='food',safety_stock=50)
    product = product_service.create_product(session,product_info)
    session.commit()
    return warehouse,product

def test_inbound_new_product(session):
    warehouse,product = create_test_data(session)
    inbound_info = InboundCreate(warehouse_id=warehouse.id,product_id=product.id,
                        quantity=50,slot_location="A-01-01")
    inbound_record = inventory_service.inbound_product(session,inbound_info)   
    assert inbound_record is not None
    assert inbound_record.quantity == 50

def test_inbound_existing_product(session):
    warehouse,product = create_test_data(session)
    inbound_info = InboundCreate(warehouse_id=warehouse.id,product_id=product.id,
                        quantity=50,slot_location="A-01-01")
    inventory_service.inbound_product(session,inbound_info)
    inventory_service.inbound_product(session,inbound_info)
    inventory = inventory_service.get_inventory_by_warehouse(session,warehouse.id)
    assert inventory[0].quantity == 100

def test_outbound_success(session):
    warehouse,product = create_test_data(session)
    inbound_info = InboundCreate(warehouse_id=warehouse.id,product_id=product.id,
                                quantity=100,slot_location="A-01-01")
    inventory_service.inbound_product(session,inbound_info)
    outbound_info = OutboundCreate(warehouse_id=warehouse.id,product_id=product.id,
                                    quantity=30)
    inventory_service.outbound_product(session,outbound_info)
    inventory = inventory_service.get_inventory_by_warehouse(session,warehouse.id)
    assert inventory[0].quantity == 70

def test_outbound_insufficient_stock(session):
    warehouse,product = create_test_data(session)
    with pytest.raises(ValueError,match="库存不足"):
        inbound_info = InboundCreate(warehouse_id=warehouse.id,product_id=product.id,
                                    quantity=10,slot_location="A-01-01")
        inventory_service.inbound_product(session,inbound_info)
        outbound_info = OutboundCreate(warehouse_id=warehouse.id,product_id=product.id,
                                        quantity=50)
        inventory_service.outbound_product(session,outbound_info)

def test_outbound_no_inventory(session):
    with pytest.raises(ValueError,match="库存记录不存在"):
        outbound_info = OutboundCreate(warehouse_id=1,product_id=1,
                                        quantity=50)
        inventory_service.outbound_product(session,outbound_info)

def test_get_alerts(session):
    warehouse,product = create_test_data(session)
    inbound_info = InboundCreate(warehouse_id=warehouse.id,product_id=product.id,
                                        quantity=10,slot_location="A-01-01")
    inventory_service.inbound_product(session,inbound_info)
    alert_list = inventory_service.get_alerts(session)
    assert len(alert_list) > 0 

def test_get_alerts_empty(session):
    warehouse,product = create_test_data(session)
    inbound_info = InboundCreate(warehouse_id=warehouse.id,product_id=product.id,
                                        quantity=100,slot_location="A-01-01")
    inventory_service.inbound_product(session,inbound_info)
    alert_list = inventory_service.get_alerts(session)
    assert len(alert_list) == 0    

