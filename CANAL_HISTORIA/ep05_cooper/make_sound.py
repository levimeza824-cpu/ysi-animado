# Banda sonora de SUSPENSO del ep05 (D. B. Cooper): drones graves, lluvia, reloj, latidos, timbales,
# ostinato para el vuelo, misterio para el dinero del río. Voz intacta, mezcla a -15 LUFS.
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
def rain(a, b, g=0.5):
    n = ns(b - a); x = bp(colored(n, r, slope=-0.2), 800, 6000); env = np.minimum(1, np.minimum(np.arange(n), n - np.arange(n)) / ns(1.0))
    put(X, x / np.abs(x).max() * 0.3 * env, a, g)
def thunder(t, g=0.6):
    n = ns(3.0); x = lp(colored(n, r, slope=-1.2), 200) * np.exp(-np.arange(n) / SR * 1.3); put(X, x / np.abs(x).max() * 0.6, t, g)
# 0–18.8 gancho: drone + reloj, golpe en "bomba", trueno en "tormenta"
drone(0, 18.8, 40, 0.45); tick(0.2, 8.4); hit(3.33, 28, 0.9)
chord(3.9, 8.5, [52, 55, 59], 0.22, 700); swell(9.8, 10.4, 0.4); hit(10.42, 26, 0.8)
rain(12.0, 18.8, 0.6); swell(13.5, 14.4, 0.5); hit(14.42, 24, 1.0); thunder(15.08, 0.8)
heart(15.9, 18.6, 70, 0.8)
# 18.8–23.1 la pista del niño
chord(18.8, 23.1, [40, 47, 52, 55, 59], 0.25, 1100, 0.3)
for t, m in [(19.8, 83), (20.7, 79), (21.8, 76), (22.4, 74)]: put(X, glock(m2f(m), vel=0.45, r=r, dur=1.6), t, 0.4)
# 23.1–37.7 Portland 1971: misterio tranquilo
hit(23.14, 24, 0.9); put(X, cymbal(vel=0.5, r=r, dur=3.0), 23.16, 0.4); rain(23.1, 29.0, 0.35)
picaro(23.2, 37.6, [52, None, 59, None, 55, 54, 55, None], 0.25, 0.3); chord(28.9, 37.7, Em, 0.15, 800)
# 37.7–50.4 despegue, la nota, "tengo una bomba"
drone(37.7, 44.8, 38, 0.35); chord(37.7, 44.8, C, 0.18, 800); tick(41.1, 44.7)
drone(44.77, 50.5, 38, 0.45); heart(45.0, 49.4, 76, 0.9); swell(48.2, 49.88, 0.6); hit(49.9, 26, 1.0)
# 50.4–58.4 maletín y rescate
chord(50.46, 54.4, Am, 0.26, 600); hit(51.63, 31, 0.5); ost(54.4, 58.4, [45, 52, 48, 52], 0.25, 0.3)
hit(57.16, 29, 0.6)
# 58.4–70 vueltas sobre Seattle, intercambio
drone(58.4, 70.0, 40, 0.35); ost(58.45, 63.4, [52, 59, 55, 59], 0.25, 0.26); chord(63.49, 70.0, Em, 0.18, 900)
# 70–75.1 el FBI fotografió: golpe
chord(70.09, 75.1, [45, 52, 57, 60], 0.25, 700); hit(71.55, 26, 0.7); heart(72.9, 74.9, 70, 0.7)
# 75.1–88.6 despegan otra vez, escalera abierta, se queda solo: ostinato rápido
hit(75.15, 24, 0.9); drone(75.1, 88.7, 40, 0.4); ost(75.2, 88.5, [52, 64, 52, 64, 53, 65, 52, 64], 0.125, 0.28, 0.45)
rain(80.2, 88.7, 0.45); swell(86.4, 88.1, 0.5)
# 88.6–98 la tormenta y el salto
rain(88.67, 98.0, 0.8); thunder(89.4, 0.7); thunder(92.4, 0.6); heart(93.9, 96.9, 80, 0.9)
swell(95.4, 97.0, 0.6); hit(97.04, 24, 1.0); put(X, cymbal(vel=0.6, r=r, dur=3.5), 97.06, 0.5)
# 98–104.9 no hay nadie
chord(98.07, 104.9, [40, 47, 52, 55], 0.3, 700, 0.6); hit(99.91, 26, 0.8)
mel([67, None, 66, None, 64, None, 62, None, 59], 100.5, 0.5, 0.25, 1.8)
# 104.9–121.7 búsqueda y sospechosos
drone(104.95, 114.6, 38, 0.4); tick(105.0, 114.5); hit(110.67, 29, 0.6); hit(114.05, 26, 0.7)
picaro(114.7, 121.7, [57, 60, 64, 60, 62, 59, 55, 59], 0.25, 0.3); chord(114.7, 121.7, Am, 0.15, 900)
# 121.7–125.6 ningún billete apareció -> ¿y el niño?
chord(121.74, 125.6, Em, 0.25, 700); heart(123.9, 125.4, 70, 0.8); swell(124.4, 125.56, 0.55)
# 125.6–139.4 1980: el niño y el dinero
hit(125.73, 24, 1.0); put(X, cymbal(vel=0.5, r=r, dur=3.0), 125.75, 0.45)
chord(125.6, 133.5, [48, 55, 60, 64], 0.24, 1100, 0.8); mel([72, None, 76, None, 79, None, 76, 74], 126.5, 0.6)
swell(132.6, 133.6, 0.5); hit(135.73, 26, 0.9)
chord(135.5, 139.4, [40, 47, 52, 55, 59], 0.3, 1100, 0.3)
for t, m in [(136.4, 83), (137.0, 79), (138.0, 76), (138.7, 83)]: put(X, glock(m2f(m), vel=0.45, r=r, dur=1.6), t, 0.4)
# 139.4–149 el FBI revisó: golpe en "Cooper", preguntas
drone(139.4, 149.1, 38, 0.4); heart(139.6, 141.9, 70, 0.8); hit(142.13, 24, 1.0); tick(143.0, 148.9)
# 149–156.6 caso cerrado sin resolver
hit(152.65, 26, 0.9); chord(149.1, 156.6, [45, 52, 57, 60], 0.28, 700); rain(153.3, 156.6, 0.4)
# 156.6–161.7 la pregunta
ost(156.62, 161.7, [52, 59, 55, 59], 0.25, 0.3); chord(156.62, 161.7, Em, 0.2)
# 161.7–175 avance + suscríbete
drone(161.75, TOTAL, 33, 0.5); swell(167.0, 169.2, 0.5); hit(169.25, 24, 1.0)
chord(169.3, TOTAL, [43, 50, 55, 59], 0.3, 1200)
for t, m in [(170.04, 88), (170.2, 93)]: put(X, glock(m2f(m), vel=0.6, r=r, dur=1.4), t, 0.6)
for t in B[1:-1]: whoosh(t)
lu = integrated
M *= dbg((lu(V) - 12.0) - lu(M)); X *= dbg((lu(V) - 9.0) - lu(X))
mix = V + M + X; mix *= dbg(-15.0 - lu(mix))
mix = np.where(np.abs(mix) > 0.8, np.sign(mix) * (0.8 + 0.18 * np.tanh((np.abs(mix) - 0.8) / 0.18)), mix)
write_wav(os.path.join(HERE, "sound", "mix.wav"), mix)
print("ok", round(lu(mix), 2), round(float(np.abs(mix).max()), 3))
