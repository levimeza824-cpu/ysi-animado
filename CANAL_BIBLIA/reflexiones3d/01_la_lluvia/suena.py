"""suena.py <facebook|youtube>: voz + música propia + lluvia, trueno, olla, toldo, pájaros y risas reales -> sound/mix_<red>.wav (-14 LUFS)"""
import sys,json,re,subprocess,numpy as np
from scipy.signal import butter,sosfilt
from scipy.ndimage import uniform_filter1d as prom
sys.argv=[sys.argv[0],sys.argv[1]]; import arma,boton
RED=sys.argv[1]; SR=48000; T=arma.TOTAL; N=int(round(T*SR));  LT,LW=arma.LT,arma.LW
def au(f,a=0,d=None): return np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-ss",str(a)]+(["-t",str(d)] if d else [])+["-i",f,"-ac","2","-ar",str(SR),"-f","f32le","-"]),np.float32).reshape(-1,2).copy()
pk=lambda x,g: x/np.abs(x).max()*g
env=lambda p: np.interp(np.arange(N)/SR,*zip(*p))[:,None]
O=np.zeros((N,2)); V=np.zeros((N,2))
def put(D,x,at,g=1):
    i=int(at*SR); x=x[max(0,-i):N-max(i,0)]; i=max(i,0); D[i:i+len(x)]+=x*g
v=au("voice/voice_full48.wav")
def fade(x,a=.01,b=.03): n,m=int(a*SR),int(b*SR); x=x.copy(); x[:n]*=np.linspace(0,1,n)[:,None]; x[-m:]*=np.linspace(1,0,m)[:,None]; return x
rms=lambda x: np.sqrt((x[np.abs(x).max(1)>.02]**2).mean())
for l,(a,b) in LT.items():
    e=b+.18; x=v[int(a*SR):int(e*SR)]
    if l=="J5" and RED=="youtube":
        k=LW["J5"][-3][1]-.06; r=rms(x); y=au("voice/J.mp3",22.31,1.3); x=np.concatenate([fade(x[:int(k*SR)]),fade(y*(r/rms(y)),.01,.08)])
    x=x*((.135 if l=="R7" else .11)/rms(x))
    if l in ("R8","J6"):   # el susurro del abrazo: se igualan las palabras suaves
        k=int(.12*SR); e=np.sqrt(np.maximum(prom((x**2).mean(1).astype(np.float64),k),0))+1e-4; x=x*np.clip((.12/e)**.65,.6,2.6)[:,None]*np.clip(e/.01,0,1)[:,None]
    if l=="J5": q=int((LW["J5"][-3][1]-.06)*SR); x[q:]*=1.5   # la frase del boton, mas clara
    put(V,fade(x,.008,.06),a)
from scipy.signal import sosfiltfilt   # suaviza las "s" filosas: la banda aguda de la voz no pasa de un nivel
ag=sosfiltfilt(butter(4,4800,"high",fs=SR,output="sos"),V,axis=0); ea=np.sqrt(np.maximum(prom((ag**2).mean(1),int(.006*SR)),0))+1e-6
V-=ag*(1-prom(np.minimum(1,.034/ea),int(.004*SR)))[:,None]
mus=lambda a,d: au("../../_motor/musica/jesus_te_habla_B.mp3",a,d)
def trozo(at,a,p):   # música desde el segundo a, entra en at, con volumen p
    d=p[-1][0]-at; m=np.zeros((N,2)); put(m,mus(a,d),at); return m*env([(0,0)]+p+[(T,p[-1][1])] if p[-1][0]<T else [(0,0)]+p)
