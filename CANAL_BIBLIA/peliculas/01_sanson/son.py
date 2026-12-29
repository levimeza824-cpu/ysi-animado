"""Sonido de la película: voz + 4 músicas por partes + efectos reales. son.py yt|sig -> sound/mix_<red>.wav (−15 LUFS)"""
import sys,json,subprocess,wave,os,numpy as np
from scipy.signal import fftconvolve,butter,sosfiltfilt
from scipy.ndimage import maximum_filter1d,uniform_filter1d
sr=48000;red=sys.argv[1];TOT=json.load(open("voice/total.json"));N=int(TOT*sr)
def lee(f):return np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-i",f,"-ac","2","-ar",str(sr),"-f","f32le","-"]),np.float32).reshape(-1,2).copy()
v=lee("voice/voice_%s48.wav"%("full" if red=="yt" else "sig"))[:N].mean(1);v=np.pad(v,(0,N-len(v)))
# escena añadida de los ojos: todo lo que viene después de CT se corre D segundos
C0,C1,NI=10878,10885,540;CT=C0/24;D=(NI-(C1-C0))/24;S=lambda t:t if t<CT else t+D
def busca(f,a,b,rms):
    y=lee("voice/"+f)[int(a*sr):int(b*sr)].mean(1).copy();q=int(.03*sr);y[:q]*=np.linspace(0,1,q);y[-q:]*=np.linspace(1,0,q);e=np.sqrt(uniform_filter1d(y**2,int(.4*sr)));return y/np.percentile(e,85)*rms
_e=np.sqrt(uniform_filter1d(v**2,int(.4*sr)));_r=np.percentile(_e[_e>.01],70);v=np.r_[v[:int(CT*sr)],np.zeros(int(round(D*sr)),v.dtype),v[int(CT*sr):]];TOT+=D;N=int(TOT*sr);v=np.pad(v,(0,max(0,N-len(v))))[:N]
VO=np.zeros(N)
for f,a,b,at,g in(("ojos_n.mp3",0,9.35,.55,1),("ojos_n.mp3",9.7,11.39,16.75,1),("ojos_p.mp3",.1,4.1,10.45,1.05),("ojos_s.mp3",.1,2.12,14.7,.9),("ojos_s.mp3",2.2,4.08,18.45,1.25),("ojos_s.mp3",4.08,5.5,20.4,.4)):
    y=busca(f,a,b,_r*g);i=int((CT+at)*sr);v[i:i+len(y)]+=y
    if f=="ojos_s.mp3":VO[i:i+len(y)]+=y
# eco: el ángel muy amplio, la cárcel y el templo un poco
rng=np.random.default_rng(5)
def ir(d,k):
    n=int(d*sr);h=rng.normal(0,1,(n,2))*np.exp(-np.arange(n)/sr*k)[:,None];h=np.c_[sosfiltfilt(butter(2,[180,4200],"band",fs=sr,output="sos"),h,axis=0)];return h/np.sqrt((h**2).sum(0))
LI={a:(S(b),S(c)) for a,b,c in json.load(open("voice/lineas.json"))};V=np.c_[v,v]
for ls,d,k,g in((("A1","A2"),2.6,1.9,.55),(("S17","P7","S20"),1.6,3.4,.22),(("P1","P8","S21"),1.5,3.6,.2)):
    h=ir(d,k)
    for l in ls:
        a,b=(int(x*sr) for x in LI[l]);x=v[a:b];w=np.c_[fftconvolve(x,h[:,0]),fftconvolve(x,h[:,1])][:N-a];V[a:a+len(w)]+=w*g
h=ir(2.2,2.4);V+=np.c_[fftconvolve(VO,h[:,0]),fftconvolve(VO,h[:,1])][:N]*.4
env=np.sqrt(np.maximum(0,uniform_filter1d(v**2,int(.05*sr))));env=np.clip(env/np.percentile(env[env>1e-3],60),0,1)
q=env[::480];q=maximum_filter1d(q,45);q=uniform_filter1d(uniform_filter1d(q,30),20);duck=np.interp(np.arange(N),np.arange(len(q))*480,q)
db=lambda x:10**(x/20)
MU={n:lee(f"sound/mus_{n}.mp3") for n in("m1","m2","m3","m4")};M=np.zeros((N,2),np.float32)
#      ini   fin   pista desde  dB
MUS=[(0,31.6,"m2",52,-3),(31.0,38.6,"m1",74,0),(37.6,134.5,"m1",5,2),(133.4,147.5,"m2",28,0),(146,163,"m1",40,0),(161.8,188.5,"m1",84,-3),(186.8,236.5,"m3",6,1),(235,251.8,"m4",8,4),(250.8,306,"m2",22,-1),(304,317.5,"m4",4,5),
(316,347,"m2",60,-2),(345.4,394,"m3",0,2),(392.6,453,"m3",46,0),(454.2,490.5,"m4",10,3),(488.8,521.6,"m2",6,-1),(520.4,552.5,"m4",50,1),(550,609,"m1",18,2),(607.2,TOT-D,"m1",96,-1)]
MUS=[(S(a),S(b),p,d,g) for a,b,p,d,g in MUS]+[(CT-1.6,CT+23.4,"m4",50,2)]
for a,b,p,d,g in MUS:
    n=int((b-a)*sr);x=MU[p][int(d*sr):int(d*sr)+n];n=len(x);e=np.ones(n);f=int(1.5*sr) if a>0 else int(.05*sr);e[:f]=np.sin(np.linspace(0,np.pi/2,f));f=int(1.6*sr);e[-f:]*=np.cos(np.linspace(0,np.pi/2,f));i=int(a*sr);M[i:i+n]+=x[:max(0,N-i)]*(e*db(g))[:N-i,None]
