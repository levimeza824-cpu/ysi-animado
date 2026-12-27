"""Añade un travelling (acercamiento + paneo) a los clips con poca cámara. uso: camara.py. Guarda el original en vid/crudo/cam_*.mp4"""
import cv2, numpy as np, subprocess, os
from concurrent.futures import ThreadPoolExecutor as P
# clip: zoom inicial, final, centro inicial (x,y), centro final
C = {"38": (1, 1.42, .5, .5, .42, .5), "38b": (1.3, 1, .3, .45, .6, .5), "9b": (1, 1.4, .3, .5, .55, .45), "10b": (1, 1.35, .6, .4, .5, .75), "37": (1.38, 1, .25, .85, .5, .4), "12": (1, 1.14, .5, .4, .5, .4), "32": (1, 1.13, .5, .3, .5, .35), "29b": (1, 1.18, .5, .5, .55, .45)}
def f(k):
    z0, z1, x0, y0, x1, y1 = C[k]; o = f"vid/crudo/cam_{k}.mp4"
    if not os.path.exists(o): subprocess.run(["cp", f"vid/{k}.mp4", o])
    F = np.frombuffer(subprocess.check_output(["ffmpeg", "-v", "error", "-i", o, "-pix_fmt", "bgr24", "-f", "rawvideo", "-"]), np.uint8).reshape(-1, 1280, 720, 3); n = len(F)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "720x1280", "-r", "24", "-i", "-", "-c:v", "libx264", "-crf", "14", "-preset", "veryfast", "-pix_fmt", "yuv420p", f"vid/{k}.mp4"], stdin=subprocess.PIPE)
    for i, x in enumerate(F):
        u = i/(n-1); z = z0*(z1/z0)**u; ox = (720-720/z)*(x0+(x1-x0)*u); oy = (1280-1280/z)*(y0+(y1-y0)*u)
        p.stdin.write(cv2.warpAffine(x, np.float32([[z, 0, -ox*z], [0, z, -oy*z]]), (720, 1280), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).tobytes())
    p.stdin.close(); p.wait(); return k
print(list(P(4).map(f, C)))
