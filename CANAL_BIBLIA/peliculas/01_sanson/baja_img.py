"""Junta los trabajos pedidos (del registro de la sesión), baja las imágenes a img/<clave>.png y las pone en hojas."""
import re,json,glob,os,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw,ImageFont
L=max(glob.glob("/root/.claude/projects/*/*.jsonl"),key=os.path.getmtime);t=open(L).read().replace('\\"','"')
idx=json.load(open("idx.json"));inv={v:k for k,v in idx.items()}
J=json.load(open("img_jobs.json")) if os.path.exists("img_jobs.json") else {}
if not J:
    for i,j in re.findall(r'"index":(\d+),"job_id":"([0-9a-f-]{36})","status":"pending"',t[t.index("82b4397e-f263") - 60:]):
        J.setdefault(inv[int(i)],j)
json.dump(J,open("img_jobs.json","w"))
U={m[1]:m[0] for m in re.findall(r'(https://d8j0ntlcm91z4[^"\s\\]+?_([0-9a-f-]{36})\.png)',t)}
def b(k):
    f=f"img/{k}.png";j=J.get(k)
    if j in U and not os.path.exists(f):subprocess.run(["curl","-sf","-o",f,U[j]])
    return k if not os.path.exists(f) else None
print("faltan",[x for x in ThreadPoolExecutor(12).map(b,idx) if x])
