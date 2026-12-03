"""Paso 1: datos técnicos, cortes, fotogramas y audio de un video.

Uso: python preparar.py video.mp4 carpeta_trabajo

Crea en carpeta_trabajo:
  datos.json      duración, resolución, fps, formato, LUFS
  cortes.json     tiempos de corte (umbral de escena 0,3)
  f1s/            1 fotograma por segundo
  hoja_1s.jpg     hoja de fotogramas con su tiempo (para mirar)
  audio.mp3       audio mono 44,1 kHz (para transcribir)
  subs_viejos.json cuadros que ya traen subtítulos pegados (si hay, usar limpiar_subtitulos.py)
"""
import json, os, re, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

FONT = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"


def run(*a, **k):
    return subprocess.run(list(a), capture_output=True, text=True, **k)


def main(video, out):
    os.makedirs(os.path.join(out, "f1s"), exist_ok=True)
    pr = json.loads(run("ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_streams", video).stdout)
    v = next(s for s in pr["streams"] if s["codec_type"] == "video")
    num, den = map(int, v["r_frame_rate"].split("/"))
    w, h = int(v["width"]), int(v["height"])
    rot = int(v.get("tags", {}).get("rotate", 0) or 0)
    if rot in (90, 270):
        w, h = h, w
    ratio = w / h
    fmt = "9:16" if abs(ratio - 9 / 16) < 0.03 else "16:9" if abs(ratio - 16 / 9) < 0.05 else "1:1" if abs(ratio - 1) < 0.03 else f"{w}:{h}"
    lufs = re.findall(r"I:\s+(-?[\d.]+) LUFS", run("ffmpeg", "-hide_banner", "-i", video, "-af", "ebur128", "-f", "null", "-").stderr)
    datos = {"duracion": float(pr["format"]["duration"]), "ancho": w, "alto": h, "formato": fmt,
             "fps": round(num / den, 3), "lufs": float(lufs[-1]) if lufs else None,
             "tiene_audio": any(s["codec_type"] == "audio" for s in pr["streams"])}
    json.dump(datos, open(os.path.join(out, "datos.json"), "w"), indent=1)
    print(datos)

    # cortes
    txt = os.path.join(out, "_scores.txt")
    run("ffmpeg", "-hide_banner", "-i", video, "-vf", f"select='gte(scene,0)',metadata=print:file={txt}", "-an", "-f", "null", "-")
    t = None; cuts = []; last = -1
    for line in open(txt):
        m = re.search(r"pts_time:([\d.]+)", line)
        if m:
            t = float(m.group(1))
        m = re.search(r"scene_score=([\d.]+)", line)
        if m and float(m.group(1)) > 0.3 and t - last > 0.25:
            cuts.append(round(t, 3)); last = t
    os.remove(txt)
    json.dump(cuts, open(os.path.join(out, "cortes.json"), "w"))
    b = [0] + cuts + [datos["duracion"]]
    d = np.diff(b)
    print(f"{len(d)} planos | media {d.mean():.2f} s | mediana {np.median(d):.2f} s | máx {d.max():.2f} s")

    # fotogramas y hoja
    run("ffmpeg", "-v", "error", "-y", "-i", video, "-vf", "fps=1", "-q:v", "3", os.path.join(out, "f1s", "s_%03d.jpg"))
    fs = sorted(os.listdir(os.path.join(out, "f1s")))
    tw, th, cols = 180, 320, 12
    rows = (len(fs) + cols - 1) // cols
    S = Image.new("RGB", (cols * tw, rows * (th + 22)), "white"); dr = ImageDraw.Draw(S); f = ImageFont.truetype(FONT, 16)
    for i, n in enumerate(fs):
        x, y = (i % cols) * tw, (i // cols) * (th + 22)
        S.paste(Image.open(os.path.join(out, "f1s", n)).resize((tw, th)), (x, y + 22)); dr.text((x + 3, y + 2), f"{i}s", fill="black", font=f)
    S.save(os.path.join(out, "hoja_1s.jpg"), quality=85)
    if datos["tiene_audio"]:
        run("ffmpeg", "-v", "error", "-y", "-i", video, "-vn", "-ac", "1", "-ar", "44100", "-b:a", "128k", os.path.join(out, "audio.mp3"))

    # ¿trae subtítulos pegados? (texto claro con contorno negro en la franja 55–75 % del alto)
    from scipy.ndimage import binary_dilation
    hits = 0; n = 0
    for name in fs:
        a = np.asarray(Image.open(os.path.join(out, "f1s", name)).convert("RGB").resize((360, 640))).astype(int)
        mx, mn = a.max(-1), a.min(-1)
        txt = (mx > 190) & ((mn > 190) | (mx - mn > 90)) & binary_dilation(a.sum(-1) < 110, iterations=2)
        txt[:350] = False; txt[480:] = False
        hits += txt.sum() > 120; n += 1
    json.dump({"segundos_con_texto": int(hits), "segundos": n}, open(os.path.join(out, "subs_viejos.json"), "w"))
    if hits > 0.2 * n:
        print(f"AVISO: {hits} de {n} segundos ya traen texto pegado en la zona de subtítulos -> usar limpiar_subtitulos.py")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
