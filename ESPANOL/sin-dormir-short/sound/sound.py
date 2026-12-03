# Motor de sonido original (musica y efectos sintetizados en codigo, sin derechos de terceros). Se adapta por short: SHOT_T, SECT, stingers y sfx().
# music box + vibes + soft pad + brushes), synthesized SFX timed to the picture (story.ts frames / words.json), and the
# final mix: voice unchanged, music ducked under speech (+3 dB house standard), SFX -6 dB, master -15 LUFS / -1 dBTP.
# Usage: python sound.py  (writes mix.wav, music.wav, sfx.wav, cues.md next to this file)
import json, os, sys
import numpy as np
from dsp import (SR, ns, tt, rng, lp, hp, bp, peq, colored, fades, place, pan, st, make_ir, convolve_st, integrated,
                 true_peak, read_wav, write_wav, dbg, phase, modal)
import instruments as I
import sfx_gen as G

HERE = os.path.dirname(os.path.abspath(__file__))
VOICE = os.path.join(HERE, "..", "voice", "voice_sr.wav")
WORDS = os.path.join(HERE, "..", "voice", "words_raw.json")
FPS, TOTAL = 30, 1928
DUR = TOTAL / FPS
N = ns(DUR)
F = I.m2f

# ------------------------------------------------------------------ picture timeline (mirrors story.ts)
B = [0.0, 2.6, 4.86, 7.27, 9.66, 11.8, 14.64, 16.73, 20.24, 23.05, 24.14, 26.2, 30.97, 34.3, 36.18, 36.76, 37.94, 39.85, 41.35, 44.38, 46.3, 49.06, 51.18, 53.27, 54.83, 56.36, 58.43, 60.21, 61.68, 63.1]
SHOT_T = B
SHOT_A = [round(t * 30) for t in SHOT_T]
fr = lambda f: f / FPS


# ------------------------------------------------------------------ music
BPM = 96
Q = 60 / BPM            # 0.625 s
BAR = 4 * Q             # 2.5 s -> 35.2 bars
# chord per bar (F major, quirky lullaby turns); night sections lean to Dm / Bbmaj7
CH = {
    "F": [53, 57, 60], "C": [48, 52, 55], "Dm": [50, 53, 57], "Bb": [46, 50, 53], "Gm": [55, 58, 62], "C7": [48, 52, 58],
    "Am": [57, 60, 64], "Bbm": [46, 49, 53], "A7": [45, 49, 55], "Fmaj7": [53, 57, 60, 64], "Bbmaj7": [46, 50, 53, 57],
}
PROG = ["F", "C", "Dm", "Bb", "F", "C", "Bb", "C7"]
NIGHT = ["Dm", "Bbmaj7", "F", "C", "Dm", "Bbmaj7", "Gm", "A7"]
# sections: (start s, end s, mode)
SECT = [
    (0.0, B[3], "hook"), (B[3], B[7], "bounce"), (B[7], B[10], "deadpan"), (B[10], B[13], "arcade"),
    (B[13], B[18], "night"), (B[18], B[20], "warm"), (B[20], B[24], "deadpan"), (B[24], 99.0, "warm"),
]
# melody motif (beat offset, length beats, scale degree index in F major, octave shift); our own tune
SCALE = [0, 2, 4, 5, 7, 9, 11]
MOTIF_A = [(0, .5, 4, 0), (.5, .5, 2, 0), (1, 1, 0, 0), (2, .5, 1, 0), (2.5, .5, 2, 0), (3, 1, 4, 0)]
MOTIF_B = [(0, .5, 5, 0), (.5, .5, 4, 0), (1, .5, 2, 0), (1.5, .5, 4, 0), (2, 1.5, 0, 1), (3.5, .5, 6, 0)]
MOTIF_C = [(0, 1, 2, 0), (1, .5, 1, 0), (1.5, .5, 0, 0), (2, 2, 4, -1)]


def deg(d, octv=0, root=65):
    o, i = divmod(d, 7)
    return root + 12 * (o + octv) + SCALE[i]


