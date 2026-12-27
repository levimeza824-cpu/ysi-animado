"""baja.py img|vid : baja lo terminado (lee las URL del registro de la conversación). ids.json = {carpeta: {numero: job}}"""
import json,re,glob,os,subprocess,sys
t=open(max(glob.glob("/root/.claude/projects/*/*.jsonl"),key=os.path.getmtime)).read()
k=sys.argv[1]
for n,j in json.load(open("ids.json"))[k].items():
    e="png" if k=="img" else "mp4"; u=re.findall(r'https://d8j0ntlcm91z4\.cloudfront\.net/[^"\\ ]*'+j+r'\.'+e,t); f=f"{k}/{n}.{e}" if k=="img" else f"{k}/{n}_orig.mp4"
    if u and not os.path.exists(f): subprocess.run(["curl","-sf","-o",f,u[-1]])
    print(n,"ok" if os.path.exists(f) else "falta",end=" · ")
