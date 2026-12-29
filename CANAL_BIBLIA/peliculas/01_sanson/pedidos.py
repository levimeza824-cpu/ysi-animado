"""Escribe los pedidos de Higgsfield en lotes de 12.  pedidos.py img  |  pedidos.py clip (necesita img_jobs.json y aud.json)"""
import sys,json,re
from planos import *
N=nuevos();K=list(N);IDX={k:i+1 for i,k in enumerate(K)}
def img(k):
    p=N[k];d={c:QUIEN[c] for c in QUIEN};d2=dict(d);visto=set()
    def rep(m):
        c=m.group(1);r=d[c] if c not in visto else corta(d[c]);visto.add(c);return r
    t=re.sub(r"\{(\w)\}",rep,p[3]);txt=ESTILO.format(t[0].upper()+t[1:],("Keep exactly the same face, hair, beard and clothes as in the reference image"+("s" if len(p[2])>1 else "")+". ") if p[2] else "")
    q=dict(model="gpt_image_2_6",quality="high" if p[2] else "medium",resolution="1k",aspect_ratio="16:9",use_case="film_story",prompt=txt)
    if p[2]:q["medias"]=[dict(role="image",value=REF[c]) for c in p[2]]
    return dict(index=IDX[k],params=q)
if __name__=="__main__":
    if sys.argv[1]=="img":R=[img(k) for k in K];n="img"
    json.dump({f"b{i//12}":R[i:i+12] for i in range(0,len(R),12)},open(f"{n}_req.json","w"),ensure_ascii=False,indent=0);print(len(R),(len(R)+11)//12,"lotes")
    json.dump(IDX,open("idx.json","w"))
