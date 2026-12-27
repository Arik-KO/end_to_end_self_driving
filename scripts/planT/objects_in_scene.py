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


#  this time walk through the whole scene 
sample_token = scene["first_sample_token"]
frame_count = 0
object_counts = []


while sample_token != "":
    sample = nusc.get("sample", sample_token)

    object_count = len(sample["anns"])
    object_counts.append(object_count)
    print("frame:", frame_count, "objects:" , object_count)

    frame_count += 1
    sample_token = sample["next"]


print("frame_counted:", frame_count)
print("frames in scene record:", scene["nbr_samples"])
print("fewest object in one frame:", min(object_counts))
print("most objects in one frame:", max(object_counts))
