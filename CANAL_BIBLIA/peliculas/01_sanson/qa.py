"""Revisa la película: cuadros quietos, repetidos, negros y tirones"""
import subprocess,numpy as np,sys
from concurrent.futures import ThreadPoolExecutor as P
f=sys.argv[1];T=757
def g(a):
    x=np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-ss",str(a),"-t","80","-i",f,"-vf","scale=160:90:flags=area","-pix_fmt","gray","-f","rawvideo","-"]),np.uint8).reshape(-1,90,160).astype(np.float32)
    return a,np.abs(np.diff(x,axis=0)).mean((1,2)),x.mean((1,2))
for a,d,m in P(4).map(g,range(0,T,78)):
    q=d<.35;i=0
    while i<len(q):
        if q[i]:
            j=i
            while j<len(q) and q[j]:j+=1
            if j-i>9:print("quieto %.2f–%.2f (%.1fs) mov %.2f"%(a+i/24,a+j/24,(j-i)/24,d[i:j].mean()))
            i=j
        i+=1
    k=np.where(m<6)[0]
    if len(k):print("negro",a+k[0]/24,a+k[-1]/24)
    for i in range(3,len(d)-3):
        n=np.r_[d[i-3:i-1],d[i+2:i+4]]
        if d[i]>10 and d[i]>3*n.max():print("salto %.2f %.0f/%.0f"%(a+i/24,d[i],n.max()))
