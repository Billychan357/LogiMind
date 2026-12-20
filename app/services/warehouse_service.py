from sqlalchemy.orm import Session
from sqlalchemy import select

from app.schemas.warehouse import WarehouseCreate
from app.models.warehouse import Warehouse

def create_warehouse(db:Session,warehouse:WarehouseCreate):
    db_warehouse = Warehouse(name=warehouse.name,
                             location_lat=warehouse.location_lat,
                             location_lng=warehouse.location_lng,
                             capacity=warehouse.capacity)
    db.add(db_warehouse)
    db.commit()
    db.refresh(db_warehouse)
    return db_warehouse

def get_warehouse(db:Session,warehouse_id:int):
    stmt = select(Warehouse).where(Warehouse.id == warehouse_id)
    result = db.execute(stmt)
    return result.scalar_one_or_none()

def get_warehouse_by_name(db:Session,name:str):
    stmt = select(Warehouse).where(Warehouse.name == name)
    result = db.execute(stmt)
    return result.scalar_one_or_none()

def get_warehouses(db:Session):
    stmt = select(Warehouse)
    result = db.execute(stmt)
    return result.scalars().all()