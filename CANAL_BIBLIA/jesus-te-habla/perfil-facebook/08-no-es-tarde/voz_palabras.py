"""voz_palabras.py: tiempos medidos en voice/lenta.wav, divididos por 1.07 (velocidad de voice.wav) -> voice/words.json"""
import json,re
P=open("voice/frases.txt").read().strip()
O=[]
for l in P.split("\n"):
    t,s=l.split("|"); a,b=[float(v)/1.07 for v in t.split()]; w=s.split(); n=[max(1,len(re.findall(r"[aeiouáéíóú]+",x.lower())))+.25*(len(x)>4) for x in w]
    D=b-a
    for x,k in zip(w,n): d=D*k/sum(n); O.append([x,round(a,2),round(a+d,2)]); a+=d
json.dump(O,open("voice/words.json","w"),ensure_ascii=False); print(len(O),"palabras")
