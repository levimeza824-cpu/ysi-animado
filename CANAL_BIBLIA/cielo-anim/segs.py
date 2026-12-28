"""voz de cada plano hablado -> ref/voz/<plano>.mp3 (empieza en el segundo A del video final; se guarda en segs.json)"""
import json, math, os, numpy as np
from scipy.io import wavfile
from plan import P, L, H, TOT
sr, y = wavfile.read(H+"/voice/voice_full48.wav"); O = {}; os.makedirs(H+"/ref/voz", exist_ok=True)
for p, q in zip(P, P[1:]+[(0, TOT)]):
    if not p[3] or p[2]: continue
    a, b = max(p[1], L[p[3]][1]), min(q[1], L[p[3]][2]); A = a-.08 if a == L[p[3]][1] else a; d = max(4, math.ceil(q[1]-p[1]+.14)); x = y[int(A*sr):int(b*sr)].copy(); f = int(.03*sr)
    x[:f] = x[:f]*np.linspace(0, 1, f); x[-f:] = x[-f:]*np.linspace(1, 0, f); x = np.pad(x, (0, max(0, int(min(d-.1, 14)*sr)-len(x)))); x = x[:int((d-.05)*sr)]
    wavfile.write("/tmp/s.wav", sr, x); os.system(f"ffmpeg -v error -y -i /tmp/s.wav -b:a 160k {H}/ref/voz/{p[0]}.mp3"); O[p[0]] = [round(A, 3), d, round(b-A, 2)]
json.dump(O, open(H+"/segs.json", "w")); print(O)
