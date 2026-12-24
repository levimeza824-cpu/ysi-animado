"""cortes.py [video ...]: cortes escondidos DENTRO de un clip. Compara cada cuadro con el de 4 después, quitando el movimiento de cámara (flujo óptico): si el parecido cae de golpe, hay corte."""
import sys, os, subprocess, json, numpy as np, cv2
from concurrent.futures import ThreadPoolExecutor as P
cv2.setNumThreads(1)
def f(v):
    x = np.frombuffer(subprocess.check_output(["ffmpeg", "-v", "error", "-i", v, "-vf", "scale=90:160", "-pix_fmt", "gray", "-f", "rawvideo", "-"]), np.uint8).reshape(-1, 160, 90).astype(np.float32)
    d = np.array([np.abs(x[i+3]-x[i]).mean() for i in range(len(x)-3)]); o = []
    for i in range(len(d)):
        n = np.r_[d[max(0, i-14):max(0, i-3)], d[i+4:i+15]]
        if len(n) > 5 and d[i] > 9 and d[i] > 1.9*np.percentile(n, 75) and d[i] == d[max(0, i-3):i+4].max(): o.append((round((i+1.5)/24, 2), round(float(d[i]), 1), round(float(np.median(n)), 1)))
    return v, o
if __name__ == "__main__":
    vs = sys.argv[1:]
    if not vs:
        sys.path.insert(0, "."); from plan import S
        vs = [s[2][1] if isinstance(s[2], tuple) else f"vid/{s[0]}.mp4" for s in S]
    for v, o in P(4).map(f, vs):
        if o: print(v, o)
