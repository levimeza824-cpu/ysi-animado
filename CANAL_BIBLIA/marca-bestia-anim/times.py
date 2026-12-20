# times.json: inicio de cada plano según su palabra (buscada en orden); durs.json: duración del clip.
import json, math, os
from plan import S
HERE = os.path.dirname(os.path.abspath(__file__))
W = json.load(open(os.path.join(HERE, "voice", "words.json")))
TOTAL = round(W[-1]["e"] + 1.2, 2)
norm = lambda t: t.strip('"¿¡').rstrip('.,:…"?!¡')
k = 0; T = []
for s in S:
    while norm(W[k]["w"]) != norm(s[1]):
        k += 1
    T.append([s[0], 0.0 if not T else W[k]["s"]]); k += 1
T.append(["end", TOTAL])
json.dump(T, open(os.path.join(HERE, "times.json"), "w"))
D = {}
for (i, a), (_, b) in zip(T, T[1:]):
    need = b - a + 0.3
    D[i] = max(4, min(6, math.ceil(need * 0.75)))
    print(i, round(a, 2), round(need, 2), D[i])
json.dump(D, open(os.path.join(HERE, "durs.json"), "w"))
print("TOTAL", TOTAL, "clip s:", sum(D.values()), "n", len(D))
