from scenic.simulators.gta.map import setLocalMap
setLocalMap(__file__, 'map.npz')

# scenic examples/hps/1.scenic --2d --model scenic.simulators.metadrive.model --simulate

from scenic.simulators.gta.model import *

param time = 720


ego = new Car facing roadDirection


#O3 = new Car ahead of ego by Range(5,10), facing away from ego
O3 = new Car ahead of ego by Range(10,11), facing 90 deg relative to ego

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