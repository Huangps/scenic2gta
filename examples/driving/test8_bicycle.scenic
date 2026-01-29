'''
To run this file using the MetaDrive simulator:
    scenic examples/driving/xxx.scenic --2d --model scenic.simulators.metadrive.model --simulate

To run this file using the Carla simulator:
    scenic .\examples\driving\test6_FourCars.scenic --2d --model scenic.simulators.carla.model --simulate --time 200

'''

import carla
param map = localPath('../../assets/maps/CARLA/Town05.xodr')
param carla_map = 'Town05'
param time_step = 0.05



weather1 = carla.WeatherParameters(
    cloudiness=0.0,
    precipitation=0.0,
    sun_altitude_angle=90.0)
param weather = weather1

model scenic.domains.driving.model


client = carla.Client("localhost", 2000)
world = client.load_world('Town05')
model3_bp = world.get_blueprint_library().find('vehicle.tesla.model3')


MODEL = 'vehicle.bh.crossbike'

ego = new Car with blueprint MODEL

spot = new OrientedPoint offset by  5 @ 10



Angle = Range(20,30) deg
newCar1 = new NPCCar on spot, facing Angle relative to roadDirection

newCar2 = new Car left of spot by 5

newCar3 = new Car ahead of spot by 15

