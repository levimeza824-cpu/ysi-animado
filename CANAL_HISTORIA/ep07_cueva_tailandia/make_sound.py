# Banda sonora del ep07 (la cueva de Tailandia): cama musical bonita y continua bajo el narrador (arpegio tipo piano + pads), agua, y golpes en "13" y "13 de 13". Voz intacta, mezcla a -15 LUFS.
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
# 0–21.8 gancho: atrapados, agua que sube
rain(0, 21.8, 0.45); prog(0, 16.6, [Em, C, Am, B7], 4.15, 0.26, 0.17)
hit(0.82, 26, 0.7); hit(15.23, 24, 0.9); swell(15.3, 16.55, 0.5); hit(16.58, 26, 0.6)
prog(16.6, 21.8, [Em, C], 2.6, 0.24, 0.16); tick(18.0, 21.0)
# 21.8–34.1 un día normal: fútbol, bicicletas, cumpleaños (luminoso)
put(X, cymbal(vel=0.35, r=r, dur=3.0), 21.8, 0.3)
prog(21.8, 34.1, [G, D, Em, C], 3.08, 0.3, 0.17, 0.3)
# 34.1–52.0 la lluvia y la inundación
rain(34.1, 52.0, 0.6); thunder(35.8, 0.7); thunder(39.3, 0.5)
prog(34.1, 46.5, [Em, C, Am, B7], 3.1, 0.27, 0.18, 0.3)
heart(41.4, 46.4, 84, 0.8); swell(46.6, 47.9, 0.5); hit(47.91, 24, 0.9)
prog(46.5, 52.0, [Em, Am], 2.75, 0.22, 0.2)
# 52.0–64.8 las madres lloran, todo el país se une (emotivo, sube)
prog(52.0, 56.2, [Am, Fm7], 2.1, 0.26, 0.2)
mel([69, None, 67, None, 64, None, 62, 64], 52.3, 0.5, 0.26, 1.6)
prog(56.2, 64.8, [C, G, Am, Fm7], 2.15, 0.3, 0.2, 0.3)
mel([72, None, 74, None, 76, None, 79, None, 76], 59.0, 0.55, 0.26, 1.5); hit(63.4, 28, 0.6)
# 64.8–72.8 la cueva turbia, pasan los días
drone(64.8, 72.8, 40, 0.4); arp(64.8, 72.8, Em, 0.5, 0.22); drip(65.0, 69.5)
for t in (69.94, 70.79, 71.57): hit(t, 29, 0.55)
swell(71.6, 72.3, 0.4); hit(72.32, 24, 0.8)
# 72.8–82.6 el entrenador monje, meditación (calma, bonito)
prog(72.8, 82.6, [G, Em, C, D], 2.45, 0.26, 0.18, 0.45)
for t, m in [(74.0, 79), (76.4, 83), (78.9, 86), (81.3, 83)]: put(X, glock(m2f(m), vel=0.35, r=r, dur=1.8), t, 0.35)
# 82.6–94.4 día 9: los buzos los encuentran
drone(82.6, 94.4, 38, 0.4); arp(82.6, 91.3, Bm, 0.375, 0.24); hit(83.94, 27, 0.6)
heart(87.2, 93.9, 78, 0.85); swell(92.5, 94.35, 0.6)
# 94.4 "13" — golpe grande + alegría
hit(94.4, 24, 1.0); put(X, cymbal(vel=0.6, r=r, dur=3.5), 94.42, 0.45)
prog(94.4, 100.1, [G, D, Em, C], 1.43, 0.32, 0.22, 0.25)
mel([79, None, 83, None, 86, None, 83, 81, 79], 95.1, 0.5, 0.3)
# 100.1–109.2 el problema: no saben bucear, más lluvia
prog(100.1, 109.2, [Am, Em, C, B7], 2.28, 0.24, 0.18, 0.375); rain(105.9, 109.2, 0.45); thunder(106.5, 0.5)
# 109.2–117.2 Saman (respetuoso: solo pad suave, sin golpes)
chord(109.2, 113.2, Am, 0.2, 700, 1.5); chord(113.2, 117.2, Fm7, 0.2, 700, 1.0)
mel([64, None, None, 62, None, None, 60], 110.0, 0.6, 0.2, 2.2)
# 117.2–133.9 el plan loco: tensión
hit(117.2, 26, 0.7); drone(117.2, 133.9, 38, 0.4)
arp(117.2, 126.3, Em, 0.25, 0.22, 0.3); tick(122.8, 131.2)
arp(126.3, 131.3, Am, 0.25, 0.22, 0.3); heart(128.0, 133.2, 88, 0.9); swell(132.0, 133.4, 0.6); hit(133.41, 24, 0.8)
# 133.9–141.3 8, 9 y 10 de julio: salen de 4 en 4 (sube)
for a, b, ch in [(133.9, 136.0, Am), (136.0, 138.0, Fm7), (138.0, 139.6, C), (139.6, 141.3, G)]:
    chord(a, b, ch, 0.22, 1100, 0.5); arp(a, b, ch, 0.25, 0.28, 0.3)
for t in (135.32, 137.04, 139.64): hit(t, 28, 0.6)
swell(140.3, 141.25, 0.6)
# 141.3 "13 de 13" — golpe grande + acorde feliz
hit(141.3, 24, 1.0); put(X, cymbal(vel=0.6, r=r, dur=3.5), 141.32, 0.5); hit(141.82, 24, 0.7)
chord(141.3, 143.4, [43, 50, 55, 59, 62, 67], 0.3, 1400, 0.3)
for t, m in [(141.9, 79), (142.3, 83), (142.7, 86), (143.1, 91)]: put(X, glock(m2f(m), vel=0.5, r=r, dur=1.6), t, 0.45)
# 143.4–151.6 la bomba se rompe
prog(143.4, 148.5, [Em, C], 2.55, 0.24, 0.18); heart(146.0, 148.4, 92, 0.8); swell(147.3, 148.5, 0.5)
hit(148.52, 24, 0.9); thunder(148.6, 0.5); rain(148.5, 151.6, 0.5); drone(148.5, 151.6, 38, 0.4)
# 151.6–162.3 la pregunta y comentar (bonito, cálido)
prog(151.6, 162.3, [G, D, Em, C], 2.67, 0.28, 0.18, 0.375)
mel([67, None, 71, None, 74, None, 76, 74, None, 71], 157.3, 0.5, 0.24)
# 162.3–175 avance (33 mineros) + suscríbete
drone(162.3, TOTAL, 33, 0.5); arp(162.3, 169.7, Am, 0.375, 0.22); swell(168.2, 169.65, 0.5); hit(169.68, 24, 1.0)
prog(169.7, TOTAL, [G, C], 2.65, 0.28, 0.2)
for t, m in [(170.2, 88), (170.4, 93)]: put(X, glock(m2f(m), vel=0.6, r=r, dur=1.4), t, 0.6)
for t in B[1:-1]: whoosh(t, 0.25)
lu = integrated
M *= dbg((lu(V) - 10.0) - lu(M)); X *= dbg((lu(V) - 10.0) - lu(X))
mix = V + M + X; mix *= dbg(-15.0 - lu(mix))
mix = np.where(np.abs(mix) > 0.8, np.sign(mix) * (0.8 + 0.18 * np.tanh((np.abs(mix) - 0.8) / 0.18)), mix)
write_wav(os.path.join(HERE, "sound", "mix.wav"), mix)
print("ok", round(lu(mix), 2), round(float(np.abs(mix).max()), 3))
