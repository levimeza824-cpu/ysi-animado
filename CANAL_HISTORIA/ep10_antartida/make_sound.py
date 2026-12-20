# Banda sonora del ep10 (Antártida): estilo tráiler. Viento + 'braam' de metales graves en el muro, latido que acelera en las preguntas, tambores militares y estática de radio en el tratado y Highjump, cuerdas tensas con MrBeast y SILENCIO antes de 'siempre necesitas a alguien contigo', gran acorde mayor en 'lo que pasó de verdad', caída a bajo profundo con goteo y grietas en 'está debajo', subida continua hasta 'rastros de vida' y tema épico en la pregunta final. Voz intacta, -15 LUFS.
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "_kit", "motor_sonido"))
from dsp import *  # noqa
from instruments import pluck, pad, glock, timpani, cymbal, snare, m2f, musicbox, vibes, fife, brass, snare_roll
from plan import B, TOTAL
r = rng(61); N = ns(TOTAL)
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

# 0–5.5 gancho: viento + bajo + latido
wind(0, 20.6, 0.55); drone(0, 20.6, 38, 0.45); heart(0.3, 5.5, 66, 0.8); hit(0.2, 26, 0.6)
# 5.52 "muro de hielo gigante": BRAAM
braam(5.93, 26)
# 9.1–15 ciudades que nadie te ha mostrado: caja de música fría
mbox(9.11, 17.4, Dm, 0.5, 0.3, (0, 2, 1, 3)); hit(12.93, 27, 0.5); hit(15.13, 24, 0.85)
# 17.4–20.6 primera pregunta: latido que acelera
for a_, b_, bpm in [(17.41, 18.75, 80), (18.75, 19.9, 100), (19.9, 20.6, 128)]: heart(a_, b_, bpm, 0.9)
swell(19.3, 20.6, 0.6); hit(20.63, 24, 0.9)
# 20.6–26.1 lo que dicen ellos… y lo que pasó de verdad; lo más escalofriante
drone(20.63, 26.09, 36, 0.4); arp(20.63, 26.09, Dm, 0.25, 0.22, 0.3); braam(24.2, 25, 0.8)
# 26.1–34.2 Primero: el muro existe
wind(26.09, 34.2, 0.45); cold(26.09, 34.2, [Dm, Bb, Gm, A7], 2.05, 0.32, 0.15); hit(26.09, 26, 0.7); hit(31.04, 24, 0.9)
# 34.2–47.5 Segundo: el tratado (tambores militares + estática)
hit(34.2, 26, 0.75); drone(34.2, 53.93, 33, 0.42); march(36.82, 47.55, 0.25, 0.42); radio(36.82, 41.0, 0.22)
hit(37.0, 22, 0.9); strings(41.15, 47.55, [69, 74, 77]); hit(41.15, 27, 0.5); hit(42.5, 27, 0.5); hit(44.37, 26, 0.55)
# 47.5–53.9 las preguntas: cuerdas tensas + latido
strings(47.55, 53.93, [70, 74, 77, 81], 0.25); heart(49.27, 53.93, 92, 0.85); swell(52.6, 53.9, 0.6)
# 53.93 Tercero: la operación misteriosa
braam(53.93, 24); radio(54.5, 58.0, 0.25)
drone(55.0, 79.63, 31, 0.45); march(56.43, 74.95, 0.25, 0.4); arp(56.43, 74.95, Gm, 0.25, 0.2, 0.3)
hit(56.55, 22, 0.85); hit(59.95, 26, 0.7); hit(61.29, 26, 0.6); hit(63.54, 24, 0.75); hit(64.8, 22, 0.9)
hit(68.8, 27, 0.6); strings(69.26, 74.95, [67, 70, 74])
# "la tierra más allá del polo": braam + latido
swell(73.6, 74.9, 0.6); braam(74.95, 26); heart(76.9, 79.6, 100, 0.9); strings(76.94, 79.63, [70, 73, 77], 0.25)
# 79.6–96.9 MrBeast: cuerdas tensas + reloj
hit(79.63, 26, 0.7); drone(79.63, 96.9, 33, 0.45); ost(79.63, 96.9, [57, 58, 57, 62, 57, 58, 57, 60], 0.25, 0.32)
clock(85.91, 92.0, 0.5, 0.25, 0.35); hit(85.91, 27, 0.55); radio(87.0, 88.9, 0.18)
hit(89.05, 24, 0.85); strings(89.05, 96.9, [69, 72, 76], 0.25); heart(92.02, 96.9, 88, 0.9); hit(92.65, 26, 0.6)
# 96.9–100.3 SILENCIO total antes de "siempre necesitas a alguien contigo"… y golpe
braam(100.45, 24, 3.5, 1.0); put(X, cymbal(vel=0.5, r=r, dur=3.0), 100.47, 0.35)
drone(100.49, 104.0, 31, 0.45); heart(100.9, 104.0, 76, 0.8); swell(102.8, 104.0, 0.7)
# 104.0 "lo que pasó de verdad": gran acorde mayor (el momento wow)
hit(104.01, 22, 1.0); put(X, cymbal(vel=0.7, r=r, dur=4.0), 104.03, 0.5)
chord(104.01, 109.0, [38, 50, 57, 62, 66, 69, 74], 0.32, 1600, 0.25)
put(M, brass(m2f(50), 2.5, vel=0.8, r=r, kind="horn"), 104.05, 0.4); put(M, brass(m2f(57), 2.5, vel=0.8, r=r, kind="horn"), 104.05, 0.35)
prog(105.76, 131.55, [D, G, Bm, A7], 3.2, 0.3, 0.18, 0.375)
for t in (110.58, 115.03, 118.46, 123.38): hit(t, 26, 0.55)
hit(116.82, 24, 0.7); put(X, cymbal(vel=0.35, r=r, dur=2.5), 116.84, 0.25)
crack(125.94, 0.5); wind(125.94, 131.55, 0.35)
# 131.5–136.5 ¿no hay nada escalofriante? Sí lo hay.
drone(131.55, 136.52, 33, 0.45); strings(131.55, 136.52, [70, 73, 77], 0.22); hit(134.02, 24, 0.85); swell(135.3, 136.5, 0.7)
# 136.5 "está debajo": caída a bajo profundo + braam + cueva
braam(136.82, 22, 4.0, 1.0); crack(136.9, 0.6)
drone(137.6, 158.83, 26, 0.55); cave_drip(138.5, 158.8, 0.35); rise(140.11, 153.1, 0.45, 82.0)
mbox(140.11, 153.1, Dm, 0.75, 0.22, (0, 2, 1, 3)); hit(140.11, 22, 0.6); hit(143.63, 24, 0.75); crack(146.2, 0.35)
hit(148.55, 26, 0.7); crack(150.3, 0.4); swell(151.8, 153.1, 0.7)
hit(153.1, 20, 1.0); put(X, cymbal(vel=0.55, r=r, dur=3.5), 153.12, 0.4)
hit(155.57, 24, 0.7); strings(155.57, 158.83, [62, 69, 74], 0.22)
# 158.8– tema épico y emotivo en la pregunta final
prog(158.83, TOTAL, [Dm, Bb, F, C], 2.75, 0.32, 0.2, 0.375)
for t in (158.83, 162.34, 165.62): hit(t, 26, 0.75)
put(M, brass(m2f(50), 2.6, vel=0.7, r=r, kind="horn"), 162.34, 0.3); put(M, brass(m2f(53), 2.6, vel=0.7, r=r, kind="horn"), 165.62, 0.3)
swell(168.6, 169.75, 0.5); hit(169.79, 22, 0.95); put(X, cymbal(vel=0.5, r=r, dur=3.0), 169.8, 0.35)
for t, m in [(175.3, 86), (175.5, 91)]: put(X, glock(m2f(m), vel=0.6, r=r, dur=1.4), t, 0.6)
for t in B[1:-1]: whoosh(t, 0.25)
# silencio: nada entre 96.9 y 100.3 (se borra lo que se haya colado)
a_, b_ = ns(96.95), ns(100.4); M[:, a_:b_] *= np.linspace(1, 0, b_ - a_) ** 6; X[:, a_:b_] *= np.linspace(1, 0, b_ - a_) ** 6
lu = integrated
M *= dbg((lu(V) - 10.0) - lu(M)); X *= dbg((lu(V) - 10.0) - lu(X))
mix = V + M + X; mix *= dbg(-15.0 - lu(mix))
mix = np.where(np.abs(mix) > 0.8, np.sign(mix) * (0.8 + 0.18 * np.tanh((np.abs(mix) - 0.8) / 0.18)), mix)
write_wav(os.path.join(HERE, "sound", "mix.wav"), mix)
print("ok", round(lu(mix), 2), round(float(np.abs(mix).max()), 3))
