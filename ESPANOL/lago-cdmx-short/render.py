"""Edita "La ciudad que se hunde en un lago" con la ficha referencias/historia-ia/FICHA_ESTILO.md.
Uso: python render.py [--preview]   -> lago_cdmx.mp4 (1080x1920, 30 fps)
Usa clips/<n>.mp4 si existe; si no, la imagen img/<n>.webp (para probar)."""
import json, os, subprocess, sys
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
P = lambda *a: os.path.join(HERE, *a)
PREVIEW = "--preview" in sys.argv
W, H, FPS = (540, 960, 30) if PREVIEW else (1080, 1920, 30)
WORDS = json.load(open(P("voice", "words_raw.json"), encoding="utf-8"))
VOZ_FIN = 61.25
TOTAL = VOZ_FIN + 0.6

# (clip, palabra donde empieza, transicion de salida)  negro / empuje / destello / giro
PLAN = [
    (0, 0, "destello"), (1, 12, "empuje"), (2, 17, "negro"), (3, 26, "empuje"),
    (4, 33, "negro"), (5, 41, "destello"), (6, 48, "negro"), (7, 55, "empuje"),
    (9, 62, "giro"), (8, 68, "negro"), (10, 73, "negro"), (11, 77, "empuje"),
    (12, 85, "negro"), (13, 100, "destello"), (14, 108, "negro"), (15, 117, "empuje"),
    (16, 123, "negro"), (17, 127, "destello"), (18, 137, "negro"), (19, 140, "empuje"),
    (20, 147, "negro"), (21, 152, "giro"), (22, 157, "negro"), (23, 164, "destello"),
    (24, 171, "negro"), (25, 175, "empuje"), (26, 180, None),
]
starts = [0.0] + [WORDS[w]["s"] for _, w, _ in PLAN[1:]]
ends = starts[1:] + [TOTAL]
CUTF = [round(t * FPS) for t in starts]          # cuadro de cada corte

# ---------- fuentes de imagen ----------
class Src:
    def __init__(self, n):
        self.n, self.cap, self.img = n, None, None
        f = P("clips", f"{n}.mp4")
        if os.path.exists(f):
            cap = cv2.VideoCapture(f)
            self.fps = cap.get(cv2.CAP_PROP_FPS) or 24
            self.frames = []
            while True:
                ok, fr = cap.read()
                if not ok: break
                self.frames.append(self.fit(fr))
            cap.release()
        else:
            im = cv2.imread(P("img", f"{n}.png")) if os.path.exists(P("img", f"{n}.png")) else \
                cv2.cvtColor(np.array(Image.open(P("img", f"{n}.webp")).convert("RGB")), cv2.COLOR_RGB2BGR)
            self.img = self.fit(im, 1.06)

    def fit(self, fr, extra=1.0):
        h, w = fr.shape[:2]
        s = max(W / w, H / h) * extra
        fr = cv2.resize(fr, (round(w * s), round(h * s)), interpolation=cv2.INTER_CUBIC if s > 1 else cv2.INTER_AREA)
        y, x = (fr.shape[0] - H) // 2, (fr.shape[1] - W) // 2
        return fr[y:y + H, x:x + W] if extra == 1.0 else fr

    def get(self, t, dur):
        if self.img is None:
            # el clip ocupa el plano; si el plano es mas largo que el clip, se estira un poco
            k = min(1.0, (len(self.frames) / self.fps) / max(dur, 0.01))
            i = min(int(t * k * self.fps), len(self.frames) - 1)
            return self.frames[max(i, 0)].astype(np.float32)
        z = 1.0 + 0.012 * t                        # foto de prueba: casi quieta (zoom 0,6-1 %/s)
        im = self.img; h, w = im.shape[:2]
        sh = (w - W) / 2; sv = (h - H) / 2
        M = np.float32([[z, 0, -(sh + W / 2) * z + W / 2], [0, z, -(sv + H / 2) * z + H / 2]])
        return cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT).astype(np.float32)

SRCS = {n: Src(n) for n, _, _ in PLAN}

# ---------- transiciones ----------
def zoom_blur(fr, amount, steps=14):
    acc = np.zeros_like(fr)
    for k in range(steps):
        z = 1 + amount * k / (steps - 1)
        M = cv2.getRotationMatrix2D((W / 2, H / 2), 0, z)
        acc += cv2.warpAffine(fr, M, (W, H), borderMode=cv2.BORDER_REFLECT)
    return acc / steps

def spin(fr, ang, steps=5):
    acc = np.zeros_like(fr)
    for k in range(steps):
        M = cv2.getRotationMatrix2D((W / 2, H / 2), ang * (k + 1) / steps, 1.25)
        acc += cv2.warpAffine(fr, M, (W, H), borderMode=cv2.BORDER_REFLECT)
    return acc / steps

yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
LEAK = np.dstack([
    np.clip(110 + 130 * (1 - yy / H) * (1 - xx / W), 0, 255),   # B (menos azul = calido)
    np.clip(185 + 60 * (1 - yy / H), 0, 255),                   # G
    np.full((H, W), 255, np.float32)])              # R  -> blanco/naranja calido

def shot_frame(si, f):
    n = PLAN[si][0]
    t = (f - CUTF[si]) / FPS
    return SRCS[n].get(max(t, 0), ends[si] - starts[si])

