from pydantic import BaseModel,ConfigDict

class WarehouseCreate(BaseModel):
    name:str
    location_lat:float
    location_lng:float
    capacity:int

class WarehouseResponse(BaseModel):
    model_config=ConfigDict(from_attributes=True)

    id:int
    name:str
    location_lat:float
    location_lng:float
    capacity:int