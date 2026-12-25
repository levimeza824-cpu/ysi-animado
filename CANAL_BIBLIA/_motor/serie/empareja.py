"""empareja.py entrada.mp4 salida.mp4 [sigma]: los clips generados avanzan a saltitos (ciclos de 4 cuadros: poco, poco, más, mucho). Mide el movimiento real y reparte el avance
parejo, sin cambiar la duración; los cuadros intermedios se crean con flujo óptico."""
import sys, subprocess, numpy as np, cv2
from scipy.ndimage import gaussian_filter1d
cv2.setNumThreads(1); a = sys.argv; sg = float(a[3]) if len(a) > 3 else 3.5
W, H = map(int, subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=width,height", "-of", "csv=p=0", a[1]], text=True).strip().split(",")[:2])
F = np.frombuffer(subprocess.check_output(["ffmpeg", "-v", "error", "-i", a[1], "-vf", "fps=24", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"]), np.uint8).reshape(-1, H, W, 3)
G = [cv2.cvtColor(f, cv2.COLOR_RGB2GRAY) for f in F]; g = [cv2.resize(x, (180, 320), interpolation=cv2.INTER_AREA) for x in G]; D1 = cv2.DISOpticalFlow_create(1)
def med(x): m = np.array([np.hypot(*np.moveaxis(D1.calc(p, q, None), 2, 0)).mean() for p, q in zip(x, x[1:])]); return m
tir = lambda m: round(float(np.abs(m[1:-1]-(m[:-2]+m[2:])/2).mean()/m.mean()), 2)
m = med(g); m0 = m+.08*gaussian_filter1d(m, 8); L = len(F); C = np.r_[0, np.cumsum(m0)]
v = gaussian_filter1d(m0, sg, mode="nearest"); v = v*C[-1]/v.sum(); T = np.r_[0, np.cumsum(v)]; s = np.clip(np.interp(T, C, np.arange(L)), 0, L-1)
D2 = cv2.DISOpticalFlow_create(2); Y, X = np.mgrid[0:H, 0:W].astype(np.float32); K = {}
def fl(i):
    if i not in K: K.clear(); K[i] = D2.calc(G[i], G[i+1], None), D2.calc(G[i+1], G[i], None)
    return K[i]
R = lambda im, k, c: cv2.remap(im, X+k[..., 0]*c, Y+k[..., 1]*c, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
o = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "24", "-i", "-", "-c:v", "libx264", "-crf", "13", "-preset", "veryfast", "-pix_fmt", "yuv420p", a[2]], stdin=subprocess.PIPE); n = []
for p in map(float, s):
    i = min(int(p), L-2); t = p-i
    if t < .05: z = F[i]
    elif t > .95: z = F[i+1]
    else: f, b = fl(i); z = np.clip(R(F[i], f, -t)*(1-t)+R(F[i+1], b, -(1-t))*t, 0, 255).astype(np.uint8)
    o.stdin.write(z.tobytes()); n.append(cv2.resize(cv2.cvtColor(z, cv2.COLOR_RGB2GRAY), (180, 320), interpolation=cv2.INTER_AREA))
o.stdin.close(); o.wait(); print(a[2].split("/")[-1], L, "tirones", tir(m), "->", tir(med(n)), "desfase máx", round(float(np.abs(s-np.arange(L)).max()/24), 2), "s")
