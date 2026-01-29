## SET MAP AND MODEL (i.e. definitions of all referenceable vehicle types, road library, etc)
param map = localPath('../../assets/maps/CARLA/Town05.xodr')
param carla_map = 'Town05'
model scenic.simulators.carla.model

## CONSTANTS
EGO_MODEL = "vehicle.lincoln.mkz_2017"

## DEFINING SPATIAL RELATIONS
# Please refer to scenic/domains/driving/roads.py how to access detailed road infrastructure
# 'network' is the 'class Network' object in roads.py

threeWayIntersection =filter(lambda i: i.is3Way , network.intersections) #

# make sure to put '*' to uniformly randomly select from all elements of the list
intersec = Uniform(*threeWayIntersection)
ego_start_lane = Uniform(*intersec.incomingLanes)



ego_maneuver = Uniform(*ego_start_lane.maneuvers)
ego_spawn_pt = new OrientedPoint in ego_maneuver.startLane.centerline

base_trajectory = [ego_maneuver.startLane,
                ego_maneuver.connectingLane,
                ego_maneuver.endLane]


next_lane = ego_maneuver.endLane.successor


if next_lane is not None:
    extended_trajectory = base_trajectory + [next_lane]
else:
    extended_trajectory = base_trajectory  # 保持原轨迹


ego = new Car at ego_spawn_pt,
    with blueprint EGO_MODEL,
    with behavior FollowTrajectoryBehavior(trajectory=extended_trajectory)