def mode_at(t):
    for a, b, m in SECT:
        if a <= t < b:
            return m
    return "night_end"


def music():
    r = rng(7)
    out = np.zeros((2, N + ns(4)))
    nb = int(np.ceil(DUR / BAR)) + 1
    for b in range(nb):
        t0 = b * BAR
        if t0 >= DUR:
            break
        m = mode_at(t0 + 0.01)
        night = m in ("night", "night_end")
        ch = (NIGHT if night else PROG)[b % 8]
        notes = CH[ch]
        # pad (always, quieter by day)
        pv = {"night": 0.26, "night_end": 0.26, "warm": 0.3, "drowsy": 0.24}.get(m, 0.12)
        if m not in ("deadpan", "stabs"):
            place(out, I.pad([F(n) for n in notes], BAR * 0.98, vel=pv, r=r, att=0.4, rel=0.6, warm=700 if night else 1100), t0)
        for k in range(4):
            tb = t0 + k * Q
            if tb >= DUR:
                break
            mk = mode_at(tb)
            if mk in ("deadpan",):
                continue
            # pizzicato bass on 1 and 3, chord pluck on 2 and 4 (bouncy modes)
            if mk in ("hook", "bounce", "bounce2", "arcade", "warm"):
                if k % 2 == 0:
                    bn = notes[0] - 12 if k == 0 else notes[0] - 5
                    place(out, pan(I.pluck(F(bn), vel=0.55, r=r, dur=0.8, bright=0.35), -0.15), tb)
                else:
                    for j, n in enumerate(notes[:3]):
                        place(out, pan(I.pluck(F(n + 12), vel=0.22, r=r, dur=0.4, bright=0.6), 0.25), tb + 0.008 * j)
                if mk in ("bounce", "bounce2", "arcade"):
                    place(out, pan(I.brush(0.35 if k % 2 else 0.2, r), 0.1), tb)
                    place(out, pan(I.brush(0.12, r), 0.1), tb + Q / 2)
            if mk == "drowsy" and k == 0:
                place(out, pan(I.pluck(F(notes[0] - 12), vel=0.4, r=r, dur=1.4, bright=0.2), -0.1), tb)
            if mk in ("night", "night_end") and k in (0, 2):
                place(out, pan(I.pluck(F(notes[0] - 12), vel=0.35, r=r, dur=1.3, bright=0.2), -0.1), tb)
        # melody: music box / glock by mode
        if m in ("deadpan", "stabs"):
            continue
        motif = [MOTIF_A, MOTIF_B, MOTIF_A, MOTIF_C][b % 4]
        inst = I.glock if m in ("arcade", "bounce", "bounce2", "hook") else I.musicbox
        mv = 0.38 if inst is I.glock else 0.5
        if m == "drowsy":
            mv *= 0.6
        for (ob, ln, dg, oc) in motif:
            tn = t0 + ob * Q
            if tn >= DUR or mode_at(tn) in ("deadpan", "stabs"):
                continue
            n = deg(dg, oc + (1 if inst is I.glock else 1))
            if night and dg == 2:
                n -= 1  # minor colour (Ab over Dm/Bb) at night
            place(out, pan(inst(F(n), vel=mv, r=r, dur=1.4 if inst is I.musicbox else 1.2), 0.3 * np.sin(b + ob)), tn)
        if m in ("warm", "night", "night_end"):
            # vibes counter-line on beat 3
            place(out, pan(I.vibes(F(notes[1] + 12), vel=0.22, r=r, dur=1.8), -0.3), t0 + 2 * Q)
    # stingers
    def rise(t, ns_, v=0.42):
        for i, n in enumerate(ns_):
            place(out, pan(I.glock(F(n), vel=v, r=r, dur=1.0), -0.3 + 0.15 * i), t + i * 0.06)
    def low(t, ns_, v=0.65):
        for n in ns_:
            place(out, pan(I.pluck(F(n), vel=v, r=r, dur=0.7, bright=0.5), 0), t)
    rise(B[2] + 0.05, [72, 76, 79, 84])             # el reloj abre los ojos
    low(B[4] + 0.05, [38, 45, 50])                  # 24 horas
    rise(B[11] + 0.05, [72, 76, 79, 84, 88])        # 1964, la feria
    rise(B[14] + 0.05, [77, 81, 84, 89])            # la señal es una persona
    low(B[20] + 0.1, [36, 43, 48])                  # ratas
    low(B[23] + 0.05, [36, 43, 48])                 # prohibido
    rise(B[26] + 0.05, [72, 76, 79, 84, 88, 91])    # el cerebro se limpia
    ir = make_ir(1.6, 3, hf=0.6)
    wet = convolve_st(out, ir)[:, :out.shape[1]]
    y = out + 0.22 * wet
    t = np.arange(y.shape[1]) / SR
    g = np.clip((DUR - t) / 0.35, 0, 1)
    return (y * g[None, :])[:, :N]


