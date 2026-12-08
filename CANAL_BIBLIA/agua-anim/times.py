# Calcula times.json (inicio de cada plano según la palabra) y la duración de clip de cada plano nuevo.
import json, math, os
from plan import S
HERE = os.path.dirname(os.path.abspath(__file__))
TOTAL = 149.3
raw = json.load(open(os.path.join(HERE, "voice", "words_scribe.json")))["words"]
ws = [(x["text"].strip('"¿¡').rstrip('.,:…"?!¡'), x["start"]) for x in raw if x["type"] == "word"]
k = 0; T = []
for s in S:
    w = s[1]
    while ws[k][0].strip('"¿¡') != w:
        k += 1
    T.append([s[0], 0.0 if not T else ws[k][1]]); k += 1
T.append(["end", TOTAL])
json.dump(T, open(os.path.join(HERE, "times.json"), "w"))
D = {}
for (i, a), (_, b) in zip(T, T[1:]):
    need = b - a + 0.3
    D[i] = max(4, min(10, math.ceil(need * 0.85)))
    print(i, round(a, 2), round(need, 2), D[i] if not isinstance([s for s in S if s[0] == i][0][2], tuple) else "reuse")
json.dump(D, open(os.path.join(HERE, "durs.json"), "w"))
print("clip s:", sum(v for i, v in D.items() if not isinstance([s for s in S if s[0] == int(i)][0][2], tuple)))
