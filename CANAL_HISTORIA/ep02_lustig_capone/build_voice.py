# Une intro (pregunta abierta) + cuerpo (sin la frase "Al final te cuento...") + cierre (avance + suscríbete),
# acelera 4 % para quedar < 3 min y escribe voz/voz48.wav y voz/words.txt (tiempos finales).
import json, os, numpy as np, subprocess
from scipy.io import wavfile
H = os.path.dirname(os.path.abspath(__file__)); V = os.path.join(H, "voz")
SR = 48000; SPEED = 1.04
def rd(n):
    sr, a = wavfile.read(os.path.join(V, n)); assert sr == SR
    return a.astype(np.float32) / (32768.0 if a.dtype == np.int16 else 1.0)
def txt(n): return [(l.split()[0], float(l.split()[1]), float(l.split()[2])) for l in open(os.path.join(V, n), encoding="utf-8") if l.strip()]
intro, main, outro = rd("intro.wav"), rd("main.wav"), rd("outro.wav")
mw = [(w["text"], w["start"], w["end"]) for w in json.load(open(os.path.join(V, "main_words.json")))["words"] if w["type"] == "word"]
CUT_A, CUT_B = 15.40, 21.40       # "Al final te cuento ... nadie se lo esperaba."
pieces, words, t = [], [], 0.0
def add(audio, ws, a0, a1, gap_after):
    global t
    seg = audio[int(a0 * SR):int(a1 * SR)]
    pieces.append(seg)
    for w, s, e in ws:
        if a0 <= s < a1: words.append((w, t + s - a0, t + min(e, a1) - a0))
    t += len(seg) / SR
    pieces.append(np.zeros(int(gap_after * SR), np.float32)); t += gap_after
add(intro, txt("intro_words.txt"), 0, 10.40, 0.45)
add(main, mw, 0, CUT_A, 0.15)
add(main, mw, CUT_B, len(main) / SR, 0.55)
add(outro, txt("outro_words.txt"), 0, len(outro) / SR, 0.0)
y = np.concatenate(pieces)
tmp = os.path.join(V, "_raw.wav"); wavfile.write(tmp, SR, (y * 32767).astype(np.int16))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-af", f"atempo={SPEED}", "-ac", "2", "-ar", str(SR), os.path.join(V, "voz48.wav")], check=True)
os.remove(tmp)
NUM = {"cincuenta": "50", "cinco": "5", "treinta": "30", "cien": "100", "dos": "2", "veintisiete": "27", "veinte": "20", "doce": "12"}
out = []; i = 0
while i < len(words):
    w, s, e = words[i]; base = w.strip("¿?.,…:").lower()
    if base == "mil" and i + 1 < len(words) and words[i + 1][0].lower().startswith("novecientos"):
        out.append(("1935", s, words[i + 4][2])); i += 5; continue
    if base in NUM: w = w.lower().replace(base, NUM[base])
    if base == "uno" and s > 150: w = w.replace("uno", "1")
    out.append((w, s, e)); i += 1
with open(os.path.join(V, "words.txt"), "w", encoding="utf-8") as f:
    for w, s, e in out: f.write(f"{w} {s / SPEED:.3f} {e / SPEED:.3f}\n")
print("duración voz:", round(len(y) / SR / SPEED, 2), "s; palabras:", len(out))
