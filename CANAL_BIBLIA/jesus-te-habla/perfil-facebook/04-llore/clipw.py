"""clipw.py: arma clip_w.txt con las palabras de cada clip (whisper) corregidas con los silencios reales."""
import re,glob,os,subprocess
t=open(max(glob.glob("/root/.claude/projects/*/*.jsonl"),key=os.path.getmtime)).read(); out=[]
for n in (1,2,5,9,10,12,16,14,15):
    m=re.search(rf"m4_{n}\.mp4 ((?:[^\s@\\]+@[\d.]+-[\d.]+ ?)+)",t); W=[[a,float(b),float(c)] for a,b,c in re.findall(r"(\S+?)@([\d.]+)-([\d.]+)",m[1])]
    o=subprocess.run(f"ffmpeg -hide_banner -i vid/{n}_orig.mp4 -af silencedetect=n=-34dB:d=0.12 -f null -",shell=True,capture_output=True,text=True).stderr
    Q=list(zip(map(float,re.findall(r"silence_start: ([-\d.]+)",o)),map(float,re.findall(r"silence_end: ([\d.]+)",o))))
    for w in W:
        for s,e in Q:
            if s-.12<=w[1]<e and w[2]>e+.02: w[1]=e
            elif w[1]<s-.12 and w[2]>e+.02 and e-s>.25: w[1]=e
            if w[1]<s and s<w[2]<=e+.02: w[2]=s
    out.append(f"{n}_orig.mp4 "+" ".join(f"{a}@{b:.2f}-{c:.2f}" for a,b,c in W)); print(out[-1])
open("clip_w.txt","w").write("\n".join(out)+"\n")
