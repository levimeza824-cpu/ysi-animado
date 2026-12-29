"""Portada vertical 1080x1920 para Instagram, a partir de un cuadro del clip r5. Uso: mini_vertical.py cuadro.png"""
import sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
W,H=1080,1920
im=Image.open(sys.argv[1]).convert("RGB")
def cab(w,h,cx):
    s=max(w/im.width,h/im.height);r=im.resize((int(im.width*s)+1,int(im.height*s)+1),Image.LANCZOS);x=int(min(max(cx*r.width-w/2,0),r.width-w));return r.crop((x,0,x+w,h))
c=ImageEnhance.Contrast(ImageEnhance.Color(cab(W,H,.5)).enhance(1.15)).enhance(1.08)
g=Image.new("L",(1,H));g.putdata([int(255*min(max((y-1000)/500,0),1)*.8) for y in range(H)])
c.paste((8,4,6),(0,0,W,H),g.resize((W,H)))
def t(s,z,y,f="cinzel.ttf",col=(250,200,95)):
    global c
    F=ImageFont.truetype(f,z);sh=Image.new("RGBA",(W,H));ImageDraw.Draw(sh).text((W/2,y),s,font=F,anchor="mm",fill="black",stroke_width=16,stroke_fill="black")
    c=Image.alpha_composite(c.convert("RGBA"),sh.filter(ImageFilter.GaussianBlur(9)));ImageDraw.Draw(c).text((W/2,y),s,font=F,anchor="mm",fill=col,stroke_width=2,stroke_fill=col);c=c.convert("RGB")
t("SANSÓN",215,1290);t("Y DALILA",110,1450)
B=ImageFont.truetype("../../../CANAL_HISTORIA/_fuentes/Montserrat-Black.ttf",50);d=ImageDraw.Draw(c);w=B.getlength("PELÍCULA COMPLETA")
d.rounded_rectangle((W/2-w/2-32,300,W/2+w/2+32,392),14,fill=(196,18,24));d.text((W/2,346),"PELÍCULA COMPLETA",font=B,anchor="mm",fill="white")
c.save("mini/A_vertical.jpg",quality=92)
