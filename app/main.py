from fastapi import FastAPI
from pydantic import BaseModel
from contextlib import asynccontextmanager

from app.database import Base,engine
from app.models.product import Product
from app.models.order import Order
from app.models.inventory import Inventory,Inbound_record,Outbound_record
from app.models.vehicle import Vehicles
from app.models.warehouse import Warehouse
from app.api.warehouse import router as warehouse_router
from app.api.product import router as product_router
from app.api.inventory import router as inventory_router
from app.api.order import router as order_router
from app.api.routing import router as plan_router
from app.api.chat import router as agent_router

@asynccontextmanager
async def lifespan(app:FastAPI):
    Base.metadata.create_all(bind=engine)
    yield

app = FastAPI(lifespan=lifespan)
app.include_router(warehouse_router)
app.include_router(product_router)
app.include_router(inventory_router)
app.include_router(order_router)
app.include_router(plan_router)
app.include_router(agent_router)


class HealthResponse(BaseModel):
    status: str

@app.get("/health",response_model=HealthResponse)
def health():
    return HealthResponse(status="ok")