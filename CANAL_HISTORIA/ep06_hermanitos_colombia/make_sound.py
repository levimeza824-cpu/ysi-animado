# Banda sonora del ep06 (los 4 hermanitos de Colombia): lluvia de selva, latidos, esperanza, y 4 golpes en "¡Milagro!". Voz intacta, mezcla a -15 LUFS.
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "_kit", "motor_sonido"))
from dsp import *  # noqa
from instruments import pluck, pad, glock, timpani, cymbal, snare, m2f
from plan import B, TOTAL
r = rng(41); N = ns(TOTAL)
voz, sr = read_wav(os.path.join(HERE, "voz", "voz48.wav")); assert sr == SR
V = np.zeros((2, N)); L = min(N, voz.shape[1]); V[:, :L] = st(voz)[:, :L]
M = np.zeros((2, N)); X = np.zeros((2, N))
def put(b, x, t, g=1.0): place(b, st(x), t, g)
def chord(a, b, notes, vel=0.35, warm=900, att=1.0):
    put(M, pad([m2f(n) for n in notes], b - a, vel=vel, r=r, att=att, rel=1.2, warm=warm, detune=5.0), a)
def drone(a, b, root=38, vel=0.4):
    put(M, pad([m2f(root - 12), m2f(root)], b - a, vel=vel, r=r, att=1.5, rel=1.5, warm=500, detune=3.0), a)
def ost(a, b, notes, step=0.25, vel=0.4, bright=0.3):   # ostinato de cuerdas pulsadas
    t = a; k = 0
    while t < b - 0.05:
        put(M, pluck(m2f(notes[k % len(notes)]), vel=vel, r=r, dur=0.4, bright=bright), t, 0.8); t += step; k += 1
def heart(a, b, bpm=70, g=0.9):
    t = a; per = 60.0 / bpm
    while t < b:
        for dt, v in [(0, 1.0), (0.18, 0.7)]:
            n = ns(0.25); x = np.sin(TAU * 50 * np.arange(n) / SR) * np.exp(-np.arange(n) / SR * 18)
            put(X, x * v, t + dt, 0.5 * g)
        t += per
def hit(t, f=29, g=0.8): put(X, timpani(m2f(f), vel=0.9, r=r, dur=2.6), t, g); put(X, lp(colored(ns(1.5), r, slope=-1.0), 120) * np.exp(-np.arange(ns(1.5)) / SR * 3) * 0.6, t, g)
def swell(a, b, g=0.5):
    n = ns(b - a); x = hp(colored(n, r, slope=-0.3), 3000) * np.linspace(0, 1, n) ** 2.5; put(X, x / np.abs(x).max() * 0.4, a, g)
def whoosh(t, g=0.3, dur=0.5):
    n = ns(dur); x = bp(colored(n, r, slope=-0.5), 300, 3500) * np.sin(np.linspace(0, np.pi, n)) ** 2; put(X, x / (np.abs(x).max() + 1e-9) * 0.5, t - dur * 0.6, g)
def tick(a, b, g=0.35):
    t = a
    while t < b:
        n = ns(0.03); x = hp(colored(n, r), 4000) * np.exp(-np.arange(n) / SR * 200); put(X, x * 0.6, t, g); t += 0.5


def mel(notes, t0, step, vel=0.32, dur=1.2):
    for k, m in enumerate(notes):
        if m: put(M, pluck(m2f(m), vel=vel, r=r, dur=dur, bright=0.2), t0 + k * step, 0.7)
def picaro(a, b, pat, step=0.25, vel=0.38):
    t = a; k = 0
    while t < b - 0.05:
        if pat[k % len(pat)]: put(M, pluck(m2f(pat[k % len(pat)]), vel=vel, r=r, dur=0.35, bright=0.25), t, 0.8)
        t += step; k += 1
