"""tirones.py clip.mp4 …: mide si el movimiento avanza a saltitos (0 = parejo; más de 0,4 se nota)"""
import sys, subprocess, numpy as np
for f in sys.argv[1:]:
    x = np.frombuffer(subprocess.check_output(["ffmpeg", "-v", "error", "-i", f, "-vf", "fps=24,scale=90:160", "-pix_fmt", "gray", "-f", "rawvideo", "-"]), np.uint8).reshape(-1, 160, 90).astype(float)
    d = np.abs(np.diff(x, axis=0)).mean((1, 2)); print(f, round(float(np.abs(d[1:-1]-(d[:-2]+d[2:])/2).mean()/d.mean()), 2))
