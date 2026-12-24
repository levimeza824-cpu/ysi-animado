# desfase entre la voz que "oyó" el clip y la línea original: uso desfase.py clip.mp4 linea.wav
import sys, subprocess, numpy as np
def env(f):
    x=np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-i",f,"-vn","-ac","1","-ar","16000","-af","highpass=f=150,lowpass=f=4000","-f","f32le","-"]),np.float32)
    n=len(x)//160; e=np.sqrt((x[:n*160].reshape(n,160)**2).mean(1)); return (e-e.mean())/(e.std()+1e-9)
a,b=env(sys.argv[1]),env(sys.argv[2]); best=[]
for k in range(-150,151):
    i0=max(0,k); i1=min(len(a),k+len(b))
    if i1-i0<100: continue
    p,q=a[i0:i1],b[i0-k:i1-k]; best.append((np.corrcoef(p,q)[0,1],k/100))
print(sys.argv[1],"corr %.2f desfase %+.2f s"%max(best))
