# Sonido de terror de "Gota a gota": lluvia, drones disonantes, latidos, celular que vibra, moto, golpes y caja de música rota.
# Uso: PY make_sound.py  -> sound/mix.wav (voz intacta, -14 LUFS)
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "_kit", "motor_sonido"))
from dsp import *            # noqa
from instruments import pad, timpani, cymbal, musicbox, m2f

TOTAL = 61.9
r = rng(13)
N = ns(TOTAL)
t = np.arange(N) / SR
voz, sr = read_wav(os.path.join(HERE, "voice", "voice_sr.wav"))
assert sr == SR
voz = st(voz)
V = np.zeros((2, N)); V[:, :min(N, voz.shape[1])] = voz[:, :N]


def put(buf, x, at, g=1.0):
    place(buf, st(x), at, g)


# ---------- lluvia (siempre; más fuerte en la calle, tapada en interiores)
rain = hp(colored(N, r, slope=0.3), 900, 2) * (0.8 + 0.2 * smooth_noise(N, r, 0.7))
drops = np.zeros(N); idx = r.integers(0, N, 9000); drops[idx] = r.uniform(-1, 1, len(idx))
drops = bp(drops, 2500, 9000, 1)
rain_env = curve(N, [(0, 1.0), (3.3, 1.0), (3.6, 0.35), (7.4, 0.35), (7.6, 1.0), (15.2, 1.0), (15.5, 0.3), (29.8, 0.3), (30.0, 1.0),
                     (37.3, 0.6), (39.3, 0.9), (53.3, 0.5), (56.4, 0.9), (TOTAL, 0.6)])
RAIN = widen((rain + 0.6 * drops) * rain_env, r, 13, 0.8)

# ---------- música: drones graves disonantes (do menor + tritono) que crecen
M = np.zeros((2, N))
C2, Gb2, Eb2, Ab1, D2 = m2f(36), m2f(42), m2f(39), m2f(32), m2f(38)
for at, fr, dur, v in [(0.0, [C2 / 2, C2, Gb2], 7.6, 0.55), (7.4, [Ab1, C2, Eb2 * 2], 8.0, 0.6), (15.3, [C2 / 2, Eb2, Gb2 * 2], 9.2, 0.7),
                       (24.3, [C2 / 2, C2, Gb2, Gb2 * 2.01], 8.3, 0.85), (32.4, [Ab1 / 2, Ab1, D2 * 2], 5.2, 0.8),
                       (37.4, [C2, Eb2, 196.0], 16.0, 0.45), (53.3, [C2 / 2, Gb2, C2 * 2], TOTAL - 53.3, 0.6)]:
    put(M, pad(fr, dur, vel=v, r=r, att=1.0, rel=1.5, warm=450, detune=11.0), at)
# chillido agudo de cuerdas (cluster tenso) en las partes de amenaza
def screech(dur, f0=1180.0):
    n = ns(dur); tt_ = np.arange(n) / SR
    x = sum(np.sin(TAU * (f0 * k) * tt_ + 3 * np.sin(TAU * 5.5 * tt_)) for k in (1.0, 1.059, 1.122))
    return fades(x * np.linspace(0, 1, n) ** 2 * 0.15, 0.3, 0.4)
put(M, screech(3.0), 24.4, 0.5)
put(M, screech(2.4, 930), 29.9, 0.6)
# caja de música desafinada (la "trampa" se ve inocente)
for k, f in enumerate([72, 75, 78, 77, 72, 71, 75, 74]):
    put(M, musicbox(m2f(f) * (1 + 0.012 * (k % 3)), vel=0.32, r=r, dur=1.4), 7.5 + k * 0.5)
for k, f in enumerate([72, 71, 78, 77]):
    put(M, musicbox(m2f(f) * 0.985, vel=0.28, r=r, dur=1.6), 53.4 + k * 0.7)
# latidos (dos golpes) que se aceleran con la cobranza
def heart(at, g=0.6):
    put(M, timpani(m2f(24), vel=0.55 * g, r=r, dur=0.6), at)
    put(M, timpani(m2f(24), vel=0.4 * g, r=r, dur=0.6), at + 0.22)
