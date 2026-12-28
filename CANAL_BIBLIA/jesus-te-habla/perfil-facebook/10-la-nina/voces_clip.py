# Audio de cada clip hablado: trozo exacto de voice.wav, con las frases del otro personaje en silencio
import json,subprocess,numpy as np
T=json.load(open("voice/turnos.json")); v=np.frombuffer(subprocess.check_output("ffmpeg -v error -i voice/voice.wav -f f32le -ac 1 -ar 48000 -".split()),np.float32)
off=T["jd"][0]
C={"A":(T["j1"][0]-.45,6,[]),"B":(T["na"][0]-.12,5,[]),"C":(T["ja"][0]-.1,6,["nb"]),"D":(T["nc"][0]-.02,5,["jc"]),"E":(off+3.5,7,["ne"]),"F":(T["nf"][0]-.15,7,[]),
"H":(T["je"][0]+6.7,4,[]),"I":(T["j7"][0]-.05,5,[]),"J":(T["j9"][0]-.02,7,[])}
for k,(a,d,mute) in C.items():
    x=v[int(a*48000):int((a+d-.02)*48000)].copy()
    for t,(p,q) in T.items():
        i,j=[max(0,min(len(x),int((z-a)*48000))) for z in (p-.05,q+.05)]
        ok={"A":["j1","n2","j2"],"B":["na"],"C":["ja","jb"],"D":["nc","nd"],"E":["jd","je"],"F":["nf","jh"],"H":["je"],"I":["j7"],"J":["j9"]}[k]
        if t not in ok: x[i:j]=0
    subprocess.run(f"ffmpeg -v error -y -f f32le -ar 48000 -ac 1 -i - -b:a 192k voice/c{k}.mp3".split(),input=x.tobytes()); print(k,round(a,2),round(a+d,2))
json.dump({k:[c[0],c[1]] for k,c in C.items()},open("voice/clips.json","w"))
