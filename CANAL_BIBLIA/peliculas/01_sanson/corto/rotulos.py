"""Subtítulos, letreros y botón del short, atados al tiempo de cada trozo"""
import re,numpy as np
from tramos import *
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from functools import lru_cache
W,H=1080,1920;MB="../../../CANAL_HISTORIA/_fuentes/Montserrat-Black.ttf"
INI=[u[0]/FPS for u in U]          # segundo del short donde empieza cada trozo
T0=NC/FPS                          # segundo donde entra la voz del cierre
at=lambda i,d=0:INI[i]+d
def srt(red):
    o=[]
    for b in open(f"textos/Sanson_{red}.srt").read().strip().split("\n\n"):
        l=b.split("\n");h=[int(x[:2])*3600+int(x[3:5])*60+float(x[6:].replace(",",".")) for x in l[1].split(" --> ")];o.append((h[0],h[1]," ".join(l[2:])))
    return o
def trozos(tx):
    """bloques de hasta 4 palabras, cortando en la puntuación"""
    o=[[]]
    for w in tx.split():
        if len(o[-1])>=4 or (o[-1] and len(" ".join(o[-1]+[w]))>21):o.append([])
        o[-1].append(w)
        if w[-1] in ".,:;?!…":o.append([])
    o=[x for x in o if x];r=[]
    for x in o:      # una palabra suelta se une a la anterior de la misma frase
        if r and len(x)==1 and r[-1][-1][-1] not in ".,:;?!…":r[-1]+=x
        else:r.append(x)
    return [" ".join(x) for x in r]
CI="""¿Quién@0 le@.28 cortó@.4 el@.72 cabello?@.8-1.36 A,@1.92 Dalila.@2.56-3.44 B,@3.76 otra@4.4 persona.@4.72-5.44 Escríbelo@5.68 en@6.21 los@6.32 comentarios.@6.48-7.28 Y@7.44 envíale@7.64 este@8.12 video@8.32 por@8.64 WhatsApp@8.88-9.36 a@9.44 alguien@9.6 que@9.92 crea@10.2 saberlo.@10.48-11.2 La@11.44 respuesta@11.52 está@12.12 en@12.32 la@12.44 película@12.56 completa.@13.04-13.72"""
FY="La@13.92 tienes@14.0 aquí,@14.32 en@14.84 el@14.96 canal.@15.04-15.76 Suscríbete,@15.88 y@16.68 mírala@16.88 hoy.@17.32-17.84"
FS="La@17.88 tienes@18.0 aquí,@18.36 en@18.907 mi@19.04 perfil.@19.32-19.92 Sígueme,@19.96 y@20.6 mírala@20.8 hoy.@21.24-21.68"
CORTE=13.80                         # hasta aquí es igual en las dos versiones
S0=17.80                            # la frase de "mi perfil" empieza aquí en la grabación
def subs(red):
    o=[];Q=srt(red)
    for i,(a,b) in enumerate(SEG):
        for s,e,tx in Q:
            if s<a-.25 or s>=b-.3 or e>b+.6:continue
            g=trozos(tx);L=[len(x)+2+(3 if x[-1] in ".,?!" else 0) for x in g];c=s
            for x,l in zip(g,L):d=(e-s)*l/sum(L);o.append([INI[i]+c-a,INI[i]+min(c+d,b)-a,x]);c+=d
    for tx,des in((CI,0),(FY if red=="yt" else FS,0 if red=="yt" else S0-CORTE)):
        w=[re.match(r"(.+)@([\d.]+)(?:-([\d.]+))?$",x).groups() for x in tx.split()];g=[]
        for t,s,e in w:
            if not g or g[-1][2]:g.append([float(s),[],0])
            if len(g[-1][1])>=4:g.append([float(s),[],0])
            g[-1][1].append(t)
            if e:g[-1][2]=float(e)
        for q,x in enumerate(g):
            e=x[2] or g[q+1][0];o.append([T0+x[0]-des,T0+e-des," ".join(x[1])])
    o.sort()
    for p,q in zip(o,o[1:]):
        if q[0]-p[1]<.35:p[1]=q[0]
    return o
