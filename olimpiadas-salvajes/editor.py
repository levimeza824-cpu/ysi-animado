"""Editor de "Olimpiadas Salvajes": une los clips de un episodio con cortes secos + whoosh, textos grandes con pop,
musica de show (tuba + caja) y efectos (publico, aplausos, boing, splash).
Uso: python editor.py <carpeta_episodio> [--preview]  -> <carpeta>/episodio.mp4
Usa clips/<n>.mp4 si existen; si no, img/<n>.webp con un zoom lento (para probar)."""
import json, os, subprocess, sys
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ROOT, "..", "_kit", "motor_sonido"))
import dsp, sfx_gen as G, instruments as I                      # motor de sonido propio del canal

EP = os.path.abspath(sys.argv[1]); P = lambda *a: os.path.join(EP, *a)
PREVIEW = "--preview" in sys.argv
W, H, FPS = (540, 960, 30) if PREVIEW else (1080, 1920, 30)
plan = json.load(open(P("plan.json"), encoding="utf-8"))
tomas = plan["tomas"]
starts = np.cumsum([0] + [t["dur"] for t in tomas])[:-1]
TOTAL = float(sum(t["dur"] for t in tomas))

# ---------------- imagen ----------------
def fit(fr, extra=1.0):
    h, w = fr.shape[:2]; s = max(W / w, H / h) * extra
    fr = cv2.resize(fr, (round(w * s), round(h * s)), interpolation=cv2.INTER_CUBIC)
    y, x = (fr.shape[0] - H) // 2, (fr.shape[1] - W) // 2
    return fr[y:y + H, x:x + W]

class Src:
    def __init__(self, n, dur, desde=0.0):
        self.dur, self.desde, f = dur, desde, P("clips", f"{n}.mp4")
        self.frames = None
        if os.path.exists(f):
            cap = cv2.VideoCapture(f); self.fps = cap.get(cv2.CAP_PROP_FPS) or 24; self.frames = []
            while True:
                ok, fr = cap.read()
                if not ok: break
                self.frames.append(fit(fr))
        else:
            im = cv2.cvtColor(np.array(Image.open(P("img", f"{n}.webp")).convert("RGB")), cv2.COLOR_RGB2BGR)
            self.img = fit(im, 1.08)

    def get(self, t):
        if self.frames:
            libre = len(self.frames) / self.fps - self.desde
            i = min(int((self.desde + t * min(1.0, libre / self.dur)) * self.fps), len(self.frames) - 1)
            return self.frames[i]
        z = 1 + 0.025 * t
        M = cv2.getRotationMatrix2D((W / 2, H / 2), 0, z)
        return cv2.warpAffine(self.img, M, (W, H), borderMode=cv2.BORDER_REFLECT)

srcs = [Src(t["n"], t["dur"], t.get("desde", 0.0)) for t in tomas]

# ---------------- textos (blanco, contorno negro grueso, pop) ----------------
FONT = os.path.join(ROOT, "..", "ESPANOL", "lago-cdmx-short", "fonts", "ArchivoBlack-Regular.ttf")
fnt = ImageFont.truetype(FONT, round(H * 0.052))
cache = {}

