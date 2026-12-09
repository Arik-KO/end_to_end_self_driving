import argparse

import matplotlib.pyplot as plt
from PIL import Image
from nuscenes.nuscenes import NuScenes


CAMERA_GRID = [
    ["CAM_FRONT_LEFT", "CAM_FRONT", "CAM_FRONT_RIGHT"],
    ["CAM_BACK_LEFT", "CAM_BACK", "CAM_BACK_RIGHT"],
]

DEFAULT_DATAROOT = {
    "v1.0-mini": "data/nuscenes-mini",
    "v1.0-trainval": "data/nuscenes-trainval"
}



def parse_args():
    parser = argparse.ArgumentParser(
        description = "show 6 camera images of one nuscenes keyframe"
)
    parser.add_argument(
        "--version",
        default = "v1.0-mini",
        choices = ["v1.0-mini","v1.0-trainval"],
        help = "dataset version to load (default : %(default)s)"

)

    parser.add_argument(
        "--dataroot",
        default = None,
        help = "folder that contains the version folder; if not given chosen from --version"

)

    parser.add_argument(
        "--scene-index",
        type= int,
        default = 0,
        help = "which scene to use")

    parser.add_argument(
        "--sample_index",
        type = int,
        default = 0,
        help =" which keyframe inside the scene")

    parser.add_argument("--list-scenes", action="store_true", help="print all scenes with their index, then stop")
    parser.add_argument("--count-anns", action="store_true", help="also print annotation counts per category")
    parser.add_argument("--no-plot", action="store_true", help="only print, do not open the image grid")
    return parser.parse_args()


def main():
    args = parse_args()
    print(args)

    dataroot = args.dataroot

    if dataroot is None:
        dataroot = DEFAULT_DATAROOT[args.version]
    print("version:", args.version, "| dataroot:", dataroot)

    nusc = NuScenes(version=args.version, dataroot=dataroot, verbose=False)
    scene_index = args.scene_index
    sample_index = args.sample_index

    scene = nusc.scene[scene_index]
    scene_sample_tokens = []
    token = scene["first_sample_token"]
    while token != "":
        scene_sample_tokens.append(token)
        token = nusc.get("sample", token)["next"]


    #print("the chosen scene index is:", scene_index)
    #print("the chosen sample index is:", sample_index)
    #print("the token for the chosen scene and sample is:",scene_sample_tokens[sample_index])
    #print("Scene index information: \n", scene )
    

if __name__ == "__main__":
    main()

