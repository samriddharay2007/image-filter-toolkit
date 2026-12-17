# Runs every filter on one picture and saves the results in the outputs/ folder.
#
# How to use:
#   python main.py                              -> uses test_pic.jpg
#   python main.py input_images/my_photo.jpg    -> uses your own photo

import os
import sys

import numpy as np
from PIL import Image

from basic_filters import (inv, adjust_brightness, flip_images, rotate_degree,
                           crop_images, grey_image, keep_chanel, adjust_contrast)
from advance_filters import threshold, sepia, blur

# 1. Pick the picture: the one typed after "python main.py", or test_pic.jpg
if len(sys.argv) > 1:
    path = sys.argv[1]
else:
    path = "test_pic.jpg"

# 2. Open it and turn it into a NumPy array (height x width x 3 colours)
pic = Image.open(path).convert("RGB")
img = np.array(pic)
print("Loaded", path, "with shape", img.shape)

# 3. Make the outputs folder if it is not there yet
os.makedirs("outputs", exist_ok=True)

h, w = img.shape[0], img.shape[1]

results = {
    "01_invert": inv(img),
    "02_brighter": adjust_brightness(img, 60),
    "03_darker": adjust_brightness(img, -60),
    "04_flip": flip_images(img),
    "05_rotate_90": rotate_degree(img, 1),
    "06_crop_center": crop_images(img, h//4, 3*h//4, w//4, 3*w//4),
    "07_grey": grey_image(img),
    "08_only_red": keep_chanel(img, 0),
    "09_only_green": keep_chanel(img, 1),
    "10_only_blue": keep_chanel(img, 2),
    "11_more_contrast": adjust_contrast(img, 1.5),
    "12_less_contrast": adjust_contrast(img, 0.5),
    "13_threshold": threshold(img, 128),
    "14_sepia": sepia(img),
    "15_blur": blur(img),
}

# 4. Save every result as a picture
for name, result in results.items():
    Image.fromarray(result).save("outputs/" + name + ".jpg")
    print("Saved outputs/" + name + ".jpg")

print("Done! Open the outputs folder to see your pictures.")
