"""Junta el guion exacto con los tiempos de Whisper ("palabra@ini-fin").
Uso: alinear_whisper.py guion.txt whisper.txt words_raw.json [duración]"""
import difflib, json, re, sys
W = open(sys.argv[1], encoding="utf-8").read().split()
H = [(m[1], float(m[2]), float(m[3])) for m in re.finditer(r"(\S+)@([\d.]+)-([\d.]+)", open(sys.argv[2], encoding="utf-8").read())]
n = lambda s: re.sub(r"[^\wáéíóúñü]", "", s.lower())
syl = lambda w: max(1, len(re.findall(r"[aeiouáéíóúü]+", n(w))))
a, b = [n(w) for w in W], [n(h[0]) for h in H]
T = [None] * len(W)
for o, i0, i1, j0, j1 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
    if o == "equal":
        for k in range(i1 - i0): T[i0 + k] = H[j0 + k][1:]
    elif i1 > i0:
        s = H[j0][1] if j1 > j0 else (T[i0 - 1][1] if i0 else 0)
        e = H[j1 - 1][2] if j1 > j0 else (H[j0][1] if j0 < len(H) else s + 0.3 * (i1 - i0))
        print("reparto:", W[i0:i1], "<-", [h[0] for h in H[j0:j1]], s, e)
        tot = sum(syl(w) for w in W[i0:i1]); t = s
        for k in range(i0, i1):
            d = (e - s) * syl(W[k]) / tot; T[k] = (t, t + d); t += d
json.dump([{"w": w, "s": round(t[0], 3), "e": round(max(t[1], t[0] + 0.05), 3)} for w, t in zip(W, T)], open(sys.argv[3], "w"), ensure_ascii=False, indent=0)