def frame(f):
    # plano activo
    si = max(i for i, c in enumerate(CUTF) if c <= f)
    img = shot_frame(si, f)
    # entrada del video: zoom con desenfoque radial 3 cuadros
    if f < 3:
        img = zoom_blur(img, 0.16 * (3 - f) / 3)
    # transicion con el corte anterior (entrada) o el siguiente (salida)
    for k, side in ((si, "in"), (si + 1, "out")):
        if k <= 0 or k >= len(PLAN): continue
        kind = PLAN[k - 1][2]; c = CUTF[k]; d = f - c          # d<0 antes del corte
        if kind == "negro":
            if -7 <= d <= -3: img = img * (1 - (d + 8) / 5)      # baja en 5
            elif -2 <= d <= 1: img = img * 0                    # negro 4
            elif 2 <= d <= 7: img = img * ((d - 1) / 6)          # sube en 6
        elif kind == "empuje" and -2 <= d <= 1:
            a = {-2: 0.06, -1: 0.14, 0: 0.14, 1: 0.06}[d]
            img = zoom_blur(img, a)
        elif kind == "destello" and -2 <= d <= 1:
            a = {-2: 0.45, -1: 0.92, 0: 0.92, 1: 0.45}[d]
            img = img * (1 - a) + LEAK * a
        elif kind == "giro" and -2 <= d <= 1:
            ang = {-2: -8, -1: -20, 0: 20, 1: 8}[d]
            img = spin(img, ang)
    return img

# ---------- subtitulos (1 palabra, MAYUSCULAS, metal) ----------
FONT = P("fonts", "ArchivoBlack-Regular.ttf")
CAP = 0.032 * H                                    # alto de mayusculas
fnt = ImageFont.truetype(FONT, 10)
_, t0, _, b0 = fnt.getbbox("H"); SIZE = round(10 * CAP / (b0 - t0))
fnt = ImageFont.truetype(FONT, SIZE)
CY = 0.753 * H
cache = {}

def caption(word):
    if word in cache: return cache[word]
    pad = 40
    l, t, r, b = fnt.getbbox(word)
    w, h = r - l + 2 * pad, b - t + 2 * pad
    mask = Image.new("L", (w, h), 0)
    ImageDraw.Draw(mask).text((pad - l, pad - t), word, font=fnt, fill=255)
    stroke = max(2, round(2.5 * H / 1280))
    out_m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(out_m).text((pad - l, pad - t), word, font=fnt, fill=255, stroke_width=stroke, stroke_fill=255)
    m = np.array(mask, np.float32) / 255
    o = np.array(out_m, np.float32) / 255
    sh = np.array(out_m.filter(ImageFilter.GaussianBlur(H / 400)), np.float32) / 255
    sh = np.roll(sh, round(H / 320), axis=0) * 0.55
    # degradado vertical sobre la altura de la letra
    yy_ = np.linspace(0, 1, h)[:, None]
    y0, y1 = pad / h, (h - pad) / h
    u = np.clip((yy_ - y0) / (y1 - y0), 0, 1)
    top, mid, bot = np.array([0xF8, 0xFD, 0xFC]), np.array([0xD3, 0xD5, 0xD5]), np.array([0x9C, 0x9D, 0x9C])
    col = np.where(u[..., None] < 0.5, top + (mid - top) * (u[..., None] / 0.5), mid + (bot - mid) * ((u[..., None] - 0.5) / 0.5))
    col = np.broadcast_to(col, (h, w, 3))
    rgb = np.zeros((h, w, 3), np.float32); a = np.zeros((h, w), np.float32)
    # sombra -> contorno casi negro -> relleno
    for layer_a, layer_c in ((sh, np.array([0, 0, 0])), (o, np.array([12, 12, 14])), (m, None)):
        c = col if layer_c is None else np.broadcast_to(layer_c, (h, w, 3))
        rgb = rgb * (1 - layer_a[..., None]) + c * layer_a[..., None]
        a = a + layer_a * (1 - a)
    rgb = rgb / np.maximum(a[..., None], 1e-6)
    cache[word] = (rgb[..., ::-1].astype(np.float32), a, w, h, pad, t)
    return cache[word]

clean = lambda s: "".join(ch for ch in s if ch.isalnum() or ch in "ÁÉÍÓÚÜÑáéíóúüñ").upper()
SUBS = []
for i, wd in enumerate(WORDS):
    e = WORDS[i + 1]["s"] if i + 1 < len(WORDS) else wd["e"]
    if e - wd["e"] > 0.25: e = wd["e"] + 0.05      # pausa: hueco sin texto
    SUBS.append((wd["s"], e, clean(wd["w"])))

def put_caption(img, t):
    for s, e, word in SUBS:
        if s <= t < e and word:
            rgb, a, w, h, pad, _ = caption(word)
            x0 = round(W / 2 - w / 2); y0 = round(CY - h / 2)
            xa, ya = max(0, x0), max(0, y0); xb, yb = min(W, x0 + w), min(H, y0 + h)
            sub_a = a[ya - y0:yb - y0, xa - x0:xb - x0, None]
            img[ya:yb, xa:xb] = img[ya:yb, xa:xb] * (1 - sub_a) + rgb[ya - y0:yb - y0, xa - x0:xb - x0] * sub_a
            break
    return img

# ---------- render ----------
def main():
    out = P("lago_cdmx_preview.mp4" if PREVIEW else "video_mudo.mp4")
    n = round(TOTAL * FPS)
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24",
                           "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium",
                           "-crf", "18", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for f in range(n):
        img = frame(f)
        img = put_caption(img, f / FPS)
        ff.stdin.write(np.clip(img, 0, 255).astype(np.uint8).tobytes())
        if f % 300 == 0: print(f"{f}/{n}", flush=True)
    ff.stdin.close(); ff.wait()
    json.dump([{"clip": p[0], "inicio": round(s, 3), "fin": round(e, 3), "salida": p[2]}
               for p, s, e in zip(PLAN, starts, ends)], open(P("planos.json"), "w"), indent=1)
    print("listo", out)

if __name__ == "__main__":
    main()
