# python3 make.py <carpeta con n1a.png n2.png n3.png>  -> perfil, portadas y marca de agua (0 creditos)
import sys,os,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
H=os.path.dirname(os.path.abspath(__file__));F=H+'/../../../../CANAL_HISTORIA/_fuentes/Montserrat-Black.ttf';f=lambda n:ImageFont.truetype(F,n);S=sys.argv[1];COL=dict(amarillo=([255,226,92],[255,176,28],(255,206,60,255),(120,50,0,0)),plomo=([176,182,192],[92,98,109],(196,202,212,255),(20,22,30,0)),negro=([58,62,74],[13,14,19],(255,190,60,255),(0,0,0,0)));N=sys.argv[2] if len(sys.argv)>2 else 'amarillo';C0,C1,LUZ,SO=COL[N];X='' if N=='amarillo' else '_'+N;O=lambda n:Image.open(f'{S}/{n}.png').convert('RGBA')
def fondo(w,h,cx,cy,r):
    y,x=np.mgrid[0:h,0:w];d=np.clip(np.hypot(x-cx*w,y-cy*h)/(r*w),0,1)[...,None];return Image.fromarray(((1-d)*np.array(C0)+d*np.array(C1)).astype('u1')).convert('RGBA')
def sombra(im,dx,dy,b,a):
    m=im.split()[3].point(lambda v:int(v*a)).filter(ImageFilter.GaussianBlur(b));s=Image.new('RGBA',im.size,SO);s.putalpha(m);r=Image.new('RGBA',im.size,(0,0,0,0));r.paste(s,(dx,dy));return r
# perfil: la cara llena el circulo
p=fondo(1600,1600,.5,.45,.62);c=O('n1a');bb=(150,60,1490,1400);k=c.crop(bb).resize((1600,1600),Image.LANCZOS)
b=Image.new('RGBA',(1600,1600),(0,0,0,0));b.paste(k,(-20,78));
if N=='negro':
    m=b.split()[3].filter(ImageFilter.MaxFilter(21));w=Image.new('RGBA',b.size,(255,255,255,255));w.putalpha(m);p.alpha_composite(w)
p.alpha_composite(sombra(b,0,26,30,.35 if N!='negro' else 0));p.alpha_composite(b);p=p.convert('RGB');p.resize((1024,1024),Image.LANCZOS).save(H+f'/perfil{X}.png')
# portada 2560x1440 (zona segura 1546x423 al centro)
w,h=2560,1440;q=fondo(w,h,.66,.5,.62);g=O('n3');L=g.convert('LA').convert('RGBA');L=Image.merge('RGBA',[*Image.merge('RGB',L.split()[:3]).point(lambda v:int(28+v*.50)).split(),g.split()[3]])
def capa(sc,dy,bl,br,dx=-60):
    a=L.resize((int(w*sc),int(h*sc)),Image.LANCZOS).filter(ImageFilter.GaussianBlur(bl));a=Image.merge('RGBA',[*ImageEnhance.Brightness(a.convert('RGB')).enhance(br).split(),a.split()[3]]);z=Image.new('RGBA',(w,h),(0,0,0,0));z.paste(a,(int((w-a.width)/2)+dx,dy+int(60*sc)));q.alpha_composite(z)
capa(1.1,-60,3,.92)
lu=Image.new('L',(w,h),0);ImageDraw.Draw(lu).ellipse((1380,380,2080,1100),fill=240);lu=lu.filter(ImageFilter.GaussianBlur(95));q.paste(Image.new('RGBA',(w,h),LUZ),(0,0),lu)
# el heroe entero (gorra y las dos manos) cabe en la franja segura; la fila de adelante tapa la base
e=O('n2');bb=e.getbbox();T=float(os.environ.get('T','605'));e=e.resize((int(T),int(T)),Image.LANCZOS);z=Image.new('RGBA',(w,h),(0,0,0,0));z.paste(e,(int(1735-T/2),int(513-bb[1]*T/1600)));q.alpha_composite(sombra(z,10,14,20,.45));q.alpha_composite(z)
capa(1.38,190,2,.72,int(os.environ.get('DX','-60')))
d=ImageDraw.Draw(q)
for t,y,n,co in(('BRAVELY',520,170,'#ffffff'),('ANIMATED',680,143,'#ffd23c')):
    m=f(n);d.text((540,y+12),t,font=m,fill='#14161f',stroke_width=22,stroke_fill='#14161f');d.text((540,y),t,font=m,fill=co,stroke_width=17,stroke_fill='#14161f');d.text((540,y),t,font=m,fill=co)
m=f(44);t='WHAT IF IT WAS YOU?';x1=d.textlength(t,font=m);d.rounded_rectangle((534,852,534+x1+52,922),35,fill='#e8202a',outline='#14161f',width=7);d.text((560,887),t,font=m,fill='white',anchor='lm')
q=q.convert('RGB');q.save(H+f'/portada_youtube{X}.jpg',quality=93);q.crop((0,233,2560,1207)).resize((1640,624),Image.LANCZOS).save(H+f'/portada_facebook{X}.jpg',quality=94)
# marca de agua
n=600;M=Image.new('L',(n*2,n*2),0);ImageDraw.Draw(M).ellipse((130,0,1070,940),fill=255);M=M.resize((n,n),Image.LANCZOS);W=Image.new('RGBA',(n,n),(0,0,0,0));fa=Image.new('RGBA',(n,n));fa.paste(p.resize((470,470),Image.LANCZOS),(65,0));W.paste(fa,(0,0),M);d=ImageDraw.Draw(W);d.ellipse((65,0,535,470),outline='#14161f',width=14)
d.rounded_rectangle((6,452,594,594),46,fill='#e8202a',outline='white',width=9);d.text((300,523),'SUBSCRIBE',font=f(84),fill='white',anchor='mm');W.save(H+f'/marca_de_agua_grande{X}.png');W.resize((150,150),Image.LANCZOS).save(H+f'/marca_de_agua{X}.png')
# hoja de prueba
A=os.path.join(S,'../av2/');Z=Image.new('RGB',(1600,1390),'#181818');Z.paste(q.resize((1600,900),Image.LANCZOS),(0,0));d=ImageDraw.Draw(Z)
def cir(im,x,y,t):im=im.convert('RGB').resize((t,t),Image.LANCZOS);m=Image.new('L',(t*4,t*4),0);ImageDraw.Draw(m).ellipse((0,0,t*4-1,t*4-1),fill=255);Z.paste(im,(x,y),m.resize((t,t),Image.LANCZOS))
cir(p,20,920,440)
for i,u in enumerate([p]+[Image.open(A+n+'.jpg') for n in('TOIHistoire','WhatIfHourss','RaphExplores','ifnationf4z','TooninoTV')]):cir(u,490+i*130,930,116);cir(u,500+i*130,1070,48)
Z.paste(W.resize((230,230)),(1330,920),W.resize((230,230)));Z.paste(q.crop((0,508,2560,931)).resize((1090,180)),(490,1180));Z.save(S+f'/hoja{X}.jpg',quality=92)
