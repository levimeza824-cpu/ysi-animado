"""pistas.py yt|sig: voz (V) y efectos (F) de la película por separado, solo cerca de los trozos usados -> corto/p_<red>.npz"""
import sys;sys.path.insert(0,".");sys.path.insert(0,"corto");red=sys.argv[1]
s=open("son.py").read().split("\nM*=db(-4.5)")[0]
exec(s)
from tramos import SEG
o={}
for i,(a,b) in enumerate(SEG+[(676,706)]):
    a0=int((a-1)*sr);b0=int((b+1)*sr)
    o[f"V{i}"]=(np.clip(V[a0:b0]*.5,-1,1)*32767).astype(np.int16);o[f"F{i}"]=(np.clip(F[a0:b0]*.5,-1,1)*32767).astype(np.int16)
    if red=="yt":
        e=np.sqrt(uniform_filter1d(v[a0:b0]**2,int(.03*sr)))[::480]>.006;r=[];k=None
        for j,z in enumerate(list(e)+[False]):
            if z and k is None:k=j
            if not z and k is not None:
                if r and k-r[-1][1]<18:r[-1][1]=j
                else:r.append([k,j])
                k=None
        print(i,(a,b),[(round(a-1+p/100,2),round(a-1+q/100,2)) for p,q in r])
np.savez(f"corto/p_{red}.npz",**o)
