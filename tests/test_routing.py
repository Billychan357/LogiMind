import pytest

from app.models.warehouse import Warehouse
from app.models.vehicle import Vehicles
from app.models.product import Product
from app.schemas.order import OrderCreate
from app.schemas.routing import RoutingRequest
from app.services import warehouse_service,product_service,order_service,routing_service

def test_plan_success(session):
    warehouse_info = Warehouse(name="深圳",location_lat=22.542883,
                    location_lng=114.062996,capacity=2000)
    warehouse = warehouse_service.create_warehouse(session,warehouse_info)

    product_info = Product(sku="FOOD-001",name="每日坚果 100克",
                    category='food',safety_stock=50)
    product = product_service.create_product(session,product_info)

    vehicle_info = Vehicles(warehouse_id=warehouse.id,
                            capacity=100,
                            max_orders=3)
    session.add(vehicle_info)
    session.commit()

    order_info = OrderCreate(warehouse_id=warehouse.id,product_id=product.id,
                             customer_name="billy",dest_lat=117,dest_lng=25,quantity=30)
    order_list = []
    order = order_service.order_create(session,order_info)
    order_list.append(order.id)

    product_info = Product(sku="FOOD-002",name="棒棒糖 20克",
                    category='food',safety_stock=50)
    product = product_service.create_product(session,product_info)

    order_info = OrderCreate(warehouse_id=warehouse.id,product_id=product.id,
                             customer_name="billy",dest_lat=117,dest_lng=25,quantity=30)
    order = order_service.order_create(session,order_info)
    order_list.append(order.id)

    route_info = RoutingRequest(warehouse_id=warehouse.id,order_ids=order_list)
    route = routing_service.plan(session,route_info)
    assert route is not None

def test_plan_no_vehicles(session):
        warehouse_info = Warehouse(name="深圳",location_lat=22.542883,
                    location_lng=114.062996,capacity=2000)
        warehouse = warehouse_service.create_warehouse(session,warehouse_info)

        product_info = Product(sku="FOOD-001",name="每日坚果 100克",
                    category='food',safety_stock=50)
        product = product_service.create_product(session,product_info)

        order_info = OrderCreate(warehouse_id=warehouse.id,product_id=product.id,
                             customer_name="billy",dest_lat=117,dest_lng=25,quantity=30)
        order_list = []
        order = order_service.order_create(session,order_info)
        order_list.append(order.id)

        route_info = RoutingRequest(warehouse_id=warehouse.id,order_ids=order_list)

        with pytest.raises(ValueError):
            route = routing_service.plan(session,route_info)

def test_plan_order_not_in_warehouse(session):
    warehouse_info = Warehouse(name="深圳",location_lat=22.542883,
                    location_lng=114.062996,capacity=2000)
    warehouse = warehouse_service.create_warehouse(session,warehouse_info)

    product_info = Product(sku="FOOD-001",name="每日坚果 100克",
                    category='food',safety_stock=50)
    product = product_service.create_product(session,product_info)

    vehicle_info = Vehicles(warehouse_id=warehouse.id,
                            capacity=100,
                            max_orders=3)
    session.add(vehicle_info)
    session.commit()

    order_info = OrderCreate(warehouse_id=2,product_id=product.id,
                             customer_name="billy",dest_lat=117,dest_lng=25,quantity=30)
    order_list = []
    order = order_service.order_create(session,order_info)
    order_list.append(order.id)

    route_info = RoutingRequest(warehouse_id=warehouse.id,order_ids=order_list)
    with pytest.raises(ValueError):
        route = routing_service.plan(session,route_info)

def test_plan_no_solution(session):
    warehouse_info = Warehouse(name="深圳",location_lat=22.542883,
                    location_lng=114.062996,capacity=2000)
    warehouse = warehouse_service.create_warehouse(session,warehouse_info)

    product_info = Product(sku="FOOD-001",name="每日坚果 100克",
                    category='food',safety_stock=50)
    product = product_service.create_product(session,product_info)

    vehicle_info = Vehicles(warehouse_id=warehouse.id,
                            capacity=100,
                            max_orders=3)
    session.add(vehicle_info)
    session.commit()

    order_info = OrderCreate(warehouse_id=warehouse.id,product_id=product.id,
                             customer_name="billy",dest_lat=117,dest_lng=25,quantity=60)
    order_list = []
    order = order_service.order_create(session,order_info)
    order_list.append(order.id)

    product_info = Product(sku="FOOD-002",name="棒棒糖 20克",
                    category='food',safety_stock=50)
    product = product_service.create_product(session,product_info)

    order_info = OrderCreate(warehouse_id=warehouse.id,product_id=product.id,
                             customer_name="billy",dest_lat=117,dest_lng=25,quantity=60)
    order = order_service.order_create(session,order_info)
    order_list.append(order.id)

    route_info = RoutingRequest(warehouse_id=warehouse.id,order_ids=order_list)
    with pytest.raises(ValueError,match="无法规划路线：可能是订单总需求超过了车辆总容量，或者无可行解。"):
        route = routing_service.plan(session,route_info)