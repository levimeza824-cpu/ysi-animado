# Banda sonora del ep08 (los 33 mineros de Chile): cama musical bonita y continua bajo el narrador, derrumbe, taladro, golpes en "Estamos bien" y "33 de 33". Voz intacta, mezcla a -15 LUFS.
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "_kit", "motor_sonido"))
from dsp import *  # noqa
from instruments import pluck, pad, glock, timpani, cymbal, snare, m2f, musicbox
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
Bm, Dm = [47, 54, 59, 62], [50, 57, 62, 65]
Fm7 = [41, 48, 53, 57]
def arp(a, b, ch, step=0.375, vel=0.3, bright=0.22, pat=(0, 1, 2, 3, 2, 1)):
    """Arpegio continuo tipo piano: bajo + notas del acorde subiendo y bajando."""
    notes = [ch[0] - 12] + [n + 12 for n in ch[1:]]
    t = a; k = 0
    while t < b - 0.05:
        i = pat[k % len(pat)]
        m = notes[0] if (k % len(pat)) == 0 else notes[1 + (i % (len(notes) - 1))]
        put(M, pluck(m2f(m), vel=vel * (1.1 if k % len(pat) == 0 else 0.85), r=r, dur=1.1, bright=bright), t, 0.75)
        t += step; k += 1
def prog(a, b, chords, per, vel=0.3, padv=0.17, step=0.375, warm=1000):
    """Progresión continua: pad + arpegio, un acorde cada 'per' segundos."""
    t = a; k = 0
    while t < b - 0.1:
        e = min(b, t + per); ch = chords[k % len(chords)]
        chord(t, e, ch, padv, warm, 0.8); arp(t, e, ch, step, vel)
        t = e; k += 1
def drip(a, b, g=0.25, every=1.7):
    t = a
    while t < b:
        put(X, glock(m2f(int(r.choice([84, 86, 88, 91]))), vel=0.25, r=r, dur=0.6), t + float(r.uniform(-0.3, 0.3)), g); t += every
# 0–22.4 gancho: 700 metros bajo tierra, 33 mineros, 69 días
drone(0, 22.4, 38, 0.35); prog(0, 19.9, [Em, C, Am, B7], 4.0, 0.25, 0.16)
hit(0.5, 26, 0.7); hit(10.01, 27, 0.6); hit(13.97, 24, 0.8); tick(15.5, 19.6)
swell(18.6, 19.85, 0.5); hit(19.88, 26, 0.6); prog(19.9, 22.4, [Em], 2.5, 0.22, 0.15)
# 22.4–34.1 Chile, 5 de agosto de 2010: un día normal en el desierto (luminoso)
put(X, cymbal(vel=0.35, r=r, dur=3.0), 22.4, 0.3)
prog(22.4, 34.1, [G, D, Em, C], 2.93, 0.29, 0.17, 0.3)
# 34.1–44.05 el ruido y el derrumbe
drone(34.1, 44.05, 36, 0.4); arp(34.1, 39.1, Em, 0.25, 0.22, 0.3); heart(35.0, 38.9, 88, 0.85)
swell(37.6, 39.05, 0.6); hit(39.1, 22, 1.0); thunder(39.15, 0.8); hit(39.6, 24, 0.6); thunder(41.0, 0.45)
# 44.05–55.55 el refugio y el jefe Luis (calma, cálido)
prog(44.05, 55.55, [Am, Fm7, C, G], 2.87, 0.25, 0.18, 0.375)
# 55.55–64.1 el hambre: 2 cucharadas cada 2 días
hit(55.55, 28, 0.5); drone(55.55, 64.1, 40, 0.35); arp(55.55, 64.1, Em, 0.5, 0.22); drip(56.5, 63.5, 0.22, 2.0); hit(59.27, 28, 0.45)
# 64.1–71.5 las familias y el Campamento Esperanza (emotivo, sube)
prog(64.1, 71.5, [C, G, Am, F], 1.85, 0.29, 0.2, 0.3)
mel([72, None, 74, None, 76, None, 79, None, 76], 66.2, 0.55, 0.26, 1.5)
# 71.5–86.1 perforar: fallan 1, 2, 3 veces… 10, 15
drone(71.5, 86.1, 38, 0.4); arp(71.5, 78.4, Am, 0.25, 0.22, 0.3); tick(73.0, 78.2)
arp(78.4, 86.1, Em, 0.25, 0.2, 0.3)
for t in (79.12, 79.95, 80.44, 82.54, 83.35): hit(t, 29, 0.55)
heart(84.0, 87.3, 80, 0.8)
# 86.1–94.6 22 de agosto, día 17: el taladro rompe la roca
swell(87.3, 88.5, 0.6); hit(88.55, 24, 0.9); put(X, cymbal(vel=0.45, r=r, dur=3.0), 88.57, 0.35)
prog(88.55, 94.6, [G, D, Em, C], 1.52, 0.3, 0.2, 0.25)
# 94.6–102.6 el papelito: 7 palabras… "Estamos bien en el refugio los 33"
drone(94.6, 99.99, 38, 0.4); arp(94.6, 99.9, Bm, 0.375, 0.22); heart(95.5, 99.6, 84, 0.9); swell(98.6, 99.95, 0.6)
hit(99.99, 24, 1.0); put(X, cymbal(vel=0.6, r=r, dur=3.5), 100.01, 0.45)
chord(99.99, 102.6, [43, 50, 55, 59, 62, 67], 0.3, 1400, 0.3)
for t, m in [(100.5, 79), (100.9, 83), (101.3, 86), (101.7, 91)]: put(X, glock(m2f(m), vel=0.5, r=r, dur=1.6), t, 0.45)
# 102.6–110.6 Chile llora de alegría, comida por el agujero
prog(102.6, 110.56, [G, D, Em, C], 1.99, 0.31, 0.2, 0.3)
mel([79, None, 83, None, 86, None, 83, 81, 79], 103.2, 0.5, 0.28)
# 110.6–116.0 Ariel ve a su hija recién nacida (tierno)
chord(110.56, 113.3, C, 0.2, 800, 1.2); chord(113.3, 116.02, Am, 0.2, 800, 0.8)
mel([64, None, 67, None, 72, None, 71], 111.0, 0.6, 0.22, 2.0)
for t, m in [(115.17, 84), (115.45, 88), (115.73, 91)]: put(X, glock(m2f(m), vel=0.45, r=r, dur=1.6), t, 0.45)
# 116.0–125.8 lo más difícil: la cápsula Fénix, 54 cm
prog(116.02, 125.81, [Am, F, C, G], 2.45, 0.26, 0.18, 0.375); hit(121.69, 27, 0.55)
# 125.8–136.9 13 de octubre: mil millones mirando, salen 1, 5, 10, 20
drone(125.81, 136.88, 38, 0.4); hit(125.81, 26, 0.6); arp(125.81, 131.7, Em, 0.25, 0.22, 0.3)
for a, b, ch in [(131.7, 132.34, Am), (132.34, 133.22, Fm7), (133.22, 133.94, C), (133.94, 136.88, G)]:
    chord(a, b, ch, 0.22, 1100, 0.3); arp(a, b, ch, 0.25, 0.28, 0.3)
