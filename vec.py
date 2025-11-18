from png_to_vector import png_to_vector
import os 
import numpy as np
import argparse

parser = argparse.ArgumentParser()
parser.add_argument("--shape",type = str,default ="28,28")
args = parser.parse_args()

shape = tuple(map(int, args.shape.split(",")))


folder_path = r"C:\Users\pvwol\Skrivebord\Projects\Letters\images\Img"

files = os.listdir(folder_path)

xlist = []
for file in files:
    file_path = os.path.join(folder_path,file)
    xlist.append(png_to_vector(file_path,shape))
    print("Sucsefully Transformed image", {file})
xlist = np.array(xlist)

file_name = "image_vectors.npy"
print(f"Saving to .npy as {file_name}")
np.save("image_vectors.npy", xlist)
print(xlist.shape)