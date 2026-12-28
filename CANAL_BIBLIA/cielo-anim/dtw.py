"""Alinea el sonido de cada clip hablado con la voz real (sin whisper) y escribe clip_w.txt + voice/plano_words.json para labios.py. uso: dtw.py [planos]"""
import json, os, subprocess, sys, numpy as np
from scipy.signal import stft
from scipy.ndimage import gaussian_filter1d
os.chdir(os.path.dirname(os.path.abspath(__file__))); SG = json.load(open("segs.json")); W = json.load(open("voice/words_scribe.json"))["words"]
T = {str(a): b for a, b in json.load(open("times.json"))}; ids = sorted(SG, key=lambda k: T[k]); ks = [str(k) for k, _ in json.load(open("times.json"))]
FIN = {a: T[b] for a, b in zip(ks, ks[1:])}; R = 16000; HP = 160
def au(f): return np.frombuffer(subprocess.check_output(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", str(R), "-f", "f32le", "-"]), np.float32)
mel = np.array([[max(0, 1-abs(f-c)/w) for f in np.arange(257)*R/512] for c, w in zip(np.geomspace(150, 6500, 28), np.geomspace(60, 900, 28))])
def ft(x):
    Z = np.abs(stft(x, R, nperseg=512, noverlap=512-HP)[2]); M = np.log(mel@Z+1e-4*max(1e-3, Z.max())); e = M.mean(0); M = M-M.mean(0)*.6; M = (M-M.mean(1, keepdims=True))/(M.std(1, keepdims=True)+1e-3)
    return np.r_[M, 1.5*(gaussian_filter1d(e, 1)[None]-e.mean())/e.std()]
LW = json.load(open("voice/plano_words.json")) if os.path.exists("voice/plano_words.json") else {}; O = {l.split(".")[0]: l for l in open("clip_w.txt")} if os.path.exists("clip_w.txt") else {}
for k in sys.argv[1:] or ids:
    f = f"vid/{k}_orig.mp4"
    if not os.path.exists(f): print("falta", k); continue
    A, _, d = SG[k]; v = au(f"ref/voz/{k}.mp3"); c = au(f); a, b = ft(v), ft(c); e = np.array([np.abs(v[max(0, z*HP-160):z*HP+160]).max() for z in range(a.shape[1])])/np.abs(v).max(); a /= np.linalg.norm(a, axis=0)+1e-6; b /= np.linalg.norm(b, axis=0)+1e-6
    C = 1-a.T@b; n, m = C.shape; D = np.full((n+1, m+1), 1e9); D[0, :(140 if k == '29' else 30)] = 0; B = np.zeros((n+1, m+1), int)   # el clip puede empezar y acabar con silencio
    for i in range(1, n+1):
        for j in range(1, m+1):
            q = (D[i-1, j-1], D[i-1, j]+.12, D[i, j-1]+(.02 if e[i-1] < .06 else .12)); s = int(np.argmin(q)); D[i, j] = C[i-1, j-1]+q[s]; B[i, j] = s
    j = int(D[n, 1:].argmin())+1; i = n; P = []
    while i > 0 and j > 0:
        P.append((i-1, j-1)); s = B[i, j]
        if s != 2: i -= 1
        if s != 1: j -= 1
    P = np.array(P[::-1]); xs = np.arange(n); y = np.array([np.median(P[P[:, 0] == x, 1]) for x in xs])*HP/R; g = lambda t: float(np.interp(t-A, xs*HP/R, y))
    cost = float(np.mean([C[p[0], p[1]] for p in P])); w = [x for x in W if T[k]-.12 <= x["start"] and x["end"] <= FIN[k]+.3 and x["start"] < FIN[k]-.05 and x["type"] == "word"]
    LW[k] = [[x["text"].strip("¿?¡!.,"), round(x["start"]-T[k], 3), round(x["end"]-T[k], 3)] for x in w]
    fin = lambda x: min(max(g(x['end']), g(x['start'])+.04), g(x['start'])+1.2*(x['end']-x['start'])+.05)   # la pausa del clip no se pega al final de la palabra
    if k == "25": g = lambda t, g0=g: (t-A)*1.03+(.6 if t-A > .9 else 0)   # "¿Oyen eso?" (pausa) "Parece un huracán": el viento del clip confunde la comparación
    O[k] = f"{k}.mp4 "+" ".join(f"{x['text'].strip('¿?¡!.,')}@{g(x['start']):.2f}-{fin(x):.2f}" for x in w)+"\n"
    off = [round(g(x["start"])-(x["start"]-T[k]), 2) for x in w]; print(k, "costo %.2f" % cost, "adelanto por palabra", off, "" if cost < .45 else "<<<")
json.dump(LW, open("voice/plano_words.json", "w"), ensure_ascii=False); open("clip_w.txt", "w").write("".join(O[k] for k in ids if k in O))
