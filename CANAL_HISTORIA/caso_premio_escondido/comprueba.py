"""Compara los tiempos de clip_w.txt con dónde hay voz de verdad en el clip."""
import re,subprocess,numpy as np
from plan import P
C={p[0]:p[2] for p in P}
G={}
for l in open("clip_w.txt"):
    i=int(l.split(".")[0]); G.setdefault(C[i],[]).append((i,[(w,float(a),float(b)) for w,a,b in re.findall(r"(\S+)@([\d.]+)-([\d.]+)",l)]))
for c,ps in G.items():
    x=np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-i",f"vid/c{c}.mp4","-af","highpass=150,lowpass=4000","-ac","1","-ar","16000","-f","f32le","-"]),np.float32)
    e=np.array([np.sqrt((x[k:k+320]**2).mean()) for k in range(0,len(x)-320,320)]); d=20*np.log10(e/e.max()+1e-6); v=d>-26
    r=[];k=0
    while k<len(v):
        if v[k]:
            j=k
            while j<len(v) and v[j:j+9].any(): j+=1
            if j-k>5: r.append((round(k*.02,2),round(j*.02,2)))
            k=j
        k+=1
    print(c,"voz",r,"| frases",[(i,w[0][1],w[-1][2]) for i,w in ps])
