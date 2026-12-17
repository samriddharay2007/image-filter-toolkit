# Image Filter Toolkit (made with NumPy)

My first Python project! A small set of photo filters (like the ones in Instagram) that I wrote **from scratch using NumPy**.
No ready-made filter functions are used. Every filter is just maths on a grid of numbers.

Pillow is only used to open and save the picture files. All the actual editing is done with NumPy arrays.

## The big idea

A colour photo is just a 3D array of numbers:

```
shape = (height, width, 3)
```

Each pixel has 3 numbers (Red, Green, Blue), each from 0 to 255.
So "editing a photo" = changing those numbers. For example, `255 - img` turns every colour into its opposite.

## Results

Original picture (`test_pic.jpg`, 267 x 267 pixels):

<img src="test_pic.jpg" width="200">

| Invert | Brighter | Darker | Flip |
|---|---|---|---|
| <img src="outputs/01_invert.jpg" width="160"> | <img src="outputs/02_brighter.jpg" width="160"> | <img src="outputs/03_darker.jpg" width="160"> | <img src="outputs/04_flip.jpg" width="160"> |
| **Rotate 90°** | **Crop (centre)** | **Grey** | **Only red** |
| <img src="outputs/05_rotate_90.jpg" width="160"> | <img src="outputs/06_crop_center.jpg" width="120"> | <img src="outputs/07_grey.jpg" width="160"> | <img src="outputs/08_only_red.jpg" width="160"> |
| **Only green** | **Only blue** | **More contrast** | **Less contrast** |
| <img src="outputs/09_only_green.jpg" width="160"> | <img src="outputs/10_only_blue.jpg" width="160"> | <img src="outputs/11_more_contrast.jpg" width="160"> | <img src="outputs/12_less_contrast.jpg" width="160"> |
| **Threshold** | **Sepia** | **Blur** | |
| <img src="outputs/13_threshold.jpg" width="160"> | <img src="outputs/14_sepia.jpg" width="160"> | <img src="outputs/15_blur.jpg" width="160"> | |

## What each filter does (and the NumPy idea behind it)

### Basic filters (`basic_filters.py`)

| Function | What it does | NumPy idea |
|---|---|---|
| `inv(img)` | Makes a "negative" of the photo | Broadcasting: `255 - img` works on every pixel at once |
| `adjust_brightness(img, amount)` | Makes the photo lighter (+) or darker (-) | Change the type to `int16` so numbers can go above 255 or below 0, then `np.clip` back into 0 to 255 |
| `flip_images(img)` | Flips the photo upside down and left to right | Slicing with a step of -1: `img[::-1, ::-1]` |
| `rotate_degree(img, times)` | Turns the photo 90° each time | `np.rot90` |
| `crop_images(img, top, bottom, left, right)` | Cuts out a part of the photo | Slicing rows and columns: `img[top:bottom, left:right]` |
| `grey_image(img)` | Makes the photo black and white (grey) | Take the R, G, B layers and mix them: `0.299*R + 0.587*G + 0.114*B` (our eyes see green as brightest) |
| `keep_chanel(img, c)` | Keeps only red (0), green (1) or blue (2) | Copy the array, then set the other colour layers to 0 |
| `adjust_contrast(img, factor)` | Makes darks darker and lights lighter (factor > 1), or flatter (factor < 1) | Move every number away from or towards the middle (128): `(x - 128) * factor + 128` |

### Advanced filters (`advance_filters.py`)

| Function | What it does | NumPy idea |
|---|---|---|
| `threshold(img, level)` | Pure black and white: every pixel becomes 0 or 255 | `np.where(gray > level, 255, 0)` picks a value for each pixel based on a condition |
| `sepia(img)` | Gives an old, brownish photo look | Each new colour is a mix of the old R, G, B. Then `np.stack` the 3 layers back together and `np.clip` |
| `blur(img)` | Softens the photo | Pad the edges with `np.pad`, then each pixel becomes the average of the 3 x 3 box around it (`box.mean(axis=(0, 1))`) |

## How to run it

You need Python 3 installed.

1. Download this project (green **Code** button, then **Download ZIP**) and unzip it.
2. Open a terminal in the project folder and install the two libraries:

   ```
   pip install -r requirements.txt
   ```

3. Run:

   ```
   python main.py
   ```

4. Open the `outputs/` folder. You will find 15 pictures, one for each filter.

## Try it on your own photo

1. Put your photo into the `input_images/` folder, for example `input_images/my_photo.jpg`.
2. Run:

   ```
   python main.py input_images/my_photo.jpg
   ```

3. Your filtered photos appear in `outputs/` (they replace the old ones).

Small photos work best, because the blur filter visits every pixel one by one and is slow on big pictures.

## Using one filter in your own code

```python
import numpy as np
from PIL import Image
from advance_filters import sepia

img = np.array(Image.open("test_pic.jpg").convert("RGB"))
Image.fromarray(sepia(img)).save("my_sepia.jpg")
```

## Project files

```
image-filter-toolkit/
├── basic_filters.py     # invert, brightness, flip, rotate, crop, grey, keep colour, contrast
├── advance_filters.py   # threshold, sepia, blur
├── main.py              # runs every filter and saves the results
├── test_pic.jpg         # the sample picture
├── input_images/        # put your own photos here
├── outputs/             # the results are saved here
├── requirements.txt     # libraries needed: numpy, pillow
└── .gitignore           # files Git should ignore
```

## What I learned

- A picture is just a NumPy array of shape `(height, width, 3)`.
- **Slicing** (`img[::-1]`, `img[top:bottom, left:right]`, `img[:, :, 0]`) lets me flip, crop and pick colour layers without loops.
- **Broadcasting** lets one line like `255 - img` change every pixel at once.
- **Data types matter**: `uint8` can only hold 0 to 255, so I convert to `int16` or `float32` before doing maths, then `np.clip` and convert back. Otherwise numbers "wrap around" and colours go crazy.
- `np.where`, `np.stack`, `np.pad`, `np.rot90` and `mean(axis=...)` are very useful.
- Loops in Python are slow compared to NumPy, which is why the blur filter takes the longest.

## Coming next

- [ ] Sharpen filter
- [ ] Edge detection
- [ ] Creative filters: pixelate, colour pop, vignette, pencil sketch, glitch
- [ ] A faster blur without Python loops
- [ ] A simple web app where you upload a photo and pick a filter
