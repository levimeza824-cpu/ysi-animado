"""cuento-3d: hoja lado a lado (referencia | mío) en los mismos segundos + números de color.
Uso: comparar.py referencia.mp4 mio.mp4 salida.jpg [t1,t2,...]"""
import sys, subprocess, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
ref, mio, dst = sys.argv[1:4]
TS = [float(x) for x in sys.argv[4].split(",")] if len(sys.argv) > 4 else [0.4, 1.5, 2.6, 6, 12, 20, 30, 40, 47, 55, 62]
def grab(p, t, w=360, h=640):
    out = subprocess.run(["ffmpeg", "-loglevel", "error", "-ss", str(t), "-i", p, "-frames:v", "1", "-vf", f"scale={w}:{h}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    return np.frombuffer(out, np.uint8).reshape(h, w, 3)
def stats(p, dur=64):
    S, L, C = [], [], []
    for t in np.arange(0.5, dur, 1.0):
        a = grab(p, t, 180, 320).astype(np.float32) / 255
        hsv = cv2.cvtColor(a, cv2.COLOR_RGB2HSV); lum = a @ [0.299, 0.587, 0.114]
        S.append(hsv[..., 1].mean()); L.append(lum.mean()); C.append(lum.std())
    return np.mean(S), np.mean(L), np.mean(C)
f = ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf", 22)
cols = len(TS); W = 360
sheet = Image.new("RGB", (cols * W // 2 + 20, 2 * 320 + 60), "white")
d = ImageDraw.Draw(sheet)
for i, t in enumerate(TS):
    for j, p in enumerate((ref, mio)):
        im = Image.fromarray(grab(p, t)).resize((W // 2, 320))
        sheet.paste(im, (10 + i * W // 2, 30 + j * 330))
    d.text((14 + i * W // 2, 4), f"{t:g}s", fill="black", font=f)
sheet.save(dst, quality=88)
for name, p in (("referencia", ref), ("mío", mio)):
    s, l, c = stats(p)
    print(f"{name}: saturación {s:.3f}  luminancia {l:.3f}  contraste {c:.3f}")
