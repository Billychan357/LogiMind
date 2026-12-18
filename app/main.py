from fastapi import FastAPI
from pydantic import BaseModel
from contextlib import asynccontextmanager

from app.database import Base,engine
from app.models.product import Product
from app.models.order import Order
from app.models.inventory import Inventory,Inbound_record,Outbound_record
from app.models.vehicle import Vehicles
from app.models.warehouse import Warehouse

@asynccontextmanager
async def lifespan(app:FastAPI):
    Base.metadata.create_all(bind=engine)
    yield

app = FastAPI(lifespan=lifespan)

class HealthResponse(BaseModel):
    status: str

@app.get("/health",response_model=HealthResponse)
def health():
    return HealthResponse(status="ok")