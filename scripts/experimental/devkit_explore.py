from nuscenes.nuscenes import NuScenes
import time
from tools import defaults

version = defaults.VERSION
dataroot = defaults.DATAROOTS[version]


nusc = NuScenes(dataroot = dataroot, version = version, verbose=False)

print(nusc.list_categories())
print()
print(nusc.list_attributes())
# print categories, counts and stats

categories = dict()
for record in nusc.sample_annotation:
    if record["category_name"] not in categories:
        categories[record["category_name"]] = []
    categories[record["category_name"]].append(record['size'] + [record['size'][1] / record['size'][0]])
    
