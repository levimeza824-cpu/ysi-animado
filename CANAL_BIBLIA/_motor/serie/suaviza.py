"""suaviza.py entrada.mp4 salida.mp4 [velocidad] [inicio] [duración]: quita cuadros repetidos y reparte el movimiento parejo (interpola con flujo óptico)"""
import sys, subprocess, numpy as np, cv2
cv2.setNumThreads(1); a = sys.argv; V = float(a[3]) if len(a) > 3 else 1.0; ss = a[4] if len(a) > 4 else "0"; W, H = 720, 1280
q = ["ffmpeg", "-v", "error", "-ss", ss]+(["-t", a[5]] if len(a) > 5 else [])+["-i", a[1], "-vf", f"fps=24,scale={W}:{H}", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"]
fr = np.frombuffer(subprocess.check_output(q), np.uint8).reshape(-1, H, W, 3)
g = [cv2.resize(cv2.cvtColor(f, cv2.COLOR_RGB2GRAY), (90, 160), interpolation=cv2.INTER_AREA).astype(float) for f in fr]
d = np.array([9]+[np.abs(x-y).mean() for x, y in zip(g, g[1:])]); med = np.array([np.median(d[max(0, i-4):i+5]) for i in range(len(d))])
U = [i for i in range(len(fr)) if i == 0 or not (d[i] < .15*med[i] and med[i] > 1)]                         # sin repetidos
pos = np.interp(np.arange(0, len(fr)-1, V), np.linspace(0, len(fr)-1, len(U)), np.arange(len(U)))
dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); y, x = np.mgrid[0:H, 0:W].astype(np.float32)
def mez(A, B, w):
    if w < .04: return A
    if w > .96: return B
    p, r = (cv2.cvtColor(z, cv2.COLOR_RGB2GRAY) for z in (A, B)); f, b = dis.calc(p, r, None), dis.calc(r, p, None)
    R = lambda im, k, c: cv2.remap(im, x+k[..., 0]*c, y+k[..., 1]*c, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    return np.clip(R(A, f, -w)*(1-w)+R(B, b, -(1-w))*w, 0, 255).astype(np.uint8)
o = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "24", "-i", "-", "-c:v", "libx264", "-crf", "14", "-preset", "veryfast", "-pix_fmt", "yuv420p", a[2]], stdin=subprocess.PIPE)
for p in map(float, pos):
    i = int(p); o.stdin.write(mez(fr[U[i]], fr[U[min(i+1, len(U)-1)]], p-i).tobytes())
o.stdin.close(); o.wait(); print(a[2], "repetidos", len(fr)-len(U), "cuadros", len(pos))
