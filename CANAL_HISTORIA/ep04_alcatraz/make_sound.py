# Banda sonora de SUSPENSO del ep04 (Alcatraz): drones graves, reloj, ostinato de fuga, latidos, timbales,
# pícaro para los trucos, misterio para la carta. Voz intacta, mezcla a -15 LUFS.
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
# 0–16 gancho: reloj + drone, golpes en "cuchara" y en la pregunta
drone(0, 16.1, 40, 0.45); tick(0.2, 15.9); hit(3.45, 28, 0.8)
swell(7.6, 9.5, 0.5); hit(9.54, 26, 0.9); chord(9.54, 15.9, [52, 55, 59], 0.25, 700); hit(12.11, 31, 0.5)
# 16–27.7 Alcatraz: frío, mar
hit(16.07, 24, 1.0); put(X, cymbal(vel=0.5, r=r, dur=3.0), 16.1, 0.45)
n = ns(11.5); sea = lp(colored(n, r, slope=-1.0), 500) * (0.6 + 0.4 * np.sin(np.linspace(0, 7 * np.pi, n)) ** 2); put(X, sea / np.abs(sea).max() * 0.35, 16.1, 0.7)
chord(16.1, 22.8, Em, 0.24, 700, 1.5); chord(22.8, 27.8, C, 0.24, 700); hit(26.57, 28, 0.7)
mel([76, None, 74, 71, None, 72, 71, None, 67], 17.2, 0.6)
# 27.7–38.2 Morris y los Anglin: pulso misterioso
drone(27.8, 38.2, 40, 0.33); picaro(27.8, 38.1, [52, None, 59, None, 55, 54, 55, None], 0.25, 0.32)
# 38.2–55.7 la rejilla, raspar, acordeón, cartón
chord(38.2, 44.6, Am, 0.22, 700); hit(41.47, 31, 0.4)
ost(44.6, 49.5, [45, 52, 48, 52], 0.25, 0.32)
for t in np.arange(44.8, 49.4, 0.5): put(X, hp(colored(ns(0.08), r), 2500) * np.exp(-np.arange(ns(0.08)) / SR * 60) * 0.5, t, 0.3)   # raspado
picaro(49.6, 55.6, [57, 60, 64, 60, 62, 59, 55, 59], 0.25, 0.36); chord(49.6, 55.7, Am, 0.16, 900)                # "acordeón"
# 55.75–62.1 el problema: latidos
drone(55.75, 62.2, 38, 0.45); heart(56.2, 61.4, 76, 0.9); swell(59.8, 61.55, 0.55); hit(61.58, 26, 0.9)
# 62.1–78.4 cabezas falsas y balsa: pícaro
picaro(62.2, 78.2, [64, None, 71, None, 67, 66, 67, None, 64, None, 72, 71, 67, None, 64, None], 0.25, 0.36)
chord(62.2, 70.0, Em, 0.15, 900); chord(70.0, 78.3, C, 0.15, 900)
put(X, glock(m2f(88), vel=0.5, r=r, dur=1.2), 69.4, 0.45); put(X, glock(m2f(91), vel=0.5, r=r, dur=1.2), 69.55, 0.45)
# 78.4–89.8 la fuga: golpe + ostinato rápido
hit(78.42, 24, 1.0); put(X, cymbal(vel=0.55, r=r, dur=3.0), 78.45, 0.5)
drone(78.4, 89.8, 40, 0.4); ost(78.5, 89.7, [52, 64, 52, 64, 53, 65, 52, 64], 0.125, 0.3, 0.45); heart(84.0, 89.6, 96, 0.7)
# 89.8–97.2 Allen West: triste
chord(89.8, 97.2, [40, 47, 52, 55], 0.3, 700, 0.6); mel([67, None, 66, None, 64, None, 62, None, 59], 91.2, 0.55, 0.25, 1.8)
hit(96.73, 31, 0.5)
# 97.2–100.4 al agua negra
swell(97.3, 100.3, 0.55); drone(97.2, 100.5, 33, 0.5)
# 100.4–105.9 la mañana: latidos -> la cabeza cae
heart(100.6, 104.6, 64, 1.0); swell(103.0, 104.85, 0.7)
hit(104.88, 24, 1.0); put(X, cymbal(vel=0.6, r=r, dur=3.5), 104.9, 0.55)
# 105.9–111 alarmas
drone(105.9, 111.0, 40, 0.45); ost(105.9, 110.9, [64, 65, 64, 65], 0.25, 0.28, 0.5)
for t in np.arange(105.95, 110.8, 1.0):
    n = ns(0.9); f = np.linspace(700, 1000, n); x = np.sin(TAU * np.cumsum(f) / SR) * np.sin(np.linspace(0, np.pi, n)); put(X, x * 0.25, t, 0.35)   # sirena
# 111–119.3 lo que encontraron: triste
chord(111.0, 117.1, Am, 0.26, 700, 1.0); chord(117.1, 119.4, [40, 47, 52], 0.3, 600); hit(118.46, 26, 0.7)
# 119.3–126.9 cierre y FBI
chord(119.3, 122.5, C, 0.22, 700); chord(122.5, 126.9, [45, 52, 57, 60], 0.25, 600); hit(122.5, 29, 0.6)
# 126.9–129.1 la pista: latidos -> 2013
heart(127.0, 128.9, 70, 0.9); swell(127.4, 129.08, 0.65)
hit(129.1, 24, 1.0); put(X, cymbal(vel=0.55, r=r, dur=3.0), 129.12, 0.5)
# 129.1–147.9 la carta: misterio
chord(129.1, 138.3, [40, 47, 52, 55, 59], 0.3, 1100, 0.3); chord(138.3, 147.9, [36, 43, 48, 52, 55], 0.3, 1000)
for k, (t, m) in enumerate([(133.0, 83), (134.2, 79), (135.4, 76), (137.0, 83), (138.4, 84), (139.6, 79), (141.6, 76), (143.2, 74), (145.0, 71)]):
    put(X, glock(m2f(m), vel=0.45, r=r, dur=1.6), t, 0.4)
# 147.9–153 el FBI analizó: silencio -> golpe
drone(147.9, 153.1, 38, 0.4); heart(148.3, 151.9, 64, 0.8); hit(152.48, 26, 0.9)
# 153–156.6 todavía los buscan
chord(153.0, 156.6, Em, 0.28, 900); tick(153.1, 156.5)
# 156.6–161.3 la pregunta
ost(156.62, 161.3, [52, 59, 55, 59], 0.25, 0.3); chord(156.62, 161.4, Em, 0.2)
# 161.3–175 avance + suscríbete
drone(161.4, TOTAL, 33, 0.5); swell(164.9, 166.58, 0.5); hit(166.6, 24, 1.0)
chord(168.8, TOTAL, [43, 50, 55, 59], 0.3, 1200)
for t, m in [(170.3, 88), (170.45, 93)]: put(X, glock(m2f(m), vel=0.6, r=r, dur=1.4), t, 0.6)
for t in B[1:]: whoosh(t)
lu = integrated
M *= dbg((lu(V) - 12.0) - lu(M)); X *= dbg((lu(V) - 9.0) - lu(X))
mix = V + M + X; mix *= dbg(-15.0 - lu(mix))
mix = np.where(np.abs(mix) > 0.8, np.sign(mix) * (0.8 + 0.18 * np.tanh((np.abs(mix) - 0.8) / 0.18)), mix)
write_wav(os.path.join(HERE, "sound", "mix.wav"), mix)
print("ok", round(lu(mix), 2), round(float(np.abs(mix).max()), 3))