# ------------------------------------------------------------------ SFX
def thud(r, f=70, dur=0.35, k=1.0):
    t = tt(dur)
    body = np.exp(-t / 0.07) * np.sin(phase(f * (1 + 0.5 * np.exp(-t / 0.015))))
    nz = lp(r.standard_normal(len(t)), 900) * np.exp(-t / 0.02) * 0.6
    return fades((body + nz) * k, 0.0, 0.05)


def pop(r, f=900, dur=0.12, k=0.6):
    t = tt(dur)
    y = np.sin(phase(f * (1 + 1.2 * np.exp(-t / 0.012)))) * np.exp(-t / 0.03)
    return fades(y * k, 0.0005, 0.02)


def boing(r, f0=180, dur=0.55, k=0.6):
    t = tt(dur)
    f = f0 * (1 + 0.35 * np.sin(2 * np.pi * 9 * t) * np.exp(-t / 0.25)) * (1 + 0.6 * np.exp(-t / 0.05))
    return fades(np.sin(phase(f)) * np.exp(-t / 0.2) * k, 0.001, 0.05)


def slide(r, f0, f1, dur, k=0.5):
    t = tt(dur)
    f = f0 * (f1 / f0) ** (t / dur)
    y = np.sin(phase(f)) + 0.3 * np.sin(phase(2 * f))
    return fades(y * np.sin(np.pi * t / dur) ** 0.6 * k, 0.005, 0.05)


def ding(r, f=1760, k=0.5, dur=1.2):
    return I.glock(f, vel=k, r=r, dur=dur)


def tick(r, k=0.25):
    t = tt(0.05)
    return modal(0.05, [(3200, 1.0, 0.006), (5100, 0.5, 0.004)], r) * k


def engine(r, dur, f=38, k=1.0, door=None):
    """diesel rumble: pulsed low harmonics + filtered noise; door = (t_pass, v m/s, d0 m) for a doppler pass-by"""
    n = ns(dur)
    t = np.arange(n) / SR
    if door:
        tp, v, d0 = door
        dist = np.sqrt(d0 ** 2 + (v * (t - tp)) ** 2)
        vr = v * v * (t - tp) / np.maximum(dist, 0.1)
        dop = 343 / (343 + vr)
        amp = 1 / np.maximum(dist, 1.5) * 6
    else:
        dop, amp = np.ones(n), np.ones(n)
    ph = phase(f * dop)
    y = sum((1 / h) * np.sin(h * ph) for h in range(1, 9)) * (0.6 + 0.4 * np.sin(phase(f / 2 * dop)) ** 2)
    nz = bp(r.standard_normal(n), 60, 900, 1) * 0.35
    return fades((lp(y, 600) + nz) * amp * k, 0.2, 0.3)


def paper(r, k=0.35):
    t = tt(0.25)
    nz = bp(r.standard_normal(len(t)), 1500, 8000, 1)
    e = np.exp(-t / 0.06) * (0.5 + 0.5 * np.abs(np.sin(2 * np.pi * 40 * t)))
    return nz * e * k


def snore(r, dur=1.4, k=0.4, base=95):
    t = tt(dur)
    f = base * (1 + 0.1 * np.sin(np.pi * t / dur))
    y = lp(np.sign(np.sin(phase(f))) * 0.4 + r.standard_normal(len(t)) * 0.5, 700)
    return fades(y * np.sin(np.pi * t / dur) ** 1.5 * k, 0.02, 0.1)


