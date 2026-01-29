'''
To run this file using the MetaDrive simulator:
    scenic examples/driving/xxx.scenic --2d --model scenic.simulators.metadrive.model --simulate

To run this file using the Carla simulator:
    scenic examples/driving/xxxx.scenic --2d --model scenic.simulators.carla.model --simulate
'''

param map = localPath('../../assets/maps/CARLA/Town01.xodr')
param carla_map = 'Town01'
param time_step = 0.05

MODEL = 'vehicle.carlamotors.carlacola'
egoMODE = 'vehicle.tesla.model3'

model scenic.domains.driving.model

ego = new Car on road , facing roadDirection



'''
car2 = new Car ahead of ego by Range(16.98, 21.98), facing away from ego
car3 = new Car at Range(-36, -31)@Range(-23, -18)  relative to ego.position , facing toward ego
car4 = new Car ahead of ego by Range(8.82, 13.82), facing away from ego
car5 = new Car ahead of car3 by Range(20.24, 25.24), facing away from car3
car6 = new Car left of car3 by Range(26, 31), facing (86, 91) relative to ego
car7 = new Car ahead of ego by Range(21.83, 26.83), facing away from ego
car1 = new Car behind car7 by Range(3.20, 8.20), facing toward car7
car8 = new Car on Range(-16, -11)@Range(3, 8) relative to ego.position, facing away from ego
'''

'''
car5 = new Car ahead of ego by [27.28, 32.28], facing [97.15, 102.15] relative to ego
car3 = new Car left of car5 by [12.94, 17.94], facing [96.15, 101.15] relative to ego
car9 = new Car ahead of ego by [35.83, 40.83], facing [93.24, 98.24] relative to ego
car11 = new Car behind car5 by [10.07, 15.07], facing toward car5
car8 = new Car ahead of ego by [25.13, 30.13], facing toward car11
car1 = new Car behind car8 by [15.62, 20.62], facing toward car11
car6 = new Car ahead of car1 by [28.16, 33.16], facing toward car1
car2 = new Car ahead of car6 by [27.54, 32.54], facing toward car6
car4 = new Car ahead of car2 by [14.44, 19.44], facing toward car2
car7 = new Car ahead of ego by [22.56, 27.56], facing toward car1
car10 = new Car ahead of car2 by [14.79, 19.79], facing away from car2
car12 = new Car left of car1 by [2.88, 7.88], facing toward car5
car13 = new Car right of car6 by [7.90, 12.90], facing away from car12
car14 = new Car ahead of car1 by [23.73, 28.73], facing [186.33, 191.33] relative to ego
car15 = new Car ahead of ego by [38.40, 43.40], facing [273.65, 278.65] relative to ego
car16 = new Car right of car6 by [16.52, 21.52], facing toward car15
'''




terminate after 25 seconds



'''
ego = new Car on road , facing roadDirection
car1 = new Car right of ego by 2, facing 0 relative to ego
car2 = new Car ahead of car1 by 2, facing away from car1
car3 = new Car ahead of car2 by 2, facing away from car1
car4 = new Car ahead of car3 by 2, facing away from car1
car5 = new Car ahead of car4 by 2, facing away from car1
car6 = new Car ahead of car5 by 2, facing away from car1
car7 = new Car ahead of car6 by 2, facing away from car1
'''



'''
ego = new Car on road , facing roadDirection
car1 = new Car right of ego by [2,3], facing 0 relative to ego
car2 = new Car ahead of car1 by [2,3], facing away from car2
car3 = new Car ahead of car2 by [2,3], facing away from car3
car4 = new Car ahead of car3 by [2,3], facing away from car4
car5 = new Car ahead of car4 by [2,3], facing away from car5
car6 = new Car ahead of car5 by [2,3], facing away from car6
car7 = new Car ahead of car6 by [2,3], facing away from car7
'''

