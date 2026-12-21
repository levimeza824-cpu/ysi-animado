# Música de comedia (pizzicato saltarín en Do mayor + glockenspiel) y efectos cómicos para "Mi billetera renunció".
import os, sys, json
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "_kit", "motor_sonido"))
from dsp import *  # noqa
from instruments import pluck, pad, vibes, glock, timpani, cymbal, snare, snare_roll, brush, m2f
from sfx_gen import clink
from dsp import tt, phase, fades, modal


def thud(r, f=70, dur=0.35, k=1.0):
    t = tt(dur)
    body = np.exp(-t / 0.07) * np.sin(phase(f * (1 + 0.5 * np.exp(-t / 0.015))))
    nz = lp(r.standard_normal(len(t)), 900) * np.exp(-t / 0.02) * 0.6
    return fades((body + nz) * k, 0.0, 0.05)


def pop(r, f=900, dur=0.12, k=0.6):
    t = tt(dur)
    return fades(np.sin(phase(f * (1 + 1.2 * np.exp(-t / 0.012)))) * np.exp(-t / 0.03) * k, 0.0005, 0.02)


def boing(r, f0=180, dur=0.55, k=0.6):
    t = tt(dur)
    f = f0 * (1 + 0.35 * np.sin(2 * np.pi * 9 * t) * np.exp(-t / 0.25)) * (1 + 0.6 * np.exp(-t / 0.05))
    return fades(np.sin(phase(f)) * np.exp(-t / 0.2) * k, 0.001, 0.05)


def slide(r, f0, f1, dur, k=0.5):
    t = tt(dur)
    f = f0 * (f1 / f0) ** (t / dur)
    y = np.sin(phase(f)) + 0.3 * np.sin(phase(2 * f))
    return fades(y * np.sin(np.pi * t / dur) ** 0.6 * k, 0.005, 0.05)


def tick(r, k=0.25):
    return modal(0.05, [(3200, 1.0, 0.006), (5100, 0.5, 0.004)], r) * k

TOTAL = 65.52
r = rng(24)
N = ns(TOTAL)
voz, sr = read_wav(os.path.join(HERE, "voice", "voice_full48.wav")); assert sr == SR
V = np.zeros((2, N)); L = min(N, voz.shape[1]); V[:, :L] = st(voz)[:, :L]
M = np.zeros((2, N)); X = np.zeros((2, N))
def put(b, x, t, g=1.0):
    if x.ndim == 1:
        x = st(x)
    place(b, x, t, g)

BEAT = 60 / 132 / 2   # corcheas a 132
PAT = {"C": [36, None, 43, None, 40, None, 43, 42], "F": [41, None, 48, None, 45, None, 48, 47],
       "G": [43, None, 50, None, 47, None, 50, 49], "Am": [45, None, 52, None, 48, None, 52, 51]}