SUB={r:subs(r) for r in("yt","sig")}
F2=T0+CORTE
LET=[(0,4.3,["¿Quién le cortó","el cabello?"]),(at(1,.15),at(1,3.2),["Contra un león,","sin armas"]),(at(2,.15),at(2,3.0),["Uno contra mil"],1),(at(3,.15),at(3,4.4),["Cargó las puertas","de la ciudad"],1),
(at(5,.1),at(5,2.1),["¿Quién era ella?"]),(at(6,.15),at(6,4.6),["El precio","de una traición"]),(at(7,2.9),at(7,6.1),["¿Por qué","no se fue?"],1),(at(8,.15),at(8,4.2),["Su mayor secreto"],1),(at(9,.15),at(9,4.4),["¿Quién tiene","la navaja?"],1),
(at(11,.15),at(11,3.8),["Lo último","que vio"]),(at(13,.15),at(13,3.4),["Algo que","nadie vigiló"]),(at(15,.9),at(15,5.4),["Una última","oración"]),(T0,T0+1.72,["¿Quién le cortó","el cabello?"])]
AB=[(T0+1.72,T0+3.62,"A","Dalila"),(T0+3.62,T0+5.6,"B","Otra persona")]
FL=[(T0+5.6,T0+7.3,["Comenta: A o B"]),(T0+7.5,T0+11.3,["Envíalo","por WhatsApp"])]
PE=(T0+11.4,N/FPS+1)
BOT={"yt":[at(4,.02),T0+15.88-1.35],"sig":[at(4,.02),T0+19.96-S0+CORTE-1.35]}
fte=lru_cache(None)(lambda f,z:ImageFont.truetype(f,z))
def dib(ls,y,f,z,col,grueso=7,paso=1.12):
    im=Image.new("RGBA",(W,H));sh=im.copy();d=ImageDraw.Draw(im);e=ImageDraw.Draw(sh)
    for s in ls:
        q=z
        while fte(f,q).getlength(s)>W-130:q-=2
        F=fte(f,q);e.text((W/2,y),s,font=F,anchor="mm",fill="black",stroke_width=grueso+7,stroke_fill="black");d.text((W/2,y),s,font=F,anchor="mm",fill=col,stroke_width=grueso if f==MB else 1,stroke_fill="black" if f==MB else col);y+=z*paso
    sh=sh.filter(ImageFilter.GaussianBlur(10));return np.asarray(Image.alpha_composite(sh,im))
@lru_cache(8)
def sub(tx):return dib([tx],1420,MB,74,"white")
@lru_cache(8)
def let(i):return dib(LET[i][2],1130 if len(LET[i])>3 else 185,"cinzel.ttf",98,(255,214,110))
@lru_cache(4)
def ab(i):return np.asarray(Image.alpha_composite(Image.fromarray(dib([AB[i][2]],300,"cinzel.ttf",330,(255,205,95))),Image.fromarray(dib([AB[i][3]],1250,"cinzel.ttf",120,(252,240,212)))))
@lru_cache(4)
def fl(i):return dib(FL[i][2],185,"cinzel.ttf",98,(255,214,110))
@lru_cache(4)
def pe(red):
    a=Image.fromarray(dib(["SANSÓN","Y DALILA"],1060,"cinzel.ttf",150,(255,205,95),paso=.98))
    t="PELÍCULA COMPLETA";c="EN EL CANAL" if red=="yt" else "EN MI PERFIL";d=ImageDraw.Draw(a);f=fte(MB,56);w=f.getlength(t)
    d.rounded_rectangle((W/2-w/2-34,1545,W/2+w/2+34,1640),16,fill=(196,18,24));d.text((W/2,1592),t,font=f,anchor="mm",fill="white")
    return np.asarray(Image.alpha_composite(a,Image.fromarray(dib([c],1700,MB,66,"white"))))
def op(t,a,b,f=.25,ini=True):return float(np.clip(min((t-a)/f if ini else 1,(b-t)/f),0,1))
def rotulo(t,red):
    o=[]
    for s,e,tx in SUB[red]:
        if s<=t<e:o.append((sub(tx),1));break
    for i,l in enumerate(LET):
        if l[0]<=t<l[1]:o.append((let(i),op(t,l[0],l[1],ini=l[0]>0)))
    for i,l in enumerate(AB):
        if l[0]<=t<l[1]:o.append((ab(i),op(t,l[0],l[1],.12)))
    for i,l in enumerate(FL):
        if l[0]<=t<l[1]:o.append((fl(i),op(t,l[0],l[1])))
    if t>=PE[0]:o.append((pe(red),op(t,*PE)))
    return o
if __name__=="__main__":
    print("dura",N/FPS,"cierre",T0)
    for r in SUB:
        for s in SUB[r]:
            if r=="yt" or s not in SUB["yt"]:print(r,"%.2f-%.2f %s"%tuple(s))