O+=trozo(0,22,[(0.01,.55),(6.2,.5),(7.1,0)])
O+=trozo(16.8,40,[(16.8,0),(18.5,.5),(22.8,.6),(23.4,.95),(27.6,.95),(28.6,.55),(39,.55),(44.2,.7),(45.3,0)])
O+=trozo(46.1,62,[(46.1,0),(46.9,1.1),(50.6,1.05),(51.4,.62),(55.4,.65),(56.8,1.1),(61.6,1.15),(63,.5),(68,.5),(69,.42),(T-1.2,.45),(T,0)])
ll=au("sound/lluvia.mp3",5,45); L=np.zeros((N,2)); put(L,ll/ np.sqrt((ll**2).mean())*.06,6.7); O+=L*env([(0,0),(6.75,0),(7.05,1.5),(9.6,1.2),(12,1.0),(14,.8),(17,.55),(23,.6),(28,.5),(43,.42),(45.2,.42),(46.5,.38),(48.3,.3),(51,0),(T,0)])
tr=au("sound/trueno.mp3"); put(O,pk(tr,.85),6.98); 
n=np.arange(int(len(tr)*1.35))/1.35; lento=np.stack([np.interp(n,np.arange(len(tr)),tr[:,c]) for c in (0,1)],1); put(O,pk(sosfilt(butter(2,900,"low",fs=SR,output="sos"),lento,axis=0),.5),12.18)
t=np.arange(int(2.2*SR))/SR; boom=(np.sin(2*np.pi*(46*t+1.6*(1-np.exp(-t*9))))*np.exp(-t*2.8))[:,None].repeat(2,1)
put(O,boom,0,.32); put(O,boom,45.95,.22)
to=au("sound/toldo.mp3",1,4.2); put(O,pk(fade(to,.1,.6),.42),6.95)
put(O,pk(au("sound/ollas.mp3"),.55),12.1); put(O,pk(au("sound/monedas.mp3"),.2),12.6)
pa=au("sound/pajaros.mp3",20,22); put(O,pk(fade(pa,1,1.5),.08),50.9); ri=au("sound/risas.mp3",2,7.5); put(O,pk(fade(ri,.8,2),.05),68.7)
c=boton.campana(SR); put(O,np.stack([c,c],1),arma.S0,.13); s=boton.campana(SR)[int(1.66*SR):int(3.2*SR)]; put(O,np.stack([s,s],1),31.25,.10)
# la música y los ambientes bajan un poco cuando alguien habla
e=np.abs(V).max(1); k=int(.18*SR); e=prom((e>.03).astype(np.float64),k); O*=(1-.5*np.clip(e*1.6,0,1))[:,None]
g=np.ones(N)   # cada frase queda al menos 11-12 dB sobre música y ambiente
for l,(a,b) in LT.items():
    i,j=int(a*SR),int(b*SR); d=20*np.log10(np.sqrt((V[i:j]**2).mean()/(O[i:j]**2).mean())); q=min(1,10**((d-(17 if l in ("R8","J6") else 12))/20)); m=np.ones(N); m[max(0,i-int(.12*SR)):j+int(.1*SR)]=q; g=np.minimum(g,m)
k=int(.22*SR); O*=prom(g,k)[:,None]
for l,(a,b) in LT.items():
    i,j=int(a*SR),int(b*SR); print(l,'voz sobre fondo %.0f dB'%(20*np.log10(np.sqrt((V[i:j]**2).mean()/(O[i:j]**2).mean()))),end=' · ')
x=(V*1.0+O).astype(np.float32); f=f"sound/mix_{RED}.wav"
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(SR),"-ac","2","-i","-","-af","alimiter=limit=0.9:level=0","-ar",str(SR),"sound/_t_"+RED+".wav"],input=x.tobytes(),check=True)
j=subprocess.run(["ffmpeg","-i","sound/_t_"+RED+".wav","-af","ebur128","-f","null","-"],capture_output=True,text=True).stderr; I=float(re.findall(r"I:\s+(-?[\d.]+) LUFS",j)[-1])
subprocess.run(["ffmpeg","-v","error","-y","-i","sound/_t_"+RED+".wav","-af",f"volume={-14.3-I}dB,alimiter=limit=0.84:level=0","-c:a","pcm_s16le",f],check=True)
j=subprocess.run(["ffmpeg","-i",f,"-af","ebur128=peak=true","-f","null","-"],capture_output=True,text=True).stderr; print(RED,I,re.findall(r"(?:I|LRA|Peak):\s+-?[\d.]+ \S+",j)[-3:])
