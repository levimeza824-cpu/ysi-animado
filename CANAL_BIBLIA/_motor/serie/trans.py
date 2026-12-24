"""Guarda en cada capítulo las transcripciones que devolvió el sandbox (se leen del registro de la sesión, sin copiarlas a mano).
<cap>_<voz>.mp3 palabras… -> <cap>-anim/voice/<voz>_w.txt ;  <cap>_<id>.mp4 palabras… -> <cap>-anim/clip_w.txt"""
import re, os, glob, json
M = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."); L = max(glob.glob("/root/.claude/projects/-home-user/*.jsonl"), key=os.path.getmtime); V, C = {}, {}
for ln in open(L):
    if "@0.00-" not in ln or '"tool_result"' not in ln: continue
    for m in re.finditer(r'(judas|cena|pilato|cruz|tumba)_(\w+)\.(mp3|mp4) ((?:[^\s@\\"{}]+@[\d.]+-[\d.]+ ?)+)', ln):
        c, v, e, w = m.groups(); w = re.sub(r"(-\d+\.\d\d)\D.*$", r"\1", w.strip()) if False else w.strip(); (V if e == "mp3" else C)[c, v] = w
for (c, v), w in V.items():
    if not os.path.exists(f"{M}/{c}-anim/voice/{v}_w.txt"): open(f"{M}/{c}-anim/voice/{v}_w.txt", "w").write(w+"\n")
for c in {k[0] for k in C}: open(f"{M}/{c}-anim/clip_w.txt", "w").write("".join(f"{v}.mp4 {w}\n" for (d, v), w in C.items() if d == c))
print(len(V), "voces", len(C), "clips", sorted(C))
