from pydantic import BaseModel,ConfigDict

class RoutingRequest(BaseModel):
    warehouse_id:int
    order_ids:list[int]
    vehicle_count:int
    vehicle_capacity:int

class VehicleRoute(BaseModel):
    vehicle_id:int
    stops:list[int]
    total_distance:float
    total_load:int

class RoutingResponse(BaseModel):
    routes:list[VehicleRoute]
    total_distance:float
    total_load:int