F=np.zeros((N,2),np.float32);SF={}
def fx(n,at,g,ini=0,d=None,fi=.03,fo=.4,crudo=False):
    if not crudo:at=S(at)
    """n archivo, segundo de la película, dB (pico respecto a la voz), desde, duración"""
    if n not in SF:SF[n]=lee(f"sound/{n}.mp3")
    y=SF[n][int(ini*sr):];y=(y[:int(d*sr)] if d else y)[:max(0,N-int(at*sr))].copy();r=np.sqrt(max(0,uniform_filter1d((y.astype(float)**2).mean(1),int(.2*sr)).max()))+1e-9;y=y/r*.16*db(g)
    a,b=min(len(y),int(fi*sr)),min(len(y),int(fo*sr));y[:a]*=np.linspace(0,1,a)[:,None];y[-b:]*=np.linspace(1,0,b)[:,None];i=int(at*sr);F[i:i+len(y)]+=y
amb=lambda n,a,b,g,ini=0:fx(n,a,g,ini,b-a,1.2,1.4)
exec(open("efectos.py").read())
o=lambda n,at,*a:fx(n,CT+at,*a,crudo=True)
o("fuego",0,-9,2,18.6,1,.5);o("cadenas",.3,-6,4,2.6,.1,.6);o("soga",1.4,-6,0,1.6);o("viento",9.9,-10,5,8.4,2,.3);o("fuego",16.6,3,4,2.1,1.2,.15);o("trueno",18.5,0,0,3.8,.02,2)
sys.path.insert(0,"../../../CANAL_HISTORIA/caso_premio_escondido");import boton as B
w=json.load(open("voice/words_scribe.json"))["words"] if red=="yt" else json.load(open("voice/sig.json"))["words"]
for x in w:
    if x["text"].lower().startswith("suscr" if red=="yt" else "sígue"):
        i=int((S(x["start"])+.35-1.7)*sr);c=B.campana(sr)*.34;c=c[:N-i];F[i:i+len(c)]+=c[:,None]
M*=db(-4.5)*(1-duck*(1-db(-11.5)))[:,None];F*=(1-duck*(1-db(-4.5)))[:,None]
x=V*1.0+M*.9+F
def lufs(f):
    r=subprocess.run(["ffmpeg","-hide_banner","-i",f,"-af","ebur128=peak=true","-f","null","-"],capture_output=True,text=True).stderr;return float(r.split("Integrated loudness:")[1].split("I:")[1].split("LUFS")[0]),r[-500:]
def guarda(x,f):
    subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(sr),"-ac","2","-i","-","-c:a","pcm_s16le",f],input=x.astype(np.float32).tobytes(),check=True)
o=f"sound/mix_{red}.wav";t=int(1*sr);x[-t:]*=np.linspace(1,0,t)[:,None];guarda(np.clip(x*.5,-1,1),o);l,_=lufs(o);k=.5*db(-15-l)
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(sr),"-ac","2","-i","-","-af","aresample=192000,alimiter=limit=0.84:attack=3:release=80:level=0,aresample=48000","-c:a","pcm_s16le",o],input=(x*k*db(.3)).astype(np.float32).tobytes(),check=True);q=lufs(o);print(red,q[0],"pico",q[1].split("Peak:")[-1].strip()[:12])
r=lambda z:20*np.log10(np.sqrt((z**2).mean())+1e-9)
if red=="yt":
    hab=duck>.8;print("voz %.1f música bajo voz %.1f música sola %.1f efectos %.1f"%(r(V[hab]*k),r(M[hab]*.9*k),r(M[~hab]*.9*k),r(F*k)))
    for a in range(0,int(TOT),20):s=slice(a*sr,(a+20)*sr);print(a,"v%.0f m%.0f f%.0f"%(r(V[s]*k),r(M[s]*.9*k),r(F[s]*k)),end=" | ")
