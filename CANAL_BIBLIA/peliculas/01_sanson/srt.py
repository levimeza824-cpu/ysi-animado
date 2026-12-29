"""Subtítulos para subir a YouTube (gratis): sal/Sanson_<red>.srt"""
import json,re,sys
def h(t):m=int(round(t*1000));return "%02d:%02d:%02d,%03d"%(m//3600000,m//60000%60,m//1000%60,m%1000)
for red in("yt","sig"):
    W=[w for w in json.load(open("voice/words_scribe.json"))["words"] if red=="yt" or not w["who"].endswith("yt")]
    if red=="sig":W=sorted(W+json.load(open("voice/sig.json"))["words"],key=lambda w:w["start"])
    B=[];c=[]
    for w in W:
        if c and (w["who"]!=c[-1]["who"] or w["start"]-c[-1]["end"]>.7 or len(" ".join(x["text"] for x in c))+len(w["text"])>62 or (c[-1]["text"][-1] in ".?!" and len(c)>3)):B.append(c);c=[]
        c.append(w)
    B.append(c);open(f"textos/Sanson_{red}.srt","w").write("\n".join(f"{i+1}\n{h(b[0]['start'])} --> {h(min(b[-1]['end']+.25,B[i+1][0]['start']) if i+1<len(B) else b[-1]['end']+.25)}\n{' '.join(x['text'] for x in b)}\n" for i,b in enumerate(B)));print(red,len(B))
