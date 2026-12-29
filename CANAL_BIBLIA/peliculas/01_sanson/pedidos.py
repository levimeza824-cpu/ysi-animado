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
def clip(r):
    k=r[0];p=N[k];J=json.load(open("img_jobs.json"))
    q=dict(model="seedance_2_0_mini",resolution="720p",aspect_ratio="16:9",duration=segundos(r))
    if r[4]:
        import re as _r
        quien=p[6];g=("she","her") if ("woman" in quien) else ("he","his")
        W=json.load(open("voice/words_scribe.json"))["words"];a,b=json.load(open("voice/ref.json"))[k][1:]
        txt=" ".join(w["text"] for w in W if w["who"]==r[4][0] and a+.05<=w["start"]<b-.13)
        q["generate_audio"]=True
        q["prompt"]=(f"Realistic live-action epic film shot, 35mm, natural film grain. The first frame is exactly the reference image: same people, faces, clothes, light, place and framing. Face and mouth clearly visible. Only {quien} speaks. {g[0].capitalize()} says in Spanish exactly the voice line of the reference audio: \"{txt}\" Precise lip sync: {g[1]} mouth starts moving at the very first instant, opens and closes with every word at the same rhythm as the reference audio, stays closed in the silences, and closes when the voice stops. Nobody else speaks or moves the lips. {p[4]}. Bodies, hair and hands keep moving naturally from the first to the last frame, never frozen. One continuous take, no cuts, no text, no music, no wounds, no blood.")
        q["medias"]=[dict(role="image_references",value=J[k]),dict(role="audio_references",value=json.load(open("aud.json"))[k])]
    else:
        q["generate_audio"]=False;q["prompt"]=MOV.format(p[4]);q["medias"]=[dict(role="start_image",value=J[k])]
    return dict(index=IDX[k],params=q)
if __name__=="__main__":
    if sys.argv[1]=="img":
        R=[img(k) for k in K];n="img"
    else:
        D={}
        for r in plan():
            if r[0] in N:
                c=clip(r);v=D.get(r[0]);
                if not v or (r[4] and "audio_references" not in str(v)) or c["params"]["duration"]>v["params"]["duration"] and "audio_references" not in str(v):D[r[0]]=c
        R=sorted(D.values(),key=lambda c:"audio_references" not in str(c));n="clip";print("segundos",sum(c["params"]["duration"] for c in R),len(set(N)-set(D)))
    json.dump({f"b{i//12}":R[i:i+12] for i in range(0,len(R),12)},open(f"{n}_req.json","w"),ensure_ascii=False,indent=0);print(len(R),(len(R)+11)//12,"lotes")
    json.dump(IDX,open("idx.json","w"))
