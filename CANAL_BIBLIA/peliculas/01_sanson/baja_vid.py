"""vid/crudo/<clave>.mp4 desde el registro de la sesión (último trabajo pedido por índice)."""
import re,json,glob,os,subprocess
from concurrent.futures import ThreadPoolExecutor
L=max(glob.glob("/root/.claude/projects/*/*.jsonl"),key=os.path.getmtime);t=open(L).read().replace('\\"','"');os.makedirs("vid/crudo",exist_ok=True)
t0=t[t.index('"index":1,"job_id":"7348756f'):]
inv={v:k for k,v in json.load(open("idx.json")).items()};J={}
for i,j in re.findall(r'"index":(\d+),"job_id":"([0-9a-f-]{36})","status":"pending"',t0):
    if int(i) in inv:J[inv[int(i)]]=j
viejo=json.load(open("vid_jobs.json")) if os.path.exists("vid_jobs.json") else {}
for k,j in J.items():
    if viejo.get(k,j)!=j and os.path.exists(f"vid/crudo/{k}.mp4"):os.replace(f"vid/crudo/{k}.mp4",f"vid/crudo/{k}_viejo.mp4")
json.dump(J,open("vid_jobs.json","w"))
U={m[1]:m[0] for m in re.findall(r'(https://d8j0ntlcm91z4[^"\s\\]+?_([0-9a-f-]{36})\.mp4)',t)}
def b(k):
    f=f"vid/crudo/{k}.mp4";j=J.get(k)
    if j in U and not os.path.exists(f):
        subprocess.run(["curl","-sf","--retry","2","-o",f+".t",U[j]]) .returncode==0 and os.replace(f+".t",f)
    return None if os.path.exists(f) else k
F=[x for x in ThreadPoolExecutor(12).map(b,inv.values()) if x];print("faltan",len(F),F)
