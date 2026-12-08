# Demo 2: personajes en movimiento (clips Seedance) + motor (karaoke, brillos) — primeros 20,9 s de "La mujer que tocó el manto".
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "_motor"))
from motion import render
I = lambda n: os.path.join(HERE, "img", n)
V = lambda n: os.path.join(HERE, "vid", n)
raw = json.load(open(os.path.join(HERE, "..", "..", "HIPERREAL", "manto", "voice", "words_scribe.json")))["words"]
words = [{"w": x["text"].replace('"', ""), "s": x["start"], "e": x["end"]} for x in raw if x["type"] == "word" and not x["text"].startswith("[") and x["start"] < 20.6]
TOTAL = 20.9
SH = [
 (0.00, 3.36, {"video": V("1.mp4"), "speed": 1.4, "zoom": 1.05}),
 (3.36, 6.40, {"video": V("2.mp4"), "zoom": 1.06}),
 (6.40, 10.24, {"video": V("3.mp4"), "zoom": 1.05}),
 (10.24, 17.52, {"video": V("4.mp4"), "zoom": 1.08}),
 (17.52, TOTAL, {"img": I("6.png"), "cam": [(1.0, 0.5, 0.45), (1.25, 0.5, 0.38)], "dust": 1.0,
                 "glows": [(0.06, 0.47, 90, (255, 180, 80), 0.4), (0.95, 0.47, 90, (255, 180, 80), 0.4), (0.5, 0.32, 300, (255, 220, 150), 0.08)]}),
]
print(render(SH, words, os.path.join(HERE, "demo_audio.wav"), os.path.join(HERE, "demo_personajes.mp4"), TOTAL))
