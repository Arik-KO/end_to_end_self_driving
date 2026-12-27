from pathlib import Path
from  nuscenes.nuscenes import NuScenes

from tools import config_planT 
from tools import defaults

version = defaults.VERSION
dataroot = defaults.DATAROOTS[version]

nusc = NuScenes(version = version, dataroot = dataroot, verbose = False)

scene = nusc.scene[config_planT.SCENE_INDEX]

#print(type(scene))
#print(len(scene))
print("scene:", scene) #one_scene


first_sample = nusc.get("sample", scene["first_sample_token"])
print("sample_keys:", first_sample.keys())

ann_tokens = first_sample["anns"]
print("total objects in first frame:", len(ann_tokens))

# turn one token into one object
ann = nusc.get("sample_annotation", ann_tokens[0])
print("one annotation:", ann)

#check all the object
for ann_token in ann_tokens:
    ann = nusc.get("sample_annotation", ann_token)
    print(ann["category_name"], ann["size"], ann["translation"])


# taking all mini scenes
scenes_mini = [i for i in range(10)]
objects_in_scene = {}


for scene_index in scenes_mini:
    name = f"{scene_index}th-indexed_mini-scene"
    scene = nusc.scene[scene_index]
    sample_token = scene["first_sample_token"]
    frame_counts = 0
    frame_obj_log = {}

    while sample_token != "":
        sample = nusc.get("sample", sample_token)
        object_count = len(sample["anns"])
        
        frame_obj_log[f"{frame_counts}th_frame_has_total_objects"] = object_count
        frame_counts += 1
        sample_token = sample["next"]
    objects_in_scene[name] = frame_obj_log

print()
#print(objects_in_scene.keys())

#count total frame and max objects in any frame
total_frame = 0
max_obj = 0

for key in objects_in_scene.keys():
    total_frame += len(objects_in_scene[key].keys())
    for _, obj in objects_in_scene[key].items():
        if max_obj < obj:
            max_obj = obj
print(total_frame)
print(max_obj)


