import json,sys,subprocess,re
from concurrent.futures import ThreadPoolExecutor
K=open("voice/ref.json").read();K=list(json.loads(K));L=[]
for f in sys.argv[1:]:
    d=json.loads(open(f).read());L+=d["uploads"]
assert len(L)==len(K),(len(L),len(K))
def up(a):
    k,u=a;h=[];ho=u.get("headers") or {"Content-Type":u.get("content_type","audio/mpeg")}
    for x,y in ho.items():h+=["-H",f"{x}: {y}"]
    r=subprocess.run(["curl","-s","-o","/dev/null","-w","%{http_code}","-X","PUT",*h,"--data-binary",f"@voice/ref/{k}.mp3",u["upload_url"]],capture_output=True,text=True);return k,u["media_id"],r.stdout
R=list(ThreadPoolExecutor(8).map(up,zip(K,L)))
json.dump({k:m for k,m,_ in R},open("aud.json","w"));print([r for r in R if r[2]!="200"]);print(json.dumps([r[1] for r in R]))
