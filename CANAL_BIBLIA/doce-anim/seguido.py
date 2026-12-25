"""Versión seguida del capítulo 2 (25 dic 2026): quita las pausas largas de la voz ya grabada, mete el avance del cap. 3 con la frase real de Jesús
y pasa todos los tiempos (planos, música, letreros) a la línea nueva. v1/ = versión anterior.  from seguido import F"""
import json, os, bisect, numpy as np
from scipy.io import wavfile
H = os.path.dirname(os.path.abspath(__file__)); R = lambda f: json.load(open(H+"/v1/"+f)); MX = .275
SR, v = wavfile.read(H+"/v1/voice_full48.wav"); v = v.astype(float)/32768
n = 480; e = np.sqrt(np.mean(v[:len(v)//n*n].reshape(-1, n)**2, 1)+1e-12); q = e < .006; CUT = []; i0 = None
for i, z in enumerate(list(q)+[False]):
    if z and i0 is None: i0 = i
    if not z and i0 is not None:
        a, b = i0*.01, i*.01; i0 = None; m = {61: .5, 60: .3}.get(int(a), MX)
        if b-a > m and b < 124: CUT.append((a+m*.55, b-m*.45))
INS = 122.46   # aquí entra el avance: "Esta es una casa para orar…" (voz del cap. 3)
s2 = [l for l in json.load(open(H+"/../mesas-anim/voice/lineas.json")) if l[0] == "S2"][0]; G1, G2 = .12, .04; EX = G1+(s2[2]-s2[1])+G2
def F(t):
    t = float(t); u = t-sum(max(0, min(t, b)-a) for a, b in CUT); return round(u+(EX if t > INS else 0), 3)
def inv(u):   # tiempo nuevo -> viejo (sin contar el avance)
    X = [0.0]; Y = [0.0]
    for a, b in CUT: X += [X[-1]+a-Y[-1]]*1; Y += [a]; X += [X[-1]+1e-6]; Y += [b]
    X.append(X[-1]+200); Y.append(Y[-1]+200); return np.interp(u, X, Y)
AV = F(INS)+G1
if __name__ == "__main__":
    f = int(.012*SR); seg = []; p = 0.0
    def tr(a, b):
        y = v[int(a*SR):int(b*SR)].copy(); y[:f] *= np.linspace(0, 1, f); y[-f:] *= np.linspace(1, 0, f); return y
    _, w3 = wavfile.read(H+"/../mesas-anim/voice/voice_full48.wav"); w3 = w3.astype(float)/32768; av = w3[int(s2[1]*SR):int(s2[2]*SR)].copy()
    y = np.zeros(int(F(126.54)*SR)+10)
    B = sorted([c[0] for c in CUT]+[INS, len(v)/SR]); A = sorted([0.0]+[c[1] for c in CUT]+[INS])
    for a, b in zip(A, B): x = tr(a, b); i = int(F(a+1e-4)*SR); m = min(len(x), len(y)-i); y[i:i+m] += x[:m]
    i = int(AV*SR); y[i:i+len(av)] += av; wavfile.write(H+"/voice/voice_full48.wav", SR, (np.clip(y, -.98, .98)*32767).astype(np.int16))
    W = [dict(w, start=F(w["start"]), end=max(F(w["end"]), F(w["start"])+.05)) for w in R("words_scribe.json")["words"]]
    W += [dict(w, start=round(w["start"]-s2[1]+AV, 3), end=round(w["end"]-s2[1]+AV, 3)) for w in json.load(open(H+"/../mesas-anim/voice/words_scribe.json"))["words"] if s2[1]-.02 <= w["start"] < s2[2]]
    W.sort(key=lambda w: w["start"]); json.dump({"words": W}, open(H+"/voice/words_scribe.json", "w"), ensure_ascii=False)
    json.dump([[l[0], F(l[1]), F(l[2])] for l in R("lineas.json")], open(H+"/voice/lineas.json", "w"))
    # planos
    MOV = {19: 60.12, 20: 62.2, 28: 84.62}
    T = [[i, F(MOV.get(i, t)) if t else 0.0] for i, t in R("times.json")]; vu = next(w["start"] for w in W if w["text"].startswith("vuelca"))
    k = [t[0] for t in T].index(41); T[k:k+1] = [[43, T[k][1]], [41, round(vu-.45, 3)], [44, round(AV, 3)]]; T[-2][1] = round(AV+4.57, 3); k = [t[0] for t in T].index(5); T.insert(k, [45, round(next(w['start'] for w in W if w['text'] == 'muy')-.04, 3)])
    json.dump(T, open(H+"/times.json", "w")); TOT = T[-1][1]
    C = R("cfg.json"); C.update(total=TOT, cta=F(122.55), q_at=F(C["q_at"]), q_end=F(C["q_end"]), suave=.34, bub="SÍGUEME")
    for g in ("ganchos", "carteles"): C[g] = [[F(a) if a else 0.0, F(b), x] for a, b, x in C[g]]
    C["intrigas"] = [[F(a), F(b), x] for a, b, x in ((26.6, 30.6, "¿POR QUÉ LE PIDE ESO?"), (52.5, 56.6, "¿POR QUÉ LO ODIAN TODOS?"), (77.4, 81.7, "¿A QUIÉN VA A ELEGIR?"), (91.0, 93.8, "¿DICE LA VERDAD?"))]+[[dict(map(tuple, T))[43]+.1, F(122.4)+EX-.05, "PRÓXIMO CAPÍTULO: JESÚS VUELCA LAS MESAS"]]
    json.dump(C, open(H+"/cfg.json", "w"), ensure_ascii=False, indent=1)
    M = R("sound.json"); g = lambda t: F(t) if isinstance(t, (int, float)) else t; M.update(total=TOT, cta=F(122.55))
    M["sect"] = [[g(a), g(b), c, x] for a, b, c, x in M["sect"]]
    for s_ in ("fast", "mid"): M[s_] = [[g(a), g(b)] for a, b in M[s_]]
    M["fast"][-1][1] = M["cta"]; M["glock"] = [g(a) for a in M["glock"]]; M["timp"] = [[g(a), b] for a, b in M["timp"]]+[[AV, .8], [AV+2.2, .7]]; M["timp"].sort(); M["crowd"] = [[g(a), b] for a, b in M["crowd"]]
    json.dump(M, open(H+"/sound.json", "w")); print("TOTAL", TOT, "avance", AV); print([(a[0], round(b[1]-a[1], 2)) for a, b in zip(T, T[1:])])
