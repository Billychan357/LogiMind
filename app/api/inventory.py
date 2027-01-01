from fastapi import APIRouter,Depends,HTTPException,status
from sqlalchemy.orm import Session

from app.schemas import inventory
from app.database import get_db
from app.services import inventory_service
from app.redis_utils import get_cache,set_cache,ALERTS_CACHE_KEY

router = APIRouter(prefix="/inventory",tags=["inventory management"])

@router.post("/inbound",response_model=inventory.InboundResponse,
             status_code=status.HTTP_201_CREATED)
def inbound(inbound_info:inventory.InboundCreate,db:Session=Depends(get_db)):
    new_inbound_record = inventory_service.inbound_product(db=db,inbound_info=inbound_info)
    return new_inbound_record

@router.post("/outbound",response_model=inventory.OutboundResponse)
def outbound(outbound_info:inventory.OutboundCreate,db:Session=Depends(get_db)):
    try:
        new_outbound_record = inventory_service.outbound_product(db=db,outbound_info=outbound_info)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,
                            detail=str(e))
    return new_outbound_record

@router.get("/alerts",response_model=list[inventory.AlertResponse])
def get_alerts(db:Session=Depends(get_db)):
    key = ALERTS_CACHE_KEY
    data = get_cache(key)
    if data is not None:
        return data
    else:
        result = inventory_service.get_alerts(db=db)
        data = []
        for item in result:
            data.append(item.model_dump())
        set_cache(key,data,60)
        return result

@router.get("/{warehouse_id}",response_model=list[inventory.InventoryResponse])
def get_inventory_by_id(warehouse_id:int,db:Session=Depends(get_db)):
    result = inventory_service.get_inventory_by_warehouse(db=db,warehouse_id=warehouse_id)
    if not result:
        return []
    else:
        return result



