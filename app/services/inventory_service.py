from sqlalchemy.orm import Session
from sqlalchemy import select

from app.schemas.inventory import InboundCreate,OutboundCreate,AlertResponse
from app.models.inventory import Inventory,Inbound_record,Outbound_record
from app.models.product import Product
from app.redis_utils import delete_cache,ALERTS_CACHE_KEY

def inbound_product(db:Session,inbound_info:InboundCreate):
    try:
        db_inbound_record = Inbound_record(warehouse_id=inbound_info.warehouse_id,
                                       product_id=inbound_info.product_id,
                                       quantity=inbound_info.quantity,
                                       slot_location=inbound_info.slot_location)
        db.add(db_inbound_record)
        stmt = select(Inventory).where(Inventory.warehouse_id == inbound_info.warehouse_id,
                                   Inventory.product_id == inbound_info.product_id)
        result = db.execute(stmt).scalar_one_or_none()
        if result:
            result.quantity += inbound_info.quantity
        else:
            db_inventory = Inventory(warehouse_id=inbound_info.warehouse_id,
                                 product_id=inbound_info.product_id,
                                 quantity=inbound_info.quantity,
                                 slot_location=inbound_info.slot_location)
            db.add(db_inventory)
        db.commit()
        delete_cache(ALERTS_CACHE_KEY)
        db.refresh(db_inbound_record)
        if not result:
            db.refresh(db_inventory)
    except Exception:
        db.rollback()    
    return db_inbound_record

def outbound_product(db:Session,outbound_info:OutboundCreate):
    stmt = select(Inventory).where(Inventory.warehouse_id == outbound_info.warehouse_id,
                                   Inventory.product_id == outbound_info.product_id)
    result = db.execute(stmt).scalar_one_or_none()
    if not result:
        raise ValueError("库存记录不存在")
    
    if result.quantity >= outbound_info.quantity:
        result.quantity -= outbound_info.quantity
    else:
        raise ValueError("库存不足")
    
    db_outbound_record = Outbound_record(warehouse_id=outbound_info.warehouse_id,
                                         product_id=outbound_info.product_id,
                                         quantity=outbound_info.quantity)
    db.add(db_outbound_record)
    try:
        db.commit()
        delete_cache(ALERTS_CACHE_KEY)
        db.refresh(db_outbound_record)
    except Exception:
        db.rollback()
    return db_outbound_record

def get_inventory_by_warehouse(db:Session,warehouse_id:int):
    stmt = select(Inventory).where(Inventory.warehouse_id == warehouse_id)
    result = db.execute(stmt)
    return result.scalars().all()

def get_alerts(db:Session):
    stmt = select(Inventory,Product.name,Product.sku,Product.safety_stock).join(Product,Inventory.product_id == Product.id).where(Inventory.quantity < Product.safety_stock)
    result = db.execute(stmt).all()
    alert_list = []
    for product in result:
        alert = AlertResponse(warehouse_id=product[0].warehouse_id,
                              product_name=product[1],
                              sku=product[2],
                              quantity=product[0].quantity,
                              safety_stock=product[3],
                              slot_location=product[0].slot_location)
        alert_list.append(alert)
    return alert_list




    


    

