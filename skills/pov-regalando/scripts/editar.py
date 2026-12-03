"""Aplica el estilo "POV regalando en la puerta" a un video.

Uso:  python editar.py plan.json salida.mp4

plan.json:
{
  "src": "mi_video.mp4",
  "keep": [[0.0, 2.1], [3.4, 5.0]],            # trozos del video original que se quedan (cortes de salto)
  "captions": [                                 # tiempos en el VIDEO ORIGINAL (se recolocan solos)
     {"t0": 0.2, "t1": 0.7, "text": "Hey!", "color": "blanco"}
  ],
  "cta": true,                                  # SUBSCRIBE + 3 flechas en los últimos 0,8 s
  "cta_text": "SUBSCRIBE",
  "music": null, "music_db": -14,               # pista opcional, por debajo de la voz
  "lufs": -13
}
"""
import json, os, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, "..", "assets", "fuentes")
W, H, FPS = 1080, 1920, 30
COL = {"blanco": "#FFFFFF", "amarillo": "#F2FF20", "naranja": "#F1A11C"}
CAP_Y = 0.636            # centro vertical del subtítulo (fracción del alto)
CAP_SIZE = 72            # px a 1080x1920
CAP_STROKE = 5
CAP_MAXW = 0.71          # ancho máximo del subtítulo
CTA_BOX = (279, 1284, 810, 1368)  # caja del texto SUBSCRIBE (relleno blanco) medida en la referencia
ARROW_TIP = 1758                  # y de la punta de las flechas (fija; crecen desde la punta)
ARROW_X = (246, 537, 825)         # centros: izquierda, centro, derecha
ARROW_ORDER = {537: 0, 246: 3, 825: 5}   # cuadro en que entra cada flecha
ARROW_SCALE = [0.5, 0.5, 1.0, 1.4, 1.25, 1.1, 1.0]  # escala por cuadro desde que entra
CTA_FRAMES = 28                   # el cierre dura 0,93 s
SLAM = [(1.6, 8, .35), (1.6, 8, .35), (1.35, 5, 1), (1.3, 4, 1), (1.25, 4, 1), (1.2, 3, 1), (1.15, 3, 1), (1.0, 0, 1)]  # (escala, desenfoque, opacidad) de SUBSCRIBE por cuadro (aprox., visto en los fotogramas)
RED = "#FE0006"


def font(size, name="Montserrat[wght].ttf", var="SemiBold"):
    f = ImageFont.truetype(os.path.join(FONTS, name), size)
    if var:
        f.set_variation_by_name(var)
    return f


def caption_png(text, color, path):
    size = CAP_SIZE
    f = font(size)              # tamaño fijo: las frases largas se parten en armar_plan.py
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.text((W / 2, CAP_Y * H), text, font=f, fill=COL.get(color, color), anchor="mm",
           stroke_width=CAP_STROKE, stroke_fill="#000000")
    im.save(path)


def arrow(d, cx, s):
    """flecha roja hacia abajo, medida en la referencia (a 1080): alto 240, palo 36 de ancho,
    punta 78 de alto y 102 de ancho, contorno negro de 9 px. Escala s desde la punta."""
    H_, sw, hw, hh, ol = 240 * s, 18 * s, 51 * s, 78 * s, max(2, round(9 * s))
    tip = ARROW_TIP
    top, neck = tip - H_, tip - hh
    pts = [(cx - sw, top), (cx + sw, top), (cx + sw, neck), (cx + hw, neck), (cx, tip),
           (cx - hw, neck), (cx - sw, neck)]
    d.polygon(pts, fill="#000000")
    d.line(pts + [pts[0]], fill="#000000", width=2 * ol, joint="curve")
    d.polygon(pts, fill=RED)


