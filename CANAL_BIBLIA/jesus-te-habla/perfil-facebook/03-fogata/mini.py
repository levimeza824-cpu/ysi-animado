from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np
W,H=1080,1920; f=lambda n:ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Bold.otf",n)
def hacer(img,sal,L1,L2):
    im=Image.open(img).convert("RGB"); s=max(H/im.height,(W+8)/im.width); im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS); x=(im.width-W)//2; im=im.crop((x,0,x+W,H))
    g=np.clip((np.mgrid[0:H,0:W][0]-980)/450,0,1)[...,None]*.72; im=Image.fromarray((np.asarray(im)*(1-g)).astype(np.uint8)); d=ImageDraw.Draw(im)
    y=1130
    for t,n,c in L1:
        while d.textlength(t,font=f(n))>930: n-=2
        d.text((W/2,y),t,font=f(n),fill=c,anchor="mt",stroke_width=9,stroke_fill=(0,0,0)); y+=int(n*1.12)
    n=54; w=d.textlength(L2,font=f(n))
    d.rounded_rectangle((W/2-w/2-34,y+22,W/2+w/2+34,y+22+96),22,fill=(255,214,0)); d.text((W/2,y+70),L2,font=f(n),fill=(20,20,20),anchor="mm")
    im.save(sal,quality=93)
hacer("img/2.png","mini/mini_A.jpg",[("¿NO PUEDES",118,(255,255,255)),("DORMIR?",150,(255,60,60))],"JESÚS TIENE ALGO QUE DECIRTE")
hacer("img/15.png","mini/mini_B.jpg",[("¿TE PREOCUPA",112,(255,255,255)),("EL DINERO?",146,(255,60,60))],"ESCUCHA ESTE MENSAJE")
