import argparse
from nuscenes.nuscenes import NuScenes
import matplotlib.pyplot as plt
import time
from tools import defaults

def parse_args():
    parser = argparse.ArgumentParser(description = "not decided yet")

    parser.add_argument("--dataroot", help = "where the data is located that address", default = defaults.DATAROOTS)
    parser.add_argument("--version", default = defaults.VERSION, help = "is it mini or trainval")
    parser.add_argument("--out_path", default = None, help = "where the results are going to be stored")
    parser.add_argument("--verbose", default = False, help = "True means tables information will print in terminal")
    parser.add_argument("--instance_index", default = 0, type=int, help="Under Annotation part the table instance stores all the instances ")  #normally from terminal it will be considered as str when we will define it
    parser.add_argument("--sample_annotation_index", type= int, default=0, help = "sample annotation table from annotation part that connects instance, attribute, visibility etc.")
    
    return parser.parse_args()

def main():
    args = parse_args()
    version = args.version
    dataroot = args.dataroot[version]
    verbose = args.verbose
    instance_index = args.instance_index
    sample_annotation_index = args.sample_annotation_index
    nusc = NuScenes(version = version, dataroot = dataroot, verbose = verbose)
    #make_reverse_index(nusc, verbose)
    #print(nusc.table_names)                 #tables name that are loaded if verbose = True but as a list and without the length of each tables
    # to check if everything is working
    #print(dataroot)
    #print(version)

    # pick one annotation print and follow the links
    sample_annotation = nusc.sample_annotation[sample_annotation_index]
    print(sample_annotation)
    print("instance token for this sample annotation")
    print(sample_annotation["instance_token"])
    print("attribute token")
    print(sample_annotation["attribute_tokens"])
    print("visibility token")
    print(sample_annotation["visibility_token"])


if __name__ == "__main__":
    main()
