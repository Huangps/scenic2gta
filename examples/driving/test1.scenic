'''
To run this file using the MetaDrive simulator:
    scenic examples/driving/test1.scenic --2d --model scenic.simulators.metadrive.model --simulate

To run this file using the Carla simulator:
    scenic examples/driving/test1.scenic --2d --model scenic.simulators.carla.model --simulate
'''

import matplotlib.pyplot as plt
import tqdm
import numpy as np

from nuscenes.map_expansion.map_api import NuScenesMap
from nuscenes.map_expansion import arcline_path_utils
from nuscenes.map_expansion.bitmap import BitMap

nusc_map = NuScenesMap(dataroot='D:/Scenic-main/nuscenesData/dataset/', map_name='boston-seaport')


model scenic.domains.driving.model


ego = new Car on road , facing roadDirection, with behavior FollowLaneBehavior(target_speed=5)

car1 = new Car ahead of ego by 5, facing ego.heading+90




