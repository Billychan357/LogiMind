from fastapi import APIRouter,Depends,HTTPException,status
from sqlalchemy.orm import Session

from app.schemas import routing
from app.database import get_db
from app.services import routing_service

router = APIRouter(prefix="/routing",tags=["routing management"])

@router.post("/plan",response_model=routing.RoutingResponse,
             status_code=status.HTTP_201_CREATED)
def plan(routing_info:routing.RoutingRequest,db:Session=Depends(get_db)):
    try:
        routing_result = routing_service.plan(db=db,routing_info=routing_info)
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,
                            detail=str(e))
    return routing_result
