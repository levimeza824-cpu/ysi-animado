"""avance.py: une las escenas YA animadas (vid/<n>.mp4) con voz original alineada a la boca, efectos, música y subtítulos de 1 palabra -> out/avance.mp4
avance.py tiempos = solo imprime la alineación · avance.py foto t1 t2.. = cuadros sueltos"""
import sys,subprocess,functools,numpy as np,cv2
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw,ImageFont,ImageFilter
SR=48000; FPS=24; W,H=1080,1920; FB="../../../CANAL_HISTORIA/_fuentes/Montserrat-Black.ttf"
# plano: (n, [(seg de clip inicial, final, velocidad)])
P=[(4,[(0,2.08,1)]),(10,[(.45,5.1,1)]),(11,[(0,4.95,1)]),(13,[(.3,4.75,1)]),(14,[(0,2.3,.65)]),(17,[(0,2.35,.57),(2.35,7.95,1)])]
dur=lambda q: sum((b-a)/v for a,b,v in q)
INI={}; t=0
for n,q in P: INI[n]=t; t+=dur(q)
TOTAL=round(t*FPS)/FPS; N=int(TOTAL*SR)
def au(f,a=0,d=None): return np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-ss",str(a)]+(["-t",str(d)] if d else [])+["-i",f,"-ac","1","-ar",str(SR),"-f","f32le","-"]),np.float32).copy()
def clip_a_video(n,c):
    t=INI[n]
    for a,b,v in dict(P)[n]:
        if c<=b: return t+(c-a)/v
        t+=(b-a)/v
    return t
