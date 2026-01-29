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
param time = (10, 16) * 60	# 8 am to 8 pm


ego = new Car  facing roadDirection

#O1 = new Car behind ego by (15.62, 20.62), facing toward ego
#O2 = new Car ahead of ego by (27.54, 32.54), facing toward ego
O3 =new Car ahead of ego by 5, facing Range(60, 62) relative to ego


'''
O5 = new Car ahead of ego by (27.28, 32.28), facing (97.15, 102.15) deg relative to ego.heading
O3 = new Car left of O5 by (12.94, 17.94), facing (96.15, 101.15) deg relative to ego.heading
O9 = new Car ahead of ego by (35.83, 40.83), facing (93.24, 98.24) deg relative to ego.heading
O11 = new Car behind O5 by (10.07, 15.07), facing toward O5
O8 = new Car ahead of ego by (25.13, 30.13), facing toward O11
O1 = new Car behind O8 by (15.62, 20.62), facing toward O11
O6 = new Car left of O11 by (2.23, 7.23), facing toward O1
O2 = new Car ahead of O6 by (27.54, 32.54), facing toward O6
O4 = new Car left of O5 by (7.44, 12.44), facing toward O2
O7 = new Car ahead of ego by (22.56, 27.56), facing toward O1
O10 = new Car left of O5 by (10.19, 15.19), facing away from O2
O12 = new Car ahead of O5 by (14.43, 19.43), facing toward O5
O13 = new Car right of O11 by (2.56, 7.56), facing away from O12
O14 =new Car ahead of O1 by (23.73, 28.73), facing (186.33, 191.33) deg relative to ego.heading
O15 =new Car ahead of ego by (38.40, 43.40), facing (273.65, 278.65) deg relative to ego.heading
O16 =new Car right of O11 by (11.17, 16.17), facing toward O15
'''