Em, C, Am, B7, D, G = [52, 59, 64, 67], [48, 55, 60, 64], [45, 52, 57, 60], [47, 54, 59, 63], [50, 57, 62, 66], [43, 50, 55, 59]
def rain(a, b, g=0.5):
    n = ns(b - a); x = bp(colored(n, r, slope=-0.2), 800, 6000); env = np.minimum(1, np.minimum(np.arange(n), n - np.arange(n)) / ns(1.0))
    put(X, x / np.abs(x).max() * 0.3 * env, a, g)
def thunder(t, g=0.6):
    n = ns(3.0); x = lp(colored(n, r, slope=-1.2), 200) * np.exp(-np.arange(n) / SR * 1.3); put(X, x / np.abs(x).max() * 0.6, t, g)
F = [41, 48, 53, 57]
# 0–23.1 gancho: lluvia, drone, golpes en "sola", "jaguares", "40 días", "4 veces"
rain(0, 23.1, 0.55); drone(0, 17.2, 38, 0.45); hit(2.49, 26, 0.8); chord(2.6, 8.1, Em, 0.2, 700)
heart(8.1, 13.5, 72, 0.8); hit(10.55, 28, 0.7); thunder(10.6, 0.7); swell(14.6, 15.9, 0.5); hit(15.95, 24, 1.0)
chord(16.0, 23.1, [40, 47, 52, 55, 59], 0.24, 1000, 0.3); tick(17.2, 21.5); hit(21.56, 26, 0.8)
for t, m in [(19.0, 83), (19.9, 79), (20.6, 76)]: put(X, glock(m2f(m), vel=0.45, r=r, dur=1.6), t, 0.4)
# 23.1–40.6 el vuelo: esperanza tranquila
hit(23.09, 24, 0.8); put(X, cymbal(vel=0.45, r=r, dur=3.0), 23.1, 0.35)
chord(23.1, 28.9, G, 0.2, 1000); chord(28.9, 34.4, D, 0.2, 1000); chord(34.4, 40.6, Em, 0.2, 900)
mel([67, None, 71, None, 74, None, 71, 69, None, 67], 29.2, 0.55, 0.26)
# 40.6–47.6 el motor falla
drone(40.6, 47.6, 36, 0.5); heart(40.7, 45.0, 90, 0.9); thunder(42.3, 0.5); swell(43.8, 45.3, 0.6); hit(45.38, 24, 1.0)
put(X, cymbal(vel=0.6, r=r, dur=3.5), 45.4, 0.45)
# 47.6–55.6 los restos, los niños no estaban
chord(47.6, 52.7, Am, 0.26, 600, 0.6); rain(47.6, 55.6, 0.35); swell(52.8, 53.9, 0.5); hit(53.98, 26, 0.9)
chord(54.0, 55.6, [40, 47, 52, 55, 59], 0.26, 1000, 0.3)
# 55.6–63.7 seguían vivos
ost(55.6, 61.9, [52, 59, 55, 59], 0.25, 0.26); swell(57.6, 58.85, 0.5); hit(58.86, 28, 0.6); chord(61.9, 63.7, Am, 0.2, 800)
# 63.7–77.3 la búsqueda y las pistas
hit(63.7, 26, 0.7); drone(63.7, 77.3, 40, 0.35); ost(63.75, 77.2, [52, 64, 52, 64, 55, 67, 52, 64], 0.125, 0.26, 0.45)
for t in (71.2, 72.3, 73.1, 74.4): hit(t, 31, 0.35)
# 77.3–84.2 el anuncio falso
chord(77.3, 80.5, C, 0.22, 1000); hit(80.58, 24, 0.9); chord(80.6, 84.2, Am, 0.26, 600, 0.6)
# 84.2–92.9 la voz de la abuela
chord(84.2, 88.0, Em, 0.18, 800); chord(88.0, 92.9, C, 0.22, 1000, 0.8); mel([64, None, 67, None, 71, None, 69, 67], 88.4, 0.55, 0.28)
# 92.9–103.1 días que pasan, Wilson se pierde
tick(92.9, 97.5); hit(94.14, 29, 0.5); hit(94.94, 27, 0.6); drone(95.9, 103.1, 38, 0.4); heart(97.6, 102.0, 66, 0.7)
mel([67, None, 66, None, 64, None, 62], 99.3, 0.5, 0.24, 1.6)
# 103.1–116.6 Lesly no se rinde: progresión que sube
hit(103.99, 26, 0.7)
for a, b, ch in [(103.1, 106.4, C), (106.4, 109.6, G), (109.6, 112.9, Am), (112.9, 116.6, F)]: chord(a, b, ch, 0.24, 1100, 0.8)
ost(111.1, 116.5, [60, 67, 64, 67], 0.25, 0.22)
# 116.6–127.7 día 40, ahí están
hit(116.6, 24, 0.9); drone(116.6, 121.4, 38, 0.45); heart(118.6, 121.2, 76, 0.9); swell(120.1, 121.45, 0.6)
hit(121.47, 24, 1.0); put(X, cymbal(vel=0.55, r=r, dur=3.5), 121.5, 0.45)
chord(121.5, 127.7, [48, 55, 60, 64, 67], 0.26, 1200, 0.8); mel([72, None, 76, None, 79, None, 76, 74], 122.4, 0.6)
# 127.7–138.6 "tengo hambre", la clave
chord(127.7, 130.4, Em, 0.2, 800); drone(130.4, 138.6, 38, 0.45); tick(130.5, 138.5); heart(134.0, 138.3, 80, 0.9)
swell(136.8, 138.65, 0.6)
# 138.69–144 ¡MILAGRO! x4
for t in (138.69, 139.42, 140.15, 140.88):
    hit(t, 24, 1.0); put(X, cymbal(vel=0.5, r=r, dur=2.0), t + 0.02, 0.35)
