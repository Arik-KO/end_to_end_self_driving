import math

import matplotlib.pyplot as plt

from nuscenes.nuscenes import NuScenes
from pyquaternion import Quaternion

from tools import config_planT
from tools import defaults

version = defaults.VERSION
dataroot = defaults.DATAROOTS[version]
nusc = NuScenes(version = version, dataroot = dataroot, verbose = False)

scene = nusc.scene[config_planT.SCENE_INDEX]
sample = nusc.get("sample", scene["first_sample_token"])



#ego position in frame
lidar_record = nusc.get("sample_data", sample["data"]["LIDAR_TOP"])  # kind of sample data table but it must be retrieve using the sample_data token (which specify sensor) from the data dict of sample
#print(lidar_record)
ego_pose = nusc.get("ego_pose", lidar_record["ego_pose_token"])
#print(ego_pose)
print("car_position:", ego_pose["translation"])
print("car_rotation:", ego_pose["rotation"])

#finding object information
ann = nusc.get("sample_annotation", sample["anns"][0])
print("object_class:", ann["category_name"])
print("object position:", ann["translation"])
print("object rotation", ann["rotation"])

car_angle = Quaternion(ego_pose["rotation"]).yaw_pitch_roll[0]  #gives angle in radians
object_angle = Quaternion(ann["rotation"]).yaw_pitch_roll[0]   # same
print(math.degrees(car_angle))
print(math.degrees(object_angle))

car_x = ego_pose["translation"][0]
car_y = ego_pose["translation"][1]
dx = ann["translation"][0] - car_x
dy = ann["translation"][1] - car_y
print("dx, dy:", dx , dy)


forward = dx * math.cos(car_angle) + dy * math.sin(car_angle)
left = -dx * math.sin(car_angle) + dy * math.cos(car_angle)
print("forward, left", forward, left)

print()

ego_all_obj_relation = []

for obj_token in sample["anns"]:
    ann = nusc.get("sample_annotation", obj_token)
    temp_dict = {}
    temp_dict['class'] = ann["category_name"]

    dx = ann["translation"][0] - car_x
    dy = ann["translation"][1] - car_y

    temp_dict["dx"] = dx
    temp_dict["dy"] = dy

    forward = dx * math.cos(car_angle) + dy * math.sin(car_angle)
    left = -dx * math.sin(car_angle) + dy * math.cos(car_angle)

    temp_dict["relative_forward"] = forward
    temp_dict["relative_left"] = left 

    obj_angle = Quaternion(ann["rotation"]).yaw_pitch_roll[0]
    relative_angle = obj_angle - car_angle
    relative_angle = math.atan2(math.sin(relative_angle), math.cos(relative_angle))

    temp_dict["relative_angle"] = relative_angle
    ego_all_obj_relation.append(temp_dict)


#print(ego_all_obj_relation)

objects_in_left = []
objects_in_right = []
vicinity_objects = 0
for relation in ego_all_obj_relation:
    if relation["relative_left"] < 0:
        objects_in_right.append(relation["relative_left"])
        if -9 <= relation["relative_left"] <= -7:
            vicinity_objects += 1
    else:
        objects_in_left.append(relation["relative_left"])

print(vicinity_objects)
plt.bar( "Total Objects in Right",   len(objects_in_right))
plt.bar("Total Objects in Left", len(objects_in_left))
plt.show()
