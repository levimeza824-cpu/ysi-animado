"""cuento-3d: cama musical + golpes + mezcla de la ficha.
Uso: musica.py voz.(mp3|wav) duracion_total salida.wav "0.85:c,12.6:c,39.5:l,59.9:r" [menor=1]
  golpes: c = golpe corto, l = golpe largo, r = retumbo grave.
Ficha (medido): cama tonal ~96 BPM, 16,5 LU bajo la voz, sube ~7 dB en los últimos 5 s, final −14 LUFS."""
import sys, os, subprocess, numpy as np
sys.path.insert(0, "/home/user/YSiAnimado/_kit/motor_sonido")
from dsp import SR, rng, place, write_wav, read_wav, lp, norm_to, integrated, dbg
from instruments import m2f, pad, pluck, timpani, cymbal, glock
import sfx_gen as fx
voz, TOTAL, dst = sys.argv[1], float(sys.argv[2]), sys.argv[3]
HITS = [(float(a), b) for a, b in (x.split(":") for x in sys.argv[4].split(","))] if len(sys.argv) > 4 and sys.argv[4] else []
MINOR = len(sys.argv) <= 5 or sys.argv[5] == "1"
r = rng(7); B = 60 / 96.0
mus = np.zeros((2, int(TOTAL * SR) + SR))
CH = [[45, 52, 60], [41, 48, 57], [43, 50, 59], [40, 47, 55]] if MINOR else [[48, 55, 64], [45, 52, 60], [41, 48, 57], [43, 50, 59]]
k = 0; t = 0.0
while t < TOTAL:
    ch = CH[(k // 4) % 4]
    if k % 4 == 0:
        place(mus, pad([m2f(n) for n in ch], 4 * B + 0.6, 0.55, r, 0.8, 1.0), t, 0.8)
    place(mus, pluck(m2f(ch[0] - 12), 0.5, r, 0.7, bright=0.3), t, 0.55)
    if k % 2 == 1:
        place(mus, pluck(m2f(ch[2] + 12), 0.25, r, 0.5, bright=0.4), t, 0.25)
    if k % 8 == 6:
        place(mus, glock(m2f(ch[2] + 12), 0.25, r, 1.2), t, 0.18)
    k += 1; t = k * B
fxb = np.zeros_like(mus)
for t, kind in HITS:
    if kind == "c":
        place(fxb, timpani(m2f(45), 0.7, r, 0.9), t, 0.8); place(fxb, fx.whoosh(0.5, r, peak=0.6), t - 0.4, 0.35)
    elif kind == "l":
        place(fxb, timpani(m2f(38), 1.0, r, 2.4), t, 1.0); place(fxb, cymbal(0.7, r, 3.0, bright=0.6), t, 0.6)
    elif kind == "r":
        place(fxb, timpani(m2f(31), 1.0, r, 3.5), t, 1.0); place(fxb, timpani(m2f(33), 0.8, r, 3.5), t + 0.05, 0.8)
mus = mus[:, :int(TOTAL * SR)]; fxb = fxb[:, :int(TOTAL * SR)]
n = mus.shape[1]; tt = np.arange(n) / SR
swell = np.where(tt > TOTAL - 5, 10 ** ((7 * np.clip((tt - (TOTAL - 5)) / 4.2, 0, 1)) / 20), 1.0)   # +7 dB al final
fade = np.clip((TOTAL - tt) / 0.5, 0, 1)
mus = lp(mus, 8000)
tmp = dst + ".voz.wav"
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", voz, "-ar", str(SR), "-ac", "2", tmp], check=True)
v, _ = read_wav(tmp); os.remove(tmp)
vox = np.zeros((2, n)); vox[:, :min(n, v.shape[1])] = v[:, :n]
Lv = integrated(vox)
mus = mus * dbg((Lv - 16.5) - integrated(mus))        # ficha: fondo 16,5 LU bajo la voz
fxb = fxb * dbg((Lv - 10) - integrated(fxb + 1e-9)) if HITS else fxb
mix = vox + (mus + fxb) * swell * fade
mix *= 0.95 / np.max(np.abs(mix))
write_wav(dst + ".tmp.wav", mix)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", dst + ".tmp.wav", "-af", "loudnorm=I=-14:TP=-1:LRA=11", "-ar", "48000", dst], check=True)
os.remove(dst + ".tmp.wav")
print("mezcla lista", dst)
