import json,glob,os,urllib.request
V={"u7QlMXJGav2GDoubt8KG":"erick","o0mgqNKUK5OXha8rrrpD":"leonardo","1jwWIgK3A3neNmBgX6ax":"nervioso","7sPbNSPG4IqCBloODqLP":"guardia","ybtcCxo7PSB1YZ8oy3fT":"dueno","YTSpUBsLa5xb3v8dAf9l":"policia"}
f=max(glob.glob("/root/.claude/projects/*/*.jsonl"),key=os.path.getmtime); got={}
def walk(o):
    if isinstance(o,dict):
        for v in o.values(): walk(v)
    elif isinstance(o,list):
        for v in o: walk(v)
    elif isinstance(o,str) and '"media":[' in o:
        try: d=json.loads(o)
        except Exception: return
        for m in d.get("media",[]): got[m["generation_id"]]=m
for l in open(f):
    if "generation_id" in l: walk(json.loads(l))
for g,n in V.items():
    if g not in got: print("falta",n); continue
    m=got[g]; open(f"voice/{n}.mp3","wb").write(urllib.request.urlopen(m["url"]).read())
    ws=m.get("words")
    if not ws and m.get("words_download_url"): ws=json.loads(urllib.request.urlopen(m["words_download_url"]).read()); ws=ws.get("words",ws) if isinstance(ws,dict) else ws
    if not ws: print(n,"sin palabras (whisper)"); continue
    out=[];tag=False
    for w in ws:
        t=w["text"].strip()
        if not t or w.get("type") not in(None,"word"): continue
        if t.startswith("["): tag=True
        if tag:
            if t.endswith("]"): tag=False
            continue
        out.append(f"{t}@{w['start']}-{w['end']}")
    open(f"voice/{n}_w.txt","w").write(" ".join(out)); print(n,len(out),m["duration_secs"],[k for k in m])
