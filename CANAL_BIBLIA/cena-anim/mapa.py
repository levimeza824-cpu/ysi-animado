"""Tiempos de la versión 1 (con pausas) -> versión 2 (seguida)"""
import json, os
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); W = lambda f: json.load(open(f"{H}/{f}"))["words"]
a, b = W("v1/words_v1.json"), W("voice/words_scribe.json"); assert len(a) == len(b)
X, Y = [0.0], [0.0]
for p, q in zip(a, b):
    for k in ("start", "end"):
        if p[k] > X[-1]+.02 and q[k] >= Y[-1]: X.append(p[k]); Y.append(q[k])
T1, T2 = 174.94, json.load(open(H+"/times.json"))[-1][1]; X.append(T1); Y.append(T2)
R = lambda t: float(np.interp(t, X, Y))
if __name__ == "__main__":
    r = lambda t: t if isinstance(t, str) else round(R(t), 2)
    c = json.load(open(H+"/v1/cfg.json")); c.update(total=T2, cta=r(170.3), q_at=r(12.9), q_end=r(17), suave=.34)
    for k in ("ganchos", "intrigas"): c[k] = [[r(x), r(y), t] for x, y, t in c[k]]
    json.dump(c, open(H+"/cfg.json", "w"), ensure_ascii=False, indent=1)
    s = json.load(open(H+"/v1/sound.json")); s.update(total=T2, cta=r(170.3), music_lufs=-23.5)
    s["sect"] = [[r(x), r(y), "Dm Gm" if n == "drone" else n, max(.42, v)] for x, y, n, v in s["sect"]]   # música seguida, sin huecos
    s["fast"] = [[r(x), r(y)] for x, y in s["fast"]]; s["mid"] = [[r(x), r(y)] for x, y in s["mid"]]; s["glock"] = [r(x) for x in s["glock"]]
    s["timp"] = [[r(x), round(v*.75, 2)] for x, v in s["timp"]]; s["crowd"] = [[r(x), v] for x, v in s["crowd"]]
    json.dump(s, open(H+"/sound.json", "w"), ensure_ascii=False); print({k: c[k] for k in ("total", "cta", "ganchos", "intrigas")})
