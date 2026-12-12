# Música de fondo suave y continua, hecha en código (sin derechos de autor de terceros).
# Pedido del usuario (12 dic 2026): sin golpes, platillos ni efectos tipo caricatura.
# Estilo lo-fi tranquilo: acordes de piano eléctrico, bajo redondo, bombo y charles muy suaves.
import numpy as np
from dsp import SR, TAU, ns, tt, rng, lp, hp, fades, place, integrated, dbg
from instruments import m2f, vibes, pad

PROGS = {
    "mayor": [[48, 55, 59, 64], [45, 52, 55, 60], [41, 48, 52, 57], [43, 50, 53, 59]],   # Cmaj7 Am7 Fmaj7 G7
    "calido": [[41, 48, 52, 57], [43, 50, 53, 59], [40, 47, 50, 55], [45, 52, 55, 60]],  # Fmaj7 G7 Em7 Am7
    "menor": [[45, 52, 55, 60], [41, 48, 52, 57], [48, 55, 59, 64], [43, 50, 53, 59]],   # Am7 Fmaj7 Cmaj7 G7
}


def epiano(f, dur, vel, r):
    """piano eléctrico suave: seno con un poco de 2º armónico y campanita corta"""
    t = tt(dur + 0.8)
    env = np.exp(-t / (0.9 + 0.3 * r.random()))
    y = np.sin(TAU * f * t + r.uniform(0, TAU)) + 0.18 * np.sin(TAU * 2 * f * t) * np.exp(-t / 0.25)
    y += 0.06 * np.sin(TAU * 4.01 * f * t) * np.exp(-t / 0.05)
    return fades(y * env * vel, 0.004, 0.3)


def bass(f, dur, vel):
    t = tt(dur)
    y = np.sin(TAU * f * t) + 0.25 * np.sin(TAU * 2 * f * t)
    env = (1 - np.exp(-t / 0.01)) * np.exp(-t / (dur * 0.9))
    return fades(lp(y * env * vel, 400), 0.003, 0.08)


def kick(vel):
    t = tt(0.35)
    f = 48 + 60 * np.exp(-t / 0.04)
    y = np.sin(TAU * np.cumsum(f) / SR) * np.exp(-t / 0.12)
    return lp(y * vel, 180)


def hat(vel, r):
    t = tt(0.08)
    y = hp(r.standard_normal(len(t)), 6000) * np.exp(-t / 0.02)
    return lp(y * vel, 11000)


def bed(total, seed=7, estilo="mayor", bpm=84):
    """devuelve (2, N) con la música de fondo de `total` segundos, ya con entrada y salida suaves"""
    r = rng(seed)
    B = 60.0 / bpm
    prog = PROGS.get(estilo, PROGS["mayor"])
    N = int((total + 2) * SR)
    m = np.zeros((2, N))
    bar = 4 * B
    k = 0
    t = 0.0
    while t < total + bar:
        ch = prog[k % 4]
        # acordes: un golpe suave al inicio del compás y otro a mitad (con swing)
        for j, (tt0, v) in enumerate([(0, 0.32), (2 * B + 0.06, 0.22)]):
            for i, n in enumerate(ch[1:]):
                x = epiano(m2f(n), bar * 0.6, v, r)
                place(m, np.stack([x * (0.8 - 0.2 * i), x * (0.6 + 0.2 * i)]), t + tt0 + i * 0.012)
        place(m, pad([m2f(n + 12) for n in ch[1:]], bar, 0.10, r, 0.8, 1.0, warm=700), t, 1.0)
        # bajo
        place(m, bass(m2f(ch[0] - 12), 1.6 * B, 0.55), t)
        place(m, bass(m2f(ch[0] - 12), 0.9 * B, 0.4), t + 2.5 * B)
        # batería muy suave (después de la primera vuelta, para que entre de a poco)
        if k >= 1:
            for b in range(4):
                if b in (0, 2):
                    place(m, kick(0.55 if b == 0 else 0.4), t + b * B)
                for h in range(2):
                    place(m, hat(0.10 if h == 0 else 0.06, r), t + b * B + h * (B / 2 + 0.04))
        k += 1
        t += bar
    m = m[:, :int(total * SR)]
    n_in, n_out = int(1.5 * SR), int(1.5 * SR)
    e = np.ones(m.shape[1])
    e[:n_in] = np.linspace(0, 1, n_in)
    e[-n_out:] = np.linspace(1, 0, n_out)
    return lp(m * e, 9000)


def mezclar(voz, mus, bajo_voz=14.0, duck_db=4.0):
    """voz y música (2, N). La música queda `bajo_voz` LU debajo de la voz y baja `duck_db` más cuando hay voz"""
    n = min(voz.shape[1], mus.shape[1])
    mus = mus[:, :n] * dbg((integrated(voz[:, :n]) - bajo_voz) - integrated(mus[:, :n]))
    env = np.abs(voz[:, :n]).mean(0)
    w = int(0.05 * SR)
    env = np.convolve(env, np.ones(w) / w, "same")
    hablando = (env > env.max() * 0.04).astype(float)
    w2 = int(0.3 * SR)
    hablando = np.convolve(hablando, np.ones(w2) / w2, "same")
    g = 1 - (1 - dbg(-duck_db)) * hablando
    out = voz[:, :n] + mus * g[None, :]
    if mus.shape[1] > n:
        pass
    return out * 0.95 / np.max(np.abs(out))
