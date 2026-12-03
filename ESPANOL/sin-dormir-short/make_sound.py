"""Crea sound/ del short "11 días sin dormir": copia el motor de sonido y lo ata a los planos.
Uso: python make_sound.py   -> sound/mix.wav (voz + musica + efectos, -15 LUFS)"""
import json, os, shutil, subprocess, sys, wave

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
SRC = os.path.join(ROOT, "_kit", "motor_sonido")
scene = json.load(open(os.path.join(ROOT, "canal", "sueno.json"), encoding="utf-8"))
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
    (0.0, B[3], "hook"), (B[3], B[7], "bounce"), (B[7], B[10], "deadpan"), (B[10], B[13], "arcade"),
    (B[13], B[18], "night"), (B[18], B[20], "warm"), (B[20], B[24], "deadpan"), (B[24], 99.0, "warm"),
]""" + s[j:]
s = between(s, "    # stingers", "    ir = make_ir", """    # stingers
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
""")
sfx = """def sfx():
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


"""
s = between(s, "def sfx():", "# ------------------------------------------------------------------ mix", sfx)
open(p, "w", encoding="utf-8").write(s)
res = subprocess.run([sys.executable, "sound.py"], cwd=dst, capture_output=True, text=True)
print(res.stdout.strip().splitlines()[-2:] if res.returncode == 0 else res.stderr[-2500:])
