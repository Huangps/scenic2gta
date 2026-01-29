'''The ego vehicle is driving on a straight road; the adversarial pedestrian stands behind a bus stop on the right front, then suddenly sprints out onto the road in front of the ego vehicle and stops.'''
Town = 'Town05'
param map = localPath('../../assets/maps/CARLA/Town05.xodr')
param carla_map = Town
model scenic.simulators.carla.model
EGO_MODEL = "vehicle.lincoln.mkz_2017"


## TRAJECTORY DEFINITION

egoTrajectory = PolylineRegion(globalParameters.waypoints)

## VEHICLE PLACEMENT

ego = new Car at globalParameters.spawnPt, with blueprint EGO_MODEL,
    with behavior FollowTrajectoryBehavior(trajectory=egoTrajectory)