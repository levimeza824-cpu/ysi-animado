import re,glob,os,subprocess
from concurrent.futures import ThreadPoolExecutor
N={"7092e56f":"diamantes","fe34e9e1":"corren","afaed7be":"boveda","d823189a":"lluvia","279a36ac":"ascensor","fc13a24b":"maletin","9544bfc6":"laca","df95bc81":"cinta","77745ae5":"llaves","0dee2d77":"cajones","de638ebe":"silbido","1c1aee2a":"freno","7413a929":"buho","02bc0295":"bosque","466b98a6":"botas","1ca754fc":"sirena","7c344f80":"esposas","d7902b85":"celda","57c58498":"lima","7f4a48d6":"mar","765ca249":"mordida","ce291468":"coro","ee909421":"bolsa","02e778f7":"auto","ce85c70f":"canica"}
t=open(max(glob.glob("/root/.claude/projects/*/*.jsonl"),key=os.path.getmtime)).read().replace('\\"','"')
U={a:u for a,u in re.findall(r'"id":"epidemic_sound:([0-9a-f]{8})[^"]*","provider":"epidemic_sound","url":"([^"]+)"',t)}
def g(k):
    n=N[k]; subprocess.run(["curl","-s","-o",n+".mp3",U[k]]); subprocess.run(["ffmpeg","-v","error","-y","-i",n+".mp3","-ar","48000","-ac","2",n+".wav"]); return n,os.path.getsize(n+".wav")//192000
print(list(ThreadPoolExecutor(8).map(g,N)))
