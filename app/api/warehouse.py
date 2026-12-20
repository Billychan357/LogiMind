from fastapi import APIRouter,Depends,HTTPException,status
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.schemas import warehouse
from app.database import get_db
from app.services import warehouse_service

router = APIRouter(prefix="/warehouses",tags=["warehouse management"])

@router.post("/",response_model=warehouse.WarehouseResponse,
             status_code=status.HTTP_201_CREATED)
def create_warehouse(warehouse_info:warehouse.WarehouseCreate,
                     db:Session=Depends(get_db)):
    try:
        new_warehouse = warehouse_service.create_warehouse(db=db,warehouse=warehouse_info)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="the warehouse already exist"
        )
    return new_warehouse

@router.get("/",response_model=list[warehouse.WarehouseResponse])
def get_warehouses(db:Session=Depends(get_db)):
    result = warehouse_service.get_warehouses(db=db)
    if not result:
        return []
    else:
        return result

@router.get("/{warehouse_id}",response_model=warehouse.WarehouseResponse)
def get_warehouse(warehouse_id:int,db:Session=Depends(get_db)):
    result = warehouse_service.get_warehouse(db=db,warehouse_id=warehouse_id)
    if not result:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="cannot find the warehouse with this id"
        )
    else:
        return result