"""Sonido del short: sonido.py yt|sig -> corto/mix_<red>.wav (−15 LUFS). Voz y efectos salen de la película; la música es nueva y sigue sin cortes."""
import sys,subprocess,numpy as np;sys.path.insert(0,"corto");sys.path.insert(0,"../../../CANAL_HISTORIA/caso_premio_escondido")
from scipy.ndimage import maximum_filter1d,uniform_filter1d
from tramos import *;import rotulos as R,boton as B
sr=48000;red=sys.argv[1];n_=int(N/FPS*sr);V=np.zeros((n_,2));F=V.copy();M=V.copy();db=lambda x:10**(x/20)
Y=np.load("corto/p_yt.npz");G=np.load("corto/p_sig.npz")
def lee(f):return np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-i",f,"-ac","2","-ar",str(sr),"-f","f32le","-"]),np.float32).reshape(-1,2).astype(float)
def suma(D,x,at,fi,fo):
    x=x.copy();a,b=int(fi*sr),int(fo*sr);x[:a]*=np.sin(np.linspace(0,np.pi/2,a))[:,None];x[-b:]*=np.cos(np.linspace(0,np.pi/2,b))[:,None];i=int(at*sr)
    if i<0:x=x[-i:];i=0
    x=x[:len(D)-i];D[i:i+len(x)]+=x
for i,(a,b) in enumerate(SEG):
    Z=G if red=="sig" and i==4 else Y;d=(U[i][1]-U[i][0])/FPS;v,f=Z[f"V{i}"]/16384.,Z[f"F{i}"]/16384.;o=a-1-int((a-1)*sr)/sr
    suma(V,v[int(sr*.985):int((1+d+.03)*sr)],R.INI[i]-.015,.015,.045);suma(F,f[int(sr*.8):int((1+d+.3)*sr)]*(.6 if i==15 else 1),R.INI[i]-.2,.35,.5)
f=Y["F16"]/16384.;suma(F,f[int(.9*sr):int(8*sr)]*.55,R.T0-.1+1.0,1.0,3.0)
# cierre: la voz nueva, con el mismo volumen que el narrador de la película
c=lee("corto/cierre.mp3");rms=lambda x:np.percentile(np.sqrt(uniform_filter1d(x.mean(1)**2,int(.4*sr))),75)
a=int((R.INI[1]-0)*sr);ref=rms(V[int(R.at(3)*sr):int(R.at(4)*sr)]);c*=ref/rms(c[:int(13*sr)])
suma(V,c[:int(R.CORTE*sr)],R.T0,.005,.03)
if red=="yt":suma(V,c[int(R.CORTE*sr):int(17.865*sr)],R.T0+R.CORTE,.02,.03)
else:suma(V,c[int(17.865*sr):],R.T0+R.CORTE+17.865-R.S0,.005,.05)
for t in R.BOT[red][1:]:
    q=B.campana(sr)*.34;suma(F,np.c_[q,q],t,.001,.05)
S=R.at;MUS=[(0,S(1)+.6,"m2",52,-2),(S(1)-.4,S(4)+.8,"m4",8,3),(S(4)-.6,S(7)+.8,"m3",0,2),(S(7)-.5,S(11)+.8,"m2",6,0),(S(11)-.6,S(12)+1,"m4",50,2),(S(12)-.4,S(14)+.9,"m1",18,2),(S(14)-.4,R.T0+.8,"m4",62,3),(R.T0-.8,N/FPS,"m1",96,1)]
for a,b,p,d,g in MUS:
    x=lee(f"sound/mus_{p}.mp3")[int(d*sr):int((d+b-a)*sr)]
    if len(x)<(b-a)*sr-10:print("música corta",p,a,b,len(x)/sr)
    suma(M,x*db(g),a,.03 if a==0 else 1.0,1.0)
v=V.mean(1);env=np.sqrt(np.maximum(0,uniform_filter1d(v**2,int(.05*sr))));env=np.clip(env/np.percentile(env[env>1e-3],60),0,1)
q=env[::480];q=maximum_filter1d(q,45);q=uniform_filter1d(uniform_filter1d(q,30),20);duck=np.interp(np.arange(n_),np.arange(len(q))*480,q)
M*=db(-4.5)*(1-duck*(1-db(-11)))[:,None]*.9;F*=(1-duck*(1-db(-8)))[:,None]
x=V+M+F;t=int(.7*sr);x[-t:]*=np.linspace(1,0,t)[:,None]
def lufs(f):
    r=subprocess.run(["ffmpeg","-hide_banner","-i",f,"-af","ebur128=peak=true","-f","null","-"],capture_output=True,text=True).stderr;return float(r.split("Integrated loudness:")[1].split("I:")[1].split("LUFS")[0]),r.split("Peak:")[-1].strip()[:12]
o=f"corto/mix_{red}.wav";k=.4
for _ in range(3):
    subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(sr),"-ac","2","-i","-","-af","aresample=192000,alimiter=limit=0.75:attack=3:release=80:level=0,aresample=48000","-c:a","pcm_s16le",o],input=(x*k).astype(np.float32).tobytes(),check=True);l,p=lufs(o);k*=db(-15-l)
r=lambda z:20*np.log10(np.sqrt((z**2).mean())+1e-9)
print(red,l,"pico",p)
for a in range(0,int(N/FPS),10):s=slice(a*sr,(a+10)*sr);print(a,"v%.0f m%.0f f%.0f"%(r(V[s]*k),r(M[s]*k),r(F[s]*k)),end=" | ")
