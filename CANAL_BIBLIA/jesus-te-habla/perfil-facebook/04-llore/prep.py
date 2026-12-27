"""prep.py [tomas…]: vid/N_orig.mp4 -> vid/N.mp4 (boca ajustada a la voz en las habladas; avance parejo en todas). clip_w.txt trae las palabras de cada clip."""
import json,subprocess,sys,os
from concurrent.futures import ThreadPoolExecutor
from plan import S,XF
W=json.load(open("voice/words.json")); cw=dict(l.rstrip("\n").split(" ",1) for l in open("clip_w.txt")) if os.path.exists("clip_w.txt") else {}
dur=lambda f:float(subprocess.check_output(["ffprobe","-v","error","-select_streams","v","-show_entries","stream=duration","-of","csv=p=0",f]))
def go(s):
    n,a,b,h=s; a0=max(0,a-XF/2); d=b+XF/2-a0; o=f"vid/{n}_orig.mp4"; t=f"vid/{n}_t.mp4"; r=""
    if h:
        v=" ".join(f"{w}@{p-a0:.2f}-{q-a0:.2f}" for w,p,q in W if a-.05<=p<b-.05)
        r=subprocess.run(["python3","../boca.py",o,cw[f"{n}_orig.mp4"],v,str(d),t],capture_output=True,text=True); r=r.stdout+r.stderr[-600:]
    else: subprocess.run(["ffmpeg","-v","error","-y","-i",o,"-t",str(d),"-an","-vf",f"setpts=PTS*{max(1,(d+.03)/dur(o)):.4f},fps=24,scale=720:1280","-crf","13",t])
    e=subprocess.run(["python3","../../../_motor/serie/empareja.py",t,f"vid/{n}.mp4"]+(["1.6"] if h else []),capture_output=True,text=True); os.remove(t); return f"{r.strip()}\n   {e.stdout.strip()}{e.stderr[-400:]}"
L=[s for s in S if len(sys.argv)<2 or str(s[0]) in sys.argv[1:]]
for x in ThreadPoolExecutor(3).map(go,L): print(x,flush=True)
