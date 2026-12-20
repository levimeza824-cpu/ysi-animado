# Banda sonora de "La marca de la bestia" (Fe Animada): terror bíblico. Drones graves, latido, braams, truenos, reloj en los datos reales, trompeta del ángel, y luz cálida al final. Voz intacta, -15 LUFS.
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "_kit", "motor_sonido"))
from dsp import *  # noqa
from instruments import pluck, pad, glock, timpani, cymbal, snare, m2f, musicbox, vibes, fife, brass, snare_roll
import json
T = json.load(open(os.path.join(HERE, "times.json"))); B = [t for _, t in T]; TOTAL = B[-1]
r = rng(61); N = ns(TOTAL)
voz, sr = read_wav(os.path.join(HERE, "voice", "voice_full48.wav")); assert sr == SR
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
Bb, Gm, A7 = [46, 53, 58, 62], [43, 50, 55, 58], [45, 52, 55, 61]
def wind(a, b, g=0.5, lo=200, hi=1400):
    n = ns(b - a); x = bp(colored(n, r, slope=-0.8), lo, hi); tt = np.arange(n) / SR
    mod = 0.55 + 0.45 * np.sin(TAU * 0.13 * tt + 1.0) * np.sin(TAU * 0.05 * tt)
    env = np.minimum(1, np.minimum(np.arange(n), n - np.arange(n)) / ns(1.2))
    put(X, x / (np.abs(x).max() + 1e-9) * 0.35 * mod * env, a, g)
def mbox(a, b, ch, step=0.5, vel=0.4, pat=(0, 1, 2, 3, 2, 1)):
    """Caja de música: notas del acorde arriba, frías."""
    notes = [n + 24 for n in ch]; t = a; k = 0
    while t < b - 0.05:
        put(M, musicbox(m2f(notes[pat[k % len(pat)] % len(notes)]), vel=vel, r=r, dur=1.4), t, 0.6); t += step; k += 1
def cold(a, b, chords, per, vel=0.36, padv=0.15, step=0.5):
    t = a; k = 0
    while t < b - 0.1:
        e = min(b, t + per); ch = chords[k % len(chords)]
        chord(t, e, ch, padv, 700, 1.0); mbox(t, e, ch, step, vel); t = e; k += 1
def clock(a, b, s0=0.6, s1=0.14, g=0.4):
    t = a
    while t < b:
        f = (t - a) / max(1e-6, b - a); n = ns(0.03)
        x = hp(colored(n, r), 3500) * np.exp(-np.arange(n) / SR * 220); put(X, x * (0.6 if int((t - a) / 0.01) % 2 else 0.5), t, g)
        t += s0 + (s1 - s0) * f
def splash(t, g=0.9):
    n = ns(2.5); x = bp(colored(n, r, slope=-0.4), 150, 6000) * np.exp(-np.arange(n) / SR * 2.2)
    x[:ns(0.05)] *= np.linspace(0, 1, ns(0.05)); put(X, x / np.abs(x).max() * 0.7, t, g)
def bells(t0, notes, step=0.4, vel=0.5, g=0.45):
    for k, m in enumerate(notes):
        if m: put(X, glock(m2f(m), vel=vel, r=r, dur=1.8), t0 + k * step, g)
Ebm = [51, 58, 63, 66]
def braam(t, root=26, dur=3.2, g=0.9):
    """Golpe de tráiler: metales graves + timbal + sub."""
    for m in (root, root + 7, root + 12):
        put(M, brass(m2f(m), dur, vel=0.95, r=r, kind="tuba", scoop=-40), t, 0.55 * g)
    hit(t, root + 2, g); n = ns(dur); put(X, np.sin(TAU * m2f(root) * np.arange(n) / SR) * np.exp(-np.arange(n) / SR * 1.2) * 0.6, t, g)
def march(a, b, step=0.25, g=0.45):
    t = a; k = 0
    while t < b - 0.05:
        if k % 8 in (0, 3, 4, 6): put(X, snare(vel=0.6 if k % 8 == 0 else 0.4, r=r), t, g)
        if k % 8 == 0: put(X, timpani(m2f(31), vel=0.6, r=r, dur=1.0), t, g * 0.8)
        t += step; k += 1
def radio(a, b, g=0.25):
    n = ns(b - a); x = bp(colored(n, r, slope=0.0), 900, 3800); tt_ = np.arange(n) / SR
    mod = 0.4 + 0.6 * (np.sin(TAU * 0.7 * tt_) > 0.3) * np.abs(np.sin(TAU * 7 * tt_))
    env = np.minimum(1, np.minimum(np.arange(n), n - np.arange(n)) / ns(0.3)); put(X, x / np.abs(x).max() * 0.3 * mod * env, a, g)
