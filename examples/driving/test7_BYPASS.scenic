'''
To run this file using the MetaDrive simulator:
    scenic examples/driving/xxx.scenic --2d --model scenic.simulators.metadrive.model --simulate

To run this file using the Carla simulator:
    scenic .\examples\driving\test7_BYPASS.scenic --2d --model scenic.simulators.carla.model --simulate

'''

import carla
param map = localPath('../../assets/maps/CARLA/Town05.xodr')
param carla_map = 'Town05'

MODEL = 'vehicle.lincoln.mkz_2017'

model scenic.domains.driving.model


initLane = Uniform(*network.lanes)
egoSpot = new OrientedPoint in initLane.centerline

behavior EgoBehavior():
    try:
        do FollowLaneBehavior(target_speed=5)
    interrupt when distance to newCar1 < 10:
        do LaneChangeBehavior(
                laneSectionToSwitch= self.laneSection._fasterLane,
                target_speed=10)
        do FollowLaneBehavior(
            target_speed=10) \
            until (distance to newCar1 ) > 30
        terminate

ego = new Car at egoSpot,
    with blueprint MODEL,
    with behavior EgoBehavior()

newCar1 = new Car ahead of ego by 20,with blueprint MODEL, with behavior FollowLaneBehavior(target_speed=2)

terminate after 25 seconds
require always (newCar1.laneSection._fasterLane is not None)
require (distance to intersection) > 30
require (distance from newCar1 to intersection) > 10