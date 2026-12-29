from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
import numpy as np
W,H=1280,720;MB="../../../CANAL_HISTORIA/_fuentes/Montserrat-Black.ttf"
def base(k,z,cx,cy,osc):
    im=Image.open(f"img/{k}.png").convert("RGB");w,h=im.size;s=max(W/w,H/h)*z;im=im.resize((int(w*s),int(h*s)),Image.LANCZOS);x=int(np.clip(cx*im.width-W/2,0,im.width-W));y=int(np.clip(cy*im.height-H/2,0,im.height-H))
    im=ImageEnhance.Contrast(ImageEnhance.Color(im.crop((x,y,x+W,y+H))).enhance(1.18)).enhance(1.1);a=np.asarray(im,np.float32);return Image.fromarray(np.clip(a*osc(*np.mgrid[0:H,0:W])[...,None],0,255).astype(np.uint8))
def txt(im,s,sz,x,y,gr=True,col=(255,255,255),f="cinzel.ttf",anc="mm",st=10):
    f=ImageFont.truetype(f,sz);sh=Image.new("RGBA",(W,H));ImageDraw.Draw(sh).text((x,y),s,font=f,anchor=anc,fill=(0,0,0,255),stroke_width=st+8,stroke_fill=(0,0,0,255));sh=sh.filter(ImageFilter.GaussianBlur(10))
    im=Image.alpha_composite(Image.alpha_composite(im.convert("RGBA"),sh),sh);ImageDraw.Draw(im).text((x,y),s,font=f,anchor=anc,fill=(20,10,2),stroke_width=st,stroke_fill=(20,10,2))
    m=Image.new("L",(W,H));ImageDraw.Draw(m).text((x,y),s,font=f,anchor=anc,fill=255,stroke_width=2,stroke_fill=255);b=m.getbbox();v=np.clip((np.arange(H)-b[1])/(b[3]-b[1]),0,1)[:,None,None]
    g=np.array((255,240,170))*(1-v)+np.array((224,140,28))*v if gr else np.array(col)[None,None]*np.ones((H,1,1));g=Image.fromarray(np.broadcast_to(g,(H,W,3)).astype(np.uint8));im.paste(g,(0,0),m);return im
def tag(im,s,x,y,sz=34):
    f=ImageFont.truetype(MB,sz);w=f.getlength(s);d=ImageDraw.Draw(im);d.rounded_rectangle((x,y,x+w+44,y+sz+26),10,fill=(196,18,24));d.text((x+22,y+(sz+26)/2),s,font=f,anchor="lm",fill="white");return im
a=base("r5",1.22,.5,.34,lambda y,x:1.12-.75*np.clip((y-430)/260,0,1));a=txt(a,"SANSÓN",232,W/2,580);a=tag(a,"PELÍCULA COMPLETA",24,22);a.convert("RGB").save("mini/A_columnas.jpg",quality=93)
b=base("k7",1.12,.46,.22,lambda y,x:1.16-.8*np.clip((y-440)/230,0,1));b=txt(b,"¿QUIÉN LO TRAICIONÓ?",92,W/2,612);b=tag(b,"PELÍCULA COMPLETA",24,22);b.convert("RGB").save("mini/B_dalila.jpg",quality=93)