def crack(t, g=0.5):
    n = ns(0.5); x = hp(colored(n, r, slope=0.3), 1500) * np.exp(-np.arange(n) / SR * 14)
    for k in range(3): put(X, x * (0.9 - 0.25 * k), t + k * 0.06, g)
    put(X, lp(colored(ns(1.2), r, slope=-1.0), 160) * np.exp(-np.arange(ns(1.2)) / SR * 4) * 0.7, t, g)
def cave_drip(a, b, g=0.35, every=1.3):
    t = a
    while t < b:
        m = int(r.choice([79, 84, 86, 91])); d = glock(m2f(m), vel=0.3, r=r, dur=0.5)
        for k, gg in enumerate([1.0, 0.45, 0.22, 0.1]): put(X, d * gg, t + k * 0.23, g)  # eco de cueva
        t += every + float(r.uniform(-0.4, 0.4))
def rise(a, b, g=0.35, f0=110.0):
    """Subida continua tipo Shepard: tonos que suben una octava, envoltura en campana."""
    n = ns(b - a); tt_ = np.arange(n) / SR; x = np.zeros(n); D = b - a
    for k in range(4):
        ph = (tt_ / D + k / 4.0) % 1.0; f = f0 * 2 ** (ph * 2); w = np.sin(np.pi * ph) ** 2
        x += np.sin(TAU * np.cumsum(f) / SR) * w
    env = np.linspace(0.2, 1.0, n) ** 1.5; put(M, x / 4 * env * 0.5, a, g)
def strings(a, b, notes, vel=0.22):  # cuerdas tensas: trémolo de notas agudas
    put(M, pad([m2f(n) for n in notes], b - a, vel=vel, r=r, att=0.8, rel=0.8, warm=2200, detune=9.0, trem=lambda t: 0.65 + 0.35 * np.sin(TAU * 9.0 * t)), a)

