"""Un mp3 por plano hablado (voz de referencia del clip): voice/ref/<clave>.mp3. El clip empieza 0,1 s antes que la voz."""
import wave,numpy as np,subprocess,json
from planos import *
w=wave.open("voice/voice_full48.wav");x=np.frombuffer(w.readframes(w.getnframes()),np.int16);O={}
for r in plan():
    if r[4]:
        a,b=max(0,r[4][1]-.08),r[4][2]+.14;y=x[int(a*48000):int(b*48000)];n=int(max(2.7,b-a+.2)*48000);y=np.concatenate([y,np.zeros(max(0,n-len(y)),np.int16)])
        subprocess.run(["ffmpeg","-v","error","-y","-f","s16le","-ar","48000","-ac","1","-i","-","-b:a","128k",f"voice/ref/{r[0]}.mp3"],input=y.tobytes());O[r[0]]=[r[4][0],round(a,3),round(b,3)]
json.dump(O,open("voice/ref.json","w"));print(len(O)," ".join(O))
