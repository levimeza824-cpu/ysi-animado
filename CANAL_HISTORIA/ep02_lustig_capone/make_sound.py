# Banda sonora DRAMÁTICA del ep02 (Lustig vs Capone): drones graves, ostinato de cuerdas, latidos, timbales,
# silencios antes de los golpes, swell de platillo antes de la sorpresa. Voz intacta, mezcla a -15 LUFS.
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "_kit", "motor_sonido"))
from dsp import *  # noqa
from instruments import pluck, pad, glock, timpani, cymbal, snare, m2f
TOTAL = 175.0
r = rng(23); N = ns(TOTAL)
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

Dm, Bb, Gm, A, F, C = [50, 57, 62, 65], [46, 53, 58, 62], [43, 55, 58, 62], [45, 52, 57, 61], [41, 53, 57, 60], [48, 55, 60, 64]
# 0–10.3 pregunta: drone + reloj + golpe
drone(0, 10.4, 38, 0.45); tick(0.2, 10.2); chord(4.1, 10.3, [50, 53, 57], 0.25, 700)
swell(8.3, 10.3, 0.5); hit(10.3, 26, 0.9)
# 10.3–25.3: tensión en Re menor con pulso
drone(10.3, 25.3, 38, 0.35)
for i, ch in enumerate([Dm, Bb, Gm, A]):
    chord(10.3 + i * 3.75, 14.05 + i * 3.75, ch, 0.28)
ost(15.7, 25.2, [50, 50, 57, 50, 53, 50, 57, 52], 0.25, 0.35)
hit(20.2, 29, 0.6)
# 25.3–45.9: París, la huida
drone(25.3, 46.0, 38, 0.3)
ost(25.3, 36.3, [50, 50, 57, 50, 58, 50, 57, 56], 0.25, 0.38)
ost(36.3, 42.4, [50, 62, 50, 62, 51, 63, 51, 63], 0.125, 0.33, 0.45)     # pasos: más rápido
for i, t in enumerate(np.arange(36.3, 39.7, 0.18)): put(X, snare(vel=0.15 + 0.4 * i / 19, r=r, dur=0.2), t, 0.35)
hit(39.8, 26, 0.8)
n = ns(4.0); storm = lp(colored(n, r, slope=-0.8), 900) * np.sin(np.linspace(0, np.pi, n)) ; put(X, storm / np.abs(storm).max() * 0.35, 42.2, 0.7)
hit(43.4, 31, 0.4)
# 45.9–66.5: Capone — drone grave, silencio y latidos
drone(45.9, 66.6, 33, 0.5); chord(49.0, 54.7, [45, 48, 52], 0.25, 600)
heart(54.7, 66.4, 72, 0.9); chord(60.2, 66.4, [44, 50, 53], 0.3, 700)
hit(65.7, 26, 0.95)
# 66.5–93.5: el plan
ost(66.5, 75.5, [50, 57, 53, 57, 50, 57, 52, 57], 0.25, 0.32)
chord(66.5, 75.5, Dm, 0.22)
heart(75.5, 82.8, 96, 1.0); drone(75.5, 82.9, 38, 0.4); swell(80.9, 82.9, 0.45)
hit(82.9, 26, 0.9)                                              # "helado"
chord(86.3, 93.6, [41, 48, 53, 57, 60], 0.38, 1500, 0.4)          # resolución mayor: risa de Capone
put(X, glock(m2f(84), vel=0.5, r=r, dur=1.4), 89.9, 0.5); put(X, glock(m2f(88), vel=0.5, r=r, dur=1.4), 90.1, 0.5)
# 93.5–108.5: caja mágica (pícaro) y el engaño
ost(93.5, 103.6, [57, None, 64, None, 60, 59, 60, None], 0.25, 0.4) if False else None
t = 93.5; k = 0; pat = [57, None, 64, None, 60, 59, 60, None]
while t < 103.6:
    if pat[k % 8]: put(M, pluck(m2f(pat[k % 8]), vel=0.45, r=r, dur=0.35, bright=0.25), t, 0.8)
    t += 0.25; k += 1
hit(104.4, 31, 0.55); chord(104.4, 108.5, [46, 53, 58], 0.25)
# 108.5–134: persecución y fuga
drone(108.5, 134.0, 38, 0.35)
ost(108.5, 121.0, [50, 50, 62, 50, 51, 50, 62, 50], 0.125, 0.3, 0.4)
for t in np.arange(116.4, 120.9, 0.25): put(X, snare(vel=0.25, r=r, dur=0.2), t, 0.3)
hit(120.9, 26, 0.9)
chord(121.7, 125.2, [43, 50, 55], 0.28)
ost(125.2, 131.5, [55, 62, 55, 63, 55, 62, 55, 60], 0.25, 0.3)
hit(131.6, 29, 0.7)
# 134–143.6: Alcatraz, triste
chord(134.0, 139.5, [38, 45, 50, 53], 0.35, 700, 1.5); chord(139.5, 142.9, [34, 41, 46, 50], 0.3, 600, 1.0)
for t, m in [(134.5, 74), (136.0, 72), (137.5, 69), (139.6, 70), (141.0, 69), (142.0, 65)]:
    put(M, pluck(m2f(m), vel=0.35, r=r, dur=2.0, bright=0.2), t, 0.7)
# silencio en "Solo." (142.9) y luego la sorpresa
drone(143.6, 151.2, 38, 0.35); heart(144.3, 149.3, 64, 0.8); swell(147.4, 149.4, 0.6)
hit(149.4, 26, 1.0); put(X, cymbal(vel=0.55, r=r, dur=3.0), 149.42, 0.5)
chord(149.4, 157.0, [38, 45, 50, 53, 57], 0.42, 1100, 0.2)
# 157–163: la pregunta
ost(157.0, 163.0, [50, 57, 53, 57], 0.25, 0.3); chord(157.0, 163.0, Dm, 0.2)
# 163–175: avance (bomba) + suscríbete
drone(163.0, 175.0, 33, 0.5); swell(164.6, 166.9, 0.5); hit(167.0, 24, 1.0)
chord(169.0, 175.0, [41, 48, 53, 57], 0.3, 1200)
for t, m in [(170.7, 88), (170.85, 93)]: put(X, glock(m2f(m), vel=0.6, r=r, dur=1.4), t, 0.6)
for t in [4.1, 7.1, 15.7, 20.8, 25.3, 31.7, 36.3, 38.0, 42.4, 45.9, 49.0, 54.7, 60.2, 66.5, 72.0, 75.5, 86.3, 93.5, 101.9,
          106.1, 108.5, 116.4, 119.2, 121.7, 125.2, 134.0, 139.5, 143.6, 151.2, 157.0, 160.0, 163.0, 169.0]:
    whoosh(t)
lu = integrated
M *= dbg((lu(V) - 12.0) - lu(M)); X *= dbg((lu(V) - 9.0) - lu(X))
mix = V + M + X; mix *= dbg(-15.0 - lu(mix))
mix = np.where(np.abs(mix) > 0.8, np.sign(mix) * (0.8 + 0.18 * np.tanh((np.abs(mix) - 0.8) / 0.18)), mix)
write_wav(os.path.join(HERE, "sound", "mix.wav"), mix)
print("ok", round(lu(mix), 2), round(float(np.abs(mix).max()), 3))
