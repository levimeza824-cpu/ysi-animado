"""Baja las voces y sus tiempos. SES: sesión de ElevenLabs -> nombre"""
import sys,os,urllib.request
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"../../_motor/serie")); from once import gens
SES={"g7wc126BPtOjREspyWc5":"n1","XcN2iYxC5T2FOPblVF23":"n2","9Ql5AXXCQawxr6PLtpQT":"sanson","ZL9ps0Rfu0f8Rig6TH7D":"principe","W8iotw278qS5tmJsP7xB":"dalila","y96dCNnPY1DpbMBJx7gu":"angel","JuTsYv4R5TWhLzRYVTMw":"madre","47uVYDE5Lz66zQvLh6WX":"manoa","rxPPkkY9ka1HWnubJd3U":"novia","VowbGkl0d6xv4Q4dmHtn":"padre","yO58dZVd6pUuy28q9vJ4":"juda","xAOINaiyWPxdaz3cw4YB":"muchacho","oP3zEeXRusVd1QL2ZSEj":"n3"}
for a in sys.argv[1:]: s,n=a.split("="); SES[s]=n
G=gens()
for s,n in SES.items():
    g=G.get(s,{})
    if g.get("status")!="completed": print("FALTA",n,g.get("status")); continue
    if not os.path.exists(f"voice/{n}.mp3"): open(f"voice/{n}.mp3","wb").write(urllib.request.urlopen(g["url"]).read())
    if not g.get("words"): print(n,g.get("dur"),"sin tiempos: transcribir"); continue
    out=[];tag=False
    for w in g["words"]:
        t=w["text"].strip()
        if not t: continue
        if t.startswith("["): tag=True
        if tag: tag=not t.endswith("]"); continue
        out.append(f"{t}@{w['start']}-{w['end']}")
    open(f"voice/{n}_w.txt","w").write(" ".join(out)); print(n,g.get("dur"),len(out))
