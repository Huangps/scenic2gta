'''
To run this file using the MetaDrive simulator:
    scenic examples/driving/xxx.scenic --2d --model scenic.simulators.metadrive.model --simulate

To run this file using the Carla simulator:
    scenic examples/driving/xxxx.scenic --2d --model scenic.simulators.carla.model --simulate
'''

param map = localPath('../../assets/maps/CARLA/Town05.xodr')
param carla_map = 'Town05'
param time_step = 0.05

model scenic.domains.driving.model

wiggle =Uniform(1.0, -1.0) * Range(10, 20) deg
ego = new Car

newCar = new Car ahead of ego by Range(20, 40), with viewAngle 30 deg