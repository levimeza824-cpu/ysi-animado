"""Tiempos de palabras sin internet: texto conocido + pausas del audio + sílabas.
Uso: alinear.py guion.txt voice.wav words_raw.json"""
import json, re, sys
import numpy as np
from scipy.io import wavfile

txt, wav, out = sys.argv[1:4]
sr, x = wavfile.read(wav)
x = x.astype(np.float32)
if x.ndim > 1: x = x.mean(1)
x /= (np.abs(x).max() + 1e-9)
hop = int(sr * 0.01)
fr = len(x) // hop
rms = np.array([np.sqrt(np.mean(x[i*hop:(i+1)*hop]**2)) for i in range(fr)])
db = 20 * np.log10(rms + 1e-9)
thr = max(db.max() - 38, -50)
voiced = db > thr
# chunks: voiced runs, joining gaps < 0.12 s
segs, i = [], 0
while i < fr:
    if voiced[i]:
        j = i
        while j < fr and voiced[j]: j += 1
        segs.append([i, j]); i = j
    else: i += 1
merged = []
for s in segs:
    if merged and (s[0] - merged[-1][1]) < 12: merged[-1][1] = s[1]
    else: merged.append(s)
chunks = [(a*0.01, b*0.01) for a, b in merged if (b - a) >= 5]

raw = open(txt, encoding="utf-8").read().split()
def syl(w):
    w = re.sub(r"[^a-záéíóúüñ]", "", w.lower())
    v = re.findall(r"[aeiouáéíóúü]+", w)
    n = 0
    for g in v:  # hiatus of strong vowels counts double
        n += 1 + len(re.findall(r"(?<=[aeoáéó])[aeoáéó]", g))
    return max(1, n)
S = [syl(w) for w in raw]
punct = [bool(re.search(r"[.,:;?!]$", w)) for w in raw]
N, K = len(raw), len(chunks)
cum = np.concatenate([[0], np.cumsum(S)])
speech = sum(b - a for a, b in chunks)
rate = speech / cum[-1]
INF = 1e18
# dp[k][j]: best cost with first k chunks covering words [0, j)
dp = np.full((K + 1, N + 1), INF); bk = np.zeros((K + 1, N + 1), int); dp[0][0] = 0
for k in range(1, K + 1):
    d = chunks[k-1][1] - chunks[k-1][0]
    for j in range(1, N + 1):
        best, arg = INF, 0
        for i in range(max(0, j - 40), j):
            if dp[k-1][i] >= INF: continue
            exp = (cum[j] - cum[i]) * rate
            c = dp[k-1][i] + ((d - exp) / max(exp, 0.3))**2 + (0 if (punct[j-1] or j == N) else 0.6)
            if c < best: best, arg = c, i
        dp[k][j], bk[k][j] = best, arg
assert dp[K][N] < INF, "no alineó"
bounds, j = [], N
for k in range(K, 0, -1):
    i = bk[k][j]; bounds.append((i, j)); j = i
bounds.reverse()
words = []
for (a, b), (i, j) in zip(chunks, bounds):
    tot = cum[j] - cum[i]; t = a
    for w in range(i, j):
        dur = (b - a) * S[w] / tot
        words.append({"w": raw[w], "s": round(t, 3), "e": round(t + dur, 3)}); t += dur
json.dump(words, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print(K, "tramos de voz,", len(words), "palabras")
for (a, b), (i, j) in zip(chunks, bounds):
    print(f"{a:6.2f}-{b:6.2f}  {' '.join(raw[i:j])}")
