"""Imagen de la película: monta.py trozo N yt|sig  -> sal/<red>_<NN>.mp4 | monta.py cuadro t1 t2 … | monta.py lista
Cada cuadro sale de t (segundos de la película): planos de planos.py, fundidos cortos, labios de mapa.json, color de cine, grano, letreros y botón."""
import json,sys,os,subprocess,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from functools import lru_cache
import planos
cv2.setNumThreads(1);W,H,FPS=1280,720,24;TOT=json.load(open("voice/total.json"));H2=.14   # medio fundido
AQ=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,AQ+"/../../../CANAL_HISTORIA/caso_premio_escondido")
REF=json.load(open("voice/ref.json"));MAPA=json.load(open("mapa.json"))
FINCLIP={"d2b":2.7,"h1":3.3};DESDE={("m6",567):3.0,("b5",575):2.2,("m2",29):2.0}
PL=[[k,a,b,next((v for q,v in DESDE.items() if q==k or (isinstance(q,tuple) and q[0]==k and int(a)==q[1])),d),h] for k,a,b,d,h in planos.plan()]
# la madre corre una sola vez, de lado: un solo plano seguido y sin labios
_q=[i for i,p in enumerate(PL) if p[0]=="b8"];PL[_q[0]]=["b8",PL[_q[0]][1],PL[_q[1]][2],0,None];del PL[_q[1]]
# la pelea: el león salta (d9), siguen las escenas nuevas (escenas.py, A) y luego el león muerto con la mandíbula caída (y27)
for p in PL:
    if p[0]=="d3":p[0]="y27"
MUDO=[("b5",575),("m6",567)]
@lru_cache(3)
def clip(k):
    v=f"vid/par/{k}.mp4" if os.path.exists(f"vid/par/{k}.mp4") else f"vid/crudo/{k}.mp4"
    return np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-i",v,"-vf",f"fps=24,scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}","-pix_fmt","rgb24","-f","rawvideo","-"]),np.uint8).reshape(-1,H,W,3)
@lru_cache(None)
def largo(k):return float(subprocess.check_output(["ffprobe","-v","error","-select_streams","v","-show_entries","stream=duration","-of","csv=p=0",f"vid/crudo/{k}.mp4"],text=True).strip().split(",")[0])
@lru_cache(None)
def mapa(i):
    """tiempo de clip de cada cuadro del plano i (de ini-H2 a fin+H2)"""
    k,a,b,d,h=PL[i];n0,n1=int(np.floor((a-H2)*FPS)),int(np.ceil((b+H2)*FPS));t=np.arange(n0,n1+1)/FPS;L=min(largo(k),FINCLIP.get(k,99))-.09
    if h:
        ini=REF[k][1];M=np.array(MAPA[k]);x,y=M[:,0]+ini,M[:,1]
        X=np.r_[x[0]-9,x,x[-1]+9];Y=np.r_[y[0]-9,y,y[-1]+9];R=9;g=np.exp(-.5*(np.arange(-R,R+1)/3.2)**2);g/=g.sum()
        tt=np.r_[t[0]-np.arange(R,0,-1)/FPS,t,t[-1]+np.arange(1,R+1)/FPS];m=np.convolve(np.interp(tt,X,Y),g,"valid")
        # sin clip antes o después de la voz: va más lento, nunca hacia atrás ni congelado
        m=np.maximum(m,.4*(t-t[0]));m=np.minimum(m,L-.4*(t[-1]-t));m=np.maximum.accumulate(m);return n0,np.clip(m,0,L)
    v=min(1.,(L-d)/(t[-1]-t[0]));return n0,d+(t-t[0])*v
