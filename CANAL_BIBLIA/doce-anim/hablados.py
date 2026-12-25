"""Pasa los 9 clips hablados (ya ajustados a la voz vieja) a la voz sin pausas: cuadros únicos + flujo óptico, 24 cuadros/s, .34 s de adelanto."""
import sys, json, subprocess, numpy as np
from concurrent.futures import ProcessPoolExecutor
IDS = sys.argv[1:]; sys.argv = ["x", "."]; sys.path[:0] = [".", "../_motor/serie"]
from seguido import inv
import cv2; cv2.setNumThreads(1)
src = open("../_motor/serie/labios.py").read(); exec(src[src.index("def morph"):src.index("SOLO =")])
T = json.load(open("times.json")); V = dict(map(tuple, json.load(open("v1/times.json")))); A = {i: (a, b) for (i, a), (_, b) in zip(T, T[1:])}
def f(i):
    fr = np.frombuffer(subprocess.check_output(["ffmpeg", "-v", "error", "-i", f"v1/vid/{i}.mp4", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]), np.uint8).reshape(-1, 1280, 720, 3)
    g = fr[:, ::8, ::8].astype(np.int16); d = np.abs(np.diff(g, axis=0)).mean((1, 2, 3)); med = np.median(d); st = np.r_[0, np.where(d > .22*med)[0]+1]
    en = np.r_[st[1:], len(fr)]; c = (st+en-1)/2/30; U = fr[st]                       # cuadros únicos y su momento
    a, b = A[i]; m = int(round((b-a+.46)*24)); t = np.arange(-12, m+12)/24; o = inv(a-.34+t)-V[i]
    k = np.exp(-.5*(np.arange(-6, 7)/2.2)**2); k /= k.sum(); o = np.convolve(np.pad(o, 6, "reflect", reflect_type="odd"), k, "valid")[12:-12]
    o = np.abs(o); E = c[-1]; o = np.where(o > E, 2*E-o, o); u = np.interp(o, c, np.arange(len(c)))
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "720x1280", "-r", "24", "-i", "-", "-c:v", "libx264", "-crf", "13", "-preset", "veryfast", "-pix_fmt", "yuv420p", f"vid/{i}.mp4"], stdin=subprocess.PIPE)
    for x in u: p.stdin.write(cuadro(U, float(x)).tobytes())
    p.stdin.close(); p.wait(); return i, len(fr), len(U), m, "vel máx", round(float(np.abs(np.diff(o)).max()*24), 1)
if __name__ == "__main__":
    for r in ProcessPoolExecutor(4).map(f, [int(x) for x in IDS] or [9, 10, 14, 15, 19, 20, 23, 24, 31]): print(*r)
