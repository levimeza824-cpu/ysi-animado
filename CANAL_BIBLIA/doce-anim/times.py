# times.json: inicio de cada plano según su palabra (en orden)
import json, os
from plan import S
H = os.path.dirname(os.path.abspath(__file__)); ws = json.load(open(H+"/voice/words_scribe.json"))["words"]; lin = json.load(open(H+"/voice/lineas.json"))
tot = lin[-1][2] + 1.9; k = 0; T = []
L = {l[0]: l for l in lin}
for s in S:
    if s[5] in L: a = L[s[5]][1]; k = next(i for i, w in enumerate(ws) if w["start"] >= a)
    else:
        while ws[k]["text"].rstrip(".,:?!¡") != s[1]: k += 1
        a = ws[k]["start"] - .04
    T.append([s[0], round(max(0, a) if T else 0.0, 3)]); k += 1
T.append(["end", round(tot, 2)]); json.dump(T, open(H+"/times.json", "w"))
for (i, a), (_, b) in zip(T, T[1:]): print(i, [s for s in S if s[0]==i][0][5], a, round(b-a, 2))
