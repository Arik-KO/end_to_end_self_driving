""" This script is based on the scripts in the experimental folders: cameras_in_keyframe.py,
 nuscenes_class_analysis.py. This script utilize Argparse to control the modified run from
the terminal in order to save different scene camera images, the calculation of driving offset,
save scene/sample information in detail if necessary """

import argparse
import matplotlib.pyplot as plt
from PIL import Image
from nuscenes.nuscenes import NuScenes

# For 6 Cameras, I = {I_1, I_2, ..., I_6}
CAMERA_GRID = [
    ["CAM_FRONT_LEFT", "CAM_FRONT", "CAM_FRONT_RIGHT"],
    ["CAM_BACK_LEFT", "CAM_BACK", "CAM_BACK_RIGHT"],
]


# A Dict that holds address as the values for particular data version(as keys)
DEFAULT_DATAROOTS = {
    "v1.0-mini" : "data/nuscenes-mini",
    "v1.0-trainval" : "data/nuscenes-trainval"
}


def parse_args():
    parser = argparse.ArgumentParser(
        description= """ This script saves 6 camera images, investigates scene and keyframes, checks camera capture time wrt to lidar collected by
        two Renault Zoe cars with identical sensor layouts in Boston and Singapore """
)


    return parser.parse_args()


def main():
    args = parse_args()
    print(args)


if __name__ == "__main__":
    main()
