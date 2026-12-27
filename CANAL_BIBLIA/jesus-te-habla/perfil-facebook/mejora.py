"""mejora.py: inicio fuerte (pregunta gigante + acercamiento rápido al rostro) y letrero SÍGUEME cerca del segundo 12. Lo usan los armar.py de cada mensaje."""
import math
from PIL import Image,ImageDraw,ImageFont,ImageFilter
FB="/usr/share/fonts/opentype/inter/Inter-Bold.otf"; W,H=1080,1920
def titulo(L):   # L=[(texto,tamaño,color)]
    im=Image.new("RGBA",(W,int(sum(n*1.16 for _,n,_ in L))+60)); d=ImageDraw.Draw(im); y=30
    for x,n,c in L:
        f=ImageFont.truetype(FB,n)
        while d.textlength(x,font=f)>980: n-=4; f=ImageFont.truetype(FB,n)
        d.text((W/2,y+n*.58),x,font=f,fill=c,anchor="mm",stroke_width=12,stroke_fill=(0,0,0,255)); y+=n*1.16
    s=Image.new("RGBA",im.size); s.putalpha(im.getchannel("A").filter(ImageFilter.GaussianBlur(16)).point(lambda v:int(v*.7))); s.alpha_composite(im); return s
def letrero():
    w,h=760,176; im=Image.new("RGBA",(w+40,h+40)); s=Image.new("RGBA",im.size); ImageDraw.Draw(s).rounded_rectangle((22,28,22+w,28+h),44,fill=(0,0,0,160)); im.alpha_composite(s.filter(ImageFilter.GaussianBlur(10)))
    d=ImageDraw.Draw(im); d.rounded_rectangle((20,20,20+w,20+h),44,fill=(24,119,242,255)); B=(255,)*4
    f=ImageFont.truetype(FB,78); a=d.textlength("SÍGUEME",font=f); x0=20+(w-a-86)/2; y=20+66
    d.line([(x0,y),(x0+56,y)],fill=B,width=14); d.line([(x0+28,y-28),(x0+28,y+28)],fill=B,width=14); d.text((x0+86,y),"SÍGUEME",font=f,fill=B,anchor="lm")
    d.text((20+w/2,20+138),"para más mensajes de Jesús",font=ImageFont.truetype(FB,42),fill=(255,235,120,255),anchor="mm"); return im
SG=letrero()
suave=lambda x:(lambda x:x*x*(3-2*x))(min(max(x,0.),1.))
def zoom(im,t,cx,cy,m=.24):   # acercamiento: rápido en 0,9 s y luego muy lento
    k=1-(1-min(t/.9,1))**3; z=1+m*k+.012*max(0,t-.9); w,h=W/z,H/z; x=min(max(cx-w*cx/W,0),W-w); y=min(max(cy-h*cy/H,0),H-h)
    return im.resize((W,H),Image.BICUBIC,box=(x,y,x+w,y+h))
def gancho(im,o,t,y,put,fin=2.7):
    if t<fin: k=min(t/.28,1); put(im,o,W/2,y,1+.08*(1-k)**2+.012*math.sin(max(0,t-.28)*6),1-suave((t-fin+.25)/.25))
def sigue(im,t,a,b,put,y=1478):
    if a<=t<=b:
        u=(t-a)/.4; s=0 if u<=0 else 1. if u>=1 else 1+2.2*(u-1)**3+1.2*(u-1)**2
        put(im,SG,W/2,y+10*math.sin((t-a)*5),s*(1-suave((t-b+.25)/.25))*(1+.02*math.sin((t-a)*7)))
