# Sonido del piloto hiperrealista "Tsunami en Lima": mar de fondo, música oscura de tensión, golpes y rugido de ola.
# Uso: PY make_sound.py  -> sound/mix.wav (voz intacta, -14 LUFS)
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "_kit", "motor_sonido"))
from dsp import *            # noqa
from instruments import pad, timpani, cymbal, m2f

TOTAL = 58.6
r = rng(7)
N = ns(TOTAL)
t = np.arange(N) / SR
voz, sr = read_wav(os.path.join(HERE, "voice", "voice_sr.wav"))
assert sr == SR
voz = st(voz)
V = np.zeros((2, N)); V[:, :voz.shape[1]] = voz[:, :N]

# ---------- mar de fondo (olas suaves que respiran; se apaga cuando el mar "se retira")
sea = colored(N, r, slope=-1.0)
sea = lp(sea, 1800, 2)
swell = 0.55 + 0.45 * np.sin(TAU * t / 7.5) ** 2
sea_env = curve(N, [(0, 0.9), (3.5, 0.9), (6, 0.35), (10, 0.25), (13, 0.5), (23.5, 0.6), (30, 1.0), (38, 0.8), (40, 0.3), (49, 0.3), (56, 0.5), (TOTAL, 0.2)])
SEA = widen(sea * swell * sea_env, r, 13, 0.7)

# ---------- música: drones graves en re menor, crecen con la historia
M = np.zeros((2, N))
def put(buf, x, at, g=1.0):
    place(buf, st(x), at, g)
D2, F2, A2, Bb1, C2 = m2f(38), m2f(41), m2f(45), m2f(34), m2f(36)
chords = [(0.0, [D2 / 2, D2, A2], 10.0, 0.45), (10.0, [Bb1, D2 * 2, F2], 8.8, 0.55), (18.8, [D2 / 2, D2, F2 * 2], 4.8, 0.6),
          (23.6, [C2, C2 * 1.5, D2 * 2], 7.4, 0.75), (31.0, [Bb1 / 2, Bb1, F2], 7.2, 0.8), (38.2, [D2 / 2, A2 / 2, D2], 11.0, 0.55),
          (49.2, [F2 / 2, C2, A2], 9.4, 0.6)]
for at, fr, dur, v in chords:
    put(M, pad(fr, dur, vel=v, r=r, att=1.2, rel=1.5, warm=500), at)
# pulso tipo latido que acelera en la tensión
for at in list(np.arange(10.2, 13.6, 0.8)) + list(np.arange(23.6, 30.6, 0.62)) + list(np.arange(49.4, 56.0, 0.75)):
    put(M, timpani(m2f(26), vel=0.35, r=r, dur=0.8), at)
# riser antes de los golpes
def riser(dur):
    n = ns(dur); x = bp(r.standard_normal(n), 300, 6000, 1) * np.linspace(0, 1, n) ** 2.5
    return fades(x, 0.01, 0.005)
for hit in (12.8, 25.4, 31.05, 40.5, 52.6):
    put(M, riser(1.6), hit - 1.6, 0.35)

# ---------- golpes (sub + timbal + platillo) en los momentos fuertes
def boom(vel=1.0):
    d = 3.0; tt_ = np.arange(ns(d)) / SR
    sub = np.sin(TAU * (55 * tt_ - 15 * (1 - np.exp(-tt_ / 0.4)) * 0.4)) * np.exp(-tt_ / 0.9)
    return st(sub * 0.9 * vel) + st(timpani(m2f(31), vel=0.9 * vel, r=r, dur=d)) + st(cymbal(0.35 * vel, r, dur=d, bright=0.6))
FX = np.zeros((2, N))
for hit, v in ((10.0, 0.6), (12.8, 1.0), (25.4, 1.0), (31.05, 1.1), (40.5, 0.9), (52.6, 0.7)):
    put(FX, boom(v), hit)
# rugido de la ola (clips B y C) y del agua en la calle
def roar(dur, lo=60, hi=900):
    n = ns(dur); x = colored(n, r, slope=-0.5)
    x = bp(x, lo, hi, 2) * (0.7 + 0.3 * smooth_noise(n, r, 3.0))
    return fades(x, 0.6, 1.2)
put(FX, widen(roar(6.0), r, 15, 0.8), 26.3, 1.3)
put(FX, widen(roar(6.0, 150, 3000), r, 15, 0.8), 32.0, 0.8)
put(FX, widen(roar(4.0), r, 15, 0.8), 40.4, 0.8)
# viento del avión
put(FX, st(fades(bp(colored(ns(4.8), r), 400, 4000, 1), 0.4, 0.8)), 18.8, 0.5)

# ---------- mezcla: música y efectos bajan cuando habla la voz
env_v = np.abs(V).max(0)
k = ns(0.25)
env_v = np.convolve(env_v, np.ones(k) / k, "same")
duck = 1 - 0.45 * np.clip(env_v / (env_v.max() * 0.25), 0, 1)
SEA = norm_to(SEA, -36, "integrated")
M = norm_to(M, -30, "integrated")
FX = norm_to(FX, -16, "momentary")
mix = V + (SEA + M) * duck[None, :] + FX * (0.55 + 0.45 * duck[None, :])
mix = norm_to(mix, -14, "integrated")
pk = np.abs(mix).max()
if pk > 0.95:
    mix *= 0.95 / pk
os.makedirs(os.path.join(HERE, "sound"), exist_ok=True)
write_wav(os.path.join(HERE, "sound", "mix.wav"), mix)
print("mix.wav", TOTAL, "s | LUFS", round(integrated(mix), 1), "| pico", round(20 * np.log10(np.abs(mix).max()), 1))
