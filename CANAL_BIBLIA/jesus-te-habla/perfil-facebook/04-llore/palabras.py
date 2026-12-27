"""palabras.py: tiempos de whisper (del registro) + texto del guion + silencios reales -> voice/words.json y voice/tomas/hN.mp3"""
import re,json,subprocess,glob,os
from plan import S
G=re.search(r"\*\*Voz:\*\*\n(.*?)\n\*\*Citas",open("../GUIONES.md").read().split("## Mensaje 4")[1],re.S).group(1).split()
t=open(max(glob.glob("/root/.claude/projects/*/*.jsonl"),key=os.path.getmtime)).read()
i=t.find("Hay@0.00-"); T=[(float(a),float(b)) for a,b in re.findall(r"@([\d.]+)-([\d.]+)",t[i:t.index("70.64-70.82",i)+11])]
print(len(G),len(T)); assert len(G)==len(T)
o=subprocess.run("ffmpeg -hide_banner -i voice/voice.wav -af silencedetect=n=-34dB:d=0.12 -f null -",shell=True,capture_output=True,text=True).stderr
Q=list(zip(map(float,re.findall(r"silence_start: ([-\d.]+)",o)),map(float,re.findall(r"silence_end: ([\d.]+)",o))))
W=[[g,a,b] for g,(a,b) in zip(G,T)]
for w in W:
    for s,e in Q:
        if s-.12<=w[1]<e and w[2]>e+.03: w[1]=e
        elif w[1]<s and w[2]>e+.03 and e-s>.25: w[1]=e
        if w[1]<s and s<w[2]<=e+.03: w[2]=s
for w in W: w[1]=round(w[1],2);w[2]=round(max(w[2],w[1]+.05),2)
json.dump(W,open('voice/words.json','w'),ensure_ascii=False)
for n,a,b,h in S:
    k=[(s,e) for s,e in Q if s<=a<=e]; b=min(b,71.18); print(n,round(b-a,2),"corte en silencio" if k or a==0 else "OJO CORTE",' '.join(w[0] for w in W if a-.05<=w[1]<b-.05))
    if h: subprocess.run(["ffmpeg","-v","error","-y","-ss",str(a),"-t",str(b-a),"-i","voice/voice.wav","-b:a","192k",f"voice/tomas/h{n}.mp3"])
print(' '.join(f"{w}@{a}-{b}" for w,a,b in W)); print([(s,e) for s,e in Q if 28<s<30 or 57<s<59])
