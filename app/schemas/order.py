from pydantic import BaseModel,ConfigDict
from datetime import datetime

class OrderCreate(BaseModel):
    warehouse_id:int
    product_id:int
    customer_name:str
    dest_lat:float
    dest_lng:float
    quantity:int

class OrderResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id:int
    warehouse_id:int
    product_id:int
    customer_name:str
    dest_lat:float
    dest_lng:float
    quantity:int
    status:str
    created_at:datetime