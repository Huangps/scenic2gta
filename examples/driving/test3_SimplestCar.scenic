'''
To run this file using the MetaDrive simulator:
    scenic examples/driving/xxx.scenic --2d --model scenic.simulators.metadrive.model --simulate

To run this file using the Carla simulator:
    scenic examples/driving/xxxx.scenic --2d --model scenic.simulators.carla.model --simulate
'''

param map = localPath('../../assets/maps/CARLA/Town05.xodr')
param carla_map = 'Town05'
#param time_step = 0.1/100
model scenic.simulators.carla.model



ego = new Car


