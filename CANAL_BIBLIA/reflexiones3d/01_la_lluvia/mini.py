"""dos miniaturas 1080x1920 -> out/mini_A.jpg y out/mini_B.jpg (texto en la zona segura del centro)"""
import sys; sys.argv=["x","facebook"]
import arma
from PIL import Image,ImageEnhance,ImageDraw,ImageFilter
def base(f,z,cx,cy):
    im=Image.open(f).convert("RGB"); w,h=im.size; s=max(1080/w,1920/h)*z; im=im.resize((int(w*s),int(h*s)),Image.LANCZOS)
    x=min(max(int(im.width*cx-540),0),im.width-1080); y=min(max(int(im.height*cy-960),0),im.height-1920); im=im.crop((x,y,x+1080,y+1920))
    im=ImageEnhance.Color(ImageEnhance.Contrast(im).enhance(1.08)).enhance(1.12).convert("RGBA")
    g=Image.new("L",(1,1920)); [g.putpixel((0,y),int(200*max(0,min(1,(y-1080)/500)))) for y in range(1920)]
    im.paste(Image.new("RGBA",im.size,(12,6,14,255)),(0,0),g.resize((1080,1920))); return im
a=base("img/1.png",1,.5,.5); arma.pega(a,arma.letra("¿POR QUÉ|*LO HIZO?",190,borde=14),1440); a.convert("RGB").save("out/mini_A.jpg",quality=92)
b=base("img/7.png",1,.5,.5); arma.pega(b,arma.letra("JESÚS LE|*ARRUINÓ TODO",170,borde=14),1440); b.convert("RGB").save("out/mini_B.jpg",quality=92)
