"""Alinea las palabras del guion a la voz sin modelo externo:
segmentos de habla (silencios) + DP que empareja pausas con puntuación + reparto por letras."""
import json, re, numpy as np
from scipy.io import wavfile
txt = open('GUION_v2.md', encoding='utf-8').read().split('## Texto de la voz')[1]
words = txt.split()
sr, x = wavfile.read('voice/voice.wav'); x = x.astype(np.float32) / 32768
hop = int(sr * 0.01); rms = np.sqrt(np.convolve(x**2, np.ones(hop)/hop, 'same'))[::hop]
q = rms < 10**(-40/20); segs = []; i = 0
while i < len(q):
    j = i
    while j < len(q) and q[j] == q[i]: j += 1
    if not q[i]: segs.append([i/100, j/100])
    i = j
m = []
for s in segs:
    if m and s[0]-m[-1][1] < 0.15: m[-1][1] = s[1]
    else: m.append(s)
segs = [s for s in m if s[1]-s[0] > 0.05]
# grupos de palabras entre puntuación
groups = []; cur = []
for w in words:
    cur.append(w)
    if re.search(r'[.,:?!;]$', w): groups.append(cur); cur = []
if cur: groups.append(cur)
L = lambda g: sum(len(w) for w in g) + len(g)
G, S = len(groups), len(segs)
# DP: asignar segmentos contiguos a grupos (cada grupo >=1 segmento) minimizando error de velocidad
dur = [b-a for a, b in segs]; cs = np.cumsum([0]+dur); gl = [L(g) for g in groups]
rate = cs[-1] / sum(gl)
INF = 1e9; D = np.full((G+1, S+1), INF); B = np.zeros((G+1, S+1), int); D[0, 0] = 0
for g in range(1, G+1):
    for s in range(g, S+1):
        for k in range(g-1, s):
            if D[g-1, k] >= INF: continue
            e = (cs[s]-cs[k]) - gl[g-1]*rate
            c = D[g-1, k] + e*e
            if c < D[g, s]: D[g, s] = c; B[g, s] = k
out = []; s = S; spans = []
for g in range(G, 0, -1):
    k = B[g, s]; spans.append((k, s)); s = k
spans.reverse()
for g, (k, s) in zip(groups, spans):
    sub = segs[k:s]; tot = sum(b-a for a, b in sub); ln = L(g); acc = 0
    def at(frac):
        t = frac*tot
        for a, b in sub:
            if t <= b-a: return a+t
            t -= b-a
        return sub[-1][1]
    for w in g:
        st = at(acc/ln); acc += len(w)+1; en = at(acc/ln)
        out.append({"w": w, "s": round(st, 3), "e": round(en, 3)})
json.dump(out, open('words.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print(G, 'grupos', S, 'segmentos')
for g, (k, s) in zip(groups, spans): print(round(segs[k][0],2), round(segs[s-1][1],2), ' '.join(g))
