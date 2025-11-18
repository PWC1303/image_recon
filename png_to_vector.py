from PIL import Image
import numpy as np

def png_to_vector(path,shape_tuple):
    img = Image.open(path)
    img = img.convert("L")
    img = img.resize(shape_tuple)
    arr = np.array(img)
    vector = arr.flatten()
    vector = vector/255
    return vector
