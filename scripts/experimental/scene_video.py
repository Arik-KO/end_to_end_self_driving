import matplotlib.pyplot as plt
import argparse
from nuscenes.nuscenes import NuScenes
from tools import defaults

def main():
    print(defaults.DATAROOTS[defaults.VERSION])
    print(defaults.VERSION)

if __name__ == "__main__":
    main()