for at in list(np.arange(11.5, 15.2, 0.9)) + list(np.arange(24.4, 32.4, 0.68)) + list(np.arange(32.5, 37.3, 0.58)):
    heart(at)
def riser(dur):
    n = ns(dur); x = bp(r.standard_normal(n), 300, 6000, 1) * np.linspace(0, 1, n) ** 2.5
    return fades(x, 0.01, 0.005)
for hit in (5.84, 17.44, 22.7, 30.0, 35.2):
    put(M, riser(1.4), hit - 1.4, 0.35)

# ---------- efectos
FX = np.zeros((2, N))
def boom(vel=1.0):
    d = 3.0; tt_ = np.arange(ns(d)) / SR
    sub = np.sin(TAU * (50 * tt_ - 15 * (1 - np.exp(-tt_ / 0.4)) * 0.4)) * np.exp(-tt_ / 0.9)
    return st(sub * 0.9 * vel) + st(timpani(m2f(29), vel=0.9 * vel, r=r, dur=d)) + st(cymbal(0.25 * vel, r, dur=d, bright=0.4))
for hit, v in ((0.0, 0.7), (5.84, 0.7), (17.44, 0.8), (22.7, 0.9), (24.32, 1.0), (30.0, 1.1), (35.2, 0.8), (56.44, 0.6)):
    put(FX, boom(v), hit)
# trueno lejano en el callejón y al final
def thunder(dur=4.0):
    n = ns(dur); x = lp(colored(n, r, slope=-1.2), 400, 2) * (0.3 + smooth_noise(n, r, 4.0) ** 2)
    return fades(x * np.exp(-np.arange(n) / SR / 1.6), 0.05, 1.0)
put(FX, widen(thunder(), r, 15, 0.8), 0.3, 0.9)
put(FX, widen(thunder(), r, 15, 0.8), 7.6, 0.7)
put(FX, widen(thunder(), r, 15, 0.8), 53.4, 0.6)
# celular vibrando (llamadas)
def buzz(dur=0.55):
    n = ns(dur); tt_ = np.arange(n) / SR
    x = np.sign(np.sin(TAU * 170 * tt_)) * (0.6 + 0.4 * np.sin(TAU * 23 * tt_))
    return fades(bp(x, 120, 2500, 2) * 0.5, 0.01, 0.03)
for at in (24.5, 25.25, 26.0, 26.75, 27.5, 28.4, 29.1):
    put(FX, buzz(), at, 0.55)
# moto encendida
def moto(dur):
    n = ns(dur); tt_ = np.arange(n) / SR
    f = 34 + 3 * smooth_noise(n, r, 2.0)
    x = np.sign(np.sin(TAU * np.cumsum(f) / SR)) * 0.5 + 0.3 * colored(n, r, slope=-0.5)
    return fades(lp(x, 900, 2), 0.25, 0.6)
put(FX, moto(7.0), 29.6, 0.5)
put(FX, moto(2.8), 32.5, 0.2)
# billetes (al ofrecer la plata)
def bills():
    n = ns(0.7); x = bp(r.standard_normal(n), 1500, 7000, 2) * (smooth_noise(n, r, 30) > 0.3)
    return fades(x * 0.4, 0.01, 0.1)
put(FX, bills(), 8.2, 0.5)

# ---------- mezcla: música y lluvia bajan cuando habla la voz
env_v = np.abs(V).max(0)
k = ns(0.25)
env_v = np.convolve(env_v, np.ones(k) / k, "same")
duck = 1 - 0.45 * np.clip(env_v / (env_v.max() * 0.25), 0, 1)
RAIN = norm_to(RAIN, -34, "integrated")
M = norm_to(M, -29, "integrated")
FX = norm_to(FX, -16, "momentary")
mix = V + (RAIN + M) * duck[None, :] + FX * (0.55 + 0.45 * duck[None, :])
mix = norm_to(mix, -14, "integrated")
pk = np.abs(mix).max()
if pk > 0.95:
    mix *= 0.95 / pk
os.makedirs(os.path.join(HERE, "sound"), exist_ok=True)
write_wav(os.path.join(HERE, "sound", "mix.wav"), mix)
print("mix.wav", TOTAL, "s | LUFS", round(integrated(mix), 1), "| pico", round(20 * np.log10(np.abs(mix).max()), 1))
