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
FPS, TOTAL = 30, 1880
DUR = TOTAL / FPS
N = ns(DUR)
F = I.m2f

# ------------------------------------------------------------------ picture timeline (mirrors story.ts)
B = [0.0, 1.84, 4.08, 8.31, 9.75, 10.68, 11.49, 12.27, 17.32, 20.25, 22.74, 25.17, 28.02, 29.35, 30.98, 32.95, 34.99, 37.67, 40.33, 42.72, 45.0, 48.19, 51.2, 53.07, 55.02, 58.26, 61.48]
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
    (0.0, B[2], "hook"), (B[2], B[10], "arcade"), (B[10], B[13], "deadpan"), (B[13], B[15], "bounce"),
    (B[15], B[16], "night"), (B[16], B[17], "bounce"), (B[17], B[18], "night"), (B[18], B[22], "bounce2"),
    (B[22], B[24], "deadpan"), (B[24], 99.0, "warm"),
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
    low(B[1] + 0.05, [36, 43, 48])                  # the Earth brakes
    rise(B[2] + 0.05, [72, 76, 79, 84, 88])         # you fly off
    low(B[9] + 0.1, [38, 45, 50])                   # the wave
    rise(B[12] + 0.05, [72, 76, 79, 84])            # 365 days
    rise(B[20] + 0.05, [77, 81, 84, 89])            # giant continent
    low(B[22] + 0.1, [36, 43, 48])                  # beach without sea
    rise(B[25] + 0.05, [72, 76, 79, 84, 88, 91])    # 1.670 km/h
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
    r = rng(31)
    out = np.zeros((2, N + ns(3)))
    cues = []

    def add(t, x, g_db=0.0, p=0.0, what=""):
        x = np.asarray(x)
        place(out, x if x.ndim == 2 else pan(x, p), t, dbg(g_db))
        cues.append((t, what, g_db))

    for t in SHOT_T[1:]:
        add(t - 0.22, G.whoosh(0.6, r, peak=0.22, f_lo=300, f_hi=2600, tail=0.2), -16, 0.0, "shot whoosh")
    add(0.0, G.water_bed(B[1], r, close=0.6), -22, 0, "beach waves")
    add(0.0, G.bird_chirps(B[1], r, density=0.25), -26, 0.3, "gulls")
    add(B[1] + 0.05, slide(r, 900, 180, 0.9, 0.6), -10, 0, "brake screech")
    add(B[1] + 0.9, thud(r, 60, 0.4, 0.9), -10, 0, "brake hit")
    add(B[2] + 0.1, G.whoosh(1.2, r, peak=0.4, f_lo=200, f_hi=3000, tail=0.4), -9, 0.4, "fly off")
    add(B[2] + 0.1, boing(r, 160, 0.5, 0.6), -14, 0, "launch")
    add(B[3] + 0.05, G.creak(1.2, r), -14, 0, "ground groans")
    add(B[4] + 0.05, G.whoa(r), -12, 0, "whoa")
    add(B[5], G.breeze(B[7] - B[5], r, level=1.0, gust=0.4, bright=1500), -16, 0, "wind")
    add(B[6] + 0.05, G.splash_big(r), -12, 0, "sea")
    add(B[7], G.breeze(B[8] - B[7], r, level=1.0, gust=0.5, bright=1800), -15, 0, "storm wind")
    for k in range(3):
        add(B[7] + 0.6 + 0.25 * k, G.whoosh(0.5, r, peak=0.2), -14, -0.4 + 0.4 * k, "people fly")
    add(B[8] + 0.1, G.whoosh(2.2, r, peak=1.1, f_lo=250, f_hi=3200, tail=0.5), -11, -0.5, "pass the plane")
    add(B[9] + 0.05, G.water_bed(B[10] - B[9], r, close=1.0, slosh_rate=1.6), -12, 0, "wave roar")
    add(B[9] + 0.3, thud(r, 55, 0.5, 1.0), -11, 0, "wave hit")
    add(B[10] + 0.1, slide(r, 500, 220, 1.6, 0.35), -17, 0, "slow down")
    for k in range(5):
        add(B[11] + 0.2 + 0.5 * k, tick(r, 0.3), -15, 0, "clock tick")
    add(B[12] + 0.05, G.whoosh(0.5, r, peak=0.15, f_lo=1200, f_hi=5000), -14, 0, "pages")
    add(B[12] + 0.3, ding(r, 2093, 0.5, 1.0), -14, 0, "365")
    add(B[13] + 0.2, slide(r, 300, 900, 1.2, 0.35), -17, 0, "sun rises")
    add(B[14], G.breeze(B[15] - B[14], r, level=0.5, bright=700), -24, 0, "hot air")
    add(B[15], G.crickets(B[16] - B[15], r), -22, 0, "night crickets")
    add(B[16] + 1.0, slide(r, 700, 200, 0.7, 0.4), -14, 0, "ice cream melts")
    add(B[16] + 1.3, boing(r, 200, 0.4, 0.5), -15, 0, "hop")
    add(B[17], G.breeze(B[18] - B[17], r, level=1.0, bright=1400), -17, 0, "freezing wind")
    add(B[17] + 0.1, G.rattle(1.8, r, density=25), -18, 0, "teeth chatter")
    add(B[18] + 0.1, pop(r, 900, 0.1, 0.5), -14, 0, "side eye")
    add(B[19] + 0.1, G.water_bed(B[20] - B[19], r, close=0.7, slosh_rate=1.2), -18, 0, "water moves")
    add(B[20] + 0.1, thud(r, 60, 0.4, 0.8), -12, 0, "continent")
    add(B[21] + 0.1, G.bubbles(1.5, r, 18), -18, 0, "oceans")
    add(B[22] + 0.1, slide(r, 800, 250, 0.7, 0.4), -14, 0, "no sea")
    add(B[22] + 0.9, G.breeze(B[24] - B[22] - 0.9, r, level=0.4, bright=600), -24, 0, "empty wind")
    add(B[24] + 0.1, pop(r, 1000, 0.12, 0.5), -14, 0, "sweat")
    add(B[25] + 0.1, ding(r, 2349, 0.5, 1.0), -12, 0, "number")
    add(B[25] + 0.1, thud(r, 60, 0.4, 0.8), -12, 0, "number hit")
    add(B[26] + 0.3, boing(r, 220, 0.4, 0.5), -14, 0, "hop")
    add(B[26], G.water_bed(3.0, r, close=0.6), -22, 0, "beach again")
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
