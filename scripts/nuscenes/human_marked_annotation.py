from nuscenes.nuscenes import NuScenes

from tools import defaults

version = defaults.VERSION
dataroot = defaults.DATAROOTS[version]

nusc = NuScenes(dataroot = dataroot, version = version, verbose=False)

# check category and sample annotation just to check
category = nusc.category[0]
sample_annotation = nusc.sample_annotation[0]

#print(category)
#print(sample_annotation)

# connect instance, visibility and attribute using one_annotation and making the link from the schema
instance_record = nusc.get('instance', sample_annotation["instance_token"])
attribute_record = [nusc.get('attribute',t) for t in sample_annotation['attribute_tokens']   ]
visibility_record = nusc.get('visibility', sample_annotation['visibility_token'])

#print(instance_record)
#print(attribute_record)
#print(visibility_record)

# the problem with this part is that keyframes are not organized in order

# from v1.0-mini raw json file does not have category_name inside the the first element which nusc.get() -> sample annotation have


# can I connect everything when I am starting from scene?
scene = nusc.scene[0]
scene_sample_token = []
token = scene["first_sample_token"]
while token != "":
    scene_sample_token.append(token)
    token = nusc.get('sample',token)["next"]

print(len(scene_sample_token))

# all the sample token for that scene has been collected using scene_sample_token

sample = nusc.get("sample", scene_sample_token[0])
print(f"scene {scene['name']}: {len(scene_sample_token)} keyframes, using keyframe index 0")

# exploring one annotation and it's link using sample annotation table from schema

first_sample_ann = nusc.get("sample_annotation", sample['anns'][0])
all_ann = [ nusc.get('sample_annotation', t) for t in sample['anns'] ]

#print(first_sample_ann)
#print(len(all_ann))
print("we have linked annotation token from the scene -> sample token")
print("explore the annotation token (a python dictionary) using it's key")
print("category name")
print(first_sample_ann["category_name"])
print("position or translation matrix")
print(first_sample_ann["translation"])
print("size of the object that is refered by the sample annotation token")
print(first_sample_ann["size"])

# correct way to link to category and instance [no more order problem]
instance = nusc.get('instance', first_sample_ann['instance_token'])
category = nusc.get('category', instance['category_token'])
print(f"total annotations stored by the instance: {instance['nbr_annotations']}")
print(f"category via instance:, {category['name']}")


# attribute and visibility
for attribute_tkn in first_sample_ann["attribute_tokens"]:
    print("attribute:", nusc.get("attribute", attribute_tkn)["name"])
print("visibility:", nusc.get("visibility", first_sample_ann["visibility_token"])["level"])

# objects in one keyframe in detail
keyframe_counts = {}

for ann_token in sample["anns"]:
    name = nusc.get("sample_annotation", ann_token)["category_name"]
    if name not in keyframe_counts:
        keyframe_counts[name] = 0
    keyframe_counts[name] = keyframe_counts[name] + 1
print(keyframe_counts)

# objects in the whole scene
scene_counts = {}
total_boxes = 0
unique_instances = set()

for sample_token in scene_sample_token:
    for ann_token in nusc.get('sample', sample_token)["anns"]:
        a = nusc.get("sample_annotation", ann_token)
        total_boxes = total_boxes + 1
        unique_instances.add(a["instance_token"])
        if a["category_name"] not in scene_counts:
            scene_counts[a["category_name"]] = 0
        scene_counts[a["category_name"]] = scene_counts[a["category_name"]] + 1 # similar logic to keyframe logic

print(scene_counts)
print(len(unique_instances))


