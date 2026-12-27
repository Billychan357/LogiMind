from ortools.constraint_solver import pywrapcp,routing_enums_pb2
from sqlalchemy.orm import Session
from sqlalchemy import select
from math import sqrt

from app.schemas.routing import RoutingRequest,VehicleRoute,RoutingResponse
from app.models.order import Order
from app.models.warehouse import Warehouse
from app.models.vehicle import Vehicles

def plan(db:Session,routing_info:RoutingRequest):
    no_of_location = len(routing_info.order_ids)+1
    vehicle_capacity = db.execute(select(Vehicles.capacity).where(Vehicles.warehouse_id == routing_info.warehouse_id)).scalars().all()
    vehicle_count = len(vehicle_capacity)
    if vehicle_count == 0:
        raise ValueError(f"Warehouse {routing_info.warehouse_id} has no vehicles")
    manager = pywrapcp.RoutingIndexManager(no_of_location,
                                           vehicle_count,
                                           0)
    routing = pywrapcp.RoutingModel(manager)

    distance_matrix = [[0]*no_of_location for i in range(no_of_location)]
    demand = [0]
    warehouse_location = db.execute(select(Warehouse.location_lat,Warehouse.location_lng).where(Warehouse.id == routing_info.warehouse_id)).one_or_none()
    if warehouse_location is None:
        raise ValueError("there is no such warehouse location")
    locations = [warehouse_location]
    for order_id in routing_info.order_ids:
        order_location = db.execute(select(Order.dest_lat,Order.dest_lng).where(Order.id == order_id)).one_or_none()
        if order_location is None:
            raise ValueError(f"Order {order_id} not found")
        order_demand = db.execute(select(Order.quantity).where(Order.id == order_id)).scalar_one_or_none()
        locations.append(order_location)
        demand.append(order_demand)
    x = 0
    for i in locations:
        y = 0
        for j in locations:
            distance_matrix[x][y] = int(sqrt((i[0]-j[0])**2 + (i[1]-j[1])**2) * 10000)
            y += 1
        x += 1

    def distance_callback(from_index,to_index):
        from_node = manager.IndexToNode(from_index)
        to_node = manager.IndexToNode(to_index)
        return distance_matrix[from_node][to_node]
    
    transit_callback_index = routing.RegisterTransitCallback(distance_callback)
    routing.SetArcCostEvaluatorOfAllVehicles(transit_callback_index)

    def demand_callback(from_index):
        from_node = manager.IndexToNode(from_index)
        return demand[from_node]

    demand_callback_index = routing.RegisterUnaryTransitCallback(demand_callback)
    routing.AddDimensionWithVehicleCapacity(demand_callback_index,
                                            0,
                                            vehicle_capacity,
                                            True,
                                            "Capacity",)
    search_parameters = pywrapcp.DefaultRoutingSearchParameters()
    search_parameters.first_solution_strategy = (
        routing_enums_pb2.FirstSolutionStrategy.PATH_CHEAPEST_ARC
    )
    search_parameters.time_limit.FromSeconds(1)

    solution = routing.SolveWithParameters(search_parameters=search_parameters)

    if solution:
        total_distance = 0
        total_load = 0
        route_list = []
        for vehicle_id in range(vehicle_count):
            index = routing.Start(vehicle_id)
            route_distance = 0
            route_load = 0
            stop = []
            while not routing.IsEnd(index):
                node_index = manager.IndexToNode(index)
                route_load += demand[node_index]
                if node_index != 0:
                    stop.append(routing_info.order_ids[node_index-1])
                previous_index = index
                index = solution.Value(routing.NextVar(index))
                route_distance += routing.GetArcCostForVehicle(previous_index,index,vehicle_id)
            route_distance /= 10000    
            total_distance += route_distance
            total_load += route_load
            vehicle = VehicleRoute(vehicle_id=vehicle_id,
                                   stops=stop,
                                   total_distance=route_distance,
                                   total_load=route_load)
            route_list.append(vehicle)
        db_routeresult = RoutingResponse(routes=route_list,total_distance=total_distance,total_load=total_load)
        return db_routeresult
    else:
        raise ValueError("无法规划路线：可能是订单总需求超过了车辆总容量，或者无可行解。")            