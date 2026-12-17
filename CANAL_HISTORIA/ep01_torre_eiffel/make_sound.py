# Música "estafa elegante": pizzicato sigiloso en La menor + vibráfono, golpes en los momentos clave.
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "_kit", "motor_sonido"))
from dsp import *  # noqa
from instruments import pluck, pad, vibes, glock, timpani, cymbal, snare, brush, m2f
from sfx_gen import clink

TOTAL = 51.6
r = rng(11)
N = ns(TOTAL)
voz, sr = read_wav(os.path.join(HERE, "voz", "voz48.wav")); assert sr == SR
V = np.zeros((2, N)); L = min(N, voz.shape[1]); V[:, :L] = st(voz)[:, :L]
M = np.zeros((2, N)); X = np.zeros((2, N))
def put(b, x, t, g=1.0): place(b, st(x), t, g)

BEAT = 0.25  # corcheas a 120
# bajo sigiloso: patrón de 8 corcheas por compás (midi), staccato
PAT = {"Am": [45, None, 52, None, 48, 47, 48, None], "Dm": [50, None, 57, None, 53, 52, 53, None],
       "E": [40, None, 47, None, 44, 43, 44, None], "F": [41, None, 48, None, 45, 44, 45, None]}
prog = ["Am", "Am", "Dm", "E"]
def bass(a, b, vel=0.55, quiet=False):
    t = a; k = 0
    while t < b - 0.05:
        ch = prog[(k // 8) % 4]; m = PAT[ch][k % 8]
        if m is not None:
            put(M, pluck(m2f(m), vel=vel * (0.6 if quiet else 1), r=r, dur=0.35, bright=0.25), t, 0.9)
        if k % 4 == 2:
            put(M, brush(vel=0.18, r=r, dur=0.2), t, 0.5)
        t += BEAT; k += 1
# vibráfono: notas sueltas "misteriosas"
def vib(a, b, notes, step=1.0, vel=0.35):
    t = a; k = 0
    while t < b - 0.2:
        put(M, vibes(m2f(notes[k % len(notes)]), vel=vel, r=r, dur=1.4), t, 0.6); t += step; k += 1

bass(0.0, 19.6)                        # presentación y plan
vib(2.0, 19.6, [69, 72, 76, 75], 2.0)
put(M, pad([m2f(m) for m in [45, 52, 57, 60]], 5.6, vel=0.3, r=r, att=0.6, rel=1.0, warm=1200), 19.6)  # "Señores": solemne
bass(25.1, 32.1, vel=0.5)               # Poisson sospecha / susurro
put(M, pad([m2f(m) for m in [40, 47, 52, 56]], 3.0, vel=0.28, r=r, att=0.3, rel=0.8, warm=900), 29.6)  # susurro
bass(32.1, 43.6, vel=0.6)               # el truco, paga, huye
bass(43.4, 47.55, vel=0.45, quiet=True)  # vuelve
vib(43.5, 47.5, [81, 79, 76, 75], 1.0, 0.3)
put(M, pad([m2f(m) for m in [45, 52, 57, 64]], 4.0, vel=0.32, r=r, att=0.2, rel=1.5, warm=1500), 47.55)  # pregunta final

# golpes y efectos
def whoosh(t, g=0.5, dur=0.45):
    n = ns(dur); x = colored(n, r, slope=-0.5); x = bp(x, 400, 4000)
    x = x * np.sin(np.linspace(0, np.pi, n)) ** 2; put(X, x / (np.abs(x).max() + 1e-9) * 0.5, t - dur * 0.6, g)
for t in [4.04, 8.96, 12.88, 15.4, 19.68, 25.08, 27.84, 32.08, 38.84, 40.68, 43.39, 47.55]:
    whoosh(t, 0.35)
put(X, timpani(m2f(33), vel=0.8, r=r, dur=2.0), 0.0, 0.8)          # golpe inicial
put(X, cymbal(vel=0.35, r=r, dur=2.0), 2.4, 0.4)                    # "vendió la Torre Eiffel"
put(X, timpani(m2f(33), vel=0.7, r=r, dur=1.6), 6.6, 0.6)          # "estafador"
put(X, glock(m2f(88), vel=0.5, r=r, dur=1.0), 14.0, 0.5)           # placa falsa brilla
put(X, timpani(m2f(31), vel=0.7, r=r, dur=1.8), 22.4, 0.5)         # "desarmar"
put(X, snare(vel=0.4, r=r, dur=0.3), 27.0, 0.5)                     # "sospechó"
for k in range(5):                                                   # dinero: monedas
    put(X, clink(r, f0=2600 + 300 * k, dur=0.15), 38.1 + k * 0.07, 0.35)
put(X, glock(m2f(84), vel=0.5, r=r, dur=1.2), 38.16, 0.5); put(X, glock(m2f(91), vel=0.5, r=r, dur=1.2), 38.32, 0.5)
n = ns(1.8); steam = bp(colored(n, r), 2000, 9000) * np.linspace(1, 0, n) ** 1.5; put(X, steam / np.abs(steam).max() * 0.3, 38.9, 0.6)  # vapor del tren
put(X, timpani(m2f(29), vel=0.5, r=r, dur=2.0), 42.6, 0.5)         # vergüenza
put(X, glock(m2f(93), vel=0.6, r=r, dur=1.4), 47.0, 0.6)           # guiño
put(X, cymbal(vel=0.3, r=r, dur=2.5), 47.6, 0.35)

M = norm_to(M, -27.0, mode="integrated") if False else M
def lufs(x): return integrated(x)
m_db = lufs(M); x_db = lufs(X); v_db = lufs(V)
M *= dbg((v_db - 13.0) - m_db)   # música ~13 dB bajo la voz
X *= dbg((v_db - 10.0) - x_db)
mix = V + M + X
mix *= dbg(-15.0 - lufs(mix))
pk = np.abs(mix).max()
if pk > 0.95: mix *= 0.95 / pk
write_wav(os.path.join(HERE, "sound", "mix.wav"), mix)
print("ok", round(lufs(mix), 2), round(float(np.abs(mix).max()), 3))
