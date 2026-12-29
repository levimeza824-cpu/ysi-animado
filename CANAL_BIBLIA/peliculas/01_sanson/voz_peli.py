"""Versión para películas: narrador = ids N*, K*, L*; pares *yt / *sig en la misma ventana.
Une las voces de un capítulo. uso: voz.py <carpeta>
guion.json: {"cola": 1.9, "lineas": [[id, voz, texto, pausa_después], ...]}  id "N" = narrador
voice/<voz>.mp3 + voice/<voz>_w.txt (whisper: palabra@ini-fin …) -> voice_full48.wav, words_scribe.json, lineas.json, linea_<id>.mp3 (>=2.6 s), linea_words.json"""
import json, os, subprocess, sys, re, difflib, unicodedata
import numpy as np
from scipy.io import wavfile
C = os.path.abspath(sys.argv[1]); V = lambda f: os.path.join(C, "voice", f); SR = 48000
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_kit", "motor_sonido"))
from dsp import integrated, st
G = json.load(open(C+"/guion.json"))
NAR = lambda w: w[0] in "NKL"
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
A, T, pos, RAW = {}, {}, {}, {}
for k in dict.fromkeys(l[1] for l in G["lineas"]):
    x = load(k+".mp3"); A[k] = x*10**((-16-integrated(st(x)))/20)
    wh = [(m[0], float(m[1]), float(m[2])) for m in re.findall(r"(\S+)@([\d.]+)-([\d.]+)", open(V(k+"_w.txt")).read())]
    tx = " ".join(l[2] for l in G["lineas"] if l[1] == k).split(); print(k, round(len(x)/SR, 2), "s"); T[k] = align(tx, wh); RAW[k] = [w[1:] for w in wh]; pos[k] = 0
