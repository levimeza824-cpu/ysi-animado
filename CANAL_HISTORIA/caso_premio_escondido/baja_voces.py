import json,sys,urllib.request
V={"YKG6HIJvqqG7gl4sT6Z0":"diana","0Hd5DbRUzSqDgKWbyzpB":"tomas","rtASAHSmZi9kY2Jj4bDi":"rosa","QiW7BfJBSM8YNGpRhgZP":"mama","NAHHhIYSDyFkc8Qce3i3":"juez","0LQj3EWOAT7ZVyl3c6jB":"mujer"}
d=json.loads(open(sys.argv[1]).read()); B={}; print(list(d))
def walk(o):
    if isinstance(o,dict):
        if o.get("generation_id") in V: B.setdefault(o["generation_id"],{}).update(o)
        for v in o.values(): walk(v)
    elif isinstance(o,list): [walk(v) for v in o]
walk(d)
for g,n in V.items():
    m=B[g]; open(f"voice/{n}.mp3","wb").write(urllib.request.urlopen(m["download_url"]).read()); print(n,list(m),"words" in m)
    ws=m.get("words") or []
    out=[];tag=False
    for w in ws:
        t=w["text"].strip()
        if not t or w.get("type") not in(None,"word"): continue
        if t.startswith("["): tag=True
        if tag:
            if t.endswith("]"): tag=False
            continue
        out.append(f"{t}@{w['start']}-{w['end']}")
    if out: open(f"voice/{n}_w.txt","w").write(" ".join(out))
