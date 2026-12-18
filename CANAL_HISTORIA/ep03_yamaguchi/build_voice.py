# Voz de Erick (1 sola toma) acelerada 5 % para quedar < 3 min; escribe voz/voz48.wav y voz/words.txt (números en cifras).
import json, os, subprocess
H = os.path.dirname(os.path.abspath(__file__)); V = os.path.join(H, "voz")
SPEED = 1.05
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(V, "voz.mp3"), "-af", f"atempo={SPEED}", "-ac", "2", "-ar", "48000",
                os.path.join(V, "voz48.wav")], check=True)
W = [(w["text"], w["start"], w["end"]) for w in json.load(open(os.path.join(V, "words_raw.json")))["words"] if w["type"] == "word"]
# frases numéricas -> cifra (en orden de aparición)
GRUPOS = [("mil novecientos cuarenta y cinco.", "1945."), ("veintinueve", "29"), ("ocho y quince", "8:15"), ("once y dos", "11:02"),
          ("noventa y tres", "93"), ("sesenta y cuatro", "64"), ("dos mil nueve.", "2009."), ("nueve", "9")]
SOLOS = {"dos": "2", "tres": "3", "uno": "1", "dos.": "2."}
out = []; i = 0
while i < len(W):
    hit = False
    for frase, cifra in GRUPOS:
        n = len(frase.split())
        if " ".join(w for w, _, _ in W[i:i + n]).lower().rstrip(",") == frase:
            out.append((cifra, W[i][1], W[i + n - 1][2])); i += n; hit = True; break
    if hit: continue
    w, s, e = W[i]; low = w.lower()
    if low in SOLOS: w = SOLOS[low]
    elif low.rstrip("?.,") in ("días", ) and False: pass
    out.append((w, s, e)); i += 1
with open(os.path.join(V, "words.txt"), "w", encoding="utf-8") as f:
    for w, s, e in out: f.write(f"{w} {s / SPEED:.3f} {e / SPEED:.3f}\n")
print("palabras:", len(out), "fin voz:", round(W[-1][2] / SPEED, 2))
