import os, sys; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); sys.path.insert(0, H+"/../_motor/serie"); from fx import *  # noqa
import json
Mezcla.suave = 1.4
M = Mezcla(H, 31); T = dict(map(tuple, json.load(open(H+"/times.json"))))
def real(f, a=0, b=None, fi=.01, fo=.06):   # trozo de una grabación real
    y, _ = read_wav(f"{H}/sound/{f}.wav"); y = st(y)[:, ns(a):ns(b) if b else None].copy(); i, o = ns(fi), ns(fo); y[:, :i] *= np.linspace(0, 1, i); y[:, -o:] *= np.linspace(1, 0, o); return y/np.abs(y).max()
def cama(f, pts, lufs):
    y = real(f, .5, None, 2, 2); n = y.shape[1]; s = n-ns(2); z = np.zeros((2, M.N+n)); k = 0
    while k < M.N: z[:, k:k+n] += y; k += s
    c = uniform_filter1d(curve(M.N, [(0, pts[0][1])]+pts+[(M.T, pts[-1][1])]), ns(1.2), mode="nearest"); M.F += norm_to(z[:, :M.N], lufs, "integrated")*c
put = lambda y, t, g: place(M.F, y, t, g)
# ambientes: mercado (se calla cuando Jesús vuelca las mesas), noche, fuego
cama("mercado", [(0,.8),(5.2,.7),(6,.1),(11.6,.1),(12.4,1),(24,.9),(33,.8),(34,.25),(37.8,.3),(38.6,.9),(46,.8),(47.4,.35),(49.8,.8),(57.5,.8),(58.4,.2),(62.6,.15),(64,0),(74.8,.1),(76,.35),(80,.3),(87.2,.35),(93,.2),(99,.1),(101.8,0),(103,.6),(107.3,.5),(112.6,.3),(120.5,.2),(121.5,0),(130.6,.15),(144.8,.15),(151.4,.1),(152.4,.5),(158.2,.4),(159.2,0)], -31)
M.grillos([(0,0),(5.7,0),(6.2,1),(11.6,1),(12,0),(120.9,0),(121.4,1),(130.2,1),(130.8,0),(158.7,0),(159.2,1),(163.6,.8),(164.4,.5),(171.8,.4)])
M.viento([(0,.15),(5.7,.6),(11.7,.5),(12.2,.12),(62.8,.3),(68,.15),(120.9,.6),(130.2,.5),(130.8,.12),(158.7,.6),(171.8,.4)])
M.golpe((0,.5),(2.88,.32),(47.85,.35),(49.95,.5),(53.4,.5),(91.3,.35),(99.4,.42),(158.75,.42),(164.0,.42))
M.latidos(97.1,2,1.0,.24); M.latidos(160.6,2,.95,.26)
# mesas, monedas y palomas: grabaciones reales
put(real("mesa", .3, 3.6, .01, .5), .05, .55); put(real("mesa", .3, 3.6, .01, .5), T[17]+.1, .6); put(real("mesa", .3, 3.6, .01, .5), T[19]+.1, .62)
put(real("monedas", .4, 3.0, .01, .6), .25, .36); put(real("monedas", 3.4, 5.0, .01, .4), T[2]+.05, .3); put(real("monedas", .4, 3.0, .01, .6), T[17]+.4, .42); put(real("monedas", 5.0, 8.1, .01, .6), T[19]+.4, .42); put(real("monedas", 3.4, 5.0, .01, .4), T[21]+.2, .28)
put(real("monedas", 5.0, 6.6, .01, .4), T[42]+.9, .16); put(real("monedas", 3.4, 4.6, .01, .4), T[10]+.5, .14); put(real("monedas", .4, 3.0, .02, .7), T[54]+.15, .4); put(real("monedas", 5.0, 8.1, .02, .7), T[72]+.1, .3)
put(real("dos", 0, None, .005, .3), T[56]+1.05, .5)
put(real("alas", 1.0, 5.4, .1, 1.0), T[20]-.25, .6); put(real("alas", 24.2, 27.0, .1, .8), T[45]+1.0, .22); put(real("alas", 1.0, 4.0, .2, 1.0), T[67]+.9, .22); put(real("alas", 6.6, 9.4, .1, .8), .3, .22)
put(real("palomas", .2, 4.6, .15, .5), T[44]-.1, .26); put(real("palomas", 3.0, 6.5, .2, .6), T[63]+.6, .18)
for t in (T[25]+.5, T[26]+.3, T[56]+1.5, T[60]+.1, T[67]+3.0): M.brillo(t, .06)
M.guarda()
