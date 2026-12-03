"""Compara un video editado con la referencia: mide subtítulos, cierre, cortes y volumen
con el mismo detector, y arma una hoja lado a lado.

Uso: python comparar.py referencia.mp4 editado.mp4 pares.json salida_prefijo
pares.json: [[t_ref, t_mio, "etiqueta"], ...]
"""
import json, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import binary_dilation

W, H = 360, 640
FONT = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"


def frame(path, t):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", path, "-frames:v", "1",
                          "-vf", f"scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(H, W, 3)


def caption(f):
    fi = f.astype(int); r, g, b = fi[..., 0], fi[..., 1], fi[..., 2]
    dark = (r + g + b) < 90
    dd = binary_dilation(dark, iterations=2)
    masks = {"blanco": (r > 215) & (g > 215) & (b > 215), "amarillo": (r > 200) & (g > 200) & (b < 110),
             "naranja": (r > 215) & (g > 120) & (g < 190) & (b < 90)}
    best = None
    for k, m in masks.items():
        m = m & dd; m[:370] = False; m[440:] = False
        if m.sum() > 60 and (best is None or m.sum() > best[1].sum()):
            best = (k, m)
    if not best:
        return None
    k, m = best
    ys, xs = np.nonzero(m)
    ring = binary_dilation(m, iterations=2) & ~m & dark
    # grosor del contorno: distancia media del texto al primer píxel no oscuro, por fila
    col = np.median(f[m], 0).astype(int)
    return {"color": k, "hex": "#%02X%02X%02X" % tuple(col), "centroY": round(float(ys.mean()), 1),
            "alto": int(ys.max() - ys.min() + 1), "ancho": int(xs.max() - xs.min() + 1),
            "centroX": round(float(xs.mean()), 1), "pix_contorno": int(ring.sum()), "pix_texto": int(m.sum())}


def cta(f):
    fi = f.astype(int); r, g, b = fi[..., 0], fi[..., 1], fi[..., 2]
    red = (r > 190) & (g < 60) & (b < 60); red[:470] = False
    if red.sum() < 50:
        return None
    ys, xs = np.nonzero(red)
    wm = (r > 220) & (g > 220) & (b > 220); wm[:415] = False; wm[470:] = False
    wy, wx = np.nonzero(wm)
    return {"flechas_y": [int(ys.min()), int(ys.max())], "flechas_x": [int(xs.min()), int(xs.max())],
            "pix_rojo": int(red.sum()),
            "subscribe_y": [int(wy.min()), int(wy.max())] if len(wy) else None,
            "subscribe_x": [int(wx.min()), int(wx.max())] if len(wx) else None}


def main(ref, mine, pares_p, out):
    pares = json.load(open(pares_p))
    f = ImageFont.truetype(FONT, 18)
    S = Image.new("RGB", (len(pares) * (W * 2 + 12), H + 30), "white")
    d = ImageDraw.Draw(S)
    rep = []
    for i, (tr, tm, lab) in enumerate(pares):
        a, b = frame(ref, tr), frame(mine, tm)
        x = i * (W * 2 + 12)
        S.paste(Image.fromarray(a), (x, 30)); S.paste(Image.fromarray(b), (x + W, 30))
        d.text((x + 4, 6), f"{lab}: ref {tr}s | mío {tm}s", fill="black", font=f)
        rep.append({"etiqueta": lab, "ref": {"sub": caption(a), "cta": cta(a)}, "mio": {"sub": caption(b), "cta": cta(b)}})
    S.save(out + "_hoja.jpg", quality=88)
    json.dump(rep, open(out + "_medidas.json", "w"), indent=1, ensure_ascii=False)
    for r in rep:
        print(r["etiqueta"])
        for k in ("ref", "mio"):
            print("  ", k, r[k]["sub"] or "", r[k]["cta"] or "")


if __name__ == "__main__":
    main(*sys.argv[1:5])