def text_img(txt):
    if txt in cache: return cache[txt]
    txt = "".join(ch for ch in txt if ord(ch) < 0x2000)            # sin emojis (no hay fuente de color)
    lines = [l.strip() for l in txt.strip().split("\n") if l.strip()]
    sw = round(H * 0.006)
    img = Image.new("RGBA", (W, round(H * 0.2)), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    lh = round(H * 0.062); y = (img.height - lh * len(lines)) // 2
    for k, l in enumerate(lines):
        col = (255, 225, 40, 255) if k == len(lines) - 1 and len(lines) > 1 else (255, 255, 255, 255)
        d.text((W // 2, y + k * lh + lh // 2 + round(H * 0.004)), l, font=fnt, anchor="mm", fill=(0, 0, 0, 140),
               stroke_width=sw, stroke_fill=(0, 0, 0, 140))
        d.text((W // 2, y + k * lh + lh // 2), l, font=fnt, anchor="mm", fill=col, stroke_width=sw, stroke_fill=(0, 0, 0, 255))
    a = np.array(img).astype(np.float32)
    cache[txt] = (a[..., 2::-1].copy(), a[..., 3:] / 255)
    return cache[txt]

def overlay(img, txt, t_in, cy=0.2):
    rgb, a = text_img(txt)
    s = 1.0 if t_in > 0.12 else 0.6 + 0.4 * (t_in / 0.12) * 1.15    # pop: crece rapido con un pequeño rebote
    if 0.12 < t_in < 0.2: s = 1.08 - 0.08 * (t_in - 0.12) / 0.08
    if s != 1.0:
        h, w = a.shape[:2]
        rgb = cv2.resize(rgb, (round(w * s), round(h * s))); a = cv2.resize(a, (round(w * s), round(h * s)))[..., None]
    h, w = a.shape[:2]
    x0 = (W - w) // 2; y0 = round(H * cy - h / 2)
    xa, ya, xb, yb = max(0, x0), max(0, y0), min(W, x0 + w), min(H, y0 + h)
    sa = a[ya - y0:yb - y0, xa - x0:xb - x0]
    img[ya:yb, xa:xb] = img[ya:yb, xa:xb] * (1 - sa) + rgb[ya - y0:yb - y0, xa - x0:xb - x0] * sa
    return img

fnt_s = ImageFont.truetype(FONT, round(H * 0.026))
def label(img, txt):
    if ("L", txt) not in cache:
        l, t, r, b = fnt_s.getbbox(txt); pw, ph = round(H * 0.012), round(H * 0.008)
        im = Image.new("RGBA", (r - l + 2 * pw, b - t + 2 * ph), (0, 0, 0, 170)); d = ImageDraw.Draw(im)
        d.text((pw - l, ph - t), txt, font=fnt_s, fill=(255, 255, 255, 255))
        a = np.array(im).astype(np.float32); cache[("L", txt)] = (a[..., 2::-1].copy(), a[..., 3:] / 255)
    rgb, a = cache[("L", txt)]; h, w = a.shape[:2]; x0, y0 = (W - w) // 2, round(H * 0.085)
    img[y0:y0 + h, x0:x0 + w] = img[y0:y0 + h, x0:x0 + w] * (1 - a) + rgb * a
    return img

def render_video(out):
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "18",
                           "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for f in range(round(TOTAL * FPS)):
        t = f / FPS
        k = int(np.searchsorted(starts, t, side="right") - 1)
        lt = t - starts[k]
        img = srcs[k].get(lt).astype(np.float32)
        if lt < 2 / FPS and k > 0:                                    # corte seco con un golpe de zoom de 2 cuadros
            img = cv2.warpAffine(img, cv2.getRotationMatrix2D((W / 2, H / 2), 0, 1.06 - 0.03 * f % 2), (W, H),
                                 borderMode=cv2.BORDER_REFLECT)
        if tomas[k].get("etiqueta"): img = label(img, tomas[k]["etiqueta"])
        tin = tomas[k].get("texto_t", 0.0)
        if tomas[k].get("texto") and lt >= tin:
            img = overlay(img, tomas[k]["texto"], lt - tin, cy=tomas[k].get("y", 0.2))
        if k == len(tomas) - 1 and lt > tomas[k]["dur"] - 1.3 and plan.get("final"):
            img = overlay(img, plan["final"], lt - (tomas[k]["dur"] - 1.3), cy=0.7)
        ff.stdin.write(np.clip(img, 0, 255).astype(np.uint8).tobytes())
    ff.stdin.close(); ff.wait()

# ---------------- sonido ----------------
SR = dsp.SR
def st(x):
    x = np.asarray(x, np.float64)
    return np.vstack([x, x]) if x.ndim == 1 else x

def render_audio(out):
    r = dsp.rng(11)
    N = dsp.ns(TOTAL + 0.5)
    mus = np.zeros((2, N)); fx = np.zeros((2, N))
    def add(buf, t, x, g=1.0):
        x = st(x) * g; i = dsp.ns(t); b = min(N, i + x.shape[1])
        if b > i: buf[:, i:b] += x[:, :b - i]
    # musica: oompah de show a 128 bpm (tuba en 1 y 3, caja suave en 2 y 4, glock arriba)
    beat = 60 / 128; prog = [48, 43, 45, 41]                          # C G Am F (tonica de la tuba)
    for b in range(int(TOTAL / beat) + 1):
        t = b * beat; root = prog[(b // 4) % 4]
        if b % 2 == 0: add(mus, t, I.brass(I.m2f(root - 12 + (7 if b % 4 == 2 else 0)), beat * 0.9, vel=0.8, r=r, kind="tuba"), 0.5)
        else: add(mus, t, I.snare(vel=0.35, r=r, dur=0.2), 0.25)
        if b % 4 in (1, 3): add(mus, t, I.glock(I.m2f(root + 24 + [0, 4, 7, 12][b % 4]), vel=0.35, r=r, dur=0.6), 0.25)
    # efectos
    def boing(big=False):
        d = 0.7 if big else 0.45; tt = np.arange(dsp.ns(d)) / SR
        f = (90 if big else 180) * (1 + 1.5 * np.exp(-tt * 6)) * (1 + 0.15 * np.sin(2 * np.pi * 18 * tt))
        return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * (3.5 if big else 6)) * (1.4 if big else 0.9)
    for k, tm in enumerate(tomas):
        t0 = starts[k]
        for name, dt in tm.get("sfx", []):
            t = t0 + dt
            if name == "whoosh": add(fx, t - 0.12, G.whoosh(0.35, r, peak=0.25), 0.8)
            elif name == "whoosh_down": add(fx, t, G.whoosh(0.8, r, peak=0.6, f_lo=1800, f_hi=300), 0.8)
            elif name == "whoa":
                for i in range(6): add(fx, t + 0.05 * i, G.whoa(r, base=110 + 30 * i, dur=0.8), 0.35)
            elif name == "hurrah":
                for i in range(8): add(fx, t + 0.07 * i, G.hurrah(r, 120 + 25 * (i % 5), 1.0 + 0.05 * (i % 3)), 0.25)
            elif name == "applause": add(fx, t, G.applause(2.2, r, people=24), 0.18)
            elif name == "boing": add(fx, t, boing())
            elif name == "boing_big": add(fx, t, boing(True))
            elif name == "creak": add(fx, t, G.creak(1.6, r, rate0=70, rate1=140), 0.9)
            elif name == "snare_roll":
                for ts, v in I.snare_roll(0, 2.4, 0.15, 0.9, r): add(fx, t + ts, I.snare(vel=v, r=r, dur=0.12, buzz=True), 0.35)
            elif name == "cymbal": add(fx, t, I.cymbal(vel=0.8, r=r, dur=2.0), 0.6)
            elif name == "splash": add(fx, t, G.splash_big(r), 0.9)
    def norm(x, db):
        rms = np.sqrt(np.mean(x ** 2) + 1e-12); return x * (10 ** (db / 20) / rms)
    mix = norm(mus, -24) + norm(fx, -17)
    mix /= max(1.0, np.abs(mix).max() / 0.95)
    from scipy.io import wavfile
    wavfile.write(out + ".raw.wav", SR, (mix.T * 32767).astype(np.int16))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", out + ".raw.wav", "-af", "loudnorm=I=-14:TP=-1:LRA=9", "-ar", "48000", out], check=True)
    os.remove(out + ".raw.wav")

if __name__ == "__main__":
    v, a = P("_video.mp4"), P("_audio.wav")
    render_video(v); render_audio(a)
    out = P("episodio_preview.mp4" if PREVIEW else "episodio.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", v, "-i", a, "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                    "-shortest", out], check=True)
    print("listo", out, f"{TOTAL:.1f} s")
