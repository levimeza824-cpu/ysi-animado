"""Pasa los tiempos de ElevenLabs Scribe (words_scribe.json) a las palabras EXACTAS del guion (con su puntuación).
Uso: scribe_a_words.py guion.txt words_scribe.json words_raw.json"""
import json, re, sys, difflib
g, sj, out = sys.argv[1:4]
raw = json.load(open(sj, encoding="utf-8"))
raw = raw["words"] if isinstance(raw, dict) else raw
S = []
for x in raw:
    if x["type"] != "word":
        continue
    b = re.sub(r"[^\wáéíóúñü%]", "", x["text"].lower()); s, e = x["start"], x["end"]
    if b == "10": S.append(("diez", s, e))
    elif b == "%": m = (s + e) / 2; S += [("por", s, m), ("ciento", m, e)]
    elif b == "vídeo": S.append(("video", s, e))
    else: S.append((b, s, e))
G = open(g, encoding="utf-8").read().split()
gb = [re.sub(r"[^\wáéíóúñü]", "", w.lower()) for w in G]
sm = difflib.SequenceMatcher(a=gb, b=[x[0] for x in S], autojunk=False)
T = [None] * len(G)
for a, b, n in sm.get_matching_blocks():
    for k in range(n): T[a + k] = (S[b + k][1], S[b + k][2])
print("sin tiempo:", [G[i] for i, t in enumerate(T) if t is None])
for i in range(len(T)):
    if T[i] is None:
        p = T[i - 1][1] if i else 0; j = i
        while T[j] is None: j += 1
        T[i] = (p, T[j][0])
json.dump([{"w": w, "s": round(t[0], 3), "e": round(t[1], 3)} for w, t in zip(G, T)], open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print(len(G), "palabras ->", out)
