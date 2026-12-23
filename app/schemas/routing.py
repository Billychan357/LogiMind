from pydantic import BaseModel

class RoutingRequest(BaseModel):
    warehouse_id:int
    order_ids:list[int]

class VehicleRoute(BaseModel):
    vehicle_id:int
    stops:list[int]
    total_distance:float
    total_load:int

class RoutingResponse(BaseModel):
    routes:list[VehicleRoute]
    total_distance:float
    total_load:int

