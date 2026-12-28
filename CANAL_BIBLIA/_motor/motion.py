# Motor de animación 2D "motion graphics" para historias bíblicas:
# cámara (zoom/paneo con easing), capas con paralaje, brillos que titilan, polvo dorado, viñeta,
# transiciones cortas y subtítulos karaoke arriba (palabras que aparecen; la actual en blanco y negrita).
import os, re, json, math, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = (1920, 1080, 30) if os.environ.get("HORIZ") else (1080, 1920, int(os.environ.get("FPS", 30)))
FONT_B = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
FONT_M = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"


def ease(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * (3 - 2 * x)


def lerp(a, b, k):
    return a + (b - a) * k


_cache = {}


def load(path, mode="RGB"):
    k = (path, mode)
    if k not in _cache:
        _cache[k] = Image.open(path).convert(mode)
    return _cache[k]


def view(img, z, cx, cy, out=(W, H)):
    """Encuadre de img: zoom z (1 = cubre el lienzo), centro (cx, cy) en coordenadas 0–1 de la imagen."""
    iw, ih = img.size
    s = max(out[0] / iw, out[1] / ih) * z
    hw, hh = out[0] / 2 / s, out[1] / 2 / s
    x0 = min(max(cx * iw, hw), iw - hw); y0 = min(max(cy * ih, hh), ih - hh)
    return img.transform(out, Image.AFFINE, (1 / s, 0, x0 - hw, 0, 1 / s, y0 - hh), Image.BICUBIC), s, (x0 - hw, y0 - hh)


def glow_sprite(r, color):
    n = 2 * r
    y, x = np.mgrid[0:n, 0:n]
    d = np.sqrt((x - r) ** 2 + (y - r) ** 2) / r
    a = np.clip(1 - d, 0, 1) ** 2.2
    arr = np.zeros((n, n, 4), np.uint8)
    arr[..., 0], arr[..., 1], arr[..., 2] = color
    arr[..., 3] = (a * 255).astype(np.uint8)
    return Image.fromarray(arr, "RGBA")


def bright_spots(img, k=2, min_dist=0.12):
    """Busca las k fuentes de luz más brillantes (llamas, sol) para ponerles brillo animado."""
    g = np.asarray(img.convert("L").resize((W // 10, H // 10)), np.float32)
    g = np.asarray(Image.fromarray(g.astype(np.uint8)).filter(ImageFilter.GaussianBlur(2)), np.float32)
    pts = []
    for _ in range(k):
        i = int(np.argmax(g)); y, x = divmod(i, g.shape[1])
        if g[y, x] < 170:
            break
        pts.append((x / g.shape[1], y / g.shape[0]))
        yy, xx = np.mgrid[0:g.shape[0], 0:g.shape[1]]
        g[np.sqrt(((xx - x) / g.shape[1]) ** 2 + ((yy - y) / g.shape[0]) ** 2) < min_dist] = 0
    return pts


class Dust:
    def __init__(self, n=70, seed=1, color=(255, 214, 140)):
        r = np.random.default_rng(seed)
        self.p = r.random((n, 2)); self.v = r.uniform(0.004, 0.02, n); self.s = r.uniform(2, 7, n)
        self.ph = r.uniform(0, 6.28, n); self.c = color

    def draw(self, im, t, alpha=1.0):
        ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
        for (x, y), v, s, ph in zip(self.p, self.v, self.s, self.ph):
            yy = (y - v * t) % 1.0; xx = (x + 0.01 * math.sin(t * 0.7 + ph)) % 1.0
            a = int(alpha * 150 * (0.5 + 0.5 * math.sin(t * 2.3 + ph)))
            X, Y = xx * im.size[0], yy * im.size[1]
            d.ellipse([X - s, Y - s, X + s, Y + s], fill=self.c + (a,))
        return Image.alpha_composite(im, ov.filter(ImageFilter.GaussianBlur(1.2)))


def vignette(strength=0.55):
    y, x = np.mgrid[0:H, 0:W]
    d = np.sqrt(((x - W / 2) / (W / 2)) ** 2 + ((y - H / 2) / (H / 2)) ** 2) / 1.2
    a = (np.clip(d, 0, 1) ** 2.4 * 255 * strength).astype(np.uint8)
    arr = np.zeros((H, W, 4), np.uint8); arr[..., 3] = a
    return Image.fromarray(arr, "RGBA")


VIG = None


def _vig():
    global VIG
    if VIG is None:
        VIG = vignette()
    return VIG


class VideoSrc:
    """Lee un clip cuadro a cuadro (ya escalado a 1080x1920) con un zoom suave opcional."""
    def __init__(self, path, start=0.0, speed=1.0):
        self.path, self.start, self.speed = path, start, speed
        self.p, self.i, self.last, self.first = None, -1, None, None

    def _open(self):
        vf = f"setpts=PTS/{self.speed},fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H}"
        self.p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-ss", str(self.start), "-i", self.path, "-vf", vf,
                                   "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
        self.i = -1

    def _read(self):
        b = self.p.stdout.read(W * H * 3)
        if len(b) < W * H * 3:
            return None
        return Image.frombytes("RGB", (W, H), b)

    def get(self, t):
        idx = int(round(t * FPS))
        if idx == 0 and self.first is not None and self.i != 0:
            return self.first
        if self.p is None or idx < self.i:
            self._open()
        while self.i < idx:
            fr = self._read()
            self.i += 1
            if fr is None:
                break
            self.last = fr
            if self.i == 0:
                self.first = fr
        return self.last


def render_shot(sh, t, dur):
    """sh: dict con img (o video), cam [(z, cx, cy) inicio, fin], layers, glows, dust, ease."""
    if "video" in sh:
        if "_src" not in sh:
            sh["_src"] = VideoSrc(sh["video"], sh.get("start", 0.0), sh.get("speed", 1.0))
        fr = sh["_src"].get(t)
        z = lerp(sh.get("z0", 1.0), sh.get("zoom", 1.06), t / dur)
        if z > 1.0:
            fr, _, _ = view(fr, z, 0.5, sh.get("cy", 0.5))
        frame = fr.convert("RGBA")
        frame.alpha_composite(_vig())
        return frame
    k = ease(t / dur) if sh.get("ease", True) else t / dur
    (z0, cx0, cy0), (z1, cx1, cy1) = sh["cam"]
    z, cx, cy = lerp(z0, z1, k), lerp(cx0, cx1, k), lerp(cy0, cy1, k)
    bg = load(sh["img"])
    frame, s, (ox, oy) = view(bg, z, cx, cy)
    frame = frame.convert("RGBA")
    # brillos (fuentes de luz) en coordenadas de la imagen
    for gx, gy, r, col, amp in sh.get("glows", []):
        f = 1 + amp * (0.55 * math.sin(t * 9.1 + gx * 40) + 0.45 * math.sin(t * 13.7 + gy * 30))
        rr = max(8, int(r * s * (0.9 + 0.1 * f)))
        spr = glow_sprite(rr, col)
        a = np.asarray(spr).copy(); a[..., 3] = np.clip(a[..., 3] * (0.55 + 0.35 * f), 0, 255).astype(np.uint8)
        spr = Image.fromarray(a, "RGBA")
        px, py = (gx * bg.size[0] - ox) * s, (gy * bg.size[1] - oy) * s
        frame.alpha_composite(spr, (int(px - rr), int(py - rr)))
    # capas con paralaje (coordenadas del lienzo)
    for L in sh.get("layers", []):
        im = load(L["img"], "RGBA")
        hpx = L["h"] * (1 + (z - z0) * L.get("depth", 1.0))
        sc = hpx / im.size[1]
        lim = im.resize((max(1, int(im.size[0] * sc)), max(1, int(hpx))), Image.LANCZOS)
        lx = lerp(L["x0"], L.get("x1", L["x0"]), k) * W - (cx - cx0) * W * L.get("depth", 1.0) * 0.6
        ly = lerp(L["y0"], L.get("y1", L["y0"]), k) * H - (cy - cy0) * H * L.get("depth", 1.0) * 0.6
        ly += L.get("bob", 0) * math.sin(t * 2.2)
        frame.alpha_composite(lim, (int(lx - lim.size[0] / 2), int(ly - lim.size[1])))
    if sh.get("dust"):
        frame = sh["_dust"].draw(frame, t, sh["dust"])
    frame.alpha_composite(_vig())
    return frame


# ---------------- subtítulos karaoke
def phrases_from_words(words, maxw=6):
    out, cur = [], []
    for w in words:
        cur.append(w)
        if re.search(r"[.?!:;…]$", w["w"]) or len(cur) >= maxw or (re.search(r",$", w["w"]) and len(cur) >= 3):
            out.append(cur); cur = []
    if cur:
        out.append(cur)
    return out


FB, FM = None, None


def draw_karaoke(frame, phrases, t, y=250, size=70):
    global FB, FM
    if FB is None:
        FB, FM = ImageFont.truetype(FONT_B, size), ImageFont.truetype(FONT_M, size)
    ph = None
    for p in phrases:
        if p[0]["s"] - 0.05 <= t <= p[-1]["e"] + 0.45:
            ph = p
    if not ph:
        return frame
    shown = [w for w in ph if w["s"] - 0.05 <= t]
    if not shown:
        return frame
    cur = shown[-1]
    toks = [(w["w"], w is cur) for w in shown]
    # cortar en líneas
    lines, line, lw = [], [], 0
    space = FM.getlength(" ")
    for txt, c in toks:
        wl = (FB if c else FM).getlength(txt)
        if line and lw + space + wl > W * 0.82:
            lines.append((line, lw)); line, lw = [], 0
        line.append((txt, c, wl)); lw += (space if len(line) > 1 else 0) + wl
    lines.append((line, lw))
    ov = Image.new("RGBA", frame.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    sh = Image.new("RGBA", frame.size, (0, 0, 0, 0)); ds = ImageDraw.Draw(sh)
    for i, (line, lw) in enumerate(lines):
        x = (W - lw) / 2; yy = y + i * size * 1.22
        for txt, c, wl in line:
            col = (255, 255, 255, 255) if c else (215, 210, 205, 175)
            ds.text((x + 2, yy + 4), txt, font=FB if c else FM, fill=(0, 0, 0, 170))
            d.text((x, yy), txt, font=FB if c else FM, fill=col)
            x += wl + space
    frame = Image.alpha_composite(frame, sh.filter(ImageFilter.GaussianBlur(5)))
    return Image.alpha_composite(frame, ov)


def render(shots, words, audio, out, total, xfade=0.25, sub_y=250, overlay=None, crf=20, suave=False, t0=0.0, t1=None, preset="medium"):
    """suave=True: el plano que entra ya se mueve durante el fundido (su clip lleva xfade s de adelanto) y la cámara sigue de un plano al otro. t0,t1: solo ese tramo"""
    """shots: lista de (inicio, fin, dict). words: [{w, s, e}]. audio: wav/mp3 ya mezclado."""
    for _, _, sh in shots:
        if sh.get("dust"):
            sh["_dust"] = Dust(seed=hash(sh["img"]) % 1000)
    phrases = phrases_from_words(words)
    n = int(round(total * FPS))
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                          "-i", "-"] + (["-an"] if suave else ["-i", audio, "-map", "0:v", "-map", "1:a", "-t", f"{total:.3f}"]) + [ "-c:v", "libx264", "-crf", str(crf),
                          "-preset", preset, "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out],
                         stdin=subprocess.PIPE)
    for i in range(int(round(t0 * FPS)), n if t1 is None else min(n, int(round(t1 * FPS)))):
        t = i / FPS
        j = max(k for k, (a, b, _) in enumerate(shots) if a <= t + 1e-6) if t >= shots[0][0] else 0
        a, b, sh = shots[j]
        lead = xfade if suave and j else 0.0
        fr = render_shot(sh, t - a + lead, b - a + lead)
        if j + 1 < len(shots) and t > b - xfade:          # fundido corto al siguiente plano
            a2, b2, sh2 = shots[j + 1]
            if suave:
                k = (t - (b - xfade)) / xfade
                nx = render_shot(sh2, t - (b - xfade), b2 - a2 + xfade)
                fr, nx = view(fr, 1 + .07 * k * k, .5, .45)[0], view(nx, 1 + .07 * (1 - k) ** 2, .5, .45)[0]
                fr = Image.blend(fr.convert("RGBA"), nx.convert("RGBA"), ease(k))
            else:
                nx = render_shot(sh2, 0.0, b2 - a2)
                fr = Image.blend(fr, nx, (t - (b - xfade)) / xfade)
        if overlay:
            fr = overlay(fr, t)
        fr = draw_karaoke(fr, phrases, t, y=sub_y(t) if callable(sub_y) else sub_y)
        p.stdin.write(fr.convert("RGB").tobytes())
    p.stdin.close(); p.wait()
    return out