Am = [45, 52, 57, 60]
# 0–7.1 gancho: drone + latido, pitido del escáner, braam en "no comes"
drone(0, 13.1, 38, 0.45); heart(0.3, 7.0, 72, 0.8)
for t in (2.9, 3.1): put(X, np.sin(TAU * 1760 * np.arange(ns(0.09)) / SR) * 0.25, t, 0.5)
braam(4.4, 26, 3.0, 0.8)
# 7.1 la Biblia y la tormenta
thunder(7.15, 0.7); rain(7.1, 13.1, 0.35); strings(9.6, 13.1, [62, 65, 69], 0.16)
# 13.1–18.5 el secreto del 666: reloj
clock(13.1, 18.5, 0.6, 0.2, 0.4); chord(13.1, 18.5, Dm, 0.18, 700); hit(15.0, 26, 0.6)
# 18.55 "el engaño"
braam(18.55, 26, 3.0, 0.75)
# 20.1–42.3 Jesús advierte: pad menor sobrio con arpegio suave
prog(20.1, 42.3, [Dm, Bb, Gm, A7], 2.8, 0.22, 0.14, 0.5, 900)
rise(26.3, 30.5, 0.25)
# 42.4 "si otro viene…": braam + cuerdas tensas
braam(42.4, 26, 3.4, 0.8); strings(42.4, 48.4, [61, 64, 70], 0.2); heart(44, 48.4, 64, 0.7)
# 48.4–59.1 Daniel: caja de música fría
cold(48.4, 59.1, [Dm, A7, Gm, A7], 2.7, 0.34, 0.15, 0.5); hit(57.4, 26, 0.6)
# 59.2–65.3 siete años, la paz
for k in range(7): put(X, glock(m2f(74 + [0, 3, 5, 7, 10, 12, 15][k]), vel=0.3, r=r, dur=1.0), 59.4 + k * 0.42, 0.4)
chord(62.4, 65.3, F, 0.16, 1200)
# 65.3–74.2 dato real: reloj + cuerdas, golpe en "el templo"
clock(65.3, 74.2, 0.5, 0.3, 0.35); drone(65.3, 76.6, 36, 0.35); hit(73.65, 26, 0.75)
# 76.6–86 el anticristo: falsa calma (acorde mayor) sobre bajo amenazante
chord(76.6, 86.8, [41, 53, 57, 60, 64], 0.17, 1300); drone(76.6, 86.8, 34, 0.4); mbox(81.0, 86.0, [53, 57, 60, 64], 0.5, 0.3)
braam(86.0, 25, 3.0, 0.9)
# 86.8–92.4 el mar
wind(86.8, 101.0, 0.55); thunder(87.0, 0.6); rain(86.8, 101.0, 0.3)
# 92.4 la bestia
braam(92.5, 24, 3.6, 1.0); thunder(92.4, 0.8); march(95.3, 101.0, 0.25, 0.4); drone(92.4, 111.2, 33, 0.4)
# 101–111 el falso profeta
strings(101.0, 107.3, [60, 63, 66], 0.2); heart(101, 107.3, 76, 0.7)
whoosh(107.4, 0.5, 0.8); braam(107.45, 25, 3.2, 0.9)
for t in (108.2, 109.5): hit(t, 27, 0.55)
# 111.3–126 la imagen, la pregunta y llega la marca
chord(111.3, 117.3, Ebm, 0.18, 700); hit(113.1, 26, 0.6)
heart(117.5, 123.6, 58, 0.6); strings(117.5, 123.6, [62, 65, 68], 0.14)
rise(122.0, 125.6, 0.4); braam(125.6, 24, 3.4, 1.0)
# 126–143 la marca: latido que acelera + tambores
for a_, b_, bpm in [(126.6, 131.5, 80), (131.5, 136.0, 96), (136.0, 140.5, 118)]: heart(a_, b_, bpm, 0.8)
march(131.5, 140.5, 0.25, 0.35); drone(126.1, 143.2, 34, 0.45)
for t in (140.7, 141.4, 142.2, 142.8): hit(t, 25, 0.8)
# 143.2–156 dato real del chip: reloj + estática
clock(143.2, 156.4, 0.5, 0.25, 0.35); radio(146.0, 150.3, 0.18); chord(143.2, 156.4, Am, 0.15, 800)
# 156.4–166.8 lo más aterrador: subida + el ángel (metales, campanas)
rise(156.4, 160.2, 0.45); braam(160.3, 26, 4.0, 0.9)
put(X, cymbal(0.5, r, dur=4.0, bright=0.4), 159.0, 0.45)
for k, m in enumerate([62, 69, 74]): put(M, brass(m2f(m), 2.6, vel=0.7, r=r, kind="horn", scoop=-20), 160.35 + k * 0.12, 0.35)
strings(160.3, 166.8, [62, 66, 69], 0.2)
# 166.8–171.4 decisión
heart(166.8, 171.3, 60, 0.6); drone(166.8, 172.7, 38, 0.4)
# 171.4 "la historia no termina ahí": esperanza; 172.7 lago de fuego
chord(171.4, 176.1, [43, 55, 59, 62], 0.18, 1200); hit(173.4, 26, 0.6)
# 176.2–186 reinarán con Cristo + Jesús: tema cálido mayor
prog(176.2, 186.6, [[50, 57, 62, 66], [43, 55, 59, 62], [47, 54, 59, 62], [45, 52, 57, 61]], 2.6, 0.28, 0.17, 0.375, 1400)
put(X, cymbal(0.3, r, dur=4.0, bright=0.3), 175.0, 0.4)
# 186.7–199 el secreto: caja de música + reloj, campanas en "seiscientos dieciséis"
cold(186.7, 196.7, [Dm, Bb, Gm, A7], 2.5, 0.3, 0.14, 0.5); clock(193.4, 196.7, 0.45, 0.15, 0.35)
bells(197.3, [74, 81, 86, 90], 0.12, 0.55, 0.5); hit(197.3, 26, 0.55)
# 199.3–fin: luz cálida y llamado
prog(199.3, TOTAL - 0.5, [[50, 57, 62, 66], [43, 55, 59, 62], [45, 52, 57, 61], [50, 57, 62, 66]], 2.6, 0.27, 0.17, 0.375, 1500)
bells(209.2, [74, 78, 81, 86], 0.09, 0.4, 0.45)
for t in B[1:-1]: whoosh(t, 0.2)
lu = integrated
M *= dbg((lu(V) - 10.0) - lu(M)); X *= dbg((lu(V) - 10.0) - lu(X))
mix = V + M + X; mix *= dbg(-15.0 - lu(mix))
mix = np.where(np.abs(mix) > 0.8, np.sign(mix) * (0.8 + 0.18 * np.tanh((np.abs(mix) - 0.8) / 0.18)), mix)
fo = ns(1.0); mix[:, -fo:] *= np.linspace(1, 0, fo)[None, :]
write_wav(os.path.join(HERE, "sound", "mix.wav"), mix)
print("ok", round(lu(mix), 2), round(float(np.abs(mix).max()), 3))
