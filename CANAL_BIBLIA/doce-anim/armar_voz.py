# Une las 6 voces en orden del guion -> voice/voice_full48.wav, words_scribe.json, lineas.json
import json, os, subprocess, sys
import numpy as np
from scipy.io import wavfile
HERE = os.path.dirname(os.path.abspath(__file__)); V = lambda f: os.path.join(HERE, "voice", f); SR = 48000
sys.path.insert(0, os.path.join(HERE, "..", "..", "_kit", "motor_sonido"))
from dsp import integrated, st
def load(f): return np.frombuffer(subprocess.check_output(["ffmpeg", "-v", "error", "-i", V(f), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]), np.float32).astype(float)
def lufs(x, t): return x*10**((t-integrated(st(x)))/20)
A = {k: lufs(load(k+".mp3"), -16) for k in ("mark", "jesus", "pedro", "mateo", "fariseo", "judas")}
mw = [(w["text"], w["start"], w["end"]) for w in json.load(open(V("mark_words.json")))["words"] if w["type"] == "word" and "[" not in w["text"]]
def P(s): return [(w.split("@")[0], *map(float, w.split("@")[1].split("-"))) for w in s.split()]
WW = {"jesus": P("Vuelve@.16-.4 a@.44-.48 lo@.56-.64 hondo,@.747-1.16 y@1.36-1.44 echa@1.52-1.76 las@1.84-1.92 redes.@2.04-2.56 No@2.88-2.96 tengas@3.04-3.36 miedo.@3.44-4.08 Desde@4.32-4.56 hoy,@4.64-5 vas@5.2-5.36 a@5.44-5.52 pescar@5.56-6 personas.@6.08-6.9 Sígueme.@7.2-7.8 Los@8.16-8.32 sanos@8.44-8.88 no@8.96-9.04 necesitan@9.12-9.68 médico.@9.76-10.4 Los@10.56-10.64 enfermos@10.72-11.2 sí.@11.28-11.55"),
      "pedro": P("Maestro,@.72-1.45 no@1.68-1.76 hay@1.84-1.92 nada.@2-2.55 Pero@3.1-3.28 si@3.44-3.52 tú@3.6-3.68 lo@3.76-3.84 dices,@3.88-4.52 lo@4.72-4.8 haré.@4.84-5.3 Aléjate@5.76-6.24 de@6.32-6.48 mí,@6.52-6.77 Señor.@6.83-7.4 Soy@7.6-7.76 un@7.8-7.84 hombre@7.92-8.24 malo.@8.32-8.8"),
      "mateo": P("¿Yo?@.2-.8 ¿Estás@1.5-1.84 seguro?@1.92-2.5"), "fariseo": P("¿Por@.07-.24 qué@.32-.4 come@.56-.8 con@.88-.96 esa@1.04-1.2 gente?@1.28-1.95"),
      "judas": P("Maestro,@.24-1 yo@1.28-1.52 nunca@1.6-1.92 te@2-2.08 voy@2.16-2.24 a@2.32-2.4 fallar.@2.52-2.95")}
# (nombre, voz, inicio, fin, pausa después)
O = [("N", "mark", 0, 17.6, .15), ("N", "mark", 17.62, 25.66, .25), ("S1", "jesus", 0, 2.62, .35), ("P1", "pedro", .13, 5.42, .30), ("N", "mark", 25.66, 32.53, .30),
     ("P2", "pedro", 5.5, 8.88, .35), ("S2", "jesus", 2.72, 6.98, .45), ("N", "mark", 32.55, 42.72, .35), ("S3", "jesus", 7.12, 7.95, .75), ("M", "mateo", 0, 2.55, .45),
     ("N", "mark", 42.8, 47.7, .25), ("F", "fariseo", 0, 2.05, .40), ("S4", "jesus", 8.02, 11.6, .55), ("N", "mark", 47.76, 61.1, .45), ("JU", "judas", .12, 3.04, .60),
     ("N", "mark", 61.15, 64.8, .50), ("N", "mark", 64.82, 91.0, 1.9)]
parts, words, lines, t = [], [], [], 0.0
for who, k, a, b, gap in O:
    x = A[k][int(a*SR):int(b*SR)].copy(); f = int(.012*SR); x[:f] *= np.linspace(0, 1, f); x[-f:] *= np.linspace(1, 0, f)
    if k != "mark": wavfile.write(V(f"l_{who}.wav"), SR, (np.clip(x, -.98, .98)*32767).astype(np.int16)); subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", V(f"l_{who}.wav"), "-af", "apad=pad_dur=0.3", "-b:a", "160k", V(f"linea_{who}.mp3")]); os.remove(V(f"l_{who}.wav"))
    ws = [w for w in (mw if k == "mark" else WW[k]) if a <= (w[1]+w[2])/2 < b]
    parts.append((t, x)); lines.append([who, round(t, 3), round(t+len(x)/SR, 3)])
    words += [dict(text={"TRAIDOR.": "traidor.", "JUDAS.": "Judas.", "DINERO.": "dinero."}.get(w, w), start=round(t+max(0, s-a), 3), end=round(t+e-a, 3), type="word", who=who) for w, s, e in ws]
    t += len(x)/SR+gap
y = np.zeros(int(t*SR))
for a, x in parts: i = int(a*SR); n = min(len(x), len(y)-i); y[i:i+n] += x[:n]
wavfile.write(V("voice_full48.wav"), SR, (np.clip(y, -.98, .98)*32767).astype(np.int16))
json.dump({"words": words}, open(V("words_scribe.json"), "w"), ensure_ascii=False); json.dump(lines, open(V("lineas.json"), "w"))
print("total", round(t, 2)); print(lines); print(" ".join(f"{w['text']}@{w['start']:.1f}" for w in words))
