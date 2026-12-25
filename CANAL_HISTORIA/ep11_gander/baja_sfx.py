import re,glob,os,subprocess
from concurrent.futures import ThreadPoolExecutor
N={"05645e45":"avion","d6068762":"aterriza","832e46c5":"cabina","0319820d":"perro","162810f4":"bonobo","9e1bc95b":"bus","ed3eab7a":"bocina","5f947a2d":"gente","c2ab850b":"aplauso","476d5a52":"mar","4006f7ed":"puerta","8a65610b":"lluvia","458b166f":"patines","e60f4690":"radio"}
t=open(max(glob.glob("/root/.claude/projects/*/*.jsonl"),key=os.path.getmtime)).read().replace('\\"','"')
U={a:u for a,u in re.findall(r'"id":"epidemic_sound:([0-9a-f]{8})[^"]*","provider":"epidemic_sound","url":"([^"]+)"',t)}
def g(k):
    n=N[k]; subprocess.run(["curl","-s","-o",n+".mp3",U[k]]); subprocess.run(["ffmpeg","-v","error","-y","-i",n+".mp3","-ar","48000","-ac","2",n+".wav"]); return n,os.path.getsize(n+".wav")//192000
print(list(ThreadPoolExecutor(8).map(g,N)))