def sfx():
    r = rng(37)
    out = np.zeros((2, N + ns(3)))
    cues = []

    def add(t, x, g_db=0.0, p=0.0, what=""):
        x = np.asarray(x)
        place(out, x if x.ndim == 2 else pan(x, p), t, dbg(g_db))
        cues.append((t, what, g_db))

    for t in SHOT_T[1:]:
        add(t - 0.22, G.whoosh(0.6, r, peak=0.22, f_lo=300, f_hi=2600, tail=0.2), -16, 0.0, "shot whoosh")
    add(0.0, G.crickets(B[1], r), -24, 0, "noche")
    for k in range(6):
        add(0.3 + 0.5 * k, tick(r, 0.3), -15, 0, "reloj")
    add(B[1] + 0.5, slide(r, 600, 250, 0.3, 0.3), -16, 0, "se apaga")
    add(B[1] + 0.9, pop(r, 900, 0.1, 0.5), -15, 0, "se prende")
    add(B[1] + 1.4, slide(r, 600, 250, 0.3, 0.3), -16, 0, "se apaga")
    add(B[1] + 1.8, pop(r, 900, 0.1, 0.5), -15, 0, "se prende")
    add(B[2] + 0.05, pop(r, 1200, 0.12, 0.6), -12, 0, "ojos del reloj")
    add(B[3], G.bird_chirps(B[5] - B[3], r, density=0.3), -24, 0.3, "pajaros")
    add(B[4] + 0.05, slide(r, 500, 200, 0.6, 0.4), -14, 0, "bajon")
    add(B[5] + 0.1, slide(r, 400, 700, 0.5, 0.25), -18, 0, "tambaleo")
    add(B[5] + 1.0, slide(r, 700, 400, 0.5, 0.25), -18, 0, "tambaleo")
    add(B[6], engine(r, B[7] - B[6], f=40, k=0.8), -18, 0, "coche")
    add(B[6] + 0.6, slide(r, 1200, 700, 0.6, 0.3), -16, 0.3, "derrape")
    add(B[7], G.babble(B[8] - B[7], r, 180, 1.0), -24, 0.3, "amigo habla")
    add(B[8] + 0.05, snore(r, 1.4, 0.4), -12, 0, "ronquido")
    add(B[9] + 0.05, boing(r, 200, 0.4, 0.5), -13, 0, "despierta")
    add(B[10] + 0.1, paper(r, 0.35), -14, 0, "cartel")
    add(B[11], G.applause(B[12] - B[11], r, people=24), -20, 0, "publico")
    add(B[12] + 0.2, ding(r, 2093, 0.5, 1.0), -14, 0, "11 dias")
    add(B[13], G.crickets(B[15] - B[13], r), -22, 0, "grillos")
    add(B[14] + 0.05, pop(r, 1200, 0.12, 0.6), -12, 0, "ojos de la señal")
    add(B[15] + 0.1, G.whoa(r), -14, 0, "hola")
    add(B[16] + 0.1, slide(r, 300, 500, 0.6, 0.3), -17, 0, "duda")
    add(B[17] + 0.05, thud(r, 70, 0.35, 0.8), -11, 0, "enojo")
    add(B[17] + 0.1, G.rattle(1.2, r, density=25), -18, 0, "temblor")
    add(B[18] + 0.9, snore(r, 1.8, 0.45, 85), -12, 0, "ronquido largo")
    add(B[18] + 2.9, snore(r, 1.8, 0.45, 85), -13, 0, "ronquido largo")
    add(B[19] + 0.05, boing(r, 220, 0.4, 0.5), -13, 0, "despierta feliz")
    add(B[20] + 0.1, G.bubbles(1.8, r, 10), -22, 0, "laboratorio")
    add(B[21] + 0.05, pop(r, 1400, 0.12, 0.6), -12, 0, "rata asustada")
    add(B[22] + 0.05, thud(r, 60, 0.4, 0.8), -12, 0, "trofeo")
    add(B[23] + 0.05, thud(r, 50, 0.5, 1.0), -10, 0, "prohibido")
    add(B[24] + 0.5, pop(r, 700, 0.08, 0.6), -12, 0, "click de la luz")
    add(B[24] + 0.6, G.crickets(B[26] - B[24] - 0.6, r), -24, 0, "noche")
    add(B[25] + 0.2, snore(r, 1.6, 0.35), -14, 0, "ronquido")
    add(B[26] + 0.1, G.bubbles(2.0, r, 20), -16, 0, "limpieza")
    for k in range(11):
        add(B[27] + 0.05 + 0.12 * k, tick(r, 0.3), -15, 0, "dias")
    add(B[28] + 0.05, pop(r, 1200, 0.12, 0.6), -12, 0, "señal sonrie")
    add(B[29] + 0.05, G.crickets(1.5, r), -24, 0, "loop noche")
    return out[:, :N], cues


