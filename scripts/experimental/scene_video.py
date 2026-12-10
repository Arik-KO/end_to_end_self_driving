import matplotlib.pyplot as plt
import argparse
from nuscenes.nuscenes import NuScenes
from tools import defaults



def customizer():
    arg_modifier = argparse.ArgumentParser(
    description="save a video clip from a particular scene of nuscene"
    )
    arg_modifier.add_argument("--version", default = defaults.VERSION, help="dataset version")
    arg_modifier.add_argument("--dataroot", default = defaults.DATAROOTS, help = "project root location")

    return arg_modifier.parse_args()



def main():
    args = customizer()
    dataroot = args.dataroot[args.version]
    #print(args.version)
    #print(type(dataroot))
    out_path = "work_dir/"
    nusc = NuScenes(version = args.version, dataroot = dataroot, verbose = False)
    
    scene_tokens = []
    for scene_dict in nusc.scene:                    # nusc.scene is a list and each elements are dict that is why
        scene_tokens.append(scene_dict['token'])    # this list stores all the tokens that refer to the available scene of the given version

    print(len(scene_tokens))
    #print(type(nusc.scene))
    # work with particular order of scene
    scene_06 = nusc.get('scene', scene_tokens[5])
    #print(type(scene_06))
    #print(type(scene_06['name']))
    print(out_path)
    nusc.render_scene(scene_06['token'], out_path = out_path + scene_06['name'] + ".avi")



if __name__ == "__main__":
    main()
