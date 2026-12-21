from sqlalchemy.orm import Session
from sqlalchemy import select

from app.models.order import Order
from app.schemas.order import OrderCreate

def order_create(db:Session,order:OrderCreate):
    db_order = Order(warehouse_id=order.warehouse_id,
                     product_id=order.product_id,
                     customer_name=order.customer_name,
                     dest_lat=order.dest_lat,
                     dest_lng=order.dest_lng,
                     quantity=order.quantity)
    db.add(db_order)
    db.commit()
    db.refresh(db_order)
    return db_order

def get_orders(db:Session,warehouse_id:int):
    stmt = select(Order).where(Order.warehouse_id == warehouse_id)
    result = db.execute(stmt)
    return result.scalars().all()