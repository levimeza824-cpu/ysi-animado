"""inicio.py: voz nueva del inicio (la niña llama a su mamá llorando) -> voice/cN.mp3 (8 s para el clip) y voice/voice.wav con todo corrido DD segundos"""
import subprocess,json,os,shutil,numpy as np
R=lambda f,af="anull":np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-i",f,"-af",af,"-ar","48000","-ac","1","-f","f32le","-"]),np.float32).copy()
def W(x,f,*o): subprocess.run(["ffmpeg","-y","-v","error","-f","f32le","-ar","48000","-ac","1","-i","-",*o,f],input=x.astype(np.float32).tobytes(),check=True)
x=R("voice/nina6_orig.mp3"); n=np.zeros(int(8.0*48000),np.float32); f=720
# (desde, hasta) de la toma -> segundo donde va: cada frase cae donde la niña la dice en el clip; el sollozo real llena la pausa
for a,b,t in [(.12,1.24,.05),(6.0,6.56,1.12),(1.33,2.42,1.72),(2.78,4.12,2.70),(4.20,5.45,3.86),(6.68,8.12,5.15),(8.50,9.86,6.62)]:
    W(x[int(a*48000):int(b*48000)],"tmp/f.wav"); q=R("tmp/f.wav","atempo=1.12"); q[:f]*=np.linspace(0,1,f); q[-f:]*=np.linspace(1,0,f); i=int(t*48000); n[i:i+len(q)]+=q[:len(n)-i]
W(n,"tmp/n1.wav"); n=R("tmp/n1.wav","acompressor=threshold=0.1:ratio=2.5:attack=8:release=120,loudnorm=I=-17:TP=-2:LRA=9")[:int(7.9*48000)]
if not os.path.exists("voice/voice_v1.wav"): shutil.copy("voice/voice.wav","voice/voice_v1.wav"); shutil.copy("voice/turnos.json","voice/turnos_v1.json")
FIN=8.2; DD=round(FIN-7.44,2)   # la voz de Jesús empezaba en 7,54
v=R("voice/voice_v1.wav"); r=v[int(7.44*48000):]; ini=np.zeros(int(FIN*48000),np.float32); ini[:len(n)]=n; W(np.concatenate([ini,r]),"voice/voice.wav","-af","alimiter=limit=0.9:level=false")
t={k:([0,7.9] if k=="n1" else [round(a+DD,2),round(b+DD,2)]) for k,(a,b) in json.load(open("voice/turnos_v1.json")).items()}; json.dump(t,open("voice/turnos.json","w"))
W(np.concatenate([n,np.zeros(int(8*48000)-len(n),np.float32)]),"voice/cN.mp3","-ar","44100","-b:a","192k"); print("corrido",DD,"largo voz n1",len(n)/48000,"total",FIN+len(r)/48000)
