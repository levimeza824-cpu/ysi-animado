# python3 make_marca.py <carpeta con p11_000.jpg y p12_000.jpg>  (escenas 11 y 12 de protege-tu-luz/escenas.js)
import sys,os,random
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
H=os.path.dirname(os.path.abspath(__file__));F=os.path.join(H,'../../../CANAL_HISTORIA/_fuentes/Montserrat-Black.ttf');f=lambda n:ImageFont.truetype(F,n);S=sys.argv[1]
def cine(im,cx,cy,n,seed=3):
    w,h=im.size;r=random.Random(seed)
    e=Image.new('RGB',im.size);d=ImageDraw.Draw(e)
    for _ in range(n):
        x,y=r.gauss(cx,.22)*w,r.uniform(0,1)*h;s=r.uniform(1.2,5)*h/1440;d.ellipse((x-s,y-s*1.5,x+s,y+s*1.5),fill=r.choice(['#ffb347','#ff7a2a','#ffd98a']))
    im=ImageChops.screen(im,e);im=ImageChops.screen(im,e.filter(ImageFilter.GaussianBlur(h/120)))
    a=np.asarray(im).astype('f4')/255;b=np.clip(a-.66,0,1);b=Image.fromarray((b*255).astype('u1'))
    for k,g in((h/60,1.1),(h/18,.9)):a=1-(1-a)*(1-np.clip(np.asarray(b.filter(ImageFilter.GaussianBlur(k))).astype('f4')/255*g,0,1))
    yy,xx=np.mgrid[0:h,0:w];q=np.sqrt(((xx/w-cx)*1.0*w/max(w,h))**2+((yy/h-cy)*h/max(w,h))**2)
    a=a+np.exp(-(q/.2)**2)[...,None]*np.array([.16,.075,.01])
    a=a*(1-.55*np.clip(q/.62,0,1)**2)[...,None];a=np.clip(a,0,1);a=a+.22*(a*a*(3-2*a)-a)*1.6;return Image.fromarray((np.clip(a,0,1)*255).astype('u1'))
a=cine(Image.open(S+'/p11_000.jpg').convert('RGB'),.6,.55,45);a.resize((1024,1024),Image.LANCZOS).save(H+'/logo_perfil.png')
b=cine(Image.open(S+'/p12_000.jpg').convert('RGB'),.66,.5,120)
def titulo(im,x,y,t,n,c1,c2):
    m=Image.new('L',im.size,0);ImageDraw.Draw(m).text((x,y),t,font=f(n),fill=255,anchor='la');bb=m.getbbox()
    o=m.filter(ImageFilter.MaxFilter(15));im.paste('#04060f',(0,0),o.filter(ImageFilter.GaussianBlur(14)));im.paste('#04060f',(0,0),o)
    g=Image.new('RGB',im.size);d=ImageDraw.Draw(g);A,B=[tuple(int(c[i:i+2],16) for i in(1,3,5)) for c in(c1,c2)]
    for yy in range(bb[1],bb[3]):
        k=(yy-bb[1])/(bb[3]-bb[1]);d.line((0,yy,im.width,yy),fill=tuple(int(p+(q-p)*k) for p,q in zip(A,B)))
    im.paste(g,(0,0),m);gl=Image.new('RGB',im.size);gl.paste(c2,(0,0),m);return ImageChops.screen(im,gl.filter(ImageFilter.GaussianBlur(26)).point(lambda v:int(v*.45)))
b=titulo(b,528,548,'BRAVELY',180,'#ffffff','#b9c8ff');b=titulo(b,531,716,'ANIMATED',152,'#fff0a8','#ff8a1f')
ImageDraw.Draw(b).text((537,884),'KEEP YOUR LIGHT ON',font=f(43),fill='#f3f5ff',anchor='la',stroke_width=4,stroke_fill='#04060f')
b.save(H+'/portada_youtube.jpg',quality=93);b.crop((0,250,2560,1224)).resize((1640,624),Image.LANCZOS).save(H+'/portada_facebook.jpg',quality=93)
n=600;m=Image.new('L',(n,n),0);ImageDraw.Draw(m).ellipse((40,0,560,520),fill=255);w=Image.new('RGBA',(n,n),(0,0,0,0));w.paste(a.crop((200,120,1400,1320)).resize((520,520)),(40,0),m.crop((40,0,560,520)));d=ImageDraw.Draw(w);d.ellipse((40,0,560,520),outline='#ffae34',width=16)
d.rounded_rectangle((8,440,592,590),40,fill='#e8202a',outline='white',width=8);d.text((300,515),'SUBSCRIBE',font=f(82),fill='white',anchor='mm');w.resize((150,150),Image.LANCZOS).save(H+'/marca_de_agua.png');w.save(H+'/marca_de_agua_grande.png')
c=Image.new('RGB',(1600,1500),'#222');c.paste(b.resize((1600,900)),(0,0));q=a.resize((590,590));k=Image.new('L',(590,590),0);ImageDraw.Draw(k).ellipse((0,0,589,589),fill=255);c.paste(q,(0,905),k);c.paste(q.resize((90,90)),(620,940),k.resize((90,90)));c.paste(w.resize((400,400)),(620,1060),w.resize((400,400)));c.paste(Image.open(H+'/portada_facebook.jpg').resize((560,213)),(1035,905));c.save(S+'/m.png')
