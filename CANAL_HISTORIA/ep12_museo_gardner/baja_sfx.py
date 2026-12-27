import re,glob,os,subprocess
from concurrent.futures import ThreadPoolExecutor
N={"ca2eb374":"timbre","84199908":"toque","1bed6332":"cuchilla","38dd5a21":"cinta","b672bfea":"esposas","d572a75b":"pasos","17102514":"mar","90da45bb":"metal","3a53e840":"viento","620d7915":"auto","2d74094a":"impresora","07e1990f":"marco","ff1e0ece":"gotas"}
t=open(max(glob.glob("/root/.claude/projects/*/*.jsonl"),key=os.path.getmtime)).read().replace('\\"','"')
U={a:u for a,u in re.findall(r'"id":"epidemic_sound:([0-9a-f]{8})[^"]*","provider":"epidemic_sound","url":"([^"]+)"',t)}
def g(k):
    n=N[k]; subprocess.run(["curl","-s","-o",n+".mp3",U[k]]); subprocess.run(["ffmpeg","-v","error","-y","-i",n+".mp3","-ar","48000","-ac","2",n+".wav"]); return n,os.path.getsize(n+".wav")//192000
print(list(ThreadPoolExecutor(8).map(g,N)))
