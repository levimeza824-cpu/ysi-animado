# Banda sonora DRAMÁTICA del ep03 (Yamaguchi): drones graves, ostinato de cuerdas, latidos, timbales,
# silencios antes de los golpes, swell de platillo antes de la sorpresa. Voz intacta, mezcla a -15 LUFS.
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "_kit", "motor_sonido"))
from dsp import *  # noqa
from instruments import pluck, pad, glock, timpani, cymbal, snare, m2f
from plan import B, TOTAL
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
def mel(notes, t0, step, vel=0.32, dur=1.2):
    for k, m in enumerate(notes):
        if m: put(M, pluck(m2f(m), vel=vel, r=r, dur=dur, bright=0.2), t0 + k * step, 0.7)
# escala japonesa "in": D Eb G A Bb
Dm, Gm, Bb, A, F, D = [50, 57, 62, 65], [43, 55, 58, 62], [46, 53, 58, 62], [45, 52, 57, 61], [41, 53, 57, 60], [50, 57, 62, 66]
# 0–14.7 gancho: reloj + drone, golpe en la pregunta
drone(0, 14.8, 38, 0.45); tick(0.2, 14.5); swell(4.8, 6.76, 0.5); hit(6.76, 26, 0.9)
chord(6.76, 14.6, [50, 53, 57], 0.25, 700); hit(11.71, 29, 0.5)
# 14.7–35.1 Hiroshima: calma melancólica
chord(14.67, 23.1, Dm, 0.22, 800, 1.5); chord(23.1, 30.1, Bb, 0.22, 800); chord(30.1, 35.2, Gm, 0.22, 800)
mel([74, None, 75, 79, None, 81, 82, None, 81, 79, None, 75], 15.2, 0.75)
mel([74, None, 79, 81, None, 82, 81, None, 79, 75, 74, None], 24.0, 0.75)
mel([69, 70, None, 74, None, 75, None, 74], 30.4, 0.6)
# 35.1–42.7 el avión: tensión
drone(35.1, 42.8, 33, 0.5); heart(38.6, 42.5, 84, 0.9); swell(40.7, 42.67, 0.6)
hit(42.67, 24, 1.0); put(X, cymbal(vel=0.6, r=r, dur=4.0), 42.7, 0.55)
# 42.7–48.6 el destello y el silencio: zumbido agudo
put(M, pad([m2f(86), m2f(93)], 5.8, vel=0.18, r=r, att=0.3, rel=1.5, warm=6000, detune=2.0), 42.8)
# 48.6 la onda
hit(48.57, 26, 1.0); n = ns(4.0); storm = lp(colored(n, r, slope=-0.8), 900) * np.sin(np.linspace(0, np.pi, n)); put(X, storm / np.abs(storm).max() * 0.4, 48.4, 0.8)
# 51.9–68 heridas, nube, refugio: triste
chord(51.9, 58.7, [38, 45, 50, 53], 0.33, 700, 1.0); chord(58.67, 63.4, [34, 41, 46, 50], 0.33, 600)
hit(58.67, 29, 0.6); chord(63.43, 68.0, [43, 50, 55, 58], 0.28, 600)
mel([69, None, 70, None, 67, None, 65, None, 62], 64.0, 0.45, 0.25, 2.0)
# 68–79 el viaje: ostinato
drone(68.0, 79.1, 38, 0.33); ost(68.0, 77.0, [50, 51, 55, 57, 50, 51, 55, 58], 0.25, 0.32)
swell(77.2, 79.0, 0.6); hit(79.0, 24, 1.0); put(X, cymbal(vel=0.5, r=r, dur=3.0), 79.02, 0.45)
# 79–88.9 Nagasaki, vendado
chord(79.1, 84.3, [38, 45, 50, 53], 0.33, 700); chord(84.38, 88.9, Bb, 0.25, 800)
# 88.9–104.6 la oficina: pícaro
t = 88.9; k = 0; pat = [57, None, 64, None, 60, 59, 60, None]
while t < 104.4:
    if pat[k % 8]: put(M, pluck(m2f(pat[k % 8]), vel=0.4, r=r, dur=0.35, bright=0.25), t, 0.8)
    t += 0.25; k += 1
