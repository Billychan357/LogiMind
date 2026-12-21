from fastapi import APIRouter,HTTPException,Depends,status
from sqlalchemy.orm import Session

from app.schemas import order
from app.database import get_db
from app.services import order_service

router = APIRouter(prefix="/orders",tags=["order management"])

@router.post("/",response_model=order.OrderResponse,
             status_code=status.HTTP_201_CREATED)
def create_order(order_info:order.OrderCreate,
                 db:Session=Depends(get_db)):
    try:
        new_order = order_service.order_create(db=db,order=order_info)
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    return new_order

@router.get("/{warehouse_id}",response_model=list[order.OrderResponse])
def get_order_by_warehouse_id(warehouse_id:int,db:Session=Depends(get_db)):
    result = order_service.get_orders(db=db,warehouse_id=warehouse_id)
    if not result:
        return []
    else:
        return result