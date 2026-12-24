# Une las 5 voces en orden del guion -> voice/voice_full48.wav, words_scribe.json, lineas.json (inicio de cada línea)
import json, os, subprocess, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); V = lambda f: os.path.join(HERE, "voice", f)
SR = 48000
sys.path.insert(0, os.path.join(HERE, "..", "..", "_kit", "motor_sonido"))
from dsp import integrated, st
def load(f, af=None):
    c = ["ffmpeg", "-v", "error", "-i", V(f)] + (["-af", af] if af else []) + ["-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.check_output(c), np.float32).astype(float)
def lufs(x, t): return x * 10 ** ((t - integrated(st(x))) / 20)
mw = json.load(open(V("mark_words.json"))); mw = mw["words"] if isinstance(mw, dict) else mw
mw = [w for w in mw if w.get("type", "word") == "word"]
mark = lufs(load("mark.mp3"), -16)
eco = "apad=pad_dur=1.1,aecho=0.8:0.7:90|180|300:0.35|0.22|0.12"
lin = {k: lufs(load(k + ".wav", eco if k == "C" else None), -16) for k in "J C S1 S2 S3 S4 T1 T2 T3".split()}
P = lambda s, a, b: [(w, a + (b - a) * i / len(s.split()), a + (b - a) * (i + 1) / len(s.split())) for i, w in enumerate(s.split())]
J = "0.073 4.56"
def W(txt, times):  # tiempos dados por ElevenLabs, relativos al corte
    return [(w, *t) for w, t in zip(txt.split(), times)]
S1 = W("Hazlo, Juan. Así debe ser.", [(.08,.52),(.56,1.08),(1.28,1.6),(1.68,1.84),(1.92,2.48)])
S2 = [(w, a-2.7, b-2.7) for w, a, b in [("No",2.8,2.88),("solo",3.04,3.28),("de",3.32,3.36),("pan",3.52,3.76),("vive",3.8,4),("el",4.04,4.08),("hombre,",4.16,4.68),("sino",4.88,5.12),("de",5.16,5.2),("lo",5.24,5.28),("que",5.36,5.44),("Dios",5.52,5.84),("dice.",5.92,6.48)]]
S3 = [(w, a-6.8, b-6.8) for w, a, b in [("También",6.912,7.12),("está",7.2,7.32),("escrito:",7.36,8.12),("no",8.4,8.48),("pongas",8.64,9.04),("a",9.12,9.2),("prueba",9.24,9.52),("a",9.6,9.64),("Dios.",9.68,10.28)]]
S4 = [(w, a-10.46, b-10.46) for w, a, b in [("¡Vete",10.545,10.72),("de",10.8,10.88),("aquí!",11,11.56),("Solo",11.6,11.84),("a",11.92,12),("Dios",12.08,12.32),("se",12.4,12.48),("adora.",12.68,13.02)]]
T1 = [("Tienes",.16,.48),("hambre.",.56,1.24),("Si",1.52,1.68),("de",1.72,1.76),("verdad",1.84,2.24),("eres",2.36,2.48),("el",2.52,2.56),("Hijo",2.6,2.8),("de",2.84,2.88),("Dios,",2.96,3.68),("convierte",3.76,4.24),("estas",4.32,4.56),("piedras",4.6,4.88),("en",4.96,5.12),("pan.",5.28,5.72)]
T2 = [(w, a-5.98, b-5.98) for w, a, b in [("Salta.",6.08,6.84),("Está",6.88,7.08),("escrito",7.12,7.44),("que",7.52,7.6),("los",7.68,7.76),("ángeles",7.84,8.16),("te",8.24,8.32),("van",8.4,8.48),("a",8.507,8.533),("sostener.",8.56,9.36)]]
T3 = [(w, a-9.58, b-9.58) for w, a, b in [("Todo",9.681,9.841),("esto",9.921,10.081),("es",10.161,10.321),("tuyo.",10.361,11.161),("Sin",11.201,11.361),("dolor.",11.401,12.201),("Sin",12.241,12.401),("cruz.",12.481,13.361),("Solo",13.441,13.601),("arrodíllate",13.641,14.161),("ante",14.241,14.401),("mí.",14.481,14.8)]]
JJ = [("¿Tú",.073,.16),("vienes",.24,.64),("a",.72,.76),("mí?",.8,1.36),("Soy",1.68,1.92),("yo",2.08,2.24),("el",2.28,2.32),("que",2.4,2.48),("necesita",2.52,2.96),("que",3.04,3.12),("tú",3.28,3.36),("me",3.44,3.52),("bautices.",3.6,4.46)]
CC = [(w, a-.05, b-.05) for w, a, b in [("Este",.16,.48),("es",.56,.72),("mi",.8,.88),("Hijo",.96,1.2),("amado.",1.28,2.04),("Estoy",2.32,2.8),("muy",2.88,3.2),("contento",3.52,3.88),("con",3.92,4.08),("él.",4.16,4.64)]]
WL = dict(J=JJ, C=CC, S1=S1, S2=S2, S3=S3, S4=S4, T1=T1, T2=T2, T3=T3)
# (qué, pausa después)
O = [((0, 15.62), .22), ((15.72, 23.18), .30), ("J", .15), ("S1", .30), ((23.2, 28.06), .25), ("C", -.35), ((28.08, 43.82), .45), ("T1", .30), ("S2", .40),
     ((43.9, 46.88), .30), ("T2", .45), ((46.96, 52.24), .25), ("S3", .40), ((52.26, 57.36), .30), ("T3", .50), ((57.585, 61.74), .75), ("S4", .45), ((61.76, 94.0), 1.9)]
parts, words, lines, t = [], [], [], 0.0
for q, gap in O:
    if isinstance(q, str): x, ws, who = lin[q], WL[q], q
    else:
        x = mark[int(q[0]*SR):int(q[1]*SR)].copy(); f = int(.012*SR)
        x[:f] *= np.linspace(0, 1, f); x[-f:] *= np.linspace(1, 0, f)
        ws = [(w["text"], max(w["start"], q[0]) - q[0], min(w["end"], q[1]) - q[0]) for w in mw if q[0] <= (w["start"]+w["end"])/2 < q[1] and "[" not in w["text"] and "]" not in w["text"]]; who = "N"
    parts.append((t, x)); lines.append([who, round(t, 3), round(t + len(x)/SR, 3)])
    words += [dict(text=w, start=round(t+a, 3), end=round(t+b, 3), type="word", who=who) for w, a, b in ws]
    t += len(x)/SR + gap
y = np.zeros(int(t*SR))
for a, x in parts:
    i = int(a*SR); n = min(len(x), len(y)-i); y[i:i+n] += x[:n]
from scipy.io import wavfile
wavfile.write(V("voice_full48.wav"), SR, (np.clip(y, -.98, .98)*32767).astype(np.int16))
json.dump({"words": words}, open(V("words_scribe.json"), "w"), ensure_ascii=False)
json.dump(lines, open(V("lineas.json"), "w"))
print("total", round(t, 2)); [print(l) for l in lines]
print(" ".join(f"{w['text']}@{w['start']:.1f}" for w in words))
