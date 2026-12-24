"""recoge.py <pedido.json> <jobs.json>: saca de la conversación los job_id del último envío de cada índice (respuesta de generate_*_batch) y los añade a jobs.json."""
import json, re, glob, os, sys
q = json.load(open(sys.argv[1])); q = {k: v for k, v in q.items() if isinstance(v, list)}
n = {k: len(v) for k, v in q.items()}; f = sys.argv[2]; J = json.load(open(f)) if os.path.exists(f) else {}
t = open(max(glob.glob("/root/.claude/projects/*/*.jsonl"), key=os.path.getmtime)).read().replace('\\"', '"')
name = sys.argv[3] if len(sys.argv) > 3 else os.path.basename(sys.argv[1])
for m in re.finditer(r'\{"jobs":\[(.*?)\],"submitted_count".*?"ref":"sandbox:[^"]*/'+re.escape(name)+r'#/(\w+)"', t):
    if m.group(1).count('"jobs"'): continue
    for i, j in re.findall(r'"index":(\d+),"job_id":"([0-9a-f-]{36})"', m.group(1)): J[i] = j
json.dump(J, open(f, "w"), indent=0); print(len(J), "trabajos en", f)
