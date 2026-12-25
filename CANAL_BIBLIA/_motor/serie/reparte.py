"""reparte.py original.mp4 hablado.mp4 salida.mp4 [sigma]: suaviza los tirones que deja labios.py: averigua qué cuadro del original usa cada cuadro y reparte la velocidad (cuadros reales, sin transformar)"""
import sys, subprocess, numpy as np
from scipy.ndimage import gaussian_filter1d
a = sys.argv; sg = float(a[4]) if len(a) > 4 else 5
W, H = map(int, subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=width,height", "-of", "csv=p=0", a[2]], text=True).strip().split(","))
r = lambda f, w, h, p: np.frombuffer(subprocess.check_output(["ffmpeg", "-v", "error", "-i", f, "-vf", f"fps=24,scale={w}:{h}", "-pix_fmt", p, "-f", "rawvideo", "-"]), np.uint8)
o, n = r(a[1], 90, 160, "gray").reshape(-1, 14400).astype(np.float32), r(a[2], 90, 160, "gray").reshape(-1, 14400).astype(np.float32)
C = np.stack([np.abs(o-x).mean(1) for x in n]); L = len(o); D = C[0].copy(); B = []   # camino que nunca retrocede
for c in C[1:]:
    m = np.minimum.accumulate(D); k = np.where(D == m, np.arange(L), 0); B.append(np.maximum.accumulate(k)); D = m+c
j = [int(D.argmin())]
for b in B[::-1]: j.append(int(b[j[-1]]))
j = np.array(j[::-1], float); s = gaussian_filter1d(j, sg, mode="nearest"); w = np.clip(np.minimum(np.arange(len(j)), len(j)-1-np.arange(len(j)))/(2*sg), 0, 1); s = np.maximum.accumulate(j*(1-w)+s*w)
print("salto máx", np.diff(j).max(), "->", round(np.diff(s).max(), 2), "desfase máx de boca", round(np.abs(s-j).max()/24, 2), "s"); F = r(a[1], W, H, "rgb24").reshape(-1, H, W, 3)
import cv2; D2 = cv2.DISOpticalFlow_create(1); Y, X = np.mgrid[0:H, 0:W].astype(np.float32); g = lambda i: cv2.cvtColor(F[i], cv2.COLOR_RGB2GRAY); out = []
for v in s:
    i = int(v); t = float(v-i)
    if t < .08 or i+1 >= L: out.append(F[i]); continue
    if t > .92: out.append(F[i+1]); continue
    f, b = D2.calc(g(i), g(i+1), None), D2.calc(g(i+1), g(i), None); u = cv2.remap(F[i], X-f[..., 0]*t, Y-f[..., 1]*t, 1, borderMode=cv2.BORDER_REFLECT); q = cv2.remap(F[i+1], X-b[..., 0]*(1-t), Y-b[..., 1]*(1-t), 1, borderMode=cv2.BORDER_REFLECT); out.append(cv2.addWeighted(u, 1-t, q, t, 0))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "24", "-i", "-", "-c:v", "libx264", "-crf", "12", "-preset", "veryfast", "-pix_fmt", "yuv420p", a[3]], input=np.stack(out).tobytes(), check=True)
