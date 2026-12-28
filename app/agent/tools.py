from langchain_core.tools import tool

from app.database import SessionLocal
from app.services import inventory_service,order_service,routing_service,product_service,warehouse_service
from app.schemas.inventory import InboundCreate,OutboundCreate
from app.schemas.routing import RoutingRequest

@tool
def get_inventory_alerts():
    "该工具用于查询所有库存低于安全线的商品,"
    "并返回这些商品的名称,仓库id,存货量,安全库存量以及货位，"
    "对于每一条记录,返回示例为:仓库1的商品'蓝牙耳机'(SKU:ELE-001)当前"
    "库存15件,安全库存50件,货位A-03-07"
    db = SessionLocal()
    try:
        result = inventory_service.get_alerts(db)
    except Exception as e:
        raise Exception(str(e))
    finally:
        db.close()
    statement = []
    for record in result:
        statement.append(f"仓库{record.warehouse_id}的商品'{record.product_name}'\
                        (SKU:{record.sku})当前库存{record.quantity}件,\
                        安全库存{record.safety_stock}件,货位{record.slot_location}")
    if not statement:
        return "当前没有库存预警"
    else:
        return "\n".join(statement)

@tool
def get_inventory_by_warehouse_id(warehouse_id:int):
    "该工具用于查询特定仓库的所有库存，用户提供仓库编号"
    "该工具返回这个仓库编号内所有的库存信息"
    "返回每条记录的商品ID、当前库存数量和货位编号"
    db = SessionLocal()
    try:
        result = inventory_service.get_inventory_by_warehouse(db,warehouse_id)
    except Exception as e:
        raise Exception(str(e))
    finally:
        db.close()

    statement = []
    for inventory in result:
        statement.append(f"商品ID:{inventory.product_id},\
            库存:{inventory.quantity},\
            货位:{inventory.slot_location}")
    if not statement:
        return "该仓库没有任何库存"
    else:
        return "\n".join(statement)
    
@tool
def inbound_prod(warehouse_id:int,product_id:int,quantity:int,slot_location:str):
    "该工具用于添加指定数量的商品进入指定仓库的指定货位上"
    "输入:仓库ID,商品id,数量以及货位"
    "例子为A-01-01"
    "输出(示例):成功将50件商品1存入仓库1的A-01-01货位上,入库时间为xxx"
    db = SessionLocal()
    try:
        inbound_product = InboundCreate(warehouse_id=warehouse_id,
                                        product_id=product_id,
                                        quantity=quantity,
                                        slot_location=slot_location)
        result = inventory_service.inbound_product(db,inbound_product)
    except Exception as e:
        raise Exception(str(e))
    finally:
        db.close()
    return f"成功将{result.quantity}件商品{result.product_id}存入仓库{result.warehouse_id}的{result.slot_location}货位上,\
            入库时间为{result.created_at}"

@tool
def outbound_prod(warehouse_id:int,product_id:int,quantity:int):
    "该工具用于将指定数量位于指定仓库的指定商品出库"
    "输入:仓库id,商品id,数量"
    "输出(示例):成功将50件商品1从仓库1出库,出库时间为xxx"
    db = SessionLocal()
    try:
        outbound_product = OutboundCreate(warehouse_id=warehouse_id,
                                          product_id=product_id,
                                          quantity=quantity)
        result = inventory_service.outbound_product(db,outbound_product)
    except Exception as e:
        raise Exception(str(e))
    finally:
        db.close()
    return f"成功将仓库{result.warehouse_id}的{result.quantity}件商品{result.product_id}出库,\
            出库时间为{result.created_at}"

@tool
def get_orders_by_warehouse(warehouse_id:int):
    "该工具用于查询指定仓库的所有订单"
    "输入:仓库id"
    "输出(示例):仓库1有以下的订单:{50件商品1,送到10.2,5.3。收件人:theo,创建时间:xxx,状态:xxx}"
    "返回结果包含每个订单的唯一 ID,规划路线时必须使用这些 ID"
    db = SessionLocal()
    try:
        result = order_service.get_orders(db,warehouse_id)
    except Exception as e:
        raise Exception(str(e))
    finally:
        db.close()
    orders = []
    for order in result:
        orders.append(f"订单{order.id}: {order.quantity}件商品{order.product_id},送到{order.dest_lat},{order.dest_lng}。收件人:{order.customer_name},创建时间:{order.created_at},状态:{order.status}")
    return f"仓库{warehouse_id}有以下订单:\n" + "\n".join(orders)

@tool
def plan_routing(warehouse_id:int,order_ids:list[int]):
    "该工具用于规划仓库中订单的配送路线"
    "输入:仓库id,所有需要配送的订单id"
    "输出(示例):车辆1:订单1->订单2->订单3"
    db = SessionLocal()
    try:
        routing_request = RoutingRequest(warehouse_id=warehouse_id,
                                         order_ids=order_ids)
        result = routing_service.plan(db,routing_request)
    except Exception as e:
        raise Exception(str(e))
    finally:
        db.close()
    result_routes = []
    for route in result.routes:
        stops = f"车辆{route.vehicle_id}: "
        first = True
        for stop in route.stops:
            if first:
                first = False
                stops = stops + f"订单{stop}"
            else:
                stops = stops + f"->订单{stop}"
        stops = stops + f"距离: {route.total_distance},载重: {route.total_load}"
        result_routes.append(stops)
    return "\n".join(result_routes) + "\n" + f"总距离: {result.total_distance},总载重: {result.total_load}" 

@tool
def get_product_list():
    "该工具用于展示所有商品对应的商品id,输出示例为:商品id:1 商品名称:xxx"
    db = SessionLocal()
    try:
        result = product_service.get_products(db)
    except Exception as e:
        raise Exception(str(e))
    finally:
        db.close()
    product_list = []
    for product in result:
        product_list.append(f"商品id:{product.id} 商品名称:{product.name}")
    return "\n".join(product_list)

@tool
def get_warehouse_list():
    "该工具用于展示所有仓库名称对应的仓库id,输出示例为:商品id:1 仓库名称:xxx"
    db = SessionLocal()
    try:
        result = warehouse_service.get_warehouses(db)
    except Exception as e:
        raise Exception(str(e))
    finally:
        db.close()
    warehouse_list = []
    for warehouse in result:
        warehouse_list.append(f"仓库id:{warehouse.id} 仓库名称:{warehouse.name}")
    return "\n".join(warehouse_list)