# ------------------------------------------------------------------ mix
def speech_env(words):
    t = np.arange(N) / SR
    on = np.zeros(N, bool)
    for w in words:
        a, b = ns(max(0, w["s"] - 0.08)), ns(w["e"] + 0.15)
        on[a:b] = True
    # smooth to a gain curve (attack 70 ms, release 450 ms)
    g = on.astype(float)
    a, rl = np.exp(-1 / (0.07 * SR)), np.exp(-1 / (0.45 * SR))
    y = np.zeros(N)
    v = 0.0
    for i in range(0, N, 48):  # control rate 1 kHz
        x = g[i]
        v = x + (v - x) * (a if x > v else rl) ** 48
        y[i:i + 48] = v
    return y


def main():
    v, sr = read_wav(VOICE)
    assert sr == SR, sr
    v = st(v)
    v = v[:, :N] if v.shape[1] >= N else np.pad(v, ((0, 0), (0, N - v.shape[1])))
    words = json.load(open(WORDS, encoding="utf-8"))
    Lv = integrated(v)
    print(f"voice {Lv:.2f} LUFS")
    m = music()
    s, cues = sfx()
    # music: -16 LU under the voice while speaking, -9 LU in the gaps, then the house +3 dB
    sp = speech_env(words)
    Lm = integrated(m)
    m *= dbg(Lv - 16 - Lm + 3)
    m *= dbg(7 * (1 - sp))[None, :] * 1.0
    # SFX: normalise to -10 LU under the voice, then the house -6 dB
    Ls = integrated(s)
    s *= dbg(Lv - 10 - Ls - 6)
    mix = v + m + s
    G0 = -15.0 - integrated(mix)
    y = mix * dbg(G0)
    # soft limiter at -1 dBTP
    peak = np.max(np.abs(y))
    ceil = dbg(-1.2)
    if peak > ceil:
        env = np.maximum(np.abs(y).max(axis=0), 1e-9)
        gr = np.minimum(1, ceil / env)
        k = ns(0.004)
        from scipy.ndimage import minimum_filter1d, uniform_filter1d
        gr = uniform_filter1d(minimum_filter1d(gr, k * 2), k)
        y = y * gr[None, :]
    print(f"mix {integrated(y):.2f} LUFS, TP {true_peak(y):.2f} dBTP; music {integrated(m * dbg(G0)):.1f}, sfx {integrated(s * dbg(G0)):.1f}, voice {integrated(v * dbg(G0)):.1f}")
    write_wav(os.path.join(HERE, "mix.wav"), y)
    write_wav(os.path.join(HERE, "music.wav"), m * dbg(G0))
    write_wav(os.path.join(HERE, "sfx.wav"), s * dbg(G0))
    with open(os.path.join(HERE, "cues.md"), "w", encoding="utf-8") as fh:
        fh.write("# Sound cues (time s, what, dB)\n\n")
        for t, w, g in sorted(cues):
            fh.write(f"- {t:6.2f} s (f{int(round(t * FPS))}) {w} {g:+.0f} dB\n")
    print("done", len(cues), "cues")


if __name__ == "__main__":
    main()
