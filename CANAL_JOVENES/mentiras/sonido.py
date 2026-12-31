# voz + musica propia (hecha con codigo) + efectos reales. python sonido.py carpeta_efectos salida.wav
import numpy as np,subprocess,sys;sys.path.insert(0,'../../_kit/motor_sonido')
import instruments as I
FX,OUT=sys.argv[1:3];R=48000;D=77.667;n=int(R*D);t=np.arange(n)/R;rg=np.random.default_rng(7);mus=np.zeros((n,2));efe=np.zeros((n,2))
def lee(f):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ac','1','-ar',str(R),'-'],capture_output=True).stdout,np.float32).astype(float)
def pon(b,s,at,g,p=0):
    s=np.asarray(s);s=s.T if s.ndim==2 and s.shape[0]==2 else s;j=int(at*R)
    if j<0 or j>=n:return
    s=s[:n-j];s=np.c_[s*(1-max(0,p)),s*(1+min(0,p))] if s.ndim==1 else s;b[j:j+len(s)]+=s*g
def lp(x,f):F=np.fft.rfft(x);q=np.fft.rfftfreq(len(x),1/R);return np.fft.irfft(F/(1+(q/f)**4),len(x))
def T(d):return np.arange(int(d*R))/R
m=I.m2f
# ---------- musica ----------
def comica(a,b,ac,bpm=126,nivel=1,mel=True):   # pizzicato: bajo, acorde a contratiempo y melodia de cajita
    q=60/bpm;k=0
    while a+k*q/2<b-.03:
        at=a+k*q/2;c=ac[(k//8)%len(ac)];s=k%8;v=1-.12*(s%4!=0)
        if s in(0,4):pon(mus,I.pluck(m(c[0]-12 if s==0 else c[0]-5),.9,rg,.7,.35),at,.34*nivel*v,-.1)
        if s in(2,6):
            for h in c[1:]:pon(mus,I.pluck(m(h),.6,rg,.4,.6),at,.13*nivel,.25)
        if s in(2,6):pon(mus,I.brush(.5,rg,.18),at,.1*nivel,.3)
        if mel:
            x=[c[3]+12,None,c[2]+12,c[1]+12,None,c[2]+12,c[3]+12,None][s] if (k//8)%2==0 else [c[1]+12,c[2]+12,None,c[3]+12,c[2]+12,None,c[1]+12,None][s]
            if x:pon(mus,I.musicbox(m(x),.6,rg,.9),at,.15*nivel,-.3)
        k+=1
C=(48,64,67,72);A7=(45,61,64,67);Dm=(50,65,69,74);G=(43,59,62,65);F=(41,60,65,69);Am=(45,60,64,69);E=(40,59,64,68)
comica(.05,1.85,[C,G],nivel=.8);comica(1.92,6.4,[C,A7,Dm,G]);comica(6.56,14.3,[C,A7,Dm,G]);comica(14.42,21.3,[F,C,A7,G])      # se calla cuando la silla se rinde
comica(22.06,28.45,[Am,E,F,G],116);comica(30.75,32.3,[C,G],nivel=.8)
for a,b,c in [(32.6,35.3,(45,51,57,60)),(35.5,40.5,(45,57,64,71)),(40.5,42.4,(53,60,65,69))]:pon(mus,I.pad([m(x) for x in c],b-a,.5,rg,.3,.4),a,.05)
for j,x in enumerate(np.arange(35.54,40.3,.476)):pon(mus,I.vibes(m([69,76,81,76,72,76,83,76,69,76,81,76][j%12]),.5,rg),x,.16,.3*(-1)**j)
pon(mus,I.pad([m(x) for x in(48,55,64,72)],2.5,.6,rg,.15,.5),42.55,.075)                                                      # gran plan: fanfarria
for x,k in[(42.55,67),(42.8,67),(43.05,72),(43.55,76),(44.05,79)]:pon(mus,I.brass(m(k-12),.4 if k<79 else .9,.7,rg,'horn' if False else 'tuba'),x,.12)
q=60/140/2;k=0                                                                                                                  # camion: ostinato que sube
while 45.95+k*q<58.0:
    at=45.95+k*q;u=(at-45.95)/12;b=[45,45,48,45,44,44,47,44][(k//8)%8]
    if not 50.42<at<51.62:
        pon(mus,I.pluck(m(b-(12 if k%8 in(0,3,6) else 0)),.9,rg,.35,.75),at,(.2+.16*u)*(1 if k%2==0 else .7),.15*(-1)**k)
        if k%4==0:x=T(.3);pon(mus,np.sin(2*np.pi*(52*x+9*(1-np.exp(-x*40))/4))*np.exp(-x*13),at,.32+.2*u)
        if k%2:pon(mus,I.brush(.6,rg,.12),at,.07+.07*u,.3)
    k+=1
for a,b,c in[(46,50.4,(45,52,57,60)),(51.6,54,(45,52,57,60)),(54,56.4,(44,52,59,64)),(56.4,57.95,(44,56,62,65))]:pon(mus,I.pad([m(x) for x in c],b-a,.7,rg,.2,.1),a,.05+.012*(a>51))
for a,b,c in[(59.9,63.4,(41,57,60,64)),(63.4,65.75,(38,57,60,65)),(65.8,69.4,(48,55,64,67)),(69.4,73.6,(41,57,60,67))]:pon(mus,I.pad([m(x) for x in c],b-a,.6,rg,.6,.7),a,.055)
for j,x in enumerate(np.arange(65.9,73.5,.4)):pon(mus,I.vibes(m([60,64,67,72,67,64,60,65,69,72,76,72,69,72,76,77,79,81,84][j]),.6,rg),x,.15,.35*(-1)**j)
comica(74.26,77.0,[C,A7,Dm,G],138,.95);pon(mus,I.pluck(m(36),1,rg,.8,.5),77.08,.4);pon(mus,I.musicbox(m(84),.7,rg,1),77.08,.2)
# ---------- efectos ----------
f={x:lee(f'{FX}/{x}.mp3') for x in'silla choque bocina golpe silbato roca hojas camion magia'.split()}
f={k:v/np.abs(v).max() for k,v in f.items()}
def tr(k,a,b,fo=.12):s=f[k][int(a*R):int(b*R)].copy();z=int(min(fo*R,len(s)//2));s[-z:]*=np.linspace(1,0,z);y=min(96,len(s));s[:y]*=np.linspace(0,1,y);return s
def grave(g=1,d=.9):x=T(d);return np.sin(2*np.pi*(38*x+14*(1-np.exp(-x*16))/3))*np.exp(-x*5.5)*g
def kilo(at,g=.24):x=T(.16);pon(efe,np.sin(2*np.pi*(300*x+1500*x*x))*np.exp(-x*17),at,g);pon(efe,grave(.7,.3),at+.07,g)
def aire(at,d,g,p=0):x=T(d);h=rg.normal(size=len(x));pon(efe,(lp(h,2600)-lp(h,350))*np.sin(np.pi*x/d)**2,at,g,p)
def crece(at,d,g):x=T(d);h=rg.normal(size=len(x));pon(efe,(lp(h,3200)-lp(h,300))*(x/d)**2.6,at-d,g)
g0=tr('golpe',0,.9)
pon(efe,tr('choque',0,.7),0,.4);pon(efe,grave(),0,.45)                      # segundo 0: el choque
for x in(2.1,10.18,13.46,17.9):kilo(x)
for x in(9.62,12.62):aire(x,.22,.12)
pon(efe,tr('silla',0,1.0),21.42,.5);pon(efe,g0,21.5,.55);pon(efe,grave(),21.5,.4)
for x in np.arange(22.02,24.7,np.pi/7.4):pon(efe,g0,x+.12,.26);pon(efe,grave(.7,.5),x+.12,.26)
pon(efe,I.pluck(m(33),1,rg,.1) if 0 else grave(.8,.7),25.45,.4);x=T(1.1);pon(efe,lp(np.sign(np.sin(2*np.pi*np.cumsum(95+55*x+9*np.sin(38*x))/R)),1300)*np.sin(np.pi*x/1.1)*(.6+.4*np.sin(61*x)),25.35,.07,.2)  # el bus rechina
aire(28.95,.4,.2);pon(efe,tr('silbato',0,2.2),29.32,.34);pon(efe,g0,29.22,.55);pon(efe,grave(),29.22,.4)
pon(efe,tr('hojas',.8,1.35),30.58,.3);pon(efe,tr('hojas',.8,1.3),30.92,.2,.3)
kilo(32.62,.36);crece(34.86,1.6,.1);pon(efe,tr('roca',0,1.2),34.86,.85);pon(efe,grave(1.2),34.86,.6)
for x,d in((37.0,.7),(38.7,.8)):                                             # tiza
    for j in range(5):aire(x+j*.13,.1,.07,.2)
x=T(.4);pon(efe,np.sin(2*np.pi*(420*x+500*x*x))*np.exp(-x*8),41.7,.16)
c=f['camion'];a=int(6.6*R);s=c[a:a+int(4.6*R)]*np.interp(np.arange(int(4.6*R))/R,[0,3,4,4.4,4.6],[3.2,2.4,1.4,1,0]);pon(efe,s,46.72-.6,.5)
pon(efe,tr('bocina',0,1.0),47.34,.12);pon(efe,tr('bocina',0,.8),49.2,.2)
x=T(1.0);pon(efe,(lp(rg.normal(size=len(x)),5200)-lp(rg.normal(size=len(x)),2600))*np.sin(np.pi*x)**.5*(.6+.4*np.sign(np.sin(2*np.pi*23*x))),48.24,.1)
aire(50.42,.75,.24);pon(efe,g0,51.15,.6);pon(efe,grave(),51.15,.45)
for x,h in((53.45,.8),(54.35,.95),(55.75,1.1)):kilo(x,.3*h);pon(efe,tr('roca',0,.6),x+.08,.35*h);pon(efe,grave(h),x+.08,.35)
crece(58.04,2.4,.2);pon(efe,tr('camion',9.4,10.5,.05),56.95,.5)
pon(efe,tr('choque',0,1.0),58.06,1.0);pon(efe,tr('choque',5.15,6.2),58.1,.75);pon(efe,grave(1.4,1.4),58.06,.85);pon(efe,tr('choque',2.3,4.2),58.75,.2,.3)
pon(efe,tr('magia',0,3.4,.8),69.75,.26);x=T(3.3);pon(efe,np.sin(2*np.pi*np.cumsum(330*2**(x/3.3*1.6))/R)*np.sin(np.pi*x/3.3)**2*.6,70.2,.05)
aire(74.1,1.1,.16);pon(efe,tr('silbato',0,2.2),75.0,.2)
# ---------- mezcla: la musica baja sola cuando hay voz ----------
v=lee('voz/voz.wav');v=np.r_[v,np.zeros(max(0,n-len(v)))][:n]
h=480;e=np.array([np.sqrt((v[i:i+h]**2).mean()) for i in range(0,n,h)]);e=np.convolve(e,np.ones(30)/30,'same');dk=1-.5*np.clip(e/.06,0,1)
du=np.interp(np.arange(n),np.arange(len(dk))*h,dk)[:,None]
mus/=np.sqrt((mus**2).mean())/.075;mix=v[:,None]*.95+mus*du*1.0+efe*(.55+.45*du)
mix=np.tanh(mix*1.05);z=int(.25*R);mix[-z:]*=np.linspace(1,0,z)[:,None]
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(R),'-i','-','-af','loudnorm=I=-14.5:TP=-1.5:LRA=12','-ar','48000',OUT],input=mix.astype(np.float32).tobytes())
for a,b in((2,21),(22,34),(46,58),(60,73)):
    i,j=int(a*R),int(b*R);r=lambda x:20*np.log10(np.sqrt((x[i:j]**2).mean())+1e-9);print(a,b,'voz %.1f musica %.1f efectos %.1f'%(r(v*.95),r((mus*du).mean(1)),r(efe.mean(1))))
