"""Subtítulos para subir a YouTube (gratis): sal/Sanson_<red>.srt"""
import json,re,sys
def h(t):m=int(round(t*1000));return "%02d:%02d:%02d,%03d"%(m//3600000,m//60000%60,m//1000%60,m%1000)
for red in("yt","sig"):
    W=[w for w in json.load(open("voice/words_scribe.json"))["words"] if red=="yt" or not w["who"].endswith("yt")]
    if red=="sig":W=sorted(W+json.load(open("voice/sig.json"))["words"],key=lambda w:w["start"])
    CT=10878/24;D=(540-7)/24;W=[dict(w,start=w["start"]+(D if w["start"]>=CT else 0),end=w["end"]+(D if w["start"]>=CT else 0)) for w in W]
    X=[("n1ojos",.55,"Lo@0-.16 pusieron@.24-.56 de@.6-.64 rodillas@.72-1.28 junto@1.32-1.52 al@1.6-1.68 fuego.@1.76-2.16 Con@2.72-2.88 esos@2.96-3.2 ojos@3.28-3.68 había@3.76-4.08 elegido@4.12-4.64 a@4.68-4.72 cada@4.88-5.12 mujer.@5.2-5.96 Con@6.24-6.32 esos@6.4-6.72 ojos@6.84-7.12 se@7.36-7.44 había@7.52-7.76 enamorado@7.84-8.48 de@8.52-8.56 Dalila.@8.64-9.44"),
    ("P9",10.35,"Mira@.24-.56 bien,@.6-.92 Sansón.@.96-1.8 Es@2.08-2.24 lo@2.32-2.56 último@2.64-3.12 que@3.2-3.28 vas@3.36-3.44 a@3.52-3.6 ver.@3.76-4.1"),("S22",14.6,"¡No!@.24-2.1"),("n1ojos",7.05,"Y@9.76-9.84 el@9.92-10 hierro@10.08-10.48 bajó.@10.72-11.4")]
    W=sorted(W+[dict(who=q,text=x.split("@")[0],start=CT+o+float(x.split("@")[1].split("-")[0]),end=CT+o+float(x.split("-")[-1])) for q,o,z in X for x in z.split()],key=lambda w:w["start"])
    B=[];c=[]
    for w in W:
        if c and (w["who"]!=c[-1]["who"] or w["start"]-c[-1]["end"]>.7 or len(" ".join(x["text"] for x in c))+len(w["text"])>62 or (c[-1]["text"][-1] in ".?!" and len(c)>3)):B.append(c);c=[]
        c.append(w)
    B.append(c);open(f"textos/Sanson_{red}.srt","w").write("\n".join(f"{i+1}\n{h(b[0]['start'])} --> {h(min(b[-1]['end']+.25,B[i+1][0]['start']) if i+1<len(B) else b[-1]['end']+.25)}\n{' '.join(x['text'] for x in b)}\n" for i,b in enumerate(B)));print(red,len(B))