# frases: plano, archivo, inicio, fin, texto, y dónde buscar la boca (None,x = x segundos después de empezar el plano)
FR=[(4,"mateo",2.74,4.85,"¡No, no! ¡Hoy no!",.0),
(10,"linea/10",0,1.35,"¿Por qué, Señor?",(.4,1.2)),(10,"linea/10",1.4,3.25,"Entrené toda mi vida",(1.9,3.0)),
(11,"linea/11",0,1.98,"¡Te recé todas las noches!",(0,.5)),(11,"linea/11",2.0,3.38,"¿Dónde estabas?",(1.9,2.7)),
(13,"linea/13",0,.7,"¿Tú?",(.2,1.0)),(13,"linea/13",.75,2.69,"¿Por qué me quitaste mi sueño?",(1.1,2.2)),
(14,"jesus",6.55,9.7,"En el minuto diez, tu corazón se iba a parar",.12),
(17,"jesus",13.15,17.2,"Y cuando te desmayaste, ¿quién te trajo corriendo? Tu papá",.0),
(17,"linea/17",3.85,5.5,"Perdóname, hijo",(2.1,3.0)),(17,"linea/17",5.55,7.2,"Yo sí creo en ti",(3.9,5.2))]
from scipy.signal import butter,sosfilt
def env(x):
    x=sosfilt(butter(3,[200,3500],"band",fs=SR,output="sos"),x); k=480; x=x[:len(x)//k*k].reshape(-1,k); return np.log(np.sqrt((x**2).mean(1))+2e-3)
def alinea():
    o=[]
    for n,f,a,b,tx,d in FR:
        x=au(f"voice/{f}.mp3",a,b-a); act=np.where(env(x)>np.log(.02))[0]; i0,i1=act[0]/100,(act[-1]+1)/100
        if isinstance(d,tuple):
            e=env(x); c=env(au(f"vid/{n}.mp4")); best=(-9,0)
            for s in range(int(d[0]*100),min(int(d[1]*100),len(c)-len(e))+1):
                w=c[s:s+len(e)]; r=np.corrcoef(e,w)[0,1]; best=max(best,(r,s/100))
            at=clip_a_video(n,best[1]); print(n,tx,"correlacion %.2f clip %.2f video %.2f"%(*best,at))
        else: at=INI[n]+d-min(i0,.1)
        o.append((n,tx,x,at,at+i0,at+i1))
    return o
LI=alinea()
PAL=[]
for n,tx,_,_,a,b in LI:
    ws=tx.split(); p=np.array([len(w)+1.5+(2.5 if w[-1] in ",?!" else 0) for w in ws]); q=a+(b-a)*np.r_[0,np.cumsum(p)]/p.sum(); PAL+=[(w,q[i],q[i+1]) for i,w in enumerate(ws)]
PAL=[(w,s-.03,min(e+.12,PAL[i+1][1]-.03) if i+1<len(PAL) else e+.3) for i,(w,s,e) in enumerate(PAL)]
# ---- imagen
@functools.lru_cache(8)
def F(n):
    w,h=(704,1248) if n in (4,14) else (768,1344)
    return np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-i",f"vid/{n}.mp4","-pix_fmt","rgb24","-f","rawvideo","-"]),np.uint8).reshape(-1,h,w,3)
def cuadro(n,c):
    f=F(n); p=min(max(c*24,0),len(f)-1.001); k=int(p); r=p-k
    if r<.06: return f[k]
    if r>.94: return f[k+1]
    h,w=f.shape[1:3]; g=[cv2.resize(cv2.cvtColor(f[i],cv2.COLOR_RGB2GRAY),(w//2,h//2)) for i in (k,k+1)]; D=cv2.DISOpticalFlow_create(1); Y,X=np.mgrid[0:h,0:w].astype(np.float32)
    u,v=(cv2.resize(D.calc(a,b,None),(w,h))*2 for a,b in (g,g[::-1])); R=lambda im,g,s: cv2.remap(im,X+g[...,0]*s,Y+g[...,1]*s,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    return np.clip(R(f[k],u,-r)*(1-r)+R(f[k+1],v,-(1-r))*r,0,255).astype(np.uint8)
def grande(im,z=1.0):
    h,w=im.shape[:2]; s=max(W/w,H/h)*z; g=cv2.warpAffine(im,np.float32([[s,0,(W-w*s)/2],[0,s,(H-h*s)/2]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    return cv2.addWeighted(g,1.35,cv2.GaussianBlur(g,(0,0),1.6),-.35,0)
@functools.lru_cache(64)
def letra(x):
    size=128; f=ImageFont.truetype(FB,size)
    while f.getlength(x)>900: size-=3; f=ImageFont.truetype(FB,size)
    im=Image.new("RGBA",(W,240)); s=Image.new("RGBA",(W,240)); ImageDraw.Draw(s).text((W/2,128),x,font=f,anchor="mm",fill=(0,0,0,210),stroke_width=9,stroke_fill=(0,0,0,210)); ImageDraw.Draw(im).text((W/2,120),x,font=f,anchor="mm",fill="white",stroke_width=7,stroke_fill=(15,10,10)); return Image.alpha_composite(s.filter(ImageFilter.GaussianBlur(8)),im)
def pinta(t):
    n=[n for n,_ in P if INI[n]<=t+1e-6][-1]; x=t-INI[n]
    for a,b,v in dict(P)[n]:
        if x<=(b-a)/v+1e-6 or (a,b,v)==dict(P)[n][-1]: c=a+x*v; break
        x-=(b-a)/v
    im=Image.fromarray(grande(cuadro(n,min(c,b)),1+.012*(t-INI[n]))).convert("RGBA")
    for w,s,e in PAL:
        if s<=t<e:
            z=.8+.2*min(1,(t-s)/.09); l=letra(w); l=l if z>=1 else l.resize((int(W*z),int(240*z)),Image.BILINEAR); im.alpha_composite(l,((W-l.width)//2,1290-l.height//2))
    return im.convert("RGB")
# ---- sonido
def suena():
    V=np.zeros(N+SR); O=np.zeros(N+SR)
    def put(D,x,at,g=1,a=.01,b=.06):
        x=x.copy(); i,j=int(a*SR),int(b*SR); x[:i]*=np.linspace(0,1,i); x[-j:]*=np.linspace(1,0,j); k=int(at*SR); x=x[max(0,-k):len(D)-max(k,0)]; k=max(k,0); D[k:k+len(x)]+=x*g
    rms=lambda x: np.sqrt((x[np.abs(x)>.02]**2).mean()); pk=lambda x: x/np.abs(x).max()
    for n,tx,x,at,_,_ in LI: put(V,x,at,.12/rms(x))
    q=lambda f,a,d: (lambda x:x/np.sqrt((x**2).mean()))(au(f"sound/{f}.mp3",a,d))
    ev=lambda f: np.argmax(np.abs(pk(au(f"sound/{f}.mp3")))>.25)/SR
    put(O,q("pajaros",10,2.3),0,.010,.05,.3); put(O,pk(au("sound/caida.mp3",max(0,ev("caida")-.02),2.0)),.95,.6); put(O,pk(au("sound/pelota.mp3",max(0,ev("pelota")-.02),1.6)),.35,.35)
    ll=INI[14]-INI[10]; put(O,q("lluvia",8,ll+.5),INI[10]-.1,.030,.15,.5)
    put(O,pk(au("sound/trueno.mp3",0,9)),INI[10]-.1,.35,.05,2)
    put(O,q("estadio",30,2.0),INI[14]-.05,.05,.1,.5); put(O,pk(au("sound/asombro.mp3",max(0,ev("asombro")-.05),2)),INI[14]+1.9,.16)
    la=pk(au("sound/latido.mp3",5,4)); put(O,la,INI[14]+.2,.5,.1,.6)
    c=au("vid/17.mp4"); pasos=c[:int(2.3*SR)]; g=.05/np.sqrt((pasos**2).mean()); g=min(g,6)
    for k in range(5): put(O,pasos,INI[17]-.05+k*2.15,g*(.8 if k<2 else .45),.12,.15)
    for n in (10,11,13):   # sollozos propios del clip, despues de la frase
        f=max(e for m,_,_,_,_,e in LI if m==n); c=au(f"vid/{n}.mp4"); d=dict(P)[n][0][0]; s=c[int((f-INI[n]+d+.05)*SR):int(dict(P)[n][0][1]*SR)]; put(O,s,f+.05,1.1,.05,.1)
    m=au("../../_motor/musica/jesus_te_habla_B.mp3",17,TOTAL); mm=m/np.sqrt((m**2).mean()); tt=np.arange(len(mm))/SR; vol=np.interp(tt,[0,2,INI[10],INI[11],INI[13],INI[14],INI[17],INI[17]+4,TOTAL-1,TOTAL],[.02,.02,.022,.03,.026,.02,.032,.045,.04,0]); O[:len(mm)]+=mm*vol
    k=int(.2*SR); e=np.convolve(np.abs(V)[::48],np.ones(200)/200,"same").repeat(48)[:len(O)]; e=np.pad(e,(0,len(O)-len(e))); O*=1-.45*np.clip(e*18,0,1)
    x=(V+O)[:N].astype(np.float32); subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(SR),"-ac","1","-i","-","-af","loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000","-ac","2","sound/avance.wav"],input=x.tobytes(),check=True)
if __name__=="__main__":
    print("duracion",TOTAL,INI)
    if len(sys.argv)>1 and sys.argv[1]=="tiempos": sys.exit()
    if len(sys.argv)>1: [pinta(float(t)).save(f"/dev/shm/f_{float(t):05.2f}.jpg") for t in sys.argv[2:]]; sys.exit()
    import os; os.makedirs("out",exist_ok=True); suena()
    p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","24","-i","-","-i","sound/avance.wav","-c:v","libx264","-crf","21","-preset","veryfast","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","out/avance.mp4"],stdin=subprocess.PIPE)
    for n,_ in P: F(n)
    cv2.setNumThreads(1)
    with ThreadPoolExecutor(4) as ex:
        for im in ex.map(lambda k:pinta(k/FPS).tobytes(),range(int(round(TOTAL*FPS)))): p.stdin.write(im)
    p.stdin.close();p.wait()
