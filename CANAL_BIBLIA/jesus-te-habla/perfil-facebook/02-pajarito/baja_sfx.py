import re,glob,os,subprocess
from concurrent.futures import ThreadPoolExecutor
N={"ac1a28ac":"ovejas","3bf10e3e":"pajarito","8e9b11ca":"alas","ee73b91e":"lluvia","c1cf6213":"noche","aba345d3":"moneda"}
t=open(max(glob.glob("/root/.claude/projects/*/*.jsonl"),key=os.path.getmtime)).read().replace('\\"','"')
U={a:u for a,u in re.findall(r'"id":"epidemic_sound:([0-9a-f]{8})[^"]*","provider":"epidemic_sound","url":"([^"]+)"',t)}
def g(k):
    n=N[k]; subprocess.run(["curl","-s","-o",n+".mp3",U[k]]); subprocess.run(["ffmpeg","-v","error","-y","-i",n+".mp3","-ar","48000","-ac","2",n+".wav"]); return n,os.path.getsize(n+".wav")//192000
print(list(ThreadPoolExecutor(8).map(g,N)))