def morph(A,B,w):
    a,b=(cv2.resize(cv2.cvtColor(z,cv2.COLOR_RGB2GRAY),(640,360),interpolation=cv2.INTER_AREA) for z in(A,B));o=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_FAST)
    ab,ba=(cv2.resize(cv2.GaussianBlur(f,(0,0),2.5),(W,H))*2 for f in(o.calc(a,b,None),o.calc(b,a,None)));y,x=YX
    R=lambda im,f,k:cv2.remap(im,x+f[...,0]*np.float32(k),y+f[...,1]*np.float32(k),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    return R(A,ab,-w)*(1-w)+R(B,ba,-(1-w))*w
YX=np.mgrid[0:H,0:W].astype(np.float32)
def del_plano(i,n):
    k=PL[i][0]
    if k=="titulo":return titulo(n)
    n0,m=mapa(i);u=m[min(max(n-n0,0),len(m)-1)]*24;f=clip(k);u=min(u,len(f)-1.001);j=int(u);w=u-j
    z=f[j].astype(np.float32) if w<.07 else f[j+1].astype(np.float32) if w>.93 else morph(f[j],f[j+1],w)
    if k in RECORTE:x,y,a=RECORTE[k];z=np.clip(cv2.resize(z[y:y+a*9//16,x:x+a],(W,H),interpolation=cv2.INTER_LANCZOS4),0,255)
    if k=="m7":z=z*np.array((.66,.52,.44),np.float32)   # de noche, como los planos de al lado
    return z
RECORTE={"b6":(150,0,848)}   # solo el rostro: en el clip ya se veía embarazada
def fuente(s):return ImageFont.truetype(AQ+"/cinzel.ttf",s)
TI=next(p for p in PL if p[0]=="titulo")
@lru_cache(None)
def capa_titulo():
    m=Image.new("L",(W,H));f=fuente(168);s="SANSÓN";x=(W-f.getlength(s))/2;ImageDraw.Draw(m).text((x,205),s,font=f,fill=255)
    gr=np.zeros((H,W,3),np.float32);v=np.clip((np.arange(H)-220)/190,0,1)[:,None,None];gr[:]=np.array((255,232,160))*(1-v)+np.array((176,112,34))*v
    gl=np.asarray(m.filter(ImageFilter.GaussianBlur(26)),np.float32)/255*.6;s2=Image.new("L",(W,H));f=fuente(40);s="El secreto que lo destruyó";ImageDraw.Draw(s2).text(((W-f.getlength(s))/2,432),s,font=f,fill=255)
    f=fuente(24);s="Basado en Jueces 13–16";s3=Image.new("L",(W,H));ImageDraw.Draw(s3).text(((W-f.getlength(s))/2,500),s,font=f,fill=255);z=lambda q:np.asarray(q,np.float32)[...,None]/255
    return z(m),gr,gl[...,None],z(s2),z(s3)
def titulo(n):
    t=n/FPS-TI[1];d=TI[2]-TI[1];f=clip("s9");u=np.clip(t/d,0,1)*(len(f)-3);j=int(u);w=u-j;b=(f[j]*(1-w)+f[j+1]*w)*.30
    m,gr,gl,s2,s3=capa_titulo();z=1+.012*t;M=cv2.getRotationMatrix2D((W/2,330),0,z);e=lambda a,c=.9:float(np.clip((t-a)/c,0,1))
    m=cv2.warpAffine(m,M,(W,H))[...,None];gl=cv2.warpAffine(gl,M,(W,H))[...,None];br=np.exp(-((np.arange(W)[None,:,None]-(-200+t*330))/90)**2)*.5
    b=b+np.array((200,110,20))*gl*e(.2);b=b*(1-m*e(.2))+np.clip(gr*(1+br),0,255)*m*e(.2);b=b*(1-s2*e(1.4))+np.array((235,215,175))*s2*e(1.4);return b*(1-s3*e(2.3)*.85)+np.array((205,190,160))*s3*e(2.3)*.85
# letreros: inicio, fin, líneas, posición (abajo | izq | der)
LET=[(.35,3.3,["¿Quién pudo vencer","al hombre más fuerte?"]),(15.6,19.3,["Lo venció una pregunta"]),(26.6,30.6,["¿Quién le cortó el cabello?"]),
(38.4,42.0,["Israel, hace unos 3.100 años"]),(63.2,66.9,["Una promesa,","y una sola señal: su cabello"]),(88.6,91.6,["¿Quién era ese mensajero?"]),(111.6,115.6,["¿Cuál era su debilidad?"]),
(134.2,137.3,["Algo lo sigue entre las viñas"]),(158.7,161.7,["Su primer secreto"]),(178.0,181.8,["¿Tú sabes la respuesta?"]),(193.0,197.2,["La primera traición"]),(216.0,219.6,["Una apuesta que salió cara"]),(230.6,234.6,["Va a volver a pasar"]),
(251.4,254.8,["300 zorras con antorchas"]),(269.4,273.4,["Lo entrega su propio pueblo"]),(284.0,287.6,["¿Podrán las sogas con él?"]),(296.4,300.8,["Un hombre contra mil"]),
(321.4,325.4,["Gaza: una trampa de noche"]),(340.4,343.6,["¿Quién podía detenerlo?"]),(354.6,358.2,["El precio de una traición"]),(371.4,374.6,["Primera mentira"]),(381.7,384.9,["Segunda mentira"]),(389.2,392.4,["Tercera mentira"]),
(397.2,401.6,["¿Por qué no se fue?"]),(416.4,420.6,["El secreto que nunca contó"]),(429.2,432.8,["¿Quién tiene la navaja?"]),(449.6,453.0,["Dios ya se había apartado"]),(465.0,469.0,["¿Así termina el más fuerte?"]),(482.4,486.6,["Nadie lo vigiló"]),
(503.4,507.6,["Tres mil personas en el techo"]),(533.0,536.8,["Una última oración"]),(564.6,568.4,["¿Quién le cortó el cabello?"]),(569.3,573.0,["No fue Dalila con sus manos"]),(577.2,581.2,["Su fuerza venía de Dios"]),
(587.4,591.7,["A","Dalila,","por venderlo"],"der"),(592.2,596.6,["B","Sansón,","por quedarse"],"izq"),(597.2,601.4,["Envíala por WhatsApp"]),(608.4,616.6,["Próxima película","JOSÉ, EL SOÑADOR"])]
@lru_cache(None)
def letrero(i):
    l=LET[i];ls=l[2];pos=l[3] if len(l)>3 else "abajo";im=Image.new("RGBA",(W,H));sh=Image.new("RGBA",(W,H));sz=42 if pos=="abajo" else 50
    y=H-64-54*len(ls) if pos=="abajo" else 190
    for q,s in enumerate(ls):
        f=fuente(140 if pos!="abajo" and q==0 else sz);w=f.getlength(s);x=(W-w)/2 if pos=="abajo" else (W*.74-w/2 if pos=="der" else W*.27-w/2)
        ImageDraw.Draw(sh).text((x,y),s,font=f,fill=(0,0,0,255),stroke_width=6,stroke_fill=(0,0,0,255));ImageDraw.Draw(im).text((x,y),s,font=f,fill=(255,205,95,255) if pos!="abajo" and q==0 else (252,238,208,255));y+=165 if pos!="abajo" and q==0 else 54 if pos=="abajo" else 64
    o=sh.filter(ImageFilter.GaussianBlur(7));o=Image.alpha_composite(o,o);return np.asarray(Image.alpha_composite(o,im),np.float32)
WS=json.load(open("voice/words_scribe.json"))["words"];SG=json.load(open("voice/sig.json"))["words"]
def toques(red):
    p="suscr" if red=="yt" else "sígue";return [w["start"]+.35 for w in (WS if red=="yt" else SG) if w["text"].lower().startswith(p)]
BT={r:[t-1.7 for t in toques(r)] for r in("yt","sig")}
def boton(t,red):
    import boton as B
    q=min(max(t,.5),B.DUR-.45);c=B.capa(q,"youtube" if red=="yt" else "facebook").crop((90,130,1080,760));s=.46;c=c.resize((int(990*s),int(630*s)),Image.LANCZOS)
    dy=int(260*(1-min(1,t/.45))**3+300*max(0,(t-B.DUR+.4)/.4)**2);im=Image.new("RGBA",(W,H));y=470+dy
    if y<H:im.paste(c.crop((0,0,c.width,min(c.height,H-y))),(int(W/2-450*s),y))
    return np.asarray(im,np.float32)
def pon(b,c,a):
    al=c[...,3:]/255*a;return b*(1-al)+c[...,:3]*al
VI=1-.30*np.clip(((YX[1]/W-.5)**2*1.5+(YX[0]/H-.5)**2*1.3)-.16,0,1)[...,None]*1.6
RU=[np.random.default_rng(q).normal(0,1,(H+64,W+64,1)).astype(np.float32) for q in range(3)];RU=[cv2.GaussianBlur(r,(0,0),.7)[...,None]*2.3 for r in RU]
import escenas as _X
CORTE=[x/24 for q in _X.E.values() for x in(q["C0"],q["C1"])]
def seco(x):return any(abs(x-c)<.05 for c in CORTE)   # ahí entra una escena nueva: el fundido lo hace ella
def cuadro(n,red,grano=2.6):
    t=n/FPS;b=None
    for i,p in enumerate(PL):
        if p[1]-(0 if seco(p[1]) else H2)<=t<p[2]+(0 if seco(p[2]) else H2) or (i==0 and t<p[2]) or (i==len(PL)-1 and t>=p[1]):
            if b is None:b=del_plano(i,n);continue
            w=np.clip((t-(p[1]-H2))/(2*H2),0,1);w=w*w*(3-2*w)
            if w>0:b=b*(1-w)+del_plano(i,n)*w
    g=b@np.array((.299,.587,.114),np.float32);b=g[...,None]+(b-g[...,None])*.88;b=(b-118)*1.05+118;l=np.clip(g/255,0,1)[...,None];b=(b+np.array((5,1,-6))*l+np.array((-3,0,4))*(1-l)*.7)*VI
    if grano:
        r=np.random.default_rng(n);y,x=r.integers(0,64,2);b=b+RU[n%3][y:y+H,x:x+W]*grano*(.5+l*(1-l)*2)
    for i,L in enumerate(LET):
        if L[0]<=t<L[1]:b=pon(b,letrero(i),float(np.clip(min((t-L[0])/.4,(L[1]-t)/.4),0,1)))
    for q in BT[red]:
        if q<=t<q+4.6:b=pon(b,boton(t-q,red),1)
    f=min(1,(TOT-t)/.8,1);return np.clip(b*f,0,255).astype(np.uint8)
NT=48;NF=int(round(TOT*FPS))
def rango(k):return k*NF//NT,(k+1)*NF//NT
def trozo(k,red):
    a,b=rango(k);v=f"sal/{red}_{k:02d}.mp4";os.makedirs("sal",exist_ok=True)
    p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","24","-i","-","-c:v","libx264","-crf","19","-preset","veryfast","-threads","1","-pix_fmt","yuv420p",v+".tmp.mp4"],stdin=subprocess.PIPE)
    for n in range(a,b):p.stdin.write(cuadro(n,red).tobytes())
    p.stdin.close();p.wait();os.replace(v+".tmp.mp4",v)
def toca(k):a,b=rango(k);return any(q<b/FPS and q+4.6>a/FPS for r in BT.values() for q in r)
if __name__=="__main__":
    c=sys.argv[1]
    if c=="trozo":trozo(int(sys.argv[2]),sys.argv[3])
    if c=="lista":
        for k in range(NT):print(k,"yt")
        for k in range(NT):
            if toca(k):print(k,"sig")
    if c=="cuadro":
        for t in sys.argv[3:]:Image.fromarray(cuadro(int(float(t)*24),sys.argv[2])).save(f"hojas/q_{sys.argv[2]}_{t}.png")
    if c=="revisa":
        for i,p in enumerate(PL):
            if p[0]=="titulo":continue
            n0,m=mapa(i);v=np.diff(m)*24
            if np.percentile(v,5)<.62 or v.max()>2.6 or v.min()<.05:print(p[0],p[1],"habla" if p[4] else "","vel",v.min().round(2),np.median(v).round(2),v.max().round(2),"clip",m[0].round(2),m[-1].round(2))
