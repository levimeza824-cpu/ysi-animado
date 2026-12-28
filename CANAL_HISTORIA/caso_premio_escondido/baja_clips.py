"""Baja los clips terminados (último trabajo de cada índice) a vid/c<id>.mp4"""
import re,glob,os,json,subprocess
from concurrent.futures import ThreadPoolExecutor as P
t=open(max(glob.glob("/root/.claude/projects/*/*.jsonl"),key=os.path.getmtime)).read().replace('\\"','"')
J={}
for i,j,u in re.findall(r'"index":(\d+),"job_id":"([0-9a-f-]{36})","status":"completed","type":"video".{0,120}?"result_url":"([^"]+)"',t[t.find("caso_clip.json#/c1"):]): J[int(i)]=(j,u)
F="vid_jobs.json"; O=json.load(open(F)) if os.path.exists(F) else {}
N=[i for i in J if O.get(str(i))!=J[i][0] or not os.path.exists(f"vid/c{i}.mp4")]
def g(i): subprocess.run(["curl","-sf","-o",f"vid/c{i}.mp4",J[i][1]],check=True); O[str(i)]=J[i][0]
list(P(8).map(g,N)); json.dump(O,open(F,"w")); print("nuevos",sorted(N),"tengo",len(O))
