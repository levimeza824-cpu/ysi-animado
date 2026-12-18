# Voz de Erick (1 toma): recorta pausas largas (silencios >0,45 s quedan en 0,35 s) y acelera para quedar < 3 min.
# Escribe voz/voz48.wav y voz/words.txt (números en cifras, tiempos ya ajustados).
import json, os, re, subprocess, numpy as np
from scipy.io import wavfile
H = os.path.dirname(os.path.abspath(__file__)); V = os.path.join(H, "voz")
from plan import SP as SPEED
KEEP = 0.35
raw = os.path.join(V, "voz_raw48.wav")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(V, "voz.mp3"), "-ac", "2", "-ar", "48000", raw], check=True)
log = subprocess.run(["ffmpeg", "-i", raw, "-af", "silencedetect=noise=-40dB:d=0.45", "-f", "null", "-"], capture_output=True, text=True).stderr
st = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", log)]; en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", log)]
sr, a = wavfile.read(raw)
cuts = []   # (inicio, fin) de lo que se quita, en s del original
for s, e in zip(st, en):
    if e - s > KEEP:
        m = KEEP / 2; cuts.append((s + m, e - m))
keep = np.ones(len(a), bool)
for s, e in cuts: keep[int(s * sr):int(e * sr)] = False
wavfile.write(os.path.join(V, "voz_trim.wav"), sr, a[keep])
def remap(t):
    return t - sum(min(e, t) - s for s, e in cuts if s < t)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(V, "voz_trim.wav"), "-af", f"atempo={SPEED}", "-ac", "2", "-ar", "48000",
                os.path.join(V, "voz48.wav")], check=True)
W = [(w["text"], remap(w["start"]), remap(w["end"])) for w in json.load(open(os.path.join(V, "words_raw.json")))["words"] if w["type"] == "word"]
GRUPOS = [("dos mil veintitrés.", "2023."), ("treinta y cinco.", "35."), ("treinta.", "30."), ("trece", "13"), ("cuarenta.", "40."),
          ("cuarenta", "40"), ("once", "11"), ("nueve.", "9."), ("nueve", "9"), ("cuatro.", "4."), ("cuatro", "4"), ("tres", "3"),
          ("cien", "100"), ("doce", "12"), ("dos.", "2."), ("dos", "2")]
out = []; i = 0
while i < len(W):
    hit = False
    for frase, cifra in GRUPOS:
        n = len(frase.split())
        if " ".join(w for w, _, _ in W[i:i + n]).lower() == frase:
            out.append((cifra, W[i][1], W[i + n - 1][2])); i += n; hit = True; break
    if hit: continue
    w, a_, b = W[i]
    if w.lower() == "uno" and i + 1 < len(W) and W[i + 1][0] == "o": w = "1"
    out.append((w, a_, b)); i += 1
with open(os.path.join(V, "words.txt"), "w", encoding="utf-8") as f:
    for w, s, e in out: f.write(f"{w.replace(' ', '')} {s / SPEED:.3f} {e / SPEED:.3f}\n")
print("cortes:", len(cuts), "quitado:", round(sum(e - s for s, e in cuts), 2), "palabras:", len(out), "fin voz:", round(W[-1][2] / SPEED, 2))
