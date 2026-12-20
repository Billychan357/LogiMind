from fastapi import APIRouter,Depends,HTTPException,status
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.schemas import product
from app.database import get_db
from app.services import product_service

router = APIRouter(prefix="/products",tags=["product management"])

@router.post("/",response_model=product.ProductResponse,
             status_code=status.HTTP_201_CREATED)
def create_product(product_info:product.ProductCreate,
                   db:Session=Depends(get_db)):
    try:
        new_product = product_service.create_product(db=db,product=product_info)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="the product already exist"
        )
    return new_product

@router.get("/",response_model=list[product.ProductResponse])
def get_products(db:Session=Depends(get_db)):
    result = product_service.get_products(db=db)
    if not result:
        return []
    else:
        return result

@router.get("/{product_id}",response_model=product.ProductResponse)
def get_product(product_id:int,db:Session=Depends(get_db)):
    result = product_service.get_product(db=db,product_id=product_id)
    if not result:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="cannot find the product with this id"
        )
    else:
        return result