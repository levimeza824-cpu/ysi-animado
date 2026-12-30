"""Portadas nuevas (30 dic): letra gigante, sin nada en la esquina inferior derecha (ahí YouTube pone la duración)"""
import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W,H=1280,720;MB="../../../CANAL_HISTORIA/_fuentes/Montserrat-Black.ttf"
def cuadro(t,x,y,w):
    v=cv2.VideoCapture("out/Sanson_yt.mp4");v.set(cv2.CAP_PROP_POS_MSEC,t*1000);b=v.read()[1][:,:,::-1].astype(np.float32);h=int(w*9/16);b=cv2.resize(b[y:y+h,x:x+w],(W,H),interpolation=cv2.INTER_LANCZOS4)
    b=np.clip(b,0,255);b=np.clip(b+(b-cv2.GaussianBlur(b,(0,0),2))*.6,0,255);b=255*(b/255)**.74;g=b.mean(2,keepdims=True);return np.clip(g+(b-g)*1.12,0,255)
def txt(im,ls,x,y,sz,paso):
    f=ImageFont.truetype(MB,sz);sh=Image.new("RGBA",(W,H));d=ImageDraw.Draw(sh)
    for i,(s,c) in enumerate(ls):d.text((x,y+i*paso),s,font=f,fill=(0,0,0,255),stroke_width=22,stroke_fill=(0,0,0,255))
    im=Image.alpha_composite(im.convert("RGBA"),sh.filter(ImageFilter.GaussianBlur(12)));d=ImageDraw.Draw(im)
    for i,(s,c) in enumerate(ls):d.text((x,y+i*paso),s,font=f,fill=c,stroke_width=9,stroke_fill=(12,6,2))
    return im.convert("RGB")
Y=(255,214,40);B=(255,255,255)
a=cuadro(400.5,150,0,1100);a=Image.fromarray(a.astype(np.uint8));txt(a,[("NO FUE",B),("DALILA",Y)],34,418,142,136).save("mini/C_nofue.jpg",quality=93)
b=cuadro(471.5,40,0,1240);b=Image.fromarray(b.astype(np.uint8));txt(b,[("¿QUIÉN",B),("FUE?",Y)],34,392,150,146).save("mini/D_navaja.jpg",quality=93)
