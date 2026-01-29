'''
To run this file using the MetaDrive simulator:
    scenic examples/driving/car.scenic --2d --model scenic.simulators.metadrive.model --simulate

To run this file using the Carla simulator:
    scenic examples/driving/car.scenic --2d --model scenic.simulators.carla.model --simulate
'''

param map = localPath('../../assets/maps/CARLA/Town01.xodr')

model scenic.domains.driving.model

ego = new Car on road, facing roadDirection

#car1 = new Car on Range(-20,-10) @ Range(5,10) relative to ego, facing Range(170,190) deg relative to ego

car1 = new Car on -2 @ 5 relative to ego, facing 90 deg relative to ego

car3 = new Car on 5 @ 0 relative to car1, facing 270 deg relative to ego


#car2 = new Car behind car1 by Range(5,10), facing toward car1

#human1 =  new Pedestrian left of car2 by Range(5,8), facing Range(170,190) deg relative to ego