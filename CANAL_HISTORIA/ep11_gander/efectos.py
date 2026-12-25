import os, sys, json; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H+"/../../CANAL_BIBLIA/_motor/serie"); from fx import *  # noqa
from instruments import fife, pluck, m2f
Mezcla.suave = 1.2
M = Mezcla(H, 111); T = dict(map(tuple, json.load(open(H+"/times.json"))))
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
cama("mar", tramos((39.4,43.3,.8),(112.7,117.7,1)), -30)
cama("cabina", tramos((8.8,14.6,1),(17.3,21.8,.8),(30.7,37,.9),(126.7,140.5,.9)), -31, 20)
cama("lluvia", tramos((45.8,53.5,1),(53.6,56,.6)), -31, 5)
cama("gente", tramos((21.9,27.4,.8),(56.1,58,.6),(65.4,74.9,1),(103,109,.35),(117.8,126.5,.9),(151.3,155.8,.8)), -31, 8)
cama("bus", tramos((60.9,65.3,1)), -28, 12)
M.viento([(0,.6),(4.5,.4),(8.5,0),(14.6,0),(15,.6),(17,0),(27.4,0),(28,1),(30.6,0),(78.6,0),(79.2,.5),(82,0),(151,0),(151.5,.5),(165,0)])
a = fuerte("avion"); r = fuerte("aterriza"); print("pico avión", a, "aterriza", r)
put(real("avion", max(0, a-1.6), a+3.4, .25, 1.6), 0, .55); put(real("avion", max(0, a-2), a+2.2, .6, 1.4), T[52]-.3, .3); put(real("avion", max(0, a-2.4), a+2, .7, 1.4), T[7]+.1, .32)
put(real("aterriza", max(0, r-1.6), r+2.4, .4, 1.3), T[12]-.2, .26); put(real("aterriza", max(0, r-1.2), r+2, .5, 1.2), 7.0, .2)
put(real("puerta", 0, 2.2, .01, .4), T[4]+.1, .5); put(real("puerta", 0, 2, .01, .4), T[26]+1.9, .35); put(real("puerta", 0, 2, .01, .4), T[48]+.1, .3)
put(real("radio", 1, 3.1, .03, .4), T[10]-.45, .16); put(real("radio", 6, 6.7, .02, .3), T[11]-.05, .16)
put(real("bocina", 0, None, .01, .15), T[20]+.15, .36)
put(real("patines", 1, 4.4, .1, .5), T[25]+.1, .5)
p = fuerte("perro"); print("pico perro", p); put(real("perro", max(0, p-.6), p+2.4, .08, .6), 89.95, .42); put(real("perro", max(0, p-.3), p+1.2, .05, .4), 101.0, .2)
b = fuerte("bonobo"); print("pico bonobo", b); put(real("bonobo", max(0, b-.5), b+1.6, .05, .5), 92.45, .3)
put(real("aplauso", 1, 5.4, .3, 1.4), 113.9, .34); put(real("aplauso", 3, 7, .3, 1.3), 144.6, .42)
M.golpe((0,.45),(4.75,.3),(5.4,.35),(6.0,.5),(14.65,.35),(17.25,.4),(21.85,.5),(34.2,.35),(37.0,.4),(49.2,.3),(86.5,.3),(151.3,.45),(155.85,.35),(157.45,.35))
M.latidos(15.3,2,.8,.22); M.latidos(33.2,1,.9,.24); M.latidos(47.6,2,.9,.2); M.latidos(128.6,3,.9,.2)
for t in (21.2,82.1,99.8,113.7,140.7,148.1): M.brillo(t,.07)
# melodía propia, de aire isleño (compás de 6/8): aparece cuando el pueblo ayuda, en la boda y al final
MEL = [(74,1),(78,1),(81,1),(83,2),(81,1),(78,1),(76,1),(74,1),(76,3),(74,1),(78,1),(81,1),(86,2),(83,1),(81,1),(78,1),(76,1),(74,3)]
L6 = sum(d for _, d in MEL)
def tonada(a, b, g, tono=0):
    e = (b-a)/round((b-a)/(L6*.215))/L6; t = a
    while t < b-.2:
        for m, d in MEL:
            if t >= b-.05: break
            place(M.x, st(fife(m2f(m+tono), d*e*.86, .5, M.r)), t, g*.55); place(M.x, st(pluck(m2f(m-12+tono), vel=.6, r=M.r, dur=.9, bright=.5)), t, g); t += d*e
tonada(60.9, 74.9, .075); tonada(75.0, 82.0, .08); tonada(112.8, 117.7, .085); tonada(140.6, 148.0, .085); tonada(165.2, 168.6, .075)
M.guarda()
