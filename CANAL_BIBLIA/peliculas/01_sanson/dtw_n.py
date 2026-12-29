"""Labios de las escenas añadidas -> labios_n.json: clip -> [[segundo de la escena, segundo del clip], ...]"""
import escenas as X,json,numpy as np
from dtw import au,mel
O={}
for k in "BDGH":
    for c,p0,p1,d,h in X.E[k]["P"]:
        if c not in("y7","y8","y14","y19","y21"):continue
        a,x,y,s,g=[v for v in X.E[k]["V"] if v[0][:4]!="am_n" and v[3]<p1 and v[3]+v[2]-v[1]>p0][0]
        A,ea=mel(au("voice/"+a)[int(x*16000):int(y*16000)]);B,eb=mel(au(f"vid/crudo/{c}.mp4"));n,m=A.shape[1],B.shape[1]
        D=((A[:,:,None]-B[:,None,:])**2).sum(0);C=np.full((n+1,m+1),np.inf);C[0,:]=0;S=np.zeros((n+1,m+1),np.int8)
        for i in range(1,n+1):
            for j in range(1,m+1):
                o=(C[i-1,j-1],C[i-1,j]+.05,C[i,j-1]+.05);q=int(np.argmin(o));C[i,j]=o[q]+D[i-1,j-1];S[i,j]=q
        i=n;j=int(C[n,1:].argmin())+1;r=[]
        while i>0 and j>0:r.append((i,j));q=S[i,j];i-=q!=2;j-=q!=1
        r=np.array(r[::-1]);G=[[round(s+t/100,2),round(float(np.median(r[r[:,0]==t,1]))/100,2)] for t in range(1,n+1,12) if (r[:,0]==t).any()]
        O[c]=G;e=lambda z:np.log(np.convolve(z**2,np.ones(800)/800,"same")+1e-5)
        v=e(au("voice/"+a)[int(x*16000):int(y*16000)]);w=e(au(f"vid/crudo/{c}.mp4"));t=np.arange(0,y-x,.02);z=np.interp(np.interp(t+s,*zip(*G)),np.arange(len(w))/16000,w)
        print(c,"plano",p0,p1,"coste %.2f"%(C[n,1:].min()/n),"parecido %.2f"%np.corrcoef(z,np.interp(t,np.arange(len(v))/16000,v))[0,1],G)
json.dump(O,open("labios_n.json","w"))
# y8 y y19: el dtw no engancha; basta con estirar o correr el clip (se busca el mejor parecido). Fuera de la voz, velocidad normal sin salir del clip.
e=lambda z:np.log(np.convolve(z**2,np.ones(800)/800,"same")+1e-5)
for k,c in (("B","y8"),("G","y19")):
    q=[p for p in X.E[k]["P"] if p[0]==c][0];a,x,y,s,g=[v for v in X.E[k]["V"] if v[0][:4]!="am_n" and v[3]>=q[1] and v[3]<q[2]][0]
    v=e(au("voice/"+a)[int(x*16000):int(y*16000)]);w=e(au(f"vid/crudo/{c}.mp4"));t=np.arange(0,y-x,.02);V=np.interp(t,np.arange(len(v))/16000,v);b=max((np.corrcoef(np.interp(t*m+o,np.arange(len(w))/16000,w),V)[0,1],m,o) for m in np.arange(.8,1.31,.05) for o in np.arange(0,.7,.02))
    O[c]=[[round(s+z,2),round(z*b[1]+b[2],3)] for z in (0,y-x)];print(c,b,O[c])
O["y14"]=[z for z in O["y14"] if z[0]<6.65]
for c in O:
    k,q=[(k,p) for k in "BDGH" for p in X.E[k]["P"] if p[0]==c][0];fin=len(au(f"vid/crudo/{c}.mp4"))/16000-.1
    G=O[c];r=max(.05,min(1,(fin-G[-1][1])/(q[2]+.15-G[-1][0])));G.append([q[2]+.15,round(G[-1][1]+r*(q[2]+.15-G[-1][0]),2)]);z=q[1]-.15;G.insert(0,[z,round(max(0,G[0][1]-(G[0][0]-z)),2)]);print(c,G[0],G[-1])
json.dump(O,open("labios_n.json","w"))