def bass(a, b, prog=("C", "F", "G", "C"), vel=0.6, quiet=False):
    t = a; k = 0
    while t < b - 0.05:
        ch = prog[(k // 8) % len(prog)]; m = PAT[ch][k % 8]
        if m is not None:
            put(M, pluck(m2f(m + 12), vel=vel * (0.6 if quiet else 1), r=r, dur=0.3, bright=0.35), t, 0.9)
        if k % 4 == 2:
            put(M, brush(vel=0.2, r=r, dur=0.18), t, 0.5)
        t += BEAT; k += 1

def mel(a, notes, step=BEAT * 2, vel=0.35, inst=glock):
    for k, m in enumerate(notes):
        if m:
            put(M, inst(m2f(m), vel=vel, r=r, dur=0.9), a + k * step, 0.6)

# --- secciones
bass(0.0, 11.22)
mel(0.4, [72, 76, 79, None, 77, 76, 74, None])
mel(4.0, [79, 77, 76, 74, 72, None, 67, None])
put(M, cymbal(vel=0.25, r=r, dur=1.5), 3.78, 0.4)
bass(11.22, 19.6, prog=("Am", "F", "G", "C"), vel=0.5)
mel(16.0, [76, 79, 84, None, 83, 81, 79, None], vel=0.3)
# cuenta regresiva: solo tic-tac y redoble que crece
for k in range(int((23.85 - 19.66) / 0.5) + 1):
    put(X, tick(r, k=0.5), 19.66 + k * 0.5, 0.9)
for ts, v in snare_roll(21.8, 23.8, 0.1, 0.6, r):
    put(X, snare(vel=v, r=r, dur=0.12), ts, 0.5)
put(X, timpani(m2f(36), vel=0.9, r=r, dur=1.8), 23.88, 0.8)
put(X, cymbal(vel=0.5, r=r, dur=2.2), 23.88, 0.6)
bass(23.9, 31.6, vel=0.55)
mel(26.8, [72, None, 72, 74, 76, None, 79, None])
# la tarjeta: vibráfono "galán"
for k, ch in enumerate([[62, 65, 69, 72], [60, 64, 67, 71]]):
    for m in ch:
        put(M, vibes(m2f(m), vel=0.28, r=r, dur=1.6), 31.68 + k * 1.2, 0.5)
bass(34.1, 47.9, prog=("C", "Am", "F", "G"), vel=0.55)
mel(38.7, [72, 74, 76, 77, 79, 81, 83, 84], vel=0.3)   # sube como el interés
# chanchito triste: pad menor, sin bajo
put(M, pad([m2f(m) for m in [45, 52, 57, 60]], 3.5, vel=0.32, r=r, att=0.3, rel=1.0, warm=1100), 47.94)
mel(48.1, [69, None, 67, None, 64, None, None, None], vel=0.25, inst=vibes)
# el truco: esperanza que crece
bass(51.3, 60.29, vel=0.6)
mel(51.4, [67, 72, 76, 79, 76, 72, 67, None], vel=0.28)
mel(55.0, [72, 76, 79, 84, None, None, None, None], vel=0.3)
bass(60.29, 64.9, vel=0.45, quiet=True)
put(M, glock(m2f(84), vel=0.4, r=r, dur=1.4), 64.8, 0.6)

# --- efectos cómicos
T = json.load(open(os.path.join(HERE, "times.json")))
def whoosh_(t, g=0.3, dur=0.4):
    n = ns(dur); x = bp(colored(n, r, slope=-0.5), 500, 4500)
    x = x * np.sin(np.linspace(0, np.pi, n)) ** 2; put(X, x / (np.abs(x).max() + 1e-9) * 0.5, t - dur * 0.6, g)
for _, t in T[1:-1]:
    whoosh_(t, 0.28)
put(X, boing(r, f0=260, k=0.6), 1.2, 0.7)                       # la billetera abre los ojos
put(X, thud(r, f=80, k=1.0), 3.78, 0.9)                          # ¡Renuncio! (golpe en la mesa)
put(X, slide(r, 900, 300, 0.6, k=0.4), 8.34, 0.6)                # "Pero amor…"
put(X, snare(vel=0.6, r=r, dur=0.3), 11.22, 0.6)                  # franja
for t in [16.0, 23.9, 29.6, 40.4, 53.0]:                          # stickers
    put(X, pop(r, f=1100, k=0.5), t, 0.7)
for k in range(6):                                                # caja registradora
    put(X, clink(r, f0=2400 + 250 * k, dur=0.15), 23.93 + k * 0.05, 0.4)
put(X, glock(m2f(96), vel=0.6, r=r, dur=1.2), 24.2, 0.5)
put(X, slide(r, 300, 1400, 0.7, k=0.35), 28.99, 0.6)              # 208 hamburguesas (silbato)
put(X, glock(m2f(91), vel=0.5, r=r, dur=1.2), 31.7, 0.5)         # brillo de la tarjeta
for k in range(5):
    put(X, clink(r, f0=2600 + 300 * k, dur=0.15), 40.5 + k * 0.12, 0.35)  # monedas que suben
put(X, slide(r, 700, 250, 0.9, k=0.35), 47.94, 0.5)               # chanchito triste
put(X, clink(r, f0=3000, dur=0.2), 53.2, 0.6)                    # moneda a la ranura
put(X, glock(m2f(88), vel=0.5, r=r, dur=1.2), 53.3, 0.5)
put(X, boing(r, f0=320, k=0.5), 57.86, 0.6)                      # ¡Ñam!
for k, m in enumerate([84, 88, 91, 96]):
    put(X, glock(m2f(m), vel=0.4, r=r, dur=1.0), 58.1 + k * 0.08, 0.45)
put(X, pop(r, f=900, k=0.5), 61.4, 0.7)                          # pregunta final
put(X, cymbal(vel=0.25, r=r, dur=2.0), 64.07, 0.35)

m_db = integrated(M); x_db = integrated(X); v_db = integrated(V)
M *= dbg((v_db - 12.0) - m_db)
X *= dbg((v_db - 9.0) - x_db)
mix = V + M + X
mix *= dbg(-15.0 - integrated(mix))
pk = np.abs(mix).max()
if pk > 0.95: mix *= 0.95 / pk
os.makedirs(os.path.join(HERE, "sound"), exist_ok=True)
write_wav(os.path.join(HERE, "sound", "mix.wav"), mix)
print("ok", round(integrated(mix), 2), round(float(np.abs(mix).max()), 3))
