import os, sys, json; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H+"/../../CANAL_BIBLIA/_motor/serie"); from fx import *  # noqa

Mezcla.suave = 1.2
M = Mezcla(H, 112); T = dict(map(tuple, json.load(open(H+"/times.json"))))
def real(f, a=0, b=None, fi=.01, fo=.06):   # trozo de una grabación real
    y, _ = read_wav(f"{H}/sound/{f}.wav"); y = st(y)[:, ns(a):ns(b) if b else None].copy(); i, o = ns(fi), ns(fo); y[:, :i] *= np.linspace(0, 1, i); y[:, -o:] *= np.linspace(1, 0, o); return y/np.abs(y).max()
def cama(f, pts, lufs, a=.5):
    y = real(f, a, None, 1.5, 1.5); n = y.shape[1]; s = n-ns(1.5); z = np.zeros((2, M.N+n)); k = 0
    while k < M.N: z[:, k:k+n] += y; k += s
    c = uniform_filter1d(curve(M.N, [(0, pts[0][1])]+pts+[(M.T, pts[-1][1])]), ns(1.2), mode="nearest"); M.F += norm_to(z[:, :M.N], lufs, "integrated")*c
def fuerte(f):   # segundo más fuerte de la grabación
    y, _ = read_wav(f"{H}/sound/{f}.wav"); return float(uniform_filter1d(np.abs(st(y)).max(0), ns(.3)).argmax()/SR)
put = lambda y, t, g: place(M.F, y, t, g)
def tramos(*p, base=0):   # [(a, b, nivel)] -> puntos de una cama
    o = [(0, base)]
    for a, b, v in p: o += [(max(0, a-.3), base), (a+.3, v), (b-.3, v), (b+.3, base)]
    return sorted(o)
cama("mar", tramos((52.7,57.9,1)), -24, 3)
cama("gotas", tramos((45.1,48.1,1),(89.4,91.4,1),(94.7,96,.6)), -33, 3)
cama("viento", tramos((0,4,.8),(4.1,7.5,.7),(16.6,17.7,.6),(21.8,23.9,.9),(84.8,89.4,.8),(98.3,107.3,.9),(152,153.2,0)), -33, 10)
cama("impresora", tramos((80.6,83.2,.8),(122.0,128.3,.7)), -33, 1)
M.trueno((53.6,.3),(56.4,.28), d=2.6)
put(real("toque", 0, 1.2, .005, .2), .05, .42); put(real("timbre", 0, 1.7, .01, .3), 1.35, .11); put(real("toque", 0, 1.2, .005, .2), 5.05, .16)
M.madera((7.55,.32),(17.95,.18)); M.madera((8.0,.2), f=95)
p = real("pasos", 0, 3.4, .01, .4); put(p, 8.6, .22); put(p, 37.85, .2); put(p, 48.3, .26); put(p, 122.2, .2); put(p, 128.4, .2); put(p[:, :ns(2.4)], 138.6, .13); put(p, 91.7, .15)
put(real("esposas", 1.4, 3.7, .02, .3), 39.35, .22)
put(real("cinta", 0, 1.7, .02, .2), 45.15, .24)
put(real("cuchilla", .1, .9, .005, .15), 58.15, .4); put(real("cuchilla", 1.1, 2, .005, .15), 59.4, .4); put(real("cuchilla", .1, .9, .005, .15), 155.8, .3)
put(real("marco", 0, None, .003, .1), 53.0, .3); put(real("marco", 0, None, .003, .1), 60.4, .22); put(real("marco", 0, None, .003, .1), 148.6, .3)
put(real("metal", 0, 1.4, .02, .3), 66.4, .16); put(real("metal", 2, 3.2, .01, .4), 70.2, .2)
a = fuerte("auto"); print("auto", a); put(real("auto", max(0, a-.6), a+3.2, .1, 1.2), 85.9, .32); put(real("auto", max(0, a-.2), a+1.2, .1, .6), 16.6, .2); put(real("auto", max(0, a-.4), a+2.6, .1, 1), 104.6, .22)
M.monedas(107.6, 26, 3.8, .07)
for t in (13.6, 14.5, 15.4): M.brillo(t, .05)
for t in (61.8, 109.2, 153.9): M.brillo(t, .06)
M.golpe((0,.45),(3.1,.35),(10.9,.5),(17.8,.4),(36.7,.35),(43.9,.4),(52.6,.35),(84.8,.4),(101.1,.35),(119.3,.35),(137.1,.45),(148.6,.35),(151.3,.35),(153.4,.35),(155.7,.35))
M.latidos(20.0,2,.8,.24); M.latidos(35.2,3,.85,.2); M.latidos(83.0,2,.8,.22); M.latidos(120.0,2,.9,.22); M.latidos(135.0,3,.9,.22); M.latidos(142.2,2,.9,.18)
M.guarda()
