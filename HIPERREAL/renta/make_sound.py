# Sonido del día 16 hiperrealista "Rentar 30 años": tensión que crece con los años, reflexión al final, monedas en los datos.
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "_kit", "motor_sonido"))
from dsp import *            # noqa
from instruments import pad, timpani, cymbal, glock, pluck, m2f
from sfx_gen import clink

TOTAL = 62.4
TURN = 39.36          # "No significa que rentar sea malo"
r = rng(17)
N = ns(TOTAL)
t = np.arange(N) / SR
voz, sr = read_wav(os.path.join(HERE, "voice", "voice_sr.wav"))
assert sr == SR
V = np.zeros((2, N)); vz = st(voz); V[:, :min(N, vz.shape[1])] = vz[:, :N]


def put(buf, x, at, g=1.0):
    place(buf, st(x), at, g)


M = np.zeros((2, N))
# 1.ª mitad: drones menores + latido
for at, fr, dur in [(0.0, [m2f(45), m2f(48), m2f(52)], 7.4), (7.4, [m2f(41), m2f(45), m2f(48)], 8.0),
                    (15.4, [m2f(43), m2f(46), m2f(50)], 5.8), (21.2, [m2f(40), m2f(45), m2f(48)], 5.5),
                    (26.7, [m2f(38), m2f(45), m2f(50)], 9.7), (36.4, [m2f(41), m2f(44), m2f(48)], 3.0)]:
    put(M, pad(fr, dur, vel=0.5, r=r, att=0.8, rel=1.2, warm=600), at)
for at in list(np.arange(0.4, 15.3, 0.9)) + list(np.arange(15.4, 31.0, 0.7)) + list(np.arange(31.1, TURN - 0.3, 0.55)):
    put(M, timpani(m2f(33), vel=0.28, r=r, dur=0.7), at)
# 2.ª mitad: acordes mayores + arpegio de pulsos que crece
prog = [(m2f(48), [0, 4, 7]), (m2f(43), [0, 4, 7]), (m2f(45), [0, 3, 7]), (m2f(41), [0, 4, 7])]
bar = 2.4
k = 0
for at in np.arange(TURN + 0.1, 56.6, bar):
    root, iv = prog[k % 4]; k += 1
    put(M, pad([root * 2 ** (i / 12) for i in iv], bar, vel=0.45, r=r, att=0.3, rel=0.8, warm=1400), at)
    for j in range(8):
        n = root * 2 ** (([0, 7, 12, 16, 12, 7, 0, 7][j] + (iv[1] - 4)) / 12) * 2
        if j % 2: continue
        put(M, pluck(n, vel=0.35 + 0.25 * (at - TURN) / 31, r=r, dur=0.5), at + j * bar / 8)
# cierre (loop con la tienda): vuelve el tono oscuro suave
put(M, pad([m2f(45), m2f(48), m2f(52)], TOTAL - 56.6, vel=0.4, r=r, att=0.6, rel=0.6, warm=600), 56.6)

FX = np.zeros((2, N))
def whoosh(d=0.6):
    n = ns(d); x = bp(r.standard_normal(n), 500, 5000, 1) * np.sin(np.linspace(0, np.pi, n)) ** 2
    return x
def coins(nc=6):
    out = np.zeros(ns(0.9))
    for i in range(nc):
        c = clink(r, f0=r.uniform(2400, 4200), dur=0.12)
        a = ns(i * r.uniform(0.05, 0.11)); out[a:a + len(c)] += c[:len(out) - a] * r.uniform(0.5, 1.0)
    return out
for at in (8.40, 13.56, 17.12, 19.92, 22.56, 28.48):          # datos con dinero
    put(FX, coins(), at - 0.05, 0.9)
for at in (4.48, 33.84, 37.44, 52.04):                         # golpes graves
    put(FX, st(timpani(m2f(28), vel=0.9, r=r, dur=2.5)) + st(cymbal(0.25, r, dur=2.5, bright=0.5)), at)
put(FX, whoosh(1.2), TURN - 0.5, 1.0)                              # el giro
put(FX, coins(10), 33.84, 1.0)   # los millones
# humo / fuego en el billete que arde
# llaves del dueño
for k_ in range(5):
    put(FX, clink(r, f0=r.uniform(3000, 5000), dur=0.1), 52.1 + k_ * 0.09, 0.6)
# ambiente de tienda al inicio y al final
amb = lp(colored(N, r, slope=1.0), 2500) * curve(N, [(0, 0.6), (TOTAL, 0.6)])

env_v = np.abs(V).max(0)
kk = ns(0.25)
env_v = np.convolve(env_v, np.ones(kk) / kk, "same")
duck = 1 - 0.45 * np.clip(env_v / (env_v.max() * 0.25), 0, 1)
M = norm_to(M, -29, "integrated")
AMB = norm_to(st(amb), -40, "integrated")
FX = norm_to(FX, -18, "momentary")
mix = V + (M + AMB) * duck[None, :] + FX
mix = norm_to(mix, -14, "integrated")
pk = np.abs(mix).max()
if pk > 0.95:
    mix *= 0.95 / pk
os.makedirs(os.path.join(HERE, "sound"), exist_ok=True)
write_wav(os.path.join(HERE, "sound", "mix.wav"), mix)
print("mix.wav", TOTAL, "s | LUFS", round(integrated(mix), 1), "| pico", round(20 * np.log10(np.abs(mix).max()), 1))
