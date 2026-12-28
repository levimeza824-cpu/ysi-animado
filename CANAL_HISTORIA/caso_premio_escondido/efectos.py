import os, sys, json; H = os.path.dirname(os.path.abspath(__file__)); D = os.environ.get("DEST", H); sys.path.insert(0, H); sys.path.insert(0, H+"/../../CANAL_BIBLIA/_motor/serie"); from fx import *  # noqa
import boton
Mezcla.suave = 1.2
M = Mezcla(D, 117); T = dict(map(tuple, json.load(open(H+"/times.json"))))
def real(f, a=0, b=None, fi=.01, fo=.06):
    y, _ = read_wav(f"{H}/sound/{f}.wav"); y = st(y)[:, ns(a):ns(b) if b else None].copy(); i, o = ns(fi), ns(fo); y[:, :i] *= np.linspace(0, 1, i); y[:, -o:] *= np.linspace(1, 0, o); return y/np.abs(y).max()
def cama(f, pts, lufs, a=.5):
    y = real(f, a, None, 1.5, 1.5); n = y.shape[1]; s = n-ns(1.5); z = np.zeros((2, M.N+n)); k = 0
    while k < M.N: z[:, k:k+n] += y; k += s
    c = uniform_filter1d(curve(M.N, [(0, pts[0][1])]+pts+[(M.T, pts[-1][1])]), ns(.8), mode="nearest"); M.F += norm_to(z[:, :M.N], lufs, "integrated")*c
put = lambda y, t, g: place(M.F, y, t, g)
def pico(f, pre=.05):
    y, _ = read_wav(f"{H}/sound/{f}.wav"); y = np.abs(st(y)).max(0); return max(0, float((y > .25*y.max()).argmax()/SR)-pre)
q = lambda f, d, a=0, fi=.01, fo=.25: real(f, a, a+d, fi, fo)
def tramos(*p):
    o = [(0, 0)]
    for a, b, v in p: o += [(max(0, a-.3), 0), (a+.3, v), (b-.3, v), (b+.3, 0)]
    return sorted(o)
cama("lluvia", tramos((57.4, 68.3, .8), (68.3, 70.2, 1.3)), -29, 2)
M.viento([(148, 0), (148.5, 1), (155, .6)], -36); M.grillos([(0, .8), (12.4, .8), (12.9, 0), (144, 0), (144.5, .8), (148, .8), (148.5, 0)], -48)
p = pico("papeles")
put(q("papeles", 2.6, p, .02, .6), .0, .2); put(q("papeles", 1.0, p+1, .02, .3), 3.6, .16); put(q("papeles", 2.4, p, .02, .6), 5.4, .22)
put(q("fiesta", 3.6, 2, .1, 1), 12.7, .11); M.brillo(13.1, .05)
M.monedas(21.6, 16, 2.6, .07); put(q("papeles", 2.6, p, .05, .8), 21.7, .15)
put(q("sobre", .9, 0), 48.45, .42); put(q("sobre", .8, 0), 49.7, .32); M.brillo(48.5, .05)
b = boton.campana(); c0 = json.load(open((D if D != H else H)+"/cfg.json"))["boton_medio"][0]; put(st(b), c0, .42)
put(q("lapicero", 1.0, pico("lapicero"), .01, .2), 57.25, .3)
put(q("trueno", 3.6, pico("trueno"), .02, 2), 62.9, .16)
put(q("ascensor", 2.0, pico("ascensor"), .05, .5), 70.05, .14); M.brillo(71.2, .04)
put(q("papeles", 1.2, p, .02, .3), 72.1, .16)
put(q("taza", 1.8, pico("taza", .01), .002, .6), T[30]+.12, .62)
put(q("telefono", .8, pico("telefono"), .005, .2), 77.62, .3)
put(q("publico", 2.2, pico("publico"), .05, .8), 105.0, .14)
put(q("papeles", 1.4, p, .02, .4), 107.6, .18)
put(q("martillo", 1.2, pico("martillo", .01), .002, .3), 109.5, .6)
put(q("publico", 2.4, pico("publico"), .05, .9), 125.5, .17)
put(q("martillo", .9, pico("martillo", .01), .002, .3), 128.35, .5)
put(q("campana", 5.5, pico("campana"), .01, 2), 148.2, .2)
put(st(boton.campana()[ns(1.68):]), 152.2, .3)
for t in (11.3, 32.3, 133, 144.4): M.brillo(t, .05)
M.golpe((0,.45),(9.45,.45),(27.9,.35),(45.4,.35),(62.2,.3),(72.1,.3),(85.7,.45),(90.4,.35),(93.5,.35),(101.6,.35),(114.6,.35),(121.9,.4),(125.8,.5),(128.7,.4),(148.3,.45))
M.latidos(33.4,2,.9,.2); M.latidos(63.6,2,.9,.22); M.latidos(75.0,2,.9,.24); M.latidos(83.6,2,.9,.24); M.latidos(122.4,3,.95,.22)
M.guarda()
