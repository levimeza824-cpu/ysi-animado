"""Marca de agua de Fe de Película (150x150, transparente): A = logo simple; B = logo + SUSCRÍBETE. Y vista previa sobre un cuadro."""
from make_pelicula import *
def simple(n=1080):
    e=emblema(n,False);oro(e,n/2,.575*n,"FE",.36*n);return redondo(e)
def boton(n=1080):
    im=Image.new("RGBA",(n,n));s=simple().resize((int(n*.80),)*2,Image.LANCZOS);im.alpha_composite(s,(int(n*.10),0));d=ImageDraw.Draw(im);d.rounded_rectangle([8,n*.70,n-8,n*.92],n*.06,fill=(224,22,34,255),outline=(255,255,255,255),width=int(n*.014))
    B="../../../ESPANOL/centavo-short/fonts/ArchivoBlack-Regular.ttf";p=170;t="SUSCRÍBETE"
    while ImageFont.truetype(B,p).getlength(t)>n*.90:p-=2
    d.text((n/2,n*.815),t,font=ImageFont.truetype(B,p),fill="white",anchor="mm");return im
A,Bt=simple(),boton()
for k,i in(("A",A),("B",Bt)):i.resize((150,150),Image.LANCZOS).save(O+f"marca_agua_{k}.png")
c=Image.open("arte/sanson.png").convert("RGBA");v=Image.new("RGB",(1280,1000),(20,20,24))
for j,i in enumerate((A,Bt)):
    q=c.copy();m=i.resize((96,96),Image.LANCZOS);q.alpha_composite(m,(1280-96-22,720-96-22));v.paste(q.resize((630,354)).convert("RGB"),(5+j*640,10));m=i.resize((560,560),Image.LANCZOS);v.paste(m,(40+j*640,400),m)
v.save(O+"_vista_marca_agua.jpg",quality=91)
