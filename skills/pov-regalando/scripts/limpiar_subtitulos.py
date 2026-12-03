"""Borra subtítulos que el video ya trae pegados (solo si hace falta).

Uso: python limpiar_subtitulos.py entrada.mp4 salida.mp4 [y0 y1]
  y0 y1: franja de los subtítulos viejos en proporción del alto (por defecto 0.598 0.680,
         que es donde los pone este estilo). Rellena con inpaint la caja de cada frase.
Deja una mancha borrosa donde había texto; los subtítulos nuevos van encima en el mismo sitio.
"""
import subprocess, sys
import numpy as np, cv2
from scipy.ndimage import binary_dilation


def main(src, out, f0=0.598, f1=0.680):
    pr = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height,r_frame_rate",
                         "-of", "csv=p=0", src], capture_output=True, text=True).stdout.strip().split(",")
    w, h, rate = int(pr[0]), int(pr[1]), pr[2]
    y0, y1 = int(f0 * h), int(f1 * h)
    k = max(1, round(w / 360))                    # escala de los márgenes respecto a 360 px
    dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", src, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w}x{h}", "-r", rate, "-i", "-",
                            "-i", src, "-map", "0:v", "-map", "1:a?", "-c:v", "libx264", "-crf", "14", "-preset", "fast",
                            "-c:a", "copy", "-shortest", out], stdin=subprocess.PIPE)
    n = hits = 0
    size = w * h * 3
    while True:
        buf = dec.stdout.read(size)
        if len(buf) < size:
            break
        f = np.frombuffer(buf, np.uint8).reshape(h, w, 3).copy()
        fi = f.astype(int); mx, mn = fi.max(-1), fi.min(-1)
        dark = fi.sum(-1) < 110
        txt = (mx > 190) & ((mn > 190) | (mx - mn > 90)) & binary_dilation(dark, iterations=2 * k)
        txt[:y0] = False; txt[y1:] = False
        if txt.sum() > 120 * k * k:
            ys, xs = np.nonzero(txt)
            m = np.zeros((h, w), np.uint8)
            m[max(ys.min() - 7 * k, 0):min(ys.max() + 7 * k, h), max(xs.min() - 8 * k, 0):min(xs.max() + 8 * k, w)] = 255
            f = cv2.inpaint(f, m, 7 * k, cv2.INPAINT_TELEA); hits += 1
        enc.stdin.write(f.tobytes()); n += 1
    enc.stdin.close(); enc.wait()
    print(f"cuadros: {n}, limpiados: {hits}")


if __name__ == "__main__":
    a = sys.argv[1:]
    main(a[0], a[1], *(float(x) for x in a[2:4]))
