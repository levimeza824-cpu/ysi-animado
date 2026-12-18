# Voz de Erick (1 sola toma) acelerada 9 % para quedar < 3 min; escribe voz/voz48.wav y voz/words.txt (números en cifras).
import json, os, subprocess
H = os.path.dirname(os.path.abspath(__file__)); V = os.path.join(H, "voz")
from plan import SP as SPEED
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(V, "voz.mp3"), "-af", f"atempo={SPEED}", "-ac", "2", "-ar", "48000",
                os.path.join(V, "voz48.wav")], check=True)
W = [(w["text"], w["start"], w["end"]) for w in json.load(open(os.path.join(V, "words_raw.json")))["words"] if w["type"] == "word"]
# frases numéricas -> cifra (se prueban en este orden en cada posición)
GRUPOS = [("mil novecientos sesenta y dos.", "1962."), ("mil novecientos sesenta", "1960,"), ("mil novecientos setenta y nueve", "1979,"),
          ("dos mil trece", "2013,"), ("treinta y seis", "36"), ("ochenta y tres", "83"), ("doscientos mil", "200.000"),
          ("dos.", "2."), ("cincuenta", "50"), ("once", "11"), ("dos", "2"), ("tres", "3")]
out = []; i = 0
while i < len(W):
    hit = False
    for frase, cifra in GRUPOS:
        n = len(frase.split())
        if " ".join(w for w, _, _ in W[i:i + n]).lower().rstrip(",") == frase:
            out.append((cifra, W[i][1], W[i + n - 1][2])); i += n; hit = True; break
    if hit: continue
    w, a, b = W[i]
    if w.lower() == "uno" and i + 1 < len(W) and W[i + 1][0] == "o": w = "1"   # "comenta uno o dos"
    out.append((w, a, b)); i += 1
with open(os.path.join(V, "words.txt"), "w", encoding="utf-8") as f:
    for w, s, e in out: f.write(f"{w} {s / SPEED:.3f} {e / SPEED:.3f}\n")
print("palabras:", len(out), "fin voz:", round(W[-1][2] / SPEED, 2))
