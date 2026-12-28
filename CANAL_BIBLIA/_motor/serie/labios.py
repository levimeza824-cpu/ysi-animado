"""Ajusta cada clip hablado a la voz real, palabra por palabra. uso: labios.py <carpeta>
<carpeta>/clip_w.txt: "<id>.mp4 palabra@a-b …" (whisper del clip). Se une solo con voice/linea_words.json. vid/<id>_orig.mp4 -> vid/<id>.mp4"""
import re, os, json, subprocess, sys, difflib, unicodedata, numpy as np
H = os.path.abspath(sys.argv[1]); CF = json.load(open(H+"/cfg.json")) if os.path.exists(H+"/cfg.json") else {}; LEAD = CF.get("suave", 0); FPS = int(os.environ.get("FPS", 30)); sys.path.insert(0, H); from plan import S  # noqa
LW = json.load(open(H+"/voice/linea_words.json")); LIN = {s[0]: s[5] for s in S}; PW = json.load(open(H+"/voice/plano_words.json")) if os.path.exists(H+"/voice/plano_words.json") else {}   # palabras de cada plano (dtw.py)
T = json.load(open(H+"/times.json")); DUR = {a[0]: b[1]-a[1] for a, b in zip(T, T[1:])}
norm = lambda w: re.sub(r"[^a-z0-9ñ]", "", "".join(c for c in unicodedata.normalize("NFD", w.lower()) if unicodedata.category(c) != "Mn"))
def pares(l, c):
    """empareja palabras iguales; los grupos distintos se unen como un bloque"""
    a, b = [norm(w[0]) for w in l], [norm(w[0]) for w in c]; L, C = [], []
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if tag == "equal": L += [(x[1], x[2]) for x in l[i1:i2]]; C += [(x[1], x[2]) for x in c[j1:j2]]
        elif tag == "replace": L.append((l[i1][1], l[i2-1][2])); C.append((c[j1][1], c[j2-1][2])); print("   bloque", [x[0] for x in l[i1:i2]], "<-", [x[0] for x in c[j1:j2]])
        else: print("   sin pareja", tag, a[i1:i2], b[j1:j2])
    return L, C
def morph(A, B, w):
    import cv2
    a, b = (cv2.cvtColor(z, cv2.COLOR_RGB2GRAY) for z in (A, B)); d = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
    ab, ba = (cv2.GaussianBlur(f, (0, 0), 6) for f in (d.calc(a, b, None), d.calc(b, a, None))); h, wd = a.shape; y, x = np.mgrid[0:h, 0:wd].astype(np.float32)
    R = lambda im, f, k: cv2.remap(im, x+f[..., 0]*k, y+f[..., 1]*k, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    return np.clip(R(A, ab, -w)*(1-w)+R(B, ba, -(1-w))*w, 0, 255).astype(np.uint8)
def cuadro(fr, u):
    i = int(u); w = float(u)-i
    return fr[i] if w < .06 or i+1 >= len(fr) else fr[i+1] if w > .94 else morph(fr[i], fr[i+1], w)
SOLO = [int(x) for x in sys.argv[2:]]
for ln in open(H+"/clip_w.txt"):
    if SOLO and int(ln.split(".")[0]) not in SOLO: continue
    if not ln.strip(): continue
    i = int(re.match(r"(\d+)", ln).group(1)); cw = [(m[0], float(m[1]), float(m[2])) for m in re.findall(r"(\S+)@([\d.]+)-([\d.]+)", ln)]; l, c = pares([[w, p+LEAD, q+LEAD] for w, p, q in (PW.get(str(i)) or LW[LIN[i]])], cw)
    o, v = f"{H}/vid/{i}_orig.mp4", f"{H}/vid/{i}.mp4"
    job, hecho = open(f"{H}/vid/.{i}.job").read(), f"{H}/vid/.{i}.hecho"
    if not os.path.exists(hecho) or open(hecho).read() != job: os.replace(v, o)   # clip recién bajado
    w, h = 720, 1280; fr = np.frombuffer(subprocess.check_output(["ffmpeg", "-v", "error", "-i", o, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]), np.uint8).reshape(-1, h, w, 3); L = len(fr)/24
    xs, ys = [0.0], [max(-.32, c[0][1]-l[0][1]) if LEAD else max(0, c[0][1]-l[0][1])]   # whisper pone la 1.ª palabra en 0: se alinea por su final
    for k in range(len(c)):
        for a, b in ((l[k][0], c[k][0]), (l[k][1], c[k][1])):
            if k == 0 and (a, b) == (l[0][0], c[0][0]): continue
            if a > xs[-1]+.05 and b > ys[-1]+.02: xs.append(a); ys.append(b)
    end = DUR[i]+(LEAD+.1 if LEAD else .35); xs.append(end); ys.append(ys[-1]+(end-xs[-2]) if LEAD else max(ys[-1]+.02, min(L-.05, ys[-1]+(end-xs[-2]) if len(xs) > 1 else L)))
    t = np.arange(int(end*FPS))/FPS; xa, ya = np.array(xs), np.array(ys)
    # pausas largas del clip que ya no están en la voz: se unen los dos trozos con una transformación (flujo óptico), sin salto ni acelerón
    sigue = i in CF.get("sin_transformar", [])   # clips donde la cabeza gira mucho: se pasa rápido por el movimiento real, sin transformar
    cor = [k for k in range(len(xa)-1) if LEAD and not sigue and ya[k+1]-ya[k] > .4 and (ya[k+1]-ya[k])/(xa[k+1]-xa[k]) > 3]
    lim = [0]+[k+1 for k in cor]+[len(xa)]; R6 = 9 if sigue else 6; g = np.exp(-.5*(np.arange(-R6, R6+1)/(3.4 if sigue else 2.0))**2); g /= g.sum()
    def mapa(a, b):
        X, Y = np.concatenate([[xa[a]-9], xa[a:b], [xa[b-1]+9]]), np.concatenate([[ya[a]-9], ya[a:b], [ya[b-1]+9]])
        m = np.convolve(np.interp(np.arange(-R6, len(t)+R6)/FPS, X, Y), g, "valid") if LEAD else np.interp(t, xa, ya)
        if LEAD: m = np.abs(m); m = np.where(m > L-.08, 2*(L-.08)-m, m)
        return np.clip(m*24, 0, len(fr)-1)
    print(i, 'uniones', [round((xa[k]+xa[k+1])/2, 2) for k in cor])
    I = [mapa(a, b) for a, b in zip(lim, lim[1:])]; sal = np.stack([cuadro(fr, u) for u in I[0]])   # entre dos cuadros se interpola: nada repetido ni a tirones
    for q, k in enumerate(cor):
        c0 = (xa[k]+xa[k+1])/2; wt = np.clip((t-c0)/.30+.5, 0, 1)
        for n_ in np.where(wt > 0)[0]:
            B = cuadro(fr, I[q+1][n_]); sal[n_] = B if wt[n_] >= 1 else morph(cuadro(fr, I[q][n_]), B, float(wt[n_]))
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w}x{h}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "14", "-preset", "veryfast", "-pix_fmt", "yuv420p", v], stdin=subprocess.PIPE)
    p.stdin.write(sal.tobytes()); p.stdin.close(); p.wait(); open(hecho, "w").write(job)
    print(i, "clip %.2f -> %.2f s" % (L, end), "inicio", round(ys[0], 2), "vel", np.round(np.diff(ys)/np.diff(xs), 1).tolist())