chord(88.9, 104.5, [45, 52, 57], 0.18, 800)
put(X, glock(m2f(84), vel=0.5, r=r, dur=1.2), 99.0, 0.45); put(X, glock(m2f(88), vel=0.5, r=r, dur=1.2), 99.15, 0.45)
# 104.7–107.6 "justo en ese segundo": silencio + latidos
heart(104.8, 107.3, 64, 1.0); swell(105.6, 107.55, 0.7)
hit(107.58, 24, 1.0); put(X, cymbal(vel=0.6, r=r, dur=4.0), 107.6, 0.55)
put(M, pad([m2f(86), m2f(93)], 6.0, vel=0.18, r=r, att=0.3, rel=1.5, warm=6000, detune=2.0), 107.7)
hit(111.24, 29, 0.6)
# 114.1 la explosión
hit(114.1, 26, 1.0); n = ns(4.0); storm = lp(colored(n, r, slope=-0.8), 900) * np.sin(np.linspace(0, np.pi, n)); put(X, storm / np.abs(storm).max() * 0.4, 113.9, 0.8)
drone(114.1, 120.7, 33, 0.45); swell(119.2, 120.7, 0.4)
chord(120.72, 121.9, D, 0.35, 1400, 0.1)                            # "sobrevivió"
# 121.8–128.5 la búsqueda
ost(121.81, 128.4, [50, 62, 50, 62, 51, 63, 51, 63], 0.125, 0.3, 0.45); drone(121.8, 128.5, 38, 0.35)
chord(128.53, 136.4, [38, 50, 54, 57, 62], 0.38, 1500, 0.3)        # "vivos": mayor
put(X, glock(m2f(86), vel=0.5, r=r, dur=1.6), 128.6, 0.5)
# 129.3–136.4 semanas terribles
chord(131.0, 136.4, [34, 41, 46, 50], 0.3, 600, 1.0)
# 136.4–140.3 la pregunta, 140.3 la sorpresa
drone(136.38, 140.4, 38, 0.35); heart(136.6, 139.6, 64, 0.8); swell(138.3, 140.3, 0.6)
hit(140.34, 26, 1.0); put(X, cymbal(vel=0.55, r=r, dur=3.0), 140.36, 0.5)
chord(140.34, 149.6, [38, 45, 50, 54, 57], 0.42, 1300, 0.2); hit(143.9, 29, 0.5)
mel([74, 78, 81, None, 78, 76, 74, None], 142.0, 0.6, 0.3, 1.6)
chord(149.62, 158.3, [43, 50, 55, 59, 62], 0.36, 1300, 0.6)
mel([79, None, 78, 76, None, 74, None, 76, 78], 150.2, 0.7, 0.28, 1.8)
# 158.3–163.9 la pregunta
ost(158.29, 163.8, [50, 57, 53, 57], 0.25, 0.3); chord(158.29, 163.9, Dm, 0.2)
# 163.9–174 avance Alcatraz + suscríbete
drone(163.9, TOTAL, 33, 0.5); swell(164.6, 166.5, 0.5); hit(166.55, 24, 1.0)
chord(168.8, TOTAL, [41, 48, 53, 57], 0.3, 1200)
for t, m in [(169.3, 88), (169.45, 93)]: put(X, glock(m2f(m), vel=0.6, r=r, dur=1.4), t, 0.6)
for t in B[1:]: whoosh(t)
lu = integrated
M *= dbg((lu(V) - 12.0) - lu(M)); X *= dbg((lu(V) - 9.0) - lu(X))
mix = V + M + X; mix *= dbg(-15.0 - lu(mix))
mix = np.where(np.abs(mix) > 0.8, np.sign(mix) * (0.8 + 0.18 * np.tanh((np.abs(mix) - 0.8) / 0.18)), mix)
write_wav(os.path.join(HERE, "sound", "mix.wav"), mix)
print("ok", round(lu(mix), 2), round(float(np.abs(mix).max()), 3))