for t in (131.71, 132.34, 133.22, 133.94): hit(t, 28, 0.6)
# 136.9–143.5 el último en salir… fue el jefe, Luis
swell(136.9, 138.0, 0.6); hit(138.05, 24, 0.9); put(X, cymbal(vel=0.45, r=r, dur=3.0), 138.07, 0.35)
prog(138.05, 143.54, [C, G, Am, F], 1.37, 0.3, 0.2, 0.3)
mel([72, None, 76, None, 79, None, 76, 74, 72], 139.0, 0.5, 0.26)
# 143.5–146.8 el presidente; sube hacia el final
prog(143.54, 146.84, [Am, G], 1.65, 0.28, 0.2, 0.25); swell(145.6, 146.8, 0.6)
# 146.84 "33 de 33" — golpe grande + acorde feliz
hit(146.84, 24, 1.0); put(X, cymbal(vel=0.6, r=r, dur=3.5), 146.86, 0.5); hit(147.36, 24, 0.7)
chord(146.84, 149.59, [43, 50, 55, 59, 62, 67], 0.3, 1400, 0.3)
for t, m in [(147.4, 79), (147.8, 83), (148.2, 86), (148.6, 91)]: put(X, glock(m2f(m), vel=0.5, r=r, dur=1.6), t, 0.45)
# 149.6–160.0 la pregunta y comentar (bonito, cálido)
prog(149.59, 160.03, [G, D, Em, C], 2.61, 0.28, 0.18, 0.375)
mel([67, None, 71, None, 74, None, 76, 74, None, 71], 155.2, 0.5, 0.24)
# 160.0–174 avance (el avión en el río) + suscríbete
drone(160.03, TOTAL, 33, 0.5); arp(160.03, 168.84, Am, 0.375, 0.22); swell(167.4, 168.8, 0.5); hit(168.84, 24, 1.0)
prog(168.84, TOTAL, [G, C], 2.6, 0.28, 0.2)
for t, m in [(169.3, 88), (169.5, 93)]: put(X, glock(m2f(m), vel=0.6, r=r, dur=1.4), t, 0.6)
for t in B[1:-1]: whoosh(t, 0.25)
lu = integrated
M *= dbg((lu(V) - 10.0) - lu(M)); X *= dbg((lu(V) - 10.0) - lu(X))
mix = V + M + X; mix *= dbg(-15.0 - lu(mix))
mix = np.where(np.abs(mix) > 0.8, np.sign(mix) * (0.8 + 0.18 * np.tanh((np.abs(mix) - 0.8) / 0.18)), mix)
write_wav(os.path.join(HERE, "sound", "mix.wav"), mix)
print("ok", round(lu(mix), 2), round(float(np.abs(mix).max()), 3))
