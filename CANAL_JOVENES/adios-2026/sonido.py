# Prueba sin creditos: musica propia ya pagada (Jesus te habla B) + efectos sintetizados. python3 sonido.py salida.wav
import numpy as np,subprocess,sys
R=48000;D=48.875;n=int(R*D);t=np.arange(n)/R;rg=np.random.default_rng(4)
M='/home/user/ysi-animado/CANAL_BIBLIA/_motor/musica/jesus_te_habla_B.mp3'
m=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',M,'-f','f32le','-ac','2','-ar',str(R),'-'],capture_output=True).stdout,np.float32).reshape(-1,2)
def env(p):x,y=zip(*p);return np.interp(t,x,y)[:,None]
a=np.zeros((n,2));k=int(28.4*R);a[:k]=m[int(.2*R):int(.2*R)+k];b=np.zeros((n,2));i=int(28.4*R);b[i:]=m[int(41.9*R):int(41.9*R)+n-i]
mix=a*env([(0,2.6),(12,2.5),(22,2.1),(25,1.7),(26.6,.6),(27.8,0),(48,0)])+b*env([(0,0),(48,0)])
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
for j in range(34):pon(brillo(900*2**(rg.choice([0,2,4,7,9,12,14])/12)*(1+(j>17))),22.2+j*.115+rg.uniform(0,.05),.02+.012*rg.random(),rg.uniform(-.7,.7))
for j,x in enumerate((25.0,)):pon(campana(196),x,.26)
# nace el 2027
for j in range(18):pon(brillo(1046*2**([0,4,7,12,16,19][j%6]/12)),30.2+j*.075,.028,rg.uniform(-.7,.7))
x=T(.35);pon(np.sin(2*np.pi*(260*x+900*x*x))*np.exp(-x*7),30.05,.1)
# fiesta: orquesta calida ya pagada (jose2_calida, Re mayor); un acento de la pista cae justo cuando el 2027 sonrie
J='/home/user/ysi-animado/CANAL_BIBLIA/_motor/musica/jose2_calida.mp3'
o=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss','120','-i',J,'-f','f32le','-ac','2','-ar',str(R),'-'],capture_output=True).stdout,np.float32).reshape(-1,2)
h=480;En=np.array([np.sqrt((np.diff(o[k:k+h].mean(1))**2).mean()) for k in range(0,len(o)-h,h)]);du=En[8:]-np.array([En[k:k+8].mean() for k in range(len(En)-8)])
T0=30.29;z0,z1=int(6*R/h),int(16*R/h);k0=(z0+int(np.argmax(du[z0:z1]))+8)*h;print('acento en',round(120+k0/R,2))
i0=int(27.35*R);a0=k0-int((T0-27.35)*R);seg=o[a0:a0+n-i0];mix[i0:i0+len(seg)]+=seg*np.interp(t[i0:i0+len(seg)],[27.35,28.2,29.9,30.29,31.4,32.2,35.2,35.75,48,48.8],[0,.95,1.05,1.6,1.4,.85,1.0,1.75,1.75,1.5])[:,None]
# cohetes: silbido, golpe y chisporroteo a la hora de cada estallido
for x in [33.12+2.45+k*.42 for k in range(13)]+[41.375+.2+k*.55 for k in range(13)]:
    z=T(.9);p=rg.uniform(-.6,.6);pon((lp(rg.normal(size=len(z)),240)*4+np.sin(2*np.pi*70*z)*.5)*np.exp(-z*8),x,.2,p)
    h=rg.normal(size=len(z));h=h-lp(h,2500);pon(h*np.exp(-z*4)*(rg.random(len(z))>.985)*3,x+.12,.08,-p)
for x in np.arange(41.375,48.4,np.pi/5.2):pon(paso(1.1),x,.14)

for x in np.arange(27.35,29.6,np.pi/7.6):pon(paso(.9),x,.16,.3)
for j in range(8):pon(brillo(1318*2**([0,4,7,12][j%4]/12)),33.9+j*.09,.02,rg.uniform(-.5,.5))
mix=np.tanh(mix*1.05);f=int(.8*R);mix[-f:]*=np.linspace(1,0,f)[:,None]
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(R),'-i','-','-af','loudnorm=I=-15:TP=-1.5:LRA=14','-ar','48000',sys.argv[1]],input=mix.astype(np.float32).tobytes())
