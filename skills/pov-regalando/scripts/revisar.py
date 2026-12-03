"""Lista de revisión automática: mide el video editado contra los números de la ficha.

Uso: python revisar.py editado.mp4 plan.json
Imprime PASA / REVISAR por punto y guarda revision_hoja.jpg con un fotograma de cada frase
y del cierre, para mirarlos antes de entregar.
"""
import json, os, re, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comparar import frame, caption, cta          # mismo detector usado para medir la referencia
from editar import remap, CTA_FRAMES

FONT = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
res = []


def check(ok, name, detail):
    res.append((ok, name, detail))
    print(("PASA    " if ok else "REVISAR ") + name + " | " + detail)


def main(video, plan_p):
    plan = json.load(open(plan_p))
    keep = plan["keep"]
    pr = json.loads(subprocess.run(["ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_streams", video],
                                   capture_output=True, text=True).stdout)
    v = next(s for s in pr["streams"] if s["codec_type"] == "video")
    dur = float(pr["format"]["duration"])
    check(int(v["width"]) == 1080 and int(v["height"]) == 1920, "Formato 1080x1920 (9:16)", f'{v["width"]}x{v["height"]}')
    check(v["r_frame_rate"] in ("30/1",), "30 fps", v["r_frame_rate"])

    er = subprocess.run(["ffmpeg", "-hide_banner", "-i", video, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    I = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", er)[-1]); pk = float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", er)[-1])
    check(-14 <= I <= -12, "Volumen -13 LUFS ±1", f"{I} LUFS, pico {pk} dBFS")

    bf = subprocess.run(["ffmpeg", "-hide_banner", "-i", video, "-vf", "blackdetect=d=0.2,freezedetect=n=0.003:d=1.5", "-an", "-f", "null", "-"],
                        capture_output=True, text=True).stderr
    blacks = re.findall(r"black_start:([\d.]+)", bf); freezes = re.findall(r"freeze_start: ([\d.]+)", bf)
    check(not blacks, "Sin pantallas negras", str(blacks or "ninguna"))
    check(not freezes, "Sin imagen congelada (>1,5 s)", str(freezes or "ninguna"))

    # planos: cortes detectados + cortes de salto con acercamiento
    sc = subprocess.run(["ffmpeg", "-hide_banner", "-i", video, "-vf", "select='gt(scene,0.3)',showinfo", "-an", "-f", "null", "-"],
                        capture_output=True, text=True).stderr
    cuts = [float(x) for x in re.findall(r"pts_time:([\d.]+)", sc)]
    for z0, z1, _ in plan.get("zoom", []):
        for t in (z0, z1):
            r = remap(t + 0.02, keep)
            if r is not None:
                cuts.append(r)
    b = sorted(set([0.0] + [round(c, 2) for c in cuts] + [dur]))
    d = np.diff(b); d = d[d > 0.1]
    largos = [(round(b[i], 2), round(x, 2)) for i, x in enumerate(np.diff(b)) if x > 2.3]
    check(not largos, "Ningún plano > 2,3 s", f"{len(d)} planos, media {d.mean():.2f} s, mediana {np.median(d):.2f} s, largos {largos}")
    check(0.8 <= d.mean() <= 1.25, "Plano medio ≈ 1,0 s (0,8–1,25)", f"{d.mean():.2f} s")

    # subtítulos
    cta_start = dur - CTA_FRAMES / 30
    tiles = []; bad = []
    for c in plan["captions"]:
        t0, t1 = remap(c["t0"], keep), remap(c["t1"], keep)
        if t0 is None or t1 is None or t0 >= cta_start - 0.1:
            continue
        t1 = min(t1, cta_start - 1 / 30)
        tm = (t0 + t1) / 2
        f = frame(video, tm); m = caption(f)
        ok = m and 401 <= m["centroY"] <= 413 and 10 <= m["alto"] <= 40 and m["ancho"] <= 262 and m["color"] == c["color"]
        if not ok:
            bad.append((round(tm, 2), c["text"], m and {k: m[k] for k in ("color", "centroY", "alto", "ancho")}))
        tiles.append((f, f'{tm:.1f}s {c["text"]}'))
        words = len(c["text"].split())
        if words > 4:
            bad.append((round(tm, 2), c["text"], f"{words} palabras"))
    check(not bad, "Subtítulos: 1–4 palabras, centro y≈407/640, alto 10–40 px (mirar la hoja si falla: un fondo blanco detrás confunde la medida), ancho ≤ 71 %, color correcto",
          f"{len(tiles)} frases medidas; fallan {bad[:6]}")

    if plan.get("cta", True):
        f = frame(video, dur - 0.15); m = cta(f)
        ok = m and 500 <= m["flechas_y"][0] <= 512 and 580 <= m["flechas_y"][1] <= 590 and 58 <= m["flechas_x"][0] <= 74 \
            and 284 <= m["flechas_x"][1] <= 298 and m["subscribe_y"] and 422 <= m["subscribe_y"][0] <= 434
        check(bool(ok), "Cierre: SUBSCRIBE y≈428–456, flechas y≈506–585 x≈66–291 (a 360x640)", str(m))
        tiles.append((f, "cierre"))
        pre = caption(frame(video, cta_start + 0.5))
        check(pre is None or pre["centroY"] > 420, "Ningún subtítulo encima del cierre", str(pre))

    # hoja
    fnt = ImageFont.truetype(FONT, 14); cols = 8; tw, th = 180, 320
    rows = (len(tiles) + cols - 1) // cols
    S = Image.new("RGB", (cols * tw, rows * (th + 20)), "white"); dr = ImageDraw.Draw(S)
    for i, (f, lab) in enumerate(tiles):
        x, y = (i % cols) * tw, (i // cols) * (th + 20)
        S.paste(Image.fromarray(f).resize((tw, th)), (x, y + 20)); dr.text((x + 2, y + 2), lab[:26], fill="black", font=fnt)
    out = os.path.join(os.path.dirname(os.path.abspath(video)), "revision_hoja.jpg")
    S.save(out, quality=85)
    n_ok = sum(1 for r in res if r[0])
    print(f"\n{n_ok}/{len(res)} puntos pasan. Hoja para mirar: {out}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
