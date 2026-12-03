"""Crea sound/ del short "la Tierra deja de girar": copia el motor de sonido y lo ata a los planos.
Uso: python make_sound.py   -> sound/mix.wav (voz + musica + efectos, -15 LUFS)"""
import json, os, shutil, subprocess, sys, wave

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
SRC = os.path.join(ROOT, "_kit", "motor_sonido")
scene = json.load(open(os.path.join(ROOT, "canal", "tierra.json"), encoding="utf-8"))
b = [s["start"] for s in scene["shots"]]
with wave.open(os.path.join(HERE, "voice", "voice.wav")) as wv:
    dur = wv.getnframes() / wv.getframerate()


def between(s, a, z, new):
    i = s.index(a); j = s.index(z, i)
    return s[:i] + new + s[j:]


dst = os.path.join(HERE, "sound")
os.makedirs(dst, exist_ok=True)
for f in ("dsp.py", "instruments.py", "sfx_gen.py", "sound.py"):
    shutil.copy(os.path.join(SRC, f), dst)
p = os.path.join(dst, "sound.py")
s = open(p, encoding="utf-8").read()
s = s.replace("FPS, TOTAL = 30, 1890", f"FPS, TOTAL = 30, {round(dur * 30)}")
s = between(s, "SHOT_T = [", "fr = lambda", f"B = {b}\nSHOT_T = B\nSHOT_A = [round(t * 30) for t in SHOT_T]\n")
i = s.index("SECT = ["); j = s.index("]\n", i) + 1
s = s[:i] + """SECT = [
    (0.0, B[2], "hook"), (B[2], B[10], "arcade"), (B[10], B[13], "deadpan"), (B[13], B[15], "bounce"),
    (B[15], B[16], "night"), (B[16], B[17], "bounce"), (B[17], B[18], "night"), (B[18], B[22], "bounce2"),
    (B[22], B[24], "deadpan"), (B[24], 99.0, "warm"),
]""" + s[j:]
s = between(s, "    # stingers", "    ir = make_ir", """    # stingers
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
""")
sfx = """def sfx():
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


"""
s = between(s, "def sfx():", "# ------------------------------------------------------------------ mix", sfx)
open(p, "w", encoding="utf-8").write(s)
res = subprocess.run([sys.executable, "sound.py"], cwd=dst, capture_output=True, text=True)
print(res.stdout.strip().splitlines()[-2:] if res.returncode == 0 else res.stderr[-2500:])
