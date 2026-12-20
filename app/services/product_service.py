from sqlalchemy.orm import Session
from sqlalchemy import select

from app.schemas.product import ProductCreate
from app.models.product import Product

def create_product(db:Session,product:ProductCreate):
    db_product = Product(sku=product.sku,
                         name=product.name,
                         category=product.category,
                         safety_stock=product.safety_stock)
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product

def get_product(db:Session,product_id:int):
    stmt = select(Product).where(Product.id==product_id)
    result = db.execute(stmt)
    return result.scalar_one_or_none()

def get_product_by_name(db:Session,name:str):
    stmt = select(Product).where(Product.name == name)
    result = db.execute(stmt)
    return result.scalars().all()

def get_products(db:Session):
    stmt = select(Product)
    result = db.execute(stmt)
    return result.scalars().all()