def env(x): n = 480; return np.sqrt(np.mean(x[:len(x)//n*n].reshape(-1, n)**2, 1)+1e-12)
def corte(k, i, fin):
    """segundo donde empieza la palabra i de una toma (fin=False) o donde termina la i-1 (fin=True): centro del silencio más largo entre ella y su vecina REAL
    en el audio (también si la vecina es una sobra que no está en el guion). Los tiempos de whisper no son exactos."""
    R = RAW[k]
    if fin: p = T[k][i-1]; sig = [w for w in R if w[0] >= p[1]-.06 and w[0] > p[0]+.03]; n = sig[0] if sig else None
    else: n = T[k][i]; ant = [w for w in R if w[1] <= n[0]+.06 and w[0] < n[0]-.03]; p = ant[-1] if ant else None
    if p is None: return 0.0
    if n is None: return len(A[k])/SR
    a, b = p[0]+.08, max(n[0]+.3, p[1]+.1); b = min(b, n[1]+.15); e = env(A[k][int(a*SR):int(b*SR)]); q = e < .012; m = (0, 0); i0 = None
    for n_, z in enumerate(list(q)+[False]):
        if z and i0 is None: i0 = n_
        if not z and i0 is not None:
            if n_-i0 > m[1]-m[0]: m = (i0, n_)
            i0 = None
    if m[1]-m[0] < 5: print("  OJO: sin silencio entre", k, p, n); m = (int(np.argmin(e)),)*2
    return a+(m[0]+m[1])*.005
words, lines, parts, LW, t = [], [], [], {}, 0.0; sig, wsig, SIG = [], [], {}
for who, k, txt, gap in G["lineas"]:
    W = txt.split(); i = pos[k]; pos[k] += len(W); tt = T[k][i:i+len(W)]
    a0, b0 = corte(k, i, False), corte(k, i+len(W), True); x = A[k][int(a0*SR):int(b0*SR)]; e = env(x); on = np.where(e > .006)[0]
    # solo la voz de esta línea, con la última palabra entera hasta que se apaga
    s0 = max(0, on[0]*.01-.05); s1 = min(len(x)/SR, on[-1]*.01+.14); x = x[int(s0*SR):int(s1*SR)].copy(); a = a0+s0
    f = int(.012*SR); x[:f] *= np.linspace(0, 1, f); f = min(int(.06*SR), len(x)); x[-f:] *= np.linspace(1, 0, f)
    rel = [(max(0, p-a), min(len(x)/SR, max(q-a, p-a+.05))) for p, q in tt]
    if not NAR(who):
        wavfile.write(V("tmp.wav"), SR, (np.clip(x, -.98, .98)*32767).astype(np.int16)); d = max(2.6, len(x)/SR+.3)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", V("tmp.wav"), "-af", "apad", "-t", f"{d:.2f}", "-b:a", "160k", V(f"linea_{who}.mp3")]); os.remove(V("tmp.wav"))
        LW[who] = [[w, round(p, 3), round(q, 3)] for w, (p, q) in zip(W, rel)]
    mp = G.get("max_pausa") if NAR(who) else G.get("max_pausa_dialogo")
    if mp:   # acorta los silencios largos del narrador (guion.json "max_pausa": segundos)
        e = env(x); q = e < .008; cut = []; i0 = None
        for n_, z in enumerate(list(q)+[False]):
            if z and i0 is None: i0 = n_
            if not z and i0 is not None:
                if (n_-i0)*.01 > mp and i0 > 0 and n_ < len(q): c0 = i0*.01+mp/2; cut.append((c0, c0+(n_-i0)*.01-mp))
                i0 = None
        z_ = np.where(e > .006)[0]; h0, h1 = max(0, z_[0]*.01-.04), min(len(x)/SR, z_[-1]*.01+.13)   # puntas sin silencio
        cut = [(0, h0)]+cut+[(h1, len(x)/SR)]
        g = lambda u: u-sum(max(0, min(u, d)-c) for c, d in cut)
        f2 = int(.02*SR); seg = []; p0 = 0
        for c, d in cut+[(len(x)/SR, 0)]:
            y_ = x[int(p0*SR):int(c*SR)].copy()
            if len(y_) < 2*f2: p0 = d; continue
            y_[:f2] *= np.linspace(0, 1, f2); y_[-f2:] *= np.linspace(1, 0, f2); seg.append(y_); p0 = d
        x = np.concatenate(seg); rel = [(g(p), max(g(p)+.05, g(q_))) for p, q_ in rel]
    if not NAR(who):   # tiempos y audio ya sin pausas: el clip se pide con esta misma voz y no hay que recortarlo
        LW[who] = [[w, round(p, 3), round(q, 3)] for w, (p, q) in zip(W, rel)]
        if mp:
            wavfile.write(V("tmp.wav"), SR, (np.clip(x, -.98, .98)*32767).astype(np.int16)); d = max(2.6, len(x)/SR+.3)
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", V("tmp.wav"), "-af", "apad", "-t", f"{d:.2f}", "-b:a", "160k", V(f"linea_{who}.mp3")]); os.remove(V("tmp.wav"))
    niv = integrated(st(np.tile(x, max(1, int(np.ceil(3*SR/len(x))))))); x = x*10**(np.clip(-17-niv, -4, 7)/20); pk = np.abs(x).max(); x = x*min(1, .95/pk)   # susurros que se oigan, gritos sin saturar
    if who.endswith("sig"):   # misma ventana de tiempo que la versión de YouTube
        t0 = lines[-1][1]; SIG[who] = [round(t0, 3), round(t0+len(x)/SR, 3)]; sig.append((t0, x)); wsig += [dict(text=w, start=round(t0+p, 3), end=round(t0+q, 3), type="word", who=who) for w, (p, q) in zip(W, rel)]
        t = max(t, t0+len(x)/SR+gap); continue
    parts.append((t, x)); lines.append([who, round(t, 3), round(t+len(x)/SR, 3)])
    words += [dict(text=w, start=round(t+p, 3), end=round(t+q, 3), type="word", who=who) for w, (p, q) in zip(W, rel)]
    t += len(x)/SR+gap
t += G["cola"]-G["lineas"][-1][3]; y = np.zeros(int(t*SR))
for a, x in parts: i = int(a*SR); n = min(len(x), len(y)-i); y[i:i+n] += x[:n]
wavfile.write(V("voice_full48.wav"), SR, (np.clip(y, -.98, .98)*32767).astype(np.int16))
json.dump({"words": words}, open(V("words_scribe.json"), "w"), ensure_ascii=False); json.dump(lines, open(V("lineas.json"), "w")); json.dump(LW, open(V("linea_words.json"), "w"), ensure_ascii=False)
z = y.copy()
for a, x in sig:   # versión "Sígueme": quita la frase de YouTube y pone la otra
    for l in lines:
        if abs(l[1]-a) < .01: z[int(a*SR)-10:int(l[2]*SR)+10] = 0
    i = int(a*SR); z[i:i+len(x)] += x[:len(z)-i]
wavfile.write(V("voice_sig48.wav"), SR, (np.clip(z, -.98, .98)*32767).astype(np.int16))
json.dump(dict(lineas=SIG, words=wsig), open(V("sig.json"), "w"), ensure_ascii=False)
json.dump(round(t,2), open(V("total.json"), "w")); print("TOTAL", round(t, 2)); print(" ".join(f"{l[0]}:{l[1]:.2f}-{l[2]:.2f}" for l in lines)); print(" ".join(f"{w['text']}@{w['start']:.1f}" for w in words))
