"""Alinea las palabras de un guion a su voz sin modelo externo (gratis).
Uso: python alinear.py guion.txt voice.wav salida.json
Segmentos de habla (silencios < -40 dB) + DP que empareja bloques de frases (entre puntuación) con
bloques de segmentos, minimizando el error de velocidad; dentro de cada bloque reparte por letras.
Admite comas sin pausa (une hasta 4 frases) y pausas dentro de una frase (hasta 10 segmentos)."""
import json, re, sys, numpy as np
from scipy.io import wavfile

txt, wav, out = sys.argv[1:4]
words = open(txt, encoding="utf-8").read().split()
sr, x = wavfile.read(wav)
x = x.astype(np.float32) / 32768
if x.ndim > 1:
    x = x.mean(1)
hop = int(sr * 0.01)
rms = np.sqrt(np.convolve(x ** 2, np.ones(hop) / hop, "same"))[::hop]
q = rms < 10 ** (-40 / 20)
segs = []; i = 0
while i < len(q):
    j = i
    while j < len(q) and q[j] == q[i]:
        j += 1
    if not q[i]:
        segs.append([i / 100, j / 100])
    i = j
m = []
for s in segs:
    if m and s[0] - m[-1][1] < 0.12:
        m[-1][1] = s[1]
    else:
        m.append(s)
segs = [s for s in m if s[1] - s[0] > 0.05]
groups = []; cur = []
for w in words:
    cur.append(w)
    if re.search(r"[.,:?!;]$", w):
        groups.append(cur); cur = []
if cur:
    groups.append(cur)
G, S = len(groups), len(segs)
gl = [sum(len(w) for w in g) + len(g) for g in groups]
dur = [b - a for a, b in segs]
cs = np.cumsum([0] + dur); cg = np.cumsum([0] + gl)
rate = cs[-1] / cg[-1]
MG, MS = 4, 10
INF = 1e18
D = np.full((G + 1, S + 1), INF); B = {}
D[0, 0] = 0
for g in range(1, G + 1):
    for s in range(1, S + 1):
        best = INF; arg = None
        for dg in range(1, min(MG, g) + 1):
            L = cg[g] - cg[g - dg]
            for ds in range(1, min(MS, s) + 1):
                p = D[g - dg, s - ds]
                if p >= INF:
                    continue
                e = (cs[s] - cs[s - ds]) - L * rate
                c = p + e * e / max(1.0, L * rate) + 0.15 * (dg - 1) + 0.05 * (ds - 1)
                if c < best:
                    best, arg = c, (g - dg, s - ds)
        D[g, s] = best; B[(g, s)] = arg
res = []; g, s = G, S
while g > 0:
    pg, ps = B[(g, s)]
    res.append((pg, g, ps, s)); g, s = pg, ps
res.reverse()
outw = []
for pg, g, ps, s in res:
    ws = [w for gg in groups[pg:g] for w in gg]
    sub = segs[ps:s]; tot = sum(b - a for a, b in sub); ln = sum(len(w) + 1 for w in ws); acc = 0

    def at(frac):
        t = frac * tot
        for a, b in sub:
            if t <= b - a:
                return a + t
            t -= b - a
        return sub[-1][1]
    for w in ws:
        st = at(acc / ln); acc += len(w) + 1; en = at(acc / ln)
        outw.append({"w": w, "s": round(st, 3), "e": round(en, 3)})
json.dump(outw, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print(G, "frases", S, "segmentos", len(res), "bloques")
for pg, g, ps, s in res[:: max(1, len(res) // 25)]:
    print(round(segs[ps][0], 2), round(segs[s - 1][1], 2), " ".join(w for gg in groups[pg:g] for w in gg)[:80])
