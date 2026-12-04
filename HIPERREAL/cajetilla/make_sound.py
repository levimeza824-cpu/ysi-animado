# Sonido del día 16 hiperrealista "Cajetilla al día": 1.ª mitad oscura (humo), 2.ª mitad luminosa (ahorro), monedas en los datos.
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "_kit", "motor_sonido"))
from dsp import *            # noqa
from instruments import pad, timpani, cymbal, glock, pluck, m2f
from sfx_gen import clink

TOTAL = 63.6
TURN = 23.84          # "Ahora imagina lo contrario"
r = rng(16)
N = ns(TOTAL)
t = np.arange(N) / SR
voz, sr = read_wav(os.path.join(HERE, "voice", "voice_sr.wav"))
assert sr == SR
V = np.zeros((2, N)); vz = st(voz); V[:, :min(N, vz.shape[1])] = vz[:, :N]


def put(buf, x, at, g=1.0):
    place(buf, st(x), at, g)


M = np.zeros((2, N))
# 1.ª mitad: drones menores + latido
for at, fr, dur in [(0.0, [m2f(45), m2f(48), m2f(52)], 6.4), (6.4, [m2f(41), m2f(45), m2f(48)], 7.8),
                    (14.2, [m2f(43), m2f(46), m2f(50)], 6.2), (20.4, [m2f(40), m2f(45), m2f(48)], 3.6)]:
    put(M, pad(fr, dur, vel=0.5, r=r, att=0.8, rel=1.2, warm=600), at)
for at in np.arange(0.4, TURN - 0.3, 0.86):
    put(M, timpani(m2f(33), vel=0.28, r=r, dur=0.7), at)
# 2.ª mitad: acordes mayores + arpegio de pulsos que crece
prog = [(m2f(48), [0, 4, 7]), (m2f(43), [0, 4, 7]), (m2f(45), [0, 3, 7]), (m2f(41), [0, 4, 7])]
bar = 2.4
k = 0
for at in np.arange(TURN + 0.1, 55.4, bar):
    root, iv = prog[k % 4]; k += 1
    put(M, pad([root * 2 ** (i / 12) for i in iv], bar, vel=0.45, r=r, att=0.3, rel=0.8, warm=1400), at)
    for j in range(8):
        n = root * 2 ** (([0, 7, 12, 16, 12, 7, 0, 7][j] + (iv[1] - 4)) / 12) * 2
        put(M, pluck(n, vel=0.35 + 0.25 * (at - TURN) / 31, r=r, dur=0.5), at + j * bar / 8)
# cierre (loop con la tienda): vuelve el tono oscuro suave
put(M, pad([m2f(45), m2f(48), m2f(52)], TOTAL - 55.4, vel=0.4, r=r, att=0.6, rel=0.6, warm=600), 55.4)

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
for at in (5.2, 7.44, 9.64, 28.8, 42.52, 45.24, 47.63):          # datos con dinero
    put(FX, coins(), at - 0.05, 0.9)
for at in (18.48, 52.72):                                          # golpes graves
    put(FX, st(timpani(m2f(28), vel=0.9, r=r, dur=2.5)) + st(cymbal(0.25, r, dur=2.5, bright=0.5)), at)
put(FX, whoosh(1.2), TURN - 0.5, 1.0)                              # el giro
put(FX, st(glock(m2f(84), vel=0.6, r=r)) + st(glock(m2f(88), vel=0.5, r=r)), 45.24)   # el millón
# humo / fuego en el billete que arde
put(FX, fades(hp(colored(ns(3.4), r, slope=1.0), 300) * (0.6 + 0.4 * smooth_noise(ns(3.4), r, 6.0)), 0.3, 0.8), 20.4, 0.7)
# ambiente de tienda al inicio y al final
amb = lp(colored(N, r, slope=1.0), 2500) * curve(N, [(0, 1), (4, 1), (5, 0), (55.2, 0), (56, 1), (TOTAL, 1)])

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
