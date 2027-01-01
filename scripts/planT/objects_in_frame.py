import math

from nuscenes.nuscenes import NuScenes
from pyquaternion import Quaternion

from tools import config_planT
from tools import defaults


OBJECT_INDEX = 0

version = defaults.VERSION
dataroot = defaults.DATAROOTS[version]
nusc = NuScenes(dataroot = dataroot, version=version, verbose =False)

scene = nusc.scene[config_planT.SCENE_INDEX]
previous_sample = nusc.get("sample", scene["first_sample_token"])
sample = nusc.get("sample", previous_sample["next"])

time_gap = (sample["timestamp"]- previous_sample["timestamp"])
print(time_gap/ 1e6)
#time gap for this case is 0.499896


