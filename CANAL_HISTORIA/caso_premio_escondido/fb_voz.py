"""Voz de Facebook/TikTok/Instagram: la misma, con las dos frases de Rosa en versión "sígueme"."""
import json,numpy as np
from scipy.io import wavfile
import subprocess
sr,y=wavfile.read("voice/voice_full48.wav"); L={l[0]:l for l in json.load(open("voice/lineas.json"))}; LF=json.load(open("fb/voice/linea_words.json")); W=json.load(open("voice/words_scribe.json"))["words"]
y=y.copy(); fin=[]
for l,b in (("R5",L["T3"][1]),("R7",len(y)/sr)):
    a=L[l][1]; f=subprocess.check_output(["ffmpeg","-v","error","-i",f"fb/voice/linea_{l}.mp3","-ar",str(sr),"-ac",str(1 if y.ndim==1 else y.shape[1]),"-f","s16le","-"]); z=np.frombuffer(f,np.int16).reshape((-1,)+y.shape[1:])
    n=int((LF[l][-1][2]+.12)*sr); z=z[:n].astype(float); q=int(.02*sr); g=np.linspace(1,0,q); z[-q:]=(z[-q:].T*g).T
    i,j=int((a-.03)*sr),int(b*sr)-int(.02*sr); y[i:j]=0; i=int(a*sr); m=min(len(z),j-i); print(l,"cabe",round((j-i)/sr,2),"dura",round(len(z)/sr,2)); y[i:i+m]=z[:m].astype(np.int16)
    fin+=[(a,b,[{"type":"word","text":w,"start":round(a+p,3),"end":round(a+r,3)} for w,p,r in LF[l]])]
o=[w for w in W if not any(a-.05<=w["start"]<b-.05 for a,b,_ in fin)]
for _,_,z in fin: o+=z
o.sort(key=lambda w:w["start"]); json.dump({"words":o},open("fb/voice/words_scribe.json","w"),ensure_ascii=False); wavfile.write("fb/voice/voice_full48.wav",sr,y)
