# Prueba sin creditos: musica propia ya pagada (Jesus te habla B) + efectos sintetizados. python3 sonido.py salida.wav
import numpy as np,subprocess,sys
R=48000;D=44.04;n=int(R*D);t=np.arange(n)/R;rg=np.random.default_rng(4)
M='/home/user/ysi-animado/CANAL_BIBLIA/_motor/musica/jesus_te_habla_B.mp3'
m=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',M,'-f','f32le','-ac','2','-ar',str(R),'-'],capture_output=True).stdout,np.float32).reshape(-1,2)
def env(p):x,y=zip(*p);return np.interp(t,x,y)[:,None]
a=np.zeros((n,2));k=int(29.5*R);a[:k]=m[int(.2*R):int(.2*R)+k];b=np.zeros((n,2));i=int(28.4*R);b[i:]=m[int(41.9*R):int(41.9*R)+n-i]
mix=a*env([(0,2.6),(12,2.5),(22,2.1),(26,1.7),(27.6,.5),(28.8,0),(43.5,0)])+b*env([(0,0),(28.4,0),(29.6,.9),(30.3,0),(43.5,0)])
def pon(s,at,g,p=0):
    j=int(at*R);s=s[:max(0,n-j)];mix[j:j+len(s),0]+=s*g*(1-max(0,p));mix[j:j+len(s),1]+=s*g*(1+min(0,p))
def lp(x,f):
    F=np.fft.rfft(x);q=np.fft.rfftfreq(len(x),1/R);return np.fft.irfft(F/(1+(q/f)**4),len(x))
def T(d):return np.arange(int(d*R))/R
def paso(g=1):
    x=T(.22);return (lp(rg.normal(size=len(x)),420)*3+np.sin(2*np.pi*62*x)*.7)*np.exp(-x*26)*g
def campana(f,d=5):
    x=T(d);return sum(a*np.sin(2*np.pi*f*r*x)*np.exp(-x*c) for r,a,c in [(.5,.5,.6),(1,1,.9),(1.19,.6,1.2),(1.5,.35,1.5),(2,.5,1.7),(2.74,.25,2.6),(4.1,.12,4)])*(1-np.exp(-x*900))
def brillo(f,d=1.4):x=T(d);return (np.sin(2*np.pi*f*x)+.4*np.sin(2*np.pi*f*2.76*x))*np.exp(-x*4)*(1-np.exp(-x*400))
# pasos del cortejo (cada paso = pi/6.2 s), tropiezo, viento
for s,e in [(0,4.2),(4.2,8.2)]:
    x=s+.2
    while x<e:pon(paso(),x,.16,rg.uniform(-.4,.4));pon(paso(),x+.05,.1,rg.uniform(-.6,.6));x+=np.pi/6.2
pon(paso(1.6),6.05,.4);pon(lp(rg.normal(size=int(.5*R)),900)*np.exp(-T(.5)*9),6.0,.25)
v=lp(rg.normal(size=n),520);v/=np.abs(v).max();mix+=(v*(.5+.5*np.sin(t*.7))*.05)[:,None]
# se vuelve luz: brillitos que suben
for j in range(34):pon(brillo(900*2**(rg.choice([0,2,4,7,9,12,14])/12)*(1+(j>17))),23.2+j*.115+rg.uniform(0,.05),.02+.012*rg.random(),rg.uniform(-.7,.7))
for j,x in enumerate((26.0,28.0)):pon(campana(196),x,.26)
# nace el 2027
for j in range(18):pon(brillo(1046*2**([0,4,7,12,16,19][j%6]/12)),28.7+j*.075,.028,rg.uniform(-.7,.7))
x=T(.35);pon(np.sin(2*np.pi*(260*x+900*x*x))*np.exp(-x*7),29.9,.2)
# fiesta: pista propia (Fa mayor, 120) desde que abre los ojos el 2027
G={'__name__':'m'};q=open('/home/user/ysi-animado/CANAL_JOVENES/protege-tu-luz/sonido.py').read();exec(q[:q.index('# ---- Mi menor')],G)
kick,palma,plato,pad,caja,bajo,cen=[G[z] for z in('kick','palma','plato','pad','caja','bajo','cencerro')]
T0=30.05;AC=[([53,57,60,65],29),([52,55,60,64],36),([53,57,62,65],38),([53,58,62,65],34)]
ME=[(0,77),(.5,81),(1,84),(1.5,84),(2,86),(3,84),(4,79),(4.5,81),(5,84),(6,79),(7,76),(8,77),(8.5,81),(9,84),(9.5,84),(10,89),(11,86),(12,86),(12.5,84),(13,82),(14,81),(15,79)]
mix[:]*=np.where(t<T0,1,1)[:,None]
for c in range(7):
    ac,ba=AC[c%4];x=T0+c*2;pon(pad(ac,2.1,2600),x,.62)
    for j in range(8):pon(caja(ac[j%4]+12,.7),x+j*.25,.12,.4*(-1)**j)
    for j in range(4):
        pon(kick(.4),x+j*.5,.62);pon(plato(),x+j*.5+.25,.16,.2)
        if j%2:pon(palma(),x+j*.5,.5)
    for j in(0,1.5,2,3):pon(bajo(ba+12 if ba<33 else ba,.4),x+j*.5,.34)
for v in range(2):
    for b,z in ME:pon(caja(z,1.1),T0+v*8+b*.5,.34);pon(caja(z+12,.6),T0+v*8+b*.5,.1,-.3)
# cohetes: silbido, golpe y chisporroteo a la hora de cada estallido
for x in [28.29+1.75+k*.5 for k in range(12)]+[36.54+.2+k*.55 for k in range(12)]:
    z=T(.9);p=rg.uniform(-.6,.6);pon((lp(rg.normal(size=len(z)),240)*4+np.sin(2*np.pi*70*z)*.5)*np.exp(-z*8),x,.3,p)
    h=rg.normal(size=len(z));h=h-lp(h,2500);pon(h*np.exp(-z*4)*(rg.random(len(z))>.985)*3,x+.12,.12,-p)
for x in np.arange(36.54,43.6,np.pi/5.2):pon(paso(1.1),x,.14)
mix*=np.interp(t,[29.9,30.05],[1,.66])[:,None];mix=np.tanh(mix*1.05);f=int(.8*R);mix[-f:]*=np.linspace(1,0,f)[:,None]
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(R),'-i','-','-af','loudnorm=I=-15:TP=-1.5:LRA=14','-ar','48000',sys.argv[1]],input=mix.astype(np.float32).tobytes())
