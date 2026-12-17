import numpy as np
from basic_filters import grey_image


def threshold(img, level=128):
    gray = grey_image(img)
    result = np.where(gray>level,255,0)
    return result.astype(np.uint8)


def sepia(img):
    x = img.astype(np.float32)
    R = x[:, :, 0]
    G = x[:, :, 1]
    B = x[:, :, 2]

    new_R = 0.393*R + 0.769*G + 0.189*B
    new_G = 0.349*R + 0.686*G + 0.168*B
    new_B = 0.272*R + 0.534*G + 0.131*B

    result = np.stack([new_R, new_G, new_B], axis=2)
    result = np.clip(result, 0, 255)
    return result.astype(np.uint8)


def blur(img):
    x=img.astype(np.float32)
    p=np.pad(x,((1,1),(1,1),(0,0)),mode="edge")
    h,w=img.shape[0],img.shape[1]
    result=np.zeros_like(x)
    for r in range(h):
        for c in range(w):
            box=p[r:r+3,c:c+3]
            result[r,c]=box.mean(axis=(0,1))
    return result.astype(np.uint8)
