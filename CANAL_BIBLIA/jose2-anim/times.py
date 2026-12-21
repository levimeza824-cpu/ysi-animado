# times.json (inicio de cada plano según sus palabras clave) y durs.json (largo de clip de cada plano nuevo).
import json, math, os, re
from plan import S
HERE = os.path.dirname(os.path.abspath(__file__))
W = json.load(open(os.path.join(HERE, "voice", "words_final.json")))
TOTAL = W[-1]["e"] + 0.6
norm = lambda w: re.sub(r"[^\wáéíóúñü]", "", w.lower())
ws = [norm(x["w"]) for x in W]
k = 0; T = []
for s in S:
    key = [norm(x) for x in s[1].split()]
    while ws[k:k + len(key)] != key:
        k += 1
        if k >= len(ws):
            raise SystemExit(f"no encontré {s[1]!r} (plano {s[0]})")
    T.append([s[0], 0.0 if not T else W[k]["s"] - 0.1]); k += len(key)
T.append(["end", TOTAL])
json.dump(T, open(os.path.join(HERE, "times.json"), "w"))
D = {}
for (i, a), (_, b) in zip(T, T[1:]):
    need = b - a + 0.3
    D[i] = max(4, min(8, math.ceil(need * 0.75)))
    print(i, round(a, 2), round(need, 2), D[i] if not isinstance([s for s in S if s[0] == i][0][2], tuple) else "reuse")
json.dump(D, open(os.path.join(HERE, "durs.json"), "w"))
print("total", TOTAL, "clip s:", sum(v for i, v in D.items() if not isinstance([s for s in S if s[0] == int(i)][0][2], tuple)))
