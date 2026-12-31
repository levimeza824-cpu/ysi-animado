# Lamento propio (musica_triste.py) + final con Jesus te habla B (ya pagada) + efectos sintetizados. python3 sonido.py salida.wav triste.wav
import numpy as np,subprocess,sys
R=48000;D=67.8;n=int(R*D);t=np.arange(n)/R;rg=np.random.default_rng(4)
M='/home/user/ysi-animado/CANAL_BIBLIA/_motor/musica/jesus_te_habla_B.mp3'
m=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',M,'-f','f32le','-ac','2','-ar',str(R),'-'],capture_output=True).stdout,np.float32).reshape(-1,2)
def env(p):x,y=zip(*p);return np.interp(t,x,y)[:,None]
# musica: triste desde 0.2 s; en 58.8 (nace el 2027) entra la parte fuerte
T0=[0,5,9.4,14,18.2,25.6,30.8,36.2,42.4,47.2,53.4,58.8]
TR=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',sys.argv[2],'-f','f32le','-ac','2','-ar',str(R),'-'],capture_output=True).stdout,np.float32).reshape(-1,2)
a=np.zeros((n,2));k=min(len(TR),n);a[:k]=TR[:k];b=np.zeros((n,2));i=int(55.0*R);b[i:]=m[int(62*R):int(62*R)+n-i]
mix=a*env([(0,.55),(18,.6),(30,.7),(46,.66),(48.5,.45),(52,.4),(54.6,0),(67.8,0)])+b*env([(0,0),(55,0),(55.6,1.25),(66,1.25),(67.8,0)])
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
for s0,e in [(0,5),(5,9.4)]:
    x=s0+.2
    while x<e:pon(paso(),x,.16,rg.uniform(-.4,.4));pon(paso(),x+.05,.1,rg.uniform(-.6,.6));x+=np.pi/6.2
pon(paso(1.6),6.8,.4)
for a0,b0,g in [(9.6,10.9,.16),(14.1,15.2,.12),(25.7,27.4,.16),(36.3,42.3,.16),(42.4,43.2,.14),(46,47,.12),(54,55.1,.18)]:
    x=a0
    while x<b0:pon(paso(),x,g);x+=np.pi/8
v=lp(rg.normal(size=n),520);v/=np.abs(v).max();mix+=(v*(.5+.5*np.sin(t*.7))*.05)[:,None]
# bufanda (tela)
pon(lp(rg.normal(size=int(1.0*R)),2600)*np.sin(np.pi*T(1.0))**2,31.8,.16);pon(brillo(1318),33.7,.05);pon(brillo(1760),33.85,.04)
# avion: turbina que sube, pasa y se aleja
d=8.4;x=T(d);rui=rg.normal(size=len(x));e=np.interp(x,[0,1.4,2.9,4.2,6.2,8.4],[0,.35,1,.6,.22,0]);gr=lp(rui,260)*3.2+lp(rui,1100)*.8;f0=np.interp(x,[0,1.8,3,8.4],[420,900,980,560]);si=np.sin(2*np.pi*np.cumsum(f0)/R)*.10+np.sin(2*np.pi*np.cumsum(f0*1.5)/R)*.05
pon((gr/np.abs(gr).max()+si)*e,46.6,.34)
pon(campana(196),51.6,.26);pon(campana(196),53.3,.26)
for j in range(20):pon(brillo(1046*2**([0,4,7,12,16,19][j%6]/12)),55.4+j*.06,.03,rg.uniform(-.7,.7))
def cohete(at,g=.3):
    x=T(.45);pon(np.sin(2*np.pi*(700*x+1300*x*x))*np.sin(np.pi*x/.45)*.12,at-.45,g,rg.uniform(-.6,.6))
    y=T(1.5);pon(lp(rg.normal(size=len(y)),300)*4*np.exp(-y*7)+np.where(rg.random(len(y))<.0025,rg.normal(size=len(y))*2.2,0)*np.exp(-y*2.2),at,g,rg.uniform(-.5,.5))
F=[.1,.5,1.1,1.7,2.1,2.7,3.3,3.9,4.4,4.9,5.5,6.1,6.7,7.3,7.8]
for f in F:
    if f+2.5<5.3:cohete(53.4+2.5+f,.22)
    if .2<f<8.6:cohete(58.6+f,.2)
x0=58.8+np.pi/5.2/2
while x0<67.3:pon(paso(1.3),x0,.2);x0+=np.pi/5.2
mix=np.tanh(mix*1.05);f=int(.7*R);mix[-f:]*=np.linspace(1,0,f)[:,None]
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(R),'-i','-','-af','loudnorm=I=-15:TP=-1.5:LRA=14','-ar','48000',sys.argv[1]],input=mix.astype(np.float32).tobytes())
