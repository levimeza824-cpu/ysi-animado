"""Une las voces de un capítulo. uso: voz.py <carpeta>
guion.json: {"cola": 1.9, "lineas": [[id, voz, texto, pausa_después], ...]}  id "N" = narrador
voice/<voz>.mp3 + voice/<voz>_w.txt (whisper: palabra@ini-fin …) -> voice_full48.wav, words_scribe.json, lineas.json, linea_<id>.mp3 (>=2.6 s), linea_words.json"""
import json, os, subprocess, sys, re, difflib, unicodedata
import numpy as np
from scipy.io import wavfile
C = os.path.abspath(sys.argv[1]); V = lambda f: os.path.join(C, "voice", f); SR = 48000
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_kit", "motor_sonido"))
from dsp import integrated, st
G = json.load(open(C+"/guion.json"))
def load(f): return np.frombuffer(subprocess.check_output(["ffmpeg", "-v", "error", "-i", V(f), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]), np.float32).astype(float)
def norm(w): return re.sub(r"[^a-z0-9ñ]", "", "".join(c for c in unicodedata.normalize("NFD", w.lower()) if unicodedata.category(c) != "Mn"))
def align(txt, wh):
    """tiempos de whisper para cada palabra del guion real"""
    a = [norm(w) for w in txt]; b = [norm(w[0]) for w in wh]; out = [None]*len(a)
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if tag == "equal":
            for i, j in zip(range(i1, i2), range(j1, j2)): out[i] = wh[j][1:]
        elif tag == "replace":
            s, e = wh[j1][1], wh[j2-1][2]; L = np.cumsum([0]+[len(x)+1 for x in a[i1:i2]]); L = s+(e-s)*L/L[-1]
            for k, i in enumerate(range(i1, i2)): out[i] = (float(L[k]), float(L[k+1]))
            print("  distinto:", txt[i1:i2], "<-", [w[0] for w in wh[j1:j2]])
        elif tag == "delete": print("  FALTA en el audio:", txt[i1:i2])
        else: print("  SOBRA en el audio:", [w[0] for w in wh[j1:j2]])
    for i, o in enumerate(out):
        if o is None: p = out[i-1][1] if i else 0.0; out[i] = (p, p+.05)
    return out
A, T, pos = {}, {}, {}
for k in dict.fromkeys(l[1] for l in G["lineas"]):
    x = load(k+".mp3"); A[k] = x*10**((-16-integrated(st(x)))/20)
    wh = [(m[0], float(m[1]), float(m[2])) for m in re.findall(r"(\S+)@([\d.]+)-([\d.]+)", open(V(k+"_w.txt")).read())]
    tx = " ".join(l[2] for l in G["lineas"] if l[1] == k).split(); print(k, round(len(x)/SR, 2), "s"); T[k] = align(tx, wh); pos[k] = 0
def env(x): n = 480; return np.sqrt(np.mean(x[:len(x)//n*n].reshape(-1, n)**2, 1)+1e-12)
words, lines, parts, LW, t = [], [], [], {}, 0.0
for who, k, txt, gap in G["lineas"]:
    W = txt.split(); i = pos[k]; pos[k] += len(W); tt = T[k][i:i+len(W)]
    lo = T[k][i-1][1] if i else 0.0; hi = T[k][i+len(W)][0] if i+len(W) < len(T[k]) else len(A[k])/SR
    a0, b0 = max(lo-.05, 0), min(hi+.05, len(A[k])/SR); x = A[k][int(a0*SR):int(b0*SR)]; e = env(x); on = np.where(e > .012)[0]
    # solo la voz de esta línea: quita silencios de las puntas (y restos cortos de la línea vecina)
    s0 = max(0, on[0]*.01-.05, tt[0][0]-a0-.18); s1 = min(len(x)/SR, on[-1]*.01+.12, tt[-1][1]-a0+.5); x = x[int(s0*SR):int(s1*SR)].copy(); a = a0+s0
    f = int(.012*SR); x[:f] *= np.linspace(0, 1, f); x[-f:] *= np.linspace(1, 0, f)
    rel = [(max(0, p-a), min(len(x)/SR, max(q-a, p-a+.05))) for p, q in tt]
    if who != "N":
        wavfile.write(V("tmp.wav"), SR, (np.clip(x, -.98, .98)*32767).astype(np.int16)); d = max(2.6, len(x)/SR+.3)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", V("tmp.wav"), "-af", "apad", "-t", f"{d:.2f}", "-b:a", "160k", V(f"linea_{who}.mp3")]); os.remove(V("tmp.wav"))
        LW[who] = [[w, round(p, 3), round(q, 3)] for w, (p, q) in zip(W, rel)]
    mp = G.get("max_pausa") if who == "N" else G.get("max_pausa_dialogo")
    if mp:   # acorta los silencios largos del narrador (guion.json "max_pausa": segundos)
        e = env(x); q = e < .012; cut = []; i0 = None
        for n_, z in enumerate(list(q)+[False]):
            if z and i0 is None: i0 = n_
            if not z and i0 is not None:
                if (n_-i0)*.01 > mp and i0 > 0 and n_ < len(q): c0 = i0*.01+mp/2; cut.append((c0, c0+(n_-i0)*.01-mp))
                i0 = None
        z_ = np.where(e > .009)[0]; h0, h1 = max(0, z_[0]*.01-.04), min(len(x)/SR, z_[-1]*.01+.11)   # puntas sin silencio
        cut = [(0, h0)]+cut+[(h1, len(x)/SR)]
        g = lambda u: u-sum(max(0, min(u, d)-c) for c, d in cut)
        f2 = int(.006*SR); seg = []; p0 = 0
        for c, d in cut+[(len(x)/SR, 0)]:
            y_ = x[int(p0*SR):int(c*SR)].copy()
            if len(y_) < 2*f2: p0 = d; continue
            y_[:f2] *= np.linspace(0, 1, f2); y_[-f2:] *= np.linspace(1, 0, f2); seg.append(y_); p0 = d
        x = np.concatenate(seg); rel = [(g(p), max(g(p)+.05, g(q_))) for p, q_ in rel]
    if who != "N": LW[who] = [[w, round(p, 3), round(q, 3)] for w, (p, q) in zip(W, rel)]   # tiempos ya sin pausas
    parts.append((t, x)); lines.append([who, round(t, 3), round(t+len(x)/SR, 3)])
    words += [dict(text=w, start=round(t+p, 3), end=round(t+q, 3), type="word", who=who) for w, (p, q) in zip(W, rel)]
    t += len(x)/SR+gap
t += G["cola"]-G["lineas"][-1][3]; y = np.zeros(int(t*SR))
for a, x in parts: i = int(a*SR); n = min(len(x), len(y)-i); y[i:i+n] += x[:n]
wavfile.write(V("voice_full48.wav"), SR, (np.clip(y, -.98, .98)*32767).astype(np.int16))
json.dump({"words": words}, open(V("words_scribe.json"), "w"), ensure_ascii=False); json.dump(lines, open(V("lineas.json"), "w")); json.dump(LW, open(V("linea_words.json"), "w"), ensure_ascii=False)
print("TOTAL", round(t, 2)); print(" ".join(f"{l[0]}:{l[1]:.2f}-{l[2]:.2f}" for l in lines)); print(" ".join(f"{w['text']}@{w['start']:.1f}" for w in words))
