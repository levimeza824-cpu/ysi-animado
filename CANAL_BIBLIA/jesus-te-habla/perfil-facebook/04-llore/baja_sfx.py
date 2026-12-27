import re,glob,os,subprocess
from concurrent.futures import ThreadPoolExecutor
N={"951f2f06":"fuego","f1d1e9ce":"olas","8b66c4dd":"gallo","1bf59ce3":"lluvia","0a9069af":"brasa","0884fd28":"ovejas"}
t=open(max(glob.glob("/root/.claude/projects/*/*.jsonl"),key=os.path.getmtime)).read().replace('\\"','"')
U={a:u for a,u in re.findall(r'"id":"epidemic_sound:([0-9a-f]{8})[^"]*","provider":"epidemic_sound","url":"([^"]+)"',t)}
def g(k):
    n=N[k]; subprocess.run(["curl","-s","-o",n+".mp3",U[k]]); subprocess.run(["ffmpeg","-v","error","-y","-i",n+".mp3","-ar","48000","-ac","2",n+".wav"]); return n,os.path.getsize(n+".wav")//192000
print(list(ThreadPoolExecutor(8).map(g,N)))
