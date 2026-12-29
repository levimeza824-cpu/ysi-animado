"""qa_t.py: igual que qa.py, pero trozo por trozo (rápido, antes de grabar la copia final)"""
import subprocess,numpy as np,escenas as X
from concurrent.futures import ThreadPoolExecutor as P
O=X.orden("yt")
g=lambda f:np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-threads","1","-i",f,"-vf","scale=160:90:flags=fast_bilinear","-pix_fmt","gray","-f","rawvideo","-"]),np.uint8).reshape(-1,90,160)
R=list(P(4).map(g,O));n=0;L=[]
for f,x in zip(O,R):L.append((f,n/24));n+=len(x)
print("cuadros",n,"= %.2f s"%(n/24));x=np.concatenate(R).astype(np.float32);d=np.abs(np.diff(x,axis=0)).mean((1,2));m=x.mean((1,2))
def don(i):t=i/24;f=[a for a in L if a[1]<=t][-1];return f"{t:.2f} {f[0][7:-4]}+{t-f[1]:.1f}"
q=d<.35;i=0
while i<len(q):
    if q[i]:
        j=i
        while j<len(q) and q[j]:j+=1
        if j-i>8:print("quieto",don(i),"%.1fs mov %.2f"%((j-i)/24,d[i:j].mean()))
        i=j
    i+=1
k=np.where(m<6)[0]
if len(k):print("negro",don(k[0]),len(k),"cuadros")
for i in range(3,len(d)-3):
    v=np.r_[d[i-3:i-1],d[i+2:i+4]]
    if d[i]>10 and d[i]>3*v.max():print("salto",don(i),"%.0f/%.0f"%(d[i],v.max()))
