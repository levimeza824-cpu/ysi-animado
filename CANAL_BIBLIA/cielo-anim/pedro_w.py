"""Tiempos de Pedro desde la transcripción de ElevenLabs guardada en el registro. Separa la frase 'Sígueme'."""
import json,glob,os
L=max(glob.glob("/root/.claude/projects/*/*.jsonl"),key=os.path.getmtime); W=None
def busca(o):
    global W
    if isinstance(o,dict):
        if o.get("generation_id")=="FPuwGrQIL60kjcPlgsfi" and o.get("words"): W=o["words"]
        for v in o.values(): busca(v)
    elif isinstance(o,list):
        for v in o: busca(v)
for l in open(L):
    if "FPuwGrQIL60kjcPlgsfi" not in l: continue
    for x in ((json.loads(l).get("message") or {}).get("content") or []):
        if isinstance(x,dict) and x.get("type")=="tool_result":
            t=x["content"]; t=t if isinstance(t,str) else "".join(y.get("text","") for y in t)
            if "saved to: " in t[:400]: t=open(t.split("saved to: ")[1].split("\n")[0].strip()).read()
            i=t.find("{")
            if i>=0: busca(json.JSONDecoder().raw_decode(t[i:])[0])
o=[];d=False
for w in W:
    t=w["text"]
    if t.startswith("["): d=True
    if not d: o.append(f"{t}@{w['start']:.2f}-{w['end']:.2f}")
    if t.endswith("]"): d=False
i=next(k for k,x in enumerate(o) if x.startswith("Sígueme"))
open("voice/pedro_w.txt","w").write(" ".join(o[:i])+"\n"); open("voice/pedro_sigueme_w.txt","w").write(" ".join(o[i:])+"\n"); print(len(o),i)