def subscribe_img(text):
    """texto blanco con contorno negro, estirado a la caja medida (la letra original es más ancha que Bangers)"""
    f = font(200, "Bangers-Regular.ttf", None)
    bb = f.getbbox(text)
    im = Image.new("RGBA", (bb[2] - bb[0] + 20, bb[3] - bb[1] + 20), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((10 - bb[0], 10 - bb[1]), text, font=f, fill="#FFFFFF")
    x0, y0, x1, y1 = CTA_BOX
    im = im.crop(im.getbbox()).resize((x1 - x0, y1 - y0), Image.LANCZOS)
    a = im.split()[3]
    ol = 10
    big = Image.new("RGBA", (im.width + 2 * ol, im.height + 2 * ol), (0, 0, 0, 0))
    from PIL import ImageFilter
    mask = Image.new("L", big.size, 0); mask.paste(a, (ol, ol))
    mask = mask.filter(ImageFilter.MaxFilter(2 * ol + 1))
    big.paste((0, 0, 0, 255), (0, 0), mask)
    big.alpha_composite(im, (ol, ol))
    return big, (x0 - ol, y0 - ol)


def cta_frames(folder, text, n=CTA_FRAMES):
    from PIL import ImageFilter
    sub, (sx, sy) = subscribe_img(text)
    for i in range(n):
        im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        for cx in ARROW_X:
            k = i - ARROW_ORDER[cx]
            if k >= 0:
                arrow(d, cx, ARROW_SCALE[min(k, len(ARROW_SCALE) - 1)])
        sc, bl, op = SLAM[min(i, len(SLAM) - 1)]
        s2 = sub.resize((round(sub.width * sc), round(sub.height * sc)), Image.LANCZOS)
        if bl:
            s2 = s2.filter(ImageFilter.GaussianBlur(bl * 1.5))
        if op < 1:
            s2.putalpha(s2.split()[3].point(lambda v: int(v * op)))
        cx, cy = sx + sub.width / 2, sy + sub.height / 2 - (75 if sc > 1.0 else 0)  # durante el golpe va más arriba
        im.alpha_composite(s2, (round(cx - s2.width / 2), round(cy - s2.height / 2)))
        im.save(os.path.join(folder, f"cta_{i:03d}.png"))


def remap(t, keep):
    """tiempo del original -> tiempo del video editado (None si cae en un trozo quitado)"""
    acc = 0.0
    for a, b in keep:
        if a <= t <= b:
            return acc + t - a
        acc += b - a
    return None


def main(plan_path, out):
    plan = json.load(open(plan_path, encoding="utf-8"))
    base = os.path.dirname(os.path.abspath(plan_path))
    src = os.path.join(base, plan["src"])
    keep = plan["keep"]
    tmp = tempfile.mkdtemp(prefix="editar_")
    total = sum(b - a for a, b in keep)

    # 1. cortes de salto + llenar 9:16 sin barras (recorte al centro) + 30 fps
    fc = []
    zooms = plan.get("zoom", [])          # [[t0, t1, factor]]: acercamiento fijo (corte de salto)
    for i, (a, b) in enumerate(keep):
        z = next((f for z0, z1, f in zooms if z0 <= (a + b) / 2 <= z1), 1.0)
        zw, zh = round(W * z / 2) * 2, round(H * z / 2) * 2
        fc.append(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS,scale={zw}:{zh}:force_original_aspect_ratio=increase,"
                  f"crop={W}:{H},fps={FPS},setsar=1[v{i}]")
        fc.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS[a{i}]")
    fc.append("".join(f"[v{i}][a{i}]" for i in range(len(keep))) + f"concat=n={len(keep)}:v=1:a=1[cv][ca]")
    cut = os.path.join(tmp, "cut.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-filter_complex", ";".join(fc),
                    "-map", "[cv]", "-map", "[ca]", "-c:v", "libx264", "-crf", "16", "-preset", "fast",
                    "-c:a", "pcm_s16le", cut.replace(".mp4", ".mov")], check=True)
    cut = cut.replace(".mp4", ".mov")

    # 2. subtítulos como imágenes, recolocados al tiempo editado
    cta_on = plan.get("cta", True)
    cta_start = total - CTA_FRAMES / FPS if cta_on else total
    inputs, chain, last = [], [], "[0:v]"
    k = 0
    for c in plan.get("captions", []):
        t0, t1 = remap(c["t0"], keep), remap(c["t1"], keep)
        if t0 is None and t1 is None:
            continue
        t0 = t0 if t0 is not None else max(0.0, t1 - (c["t1"] - c["t0"]))
        t1 = t1 if t1 is not None else min(total, t0 + (c["t1"] - c["t0"]))
        t1 = min(t1, cta_start - 1 / FPS)       # el subtítulo se va antes del cierre
        if t1 - t0 < 0.1:
            continue
        p = os.path.join(tmp, f"cap{k:03d}.png")
        caption_png(c["text"], c.get("color", "blanco"), p)
        inputs += ["-i", p]
        chain.append(f"{last}[{k + 1}:v]overlay=0:0:enable='between(t,{t0:.3f},{t1 - 0.001:.3f})'[o{k}]")
        last = f"[o{k}]"
        k += 1

    # 3. llamado a la acción en los últimos 0,8 s
    if cta_on:
        cta_frames(tmp, plan.get("cta_text", "SUBSCRIBE"))
        start = max(0.0, cta_start)
        inputs += ["-framerate", str(FPS), "-i", os.path.join(tmp, "cta_%03d.png")]
        chain.append(f"[{k + 1}:v]setpts=PTS+{start:.3f}/TB[ctas];{last}[ctas]overlay=0:0:eof_action=pass[o{k}]")
        last = f"[o{k}]"
        k += 1

    # 4. música opcional por debajo de la voz
    amix = "[0:a]anull[am]"
    if plan.get("music"):
        inputs += ["-stream_loop", "-1", "-i", os.path.join(base, plan["music"])]
        amix = (f"[{k + 1}:a]volume={plan.get('music_db', -14)}dB,atrim=0:{total:.3f}[mu];"
                f"[0:a][mu]amix=inputs=2:duration=first:normalize=0[am]")
    vf = ";".join(chain) if chain else "[0:v]null[o0]"
    if not chain:
        last = "[o0]"
    lufs = plan.get("lufs", -13)
    fcx = f"{vf};{amix};[am]loudnorm=I={lufs}:TP=-1:LRA=7[aout]"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", cut, *inputs, "-filter_complex", fcx,
                    "-map", last, "-map", "[aout]", "-t", f"{total:.3f}", "-r", str(FPS),
                    "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", out], check=True)
    print("listo:", out, f"{total:.2f} s")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
