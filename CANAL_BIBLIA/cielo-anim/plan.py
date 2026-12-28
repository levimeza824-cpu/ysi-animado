"""Capítulo 9: (plano, segundo de corte, video, línea hablada o None, palabras de esa línea que se ven, segundos a pedir)"""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); L = {l[0]: l for l in json.load(open(H+"/voice/lineas.json"))}
a = lambda k, d=-.08: round(L[k][1]+d, 2); b = lambda k, d=.1: round(L[k][2]+d, 2); W = json.load(open(H+"/voice/words_scribe.json"))["words"]
def w(k, n, d=-.06): return round([x for x in W if x["who"] == k][n]["start"]+d, 2)   # inicio de la palabra n de la línea k
v = lambda f: ("v", f)
P = [(1, 0, "1a", "P1"), (2, w("P1", 5), "t2", None), (3, w("P1", 8), "1b", "P1"), (4, a("P2"), None, None), (5, w("P2", 9), None, "P2"), (6, a("M1"), None, "M1"), (7, a("S1"), None, "S1"), (8, a("T1"), None, "T1"),
 (9, a("S2"), None, "S2"), (10, w("S2", 11), None, "S2"), (11, b("S2", .15), None, None), (12, a("J1", -.05), None, "J1"), (13, a("P3"), None, "P3"), (14, b("P3"), None, None), (15, round(b("P3")+1.7, 2), None, None), (16, a("M2", -.05), None, "M2"),
 (17, a("H1"), None, "H1"), (18, a("T2"), None, "T2"), (19, a("J2"), None, "J2"), (20, a("A1"), None, "A1"), (21, b("A1"), None, None), (22, a("T3"), None, "T3"), (23, a("P4"), "t23", None), (24, w("P4", 5), None, "P4"),
 (25, a("M3", -.35), None, "M3"), (26, a("J3"), None, "J3"), (27, b("J3", .05), None, None), (28, round(b("J3")+1.4, 2), None, None), (29, a("T4", -.05), None, "T4"), (30, a("P5"), None, "P5"), (31, a("A2"), None, "A2"), (32, b("A2", .1), None, None),
 (33, a("E1"), None, "E1"), (34, a("R1"), None, "R1"), (35, a("B1"), None, "B1"), (36, a("P6"), None, "P6"), (37, a("P7"), "t37", None), (56, w("P7", 7), "t56", None), (38, w("P7", 12), None, "P7"), (39, b("P7", .05), None, None),
 (40, a("V1", -.05), None, "V1"), (41, a("P8"), None, "P8"), (42, b("P8", .05), None, None), (43, a("T5", -.05), None, "T5"), (44, b("T5"), None, None), (45, a("J4", -.05), None, "J4"), (47, a("P9"), None, "P9"), (48, a("H2"), None, "H2"),
 (49, a("P10"), None, None), (50, a("P11"), None, "P11"), (57, w("P11", 10), "t57", None), (58, w("P11", 14), "t58", None), (59, w("P11", 19), "t59", None), (52, a("Q1"), None, "Q1"), (53, b("Q1"), None, None), (54, a("P12"), None, None), (55, w("P12", 3), None, "P12")]
S = [(i, t, v(f"vid/{f}.mp4") if f else "", "", "", k) for i, t, f, k in P]; TOT = round(L["P12"][2]+.7, 2)
if __name__ == "__main__":
    T = [[p[0], p[1]] for p in P]+[["end", TOT]]; json.dump(T, open(H+"/times.json", "w")); s = 0
    for (i, x), (_, y), p in zip(T, T[1:], P):
        n = y-x+.44; d = max(4, __import__("math").ceil(n-.3)); s += 0 if p[2] else d; print(f"{i}:{x}+{y-x:.2f}{'*'+p[3] if p[3] else ''}{'' if d == 4 else ' ['+str(d)+'s]'}", end=" | ")
    print("\nsegundos", s, "créditos", s*916, "total", TOT)
