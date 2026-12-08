import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "_motor"))
from motion import render
I = lambda n: os.path.join(HERE, "img", n)
raw = json.load(open(os.path.join(HERE, "..", "..", "HIPERREAL", "manto", "voice", "words_scribe.json")))["words"]
words = [{"w": x["text"].replace('"', ""), "s": x["start"], "e": x["end"]} for x in raw if x["type"] == "word" and not x["text"].startswith("[") and x["start"] < 20.6]
TOTAL = 20.9
SH = [
 (0.00, 3.36, {"img": I("1.png"), "cam": [(1.0, 0.5, 0.45), (1.22, 0.35, 0.62)], "dust": 0.8,
               "layers": [{"img": I("7c.png"), "h": 700, "x0": 0.55, "x1": 0.40, "y0": 1.22, "depth": 1.8}]}),
 (3.36, 6.40, {"img": I("2.png"), "cam": [(1.35, 0.45, 0.28), (1.35, 0.45, 0.70)], "glows": [(0.55, 0.22, 260, (255, 190, 120), 0.15)]}),
 (6.40, 10.24, {"img": I("3.png"), "cam": [(1.0, 0.5, 0.5), (1.14, 0.62, 0.58)], "dust": 0.7, "glows": [(0.25, 0.43, 120, (255, 170, 90), 0.2)],
                "layers": [{"img": I("4.png"), "h": 900, "x0": 0.64, "y0": 0.90, "depth": 1.15}]}),
 (10.24, 14.24, {"img": I("5.png"), "cam": [(1.25, 0.45, 0.75), (1.0, 0.5, 0.6)], "glows": [(0.26, 0.86, 140, (255, 160, 70), 0.35)]}),
 (14.24, 17.52, {"img": I("2.png"), "cam": [(1.2, 0.5, 0.35), (1.55, 0.42, 0.26)], "glows": [(0.55, 0.22, 260, (255, 190, 120), 0.15)]}),
 (17.52, TOTAL, {"img": I("6.png"), "cam": [(1.0, 0.5, 0.45), (1.25, 0.5, 0.38)], "dust": 1.0,
                 "glows": [(0.06, 0.47, 90, (255, 180, 80), 0.4), (0.95, 0.47, 90, (255, 180, 80), 0.4), (0.5, 0.32, 300, (255, 220, 150), 0.08)]}),
]
print(render(SH, words, os.path.join(HERE, "demo_audio.wav"), os.path.join(HERE, "demo_movimiento.mp4"), TOTAL))
