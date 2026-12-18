# Banda sonora del ep09 (el avión en el río Hudson): caja de música fría en menor + viento de invierno, reloj que acelera en los 208 s, silencio cuando se apagan los motores, golpe + chapuzón al tocar el agua, piano cálido y campanas (Navidad en Nueva York) en el rescate, y un toque celta en el avance de Gander. Voz intacta, -15 LUFS.
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "_kit", "motor_sonido"))
from dsp import *  # noqa
from instruments import pluck, pad, glock, timpani, cymbal, snare, m2f, musicbox, vibes, fife
from plan import B, TOTAL
r = rng(59); N = ns(TOTAL)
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
# 0–18.5 gancho: los motores se apagan sobre Nueva York (caja de música fría + viento)
wind(0, 18.5, 0.5); cold(0, 18.5, [Dm, Bb, Gm, A7], 4.6, 0.34, 0.15)
hit(0.4, 26, 0.7); hit(3.57, 24, 0.8); hit(12.35, 27, 0.6); swell(16.3, 17.55, 0.5); hit(17.58, 24, 0.85)
# 18.5–27.2 ¿sobrevivieron? 208 segundos y el simulador
drone(18.5, 27.16, 38, 0.4); mbox(18.5, 27.16, Dm, 0.375, 0.3); clock(20.43, 26.2, 0.5, 0.25, 0.35)
swell(25.2, 26.35, 0.5); hit(26.38, 26, 0.7)
# 27.2–45.8 15 de enero de 2009, -7 °C, despegan (invierno bonito)
wind(27.16, 45.8, 0.4, 300, 2000); put(X, cymbal(vel=0.3, r=r, dur=3.0), 27.16, 0.25)
cold(27.16, 43.97, [Dm, F, C, Am], 4.2, 0.36, 0.16)
for t, m in [(29.2, 81), (29.6, 86), (36.2, 84), (38.5, 88)]: put(M, vibes(m2f(m), vel=0.35, r=r, dur=1.8), t, 0.5)
prog(43.97, 45.8, [F], 1.9, 0.26, 0.17, 0.25)
# 45.8–55.0 los gansos: reloj que acelera + corazón
drone(45.8, 55.0, 36, 0.45); arp(45.8, 55.0, Dm, 0.25, 0.22, 0.3); clock(45.8, 55.0, 0.6, 0.14, 0.42)
heart(48.8, 55.0, 96, 0.9); hit(50.36, 27, 0.7); swell(53.6, 54.95, 0.6); hit(55.0, 22, 1.0)
# 55.0–60.0 se apagan… silencio: solo viento
wind(55.0, 60.3, 0.9, 150, 1100)
# 60.0–87.9 Sully toma el control, la radio, el Hudson, "prepárense"
drone(59.97, 87.9, 38, 0.45); heart(59.97, 70.6, 84, 0.75); arp(59.97, 70.6, Dm, 0.375, 0.2)
hit(62.24, 28, 0.6); hit(65.05, 29, 0.45); swell(69.6, 70.85, 0.6); hit(70.89, 24, 0.95)
arp(70.89, 87.9, Gm, 0.25, 0.2, 0.3); clock(75.44, 78.7, 0.45, 0.15, 0.4); hit(78.78, 22, 1.0); thunder(78.82, 0.4)
heart(79.5, 87.9, 104, 0.9); wind(82.9, 90.2, 0.5)
# 87.9–90.26 levanta la nariz… toca el agua: golpe + chapuzón
swell(88.0, 90.2, 0.8); hit(90.26, 20, 1.0); splash(90.26, 1.0); put(X, cymbal(vel=0.5, r=r, dur=3.0), 90.28, 0.3)
# 90.3–99.75 flotando: calma
chord(90.8, 99.75, Dm + [69], 0.2, 800, 1.5); mbox(91.2, 99.75, F, 0.6, 0.3)
hit(94.69, 24, 0.85)
# 99.75–109.65 agua a 5 °C, salen a las alas
wind(99.75, 109.65, 0.45); drone(99.75, 109.65, 33, 0.4); arp(99.75, 109.65, Am, 0.375, 0.22); hit(100.87, 27, 0.6)
# 109.65–122.15 los barcos llegan: piano cálido + campanas (Navidad en Nueva York)
put(X, cymbal(vel=0.35, r=r, dur=3.0), 109.65, 0.3)
prog(109.65, 122.1, [D, G, Bm, A7], 3.1, 0.31, 0.2, 0.375)
bells(110.2, [74, None, 78, None, 81, None, 86], 0.4); bells(115.6, [81, 79, 78, None, 76, 74], 0.4, 0.45, 0.4)
swell(120.9, 122.1, 0.6)
# 122.15 "155 de 155" — golpe grande + acorde feliz + campanas
hit(122.15, 24, 1.0); put(X, cymbal(vel=0.6, r=r, dur=3.5), 122.17, 0.5); hit(122.65, 24, 0.7)
chord(122.15, 126.24, [38, 50, 57, 62, 66, 69], 0.3, 1400, 0.3)
bells(122.7, [86, 90, 93, 98], 0.4, 0.55, 0.5)
# 126.2–143.7 el simulador (misterio) y "Sully tenía razón"
drone(126.24, 140.44, 38, 0.4); mbox(126.24, 134.9, Dm, 0.5, 0.34, (0, 2, 1, 3)); hit(126.24, 26, 0.6)
hit(134.95, 24, 0.85); clock(134.95, 139.1, 0.5, 0.5, 0.35); mbox(134.95, 140.4, Gm, 0.375, 0.3)
swell(139.2, 140.4, 0.6); hit(140.44, 26, 0.7); prog(140.44, 143.71, [D, G], 1.65, 0.3, 0.2, 0.3)
# 143.7–149.8 el avión en el museo de Charlotte: al final sí llegó
prog(143.71, 149.84, [G, D, Em, C], 1.55, 0.3, 0.19, 0.3); bells(148.3, [79, 83, 86], 0.35, 0.45, 0.4)
# 149.8–161.35 la pregunta: rezar o escribir
cold(149.84, 161.35, [Dm, Bb, F, C], 2.9, 0.32, 0.17, 0.5)
# 161.35– avance: Gander, 6.700 desconocidos (toque celta) + suscríbete
drone(161.35, TOTAL, 38, 0.45); arp(161.35, 169.5, D, 0.375, 0.2)
for t, m, d in [(162.0, 74, 0.4), (162.4, 76, 0.4), (162.8, 78, 0.8), (163.6, 81, 0.4), (164.0, 78, 0.4), (164.4, 76, 0.8),
                (165.4, 74, 0.4), (165.8, 72, 0.4), (166.2, 74, 1.2)]:
    put(M, fife(m2f(m), d, vel=0.4, r=r), t, 0.45)
swell(168.2, 169.5, 0.5); hit(169.56, 24, 1.0)
prog(169.56, TOTAL, [G, D], 2.6, 0.28, 0.2)
for t, m in [(170.0, 86), (170.2, 91)]: put(X, glock(m2f(m), vel=0.6, r=r, dur=1.4), t, 0.6)
for t in B[1:-1]: whoosh(t, 0.25)
lu = integrated
M *= dbg((lu(V) - 10.0) - lu(M)); X *= dbg((lu(V) - 10.0) - lu(X))
mix = V + M + X; mix *= dbg(-15.0 - lu(mix))
mix = np.where(np.abs(mix) > 0.8, np.sign(mix) * (0.8 + 0.18 * np.tanh((np.abs(mix) - 0.8) / 0.18)), mix)
write_wav(os.path.join(HERE, "sound", "mix.wav"), mix)
print("ok", round(lu(mix), 2), round(float(np.abs(mix).max()), 3))