chord(138.7, 144.0, [43, 50, 55, 59, 62, 67], 0.3, 1400, 0.4)
for t, m in [(141.9, 79), (142.3, 83), (142.9, 86), (143.3, 91)]: put(X, glock(m2f(m), vel=0.55, r=r, dur=1.6), t, 0.45)
# 144–152.6 el perro misterioso
chord(144.0, 152.6, [40, 47, 52, 55, 59], 0.24, 1000, 0.3); rain(144.0, 152.6, 0.3)
for t, m in [(145.0, 83), (146.4, 79), (147.6, 76), (149.9, 83), (151.0, 88)]: put(X, glock(m2f(m), vel=0.45, r=r, dur=1.6), t, 0.4)
# 152.6–157.7 hospital
chord(152.6, 157.7, G, 0.24, 1200, 0.8); mel([67, 71, 74, None, 79], 152.9, 0.5, 0.26)
# 157.7–162.6 la pregunta
ost(157.7, 162.6, [52, 59, 55, 59], 0.25, 0.3); chord(157.7, 162.6, Em, 0.2)
# 162.6–175 avance (la cueva) + suscríbete
drone(162.6, TOTAL, 33, 0.5); rain(162.6, 170.0, 0.4); swell(167.5, 169.1, 0.5); hit(169.12, 24, 1.0)
chord(169.2, TOTAL, [43, 50, 55, 59], 0.3, 1200)
for t, m in [(170.12, 88), (170.3, 93)]: put(X, glock(m2f(m), vel=0.6, r=r, dur=1.4), t, 0.6)
for t in B[1:-1]: whoosh(t)
lu = integrated
M *= dbg((lu(V) - 12.0) - lu(M)); X *= dbg((lu(V) - 9.0) - lu(X))
mix = V + M + X; mix *= dbg(-15.0 - lu(mix))
mix = np.where(np.abs(mix) > 0.8, np.sign(mix) * (0.8 + 0.18 * np.tanh((np.abs(mix) - 0.8) / 0.18)), mix)
write_wav(os.path.join(HERE, "sound", "mix.wav"), mix)
print("ok", round(lu(mix), 2), round(float(np.abs(mix).max()), 3))
