import re,glob,os,subprocess
from concurrent.futures import ThreadPoolExecutor
os.chdir(os.path.dirname(os.path.abspath(__file__))+"/sound")
N={"bdcaaca8":"lluvia","ef00916b":"taza","55b17daa":"martillo","872507d8":"lapicero","71e0d2bd":"papeles","541cb510":"fiesta","ee8c83f3":"ascensor","a5da9fbb":"sobre","0063b70b":"trueno","45e22d9d":"publico","391a0eb8":"campana","74a61d4f":"telefono"}
t=open(max(glob.glob("/root/.claude/projects/*/*.jsonl"),key=os.path.getmtime)).read().replace('\\"','"')
U={a:u for a,u in re.findall(r'"id":"epidemic_sound:([0-9a-f]{8})[^"]*","provider":"epidemic_sound","url":"([^"]+)"',t)}
def g(k):
    n=N[k]; subprocess.run(["curl","-s","-o",n+".mp3",U[k].replace("\\u0026","&")]); subprocess.run(["ffmpeg","-v","error","-y","-i",n+".mp3","-ar","48000","-ac","2",n+".wav"]); return n,round(os.path.getsize(n+".wav")/192000,1)
print(list(ThreadPoolExecutor(8).map(g,N)))
