from pydantic import BaseModel,ConfigDict
from datetime import datetime

class InventoryCreate(BaseModel):
    warehouse_id:int
    product_id:int
    quantity:int
    slot_location:str

class InventoryResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id:int
    warehouse_id:int
    product_id:int
    quantity:int
    slot_location:str

class InboundCreate(BaseModel):
    warehouse_id:int
    product_id:int
    quantity:int
    slot_location:str

class InboundResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id:int
    warehouse_id:int
    product_id:int
    quantity:int
    slot_location:str
    created_at:datetime

class OutboundCreate(BaseModel):
    warehouse_id:int
    product_id:int
    quantity:int

class OutboundResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id:int
    warehouse_id:int
    product_id:int
    quantity:int
    created_at:datetime

class AlertResponse(BaseModel):
    warehouse_id:int
    product_name:str
    sku:str
    quantity:int
    safety_stock:int
    slot_location:str