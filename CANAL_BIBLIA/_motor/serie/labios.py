"""Ajusta cada clip hablado a la voz real, palabra por palabra. uso: labios.py <carpeta>
<carpeta>/clip_w.txt: "<id>.mp4 palabra@a-b …" (whisper del clip). Se une solo con voice/linea_words.json. vid/<id>_orig.mp4 -> vid/<id>.mp4"""
import re, os, json, subprocess, sys, difflib, unicodedata, numpy as np
H = os.path.abspath(sys.argv[1]); FPS = 30; sys.path.insert(0, H); from plan import S  # noqa
LW = json.load(open(H+"/voice/linea_words.json")); LIN = {s[0]: s[5] for s in S}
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
for ln in open(H+"/clip_w.txt"):
    if not ln.strip(): continue
    i = int(re.match(r"(\d+)", ln).group(1)); cw = [(m[0], float(m[1]), float(m[2])) for m in re.findall(r"(\S+)@([\d.]+)-([\d.]+)", ln)]; l, c = pares(LW[LIN[i]], cw)
    o, v = f"{H}/vid/{i}_orig.mp4", f"{H}/vid/{i}.mp4"
    job, hecho = open(f"{H}/vid/.{i}.job").read(), f"{H}/vid/.{i}.hecho"
    if not os.path.exists(hecho) or open(hecho).read() != job: os.replace(v, o)   # clip recién bajado
    w, h = 720, 1280; fr = np.frombuffer(subprocess.check_output(["ffmpeg", "-v", "error", "-i", o, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]), np.uint8).reshape(-1, h, w, 3); L = len(fr)/24
    xs, ys = [0.0], [max(0, c[0][1]-l[0][1])]   # whisper pone la 1.ª palabra en 0: se alinea por su final
    for k in range(len(c)):
        for a, b in ((l[k][0], c[k][0]), (l[k][1], c[k][1])):
            if k == 0 and (a, b) == (l[0][0], c[0][0]): continue
            if a > xs[-1]+.05 and b > ys[-1]+.02: xs.append(a); ys.append(b)
    end = DUR[i]+.35; xs.append(end); ys.append(max(ys[-1]+.02, min(L-.05, ys[-1]+(end-xs[-2]) if len(xs) > 1 else L)))
    t = np.arange(int(end*FPS))/FPS; idx = np.clip(np.round(np.interp(t, xs, ys)*24).astype(int), 0, len(fr)-1)
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w}x{h}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "14", "-preset", "veryfast", "-pix_fmt", "yuv420p", v], stdin=subprocess.PIPE)
    p.stdin.write(fr[idx].tobytes()); p.stdin.close(); p.wait(); open(hecho, "w").write(job)
    print(i, "clip %.2f -> %.2f s" % (L, end), "inicio", round(ys[0], 2), "vel", np.round(np.diff(ys)/np.diff(xs), 1).tolist())
