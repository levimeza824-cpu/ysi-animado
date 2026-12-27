import os, sys, json; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H+"/../../../CANAL_BIBLIA/_motor/serie"); from fx import *  # noqa

Mezcla.suave = 1.2
M = Mezcla(H, 113); T = dict(map(tuple, json.load(open(H+"/times.json"))))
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
cama("lluvia", tramos((16,18.9,1),(41.9,44.5,.8),(69.2,71.3,.7),(81.8,87.3,.5)), -31, 5)
cama("bosque", tramos((4.2,6.6,.6),(92.5,101.2,1),(103,115.5,.9)), -30, 10)
cama("mar", tramos((155.1,158.2,1)), -26, 3)
q = lambda f, d, a=0, fi=.01, fo=.25: real(f, a, a+d, fi, fo)
def pico(f, pre=.05):   # empieza justo antes del primer golpe
    y, _ = read_wav(f"{H}/sound/{f}.wav"); y = np.abs(st(y)).max(0); return max(0, float((y > .25*y.max()).argmax()/SR)-pre)
put(q("mordida", .9, pico("mordida")), .02, .5); put(q("diamantes", 2.2, pico("diamantes")), .9, .1)
put(q("canica", .8, pico("canica")), 3.95, .14); put(q("coro", 2.4, .3, .1, .8), 2.4, .1)
put(q("corren", 2.0, 2, .05, .4), 6.6, .2); put(q("diamantes", 3.4, pico("diamantes"), .05, .8), 8.05, .2)
put(q("llaves", 2.0, pico("llaves"), .02, .5), 13.6, .18)
a = fuerte("ascensor"); print("ascensor", a); put(q("ascensor", 3.4, 1, .3, .6), 18.95, .18)
put(q("boveda", 1.9, 0, .05, .5), 25.45, .34)
put(q("canica", .8, pico("canica")), 34.6, .16)
put(q("maletin", 1.0, 0, .01, .2), 35.6, .26)
put(q("corren", 1.6, 9, .05, .4), 45.95, .09); put(q("corren", 2.0, 9, .05, .4), 50.4, .08)
put(q("laca", 1.3, pico("laca"), .01, .2), 53.4, .24); put(q("laca", .8, pico("laca"), .01, .2), 55.9, .2)
put(q("cinta", .9, pico("cinta"), .01, .2), 58.2, .3)
put(q("llaves", 1.3, pico("llaves"), .02, .4), 61.6, .2)
put(q("cajones", 2.3, pico("cajones"), .02, .4), 63.0, .24); put(q("diamantes", 2.2, pico("diamantes"), .05, .6), 65.3, .18); put(q("corren", 1.7, 5, .05, .4), 67.45, .18)
put(q("silbido", 1.5, pico("silbido"), .02, .2), 71.35, .16); put(q("llaves", .8, pico("llaves"), .01, .3), 72.75, .2)
put(q("cajones", 1.6, 5, .02, .4), 80.2, .15)
put(q("freno", 1.9, 0, .1, .5), 81.8, .2); put(q("bolsa", .9, pico("bolsa")), 83.7, .24)
a = pico("buho"); print("buho", a); put(q("buho", 1.9, a, .05, .5), 85.4, .3)
put(q("bolsa", .9, pico("bolsa")), 90.75, .3); a = fuerte("auto"); print("auto", a); put(q("auto", 2.6, max(0, a-.3), .15, 1.2), 91.4, .2)
put(q("botas", 3.1, pico("botas"), .03, .4), 94.7, .24)
put(q("sirena", 3.4, fuerte("sirena")-2, .3, 1), 106.8, .13)
put(q("coro", 3.4, .3, .15, 1), 111.9, .13); put(q("mordida", .9, pico("mordida")), 113.5, .24)
put(q("esposas", 1.2, pico("esposas"), .01, .3), 122.1, .3); put(q("celda", 2.4, pico("celda"), .005, .8), 124.0, .3)
put(q("maletin", 1.0, 0, .01, .2), 134.0, .2)
put(q("llaves", 1.7, pico("llaves"), .02, .5), 141.2, .18); put(q("llaves", 2.5, pico("llaves"), .02, .7), 143.0, .2)
put(q("lima", 1.9, 1, .05, .3), 145.4, .16); put(q("llaves", 2.0, pico("llaves"), .02, .5), 150.3, .14)
put(q("maletin", 1.0, 0, .01, .2), 158.9, .2); put(q("mordida", .9, pico("mordida")), 160.5, .24); put(q("diamantes", 3.0, pico("diamantes"), .05, .8), 165.6, .14)
for t in (15.4, 28.4, 60.0, 65.6, 105.2, 114.6, 135.6, 152.6): M.brillo(t, .05)
M.golpe((0,.45),(8.15,.3),(11.7,.45),(25.6,.5),(47.6,.3),(56.0,.3),(73.6,.45),(85.6,.35),(92.7,.35),(106.9,.35),(111.9,.3),(117.3,.35),(122.0,.5),(132.9,.35),(140.9,.45),(150.2,.3),(152.9,.35),(155.1,.35),(158.3,.35))
M.latidos(43.0,3,.8,.22); M.latidos(47.6,2,.8,.24); M.latidos(83.9,2,.8,.2); M.latidos(118.4,3,.9,.22); M.latidos(141.8,2,.9,.2); M.latidos(150.6,2,.9,.18)
M.guarda()
