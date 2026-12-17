import numpy as np


def inv(img):
    return 255-img


def adjust_brightness(img,amount):
    bigger=img.astype(np.int16)
    bigger= bigger+amount
    result=np.clip(bigger,0,255)
    return result.astype(np.uint8)


def flip_images(img):
    return (img)[::-1,::-1]


def rotate_degree(img,times=1):
    return np.rot90(img,k=times,axes=(0,1))


def crop_images(img,top=0,bottom=None,left=0,right=None):
    return img[top:bottom,left:right]


def grey_image(img):
    R=img[:,:,0]
    G=img[:,:,1]
    B=img[:,:,2]
    gray=0.299*R+0.587*G+0.114*B
    return gray.astype(np.uint8)


def keep_chanel(img,c):
    new=img.copy()
    if c==0:
        new[:,:,1]=0
        new[:,:,2]=0
    elif c==1:
        new[:,:,0]=0
        new[:,:,2]=0
    elif c==2:
        new[:,:,0]=0
        new[:,:,1]=0

    return new


def adjust_contrast(img,factor):
    x=img.astype(np.float32)
    x=(x-128)*factor+128
    x=np.clip(x,0,255)
    return x.astype(np.uint8)
