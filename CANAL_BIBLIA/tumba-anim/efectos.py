import os, sys; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); sys.path.insert(0, H+"/../_motor/serie"); from fx import *  # noqa
import json
Mezcla.suave = 1.4
M = Mezcla(H, 81); T = {str(a): b for a, b in json.load(open(H+"/times.json"))}; T = {int(k) if k.isdigit() else k: v for k, v in T.items()}; SPL = .78   # segundo del plano 51 en que Pedro toca el agua
def real(f, a=0, b=None, fi=.01, fo=.06):   # trozo de una grabación real
    y, _ = read_wav(f"{H}/sound/{f}.wav"); y = st(y)[:, ns(a):ns(b) if b else None].copy(); i, o = ns(fi), ns(fo); y[:, :i] *= np.linspace(0, 1, i); y[:, -o:] *= np.linspace(1, 0, o); return y/np.abs(y).max()
def cama(f, pts, lufs):
    y = real(f, .5, None, 2, 2); n = y.shape[1]; s = n-ns(2); z = np.zeros((2, M.N+n)); k = 0
    while k < M.N: z[:, k:k+n] += y; k += s
    c = uniform_filter1d(curve(M.N, [(0, pts[0][1])]+pts+[(M.T, pts[-1][1])]), ns(1.2), mode="nearest"); M.F += norm_to(z[:, :M.N], lufs, "integrated")*c
def picos(f, n, sep=.35):   # segundos de los n golpes más fuertes de la grabación
    y, _ = read_wav(f"{H}/sound/{f}.wav"); e = np.abs(st(y)).max(0); P = []
    e = e.copy()
    for _ in range(n): i = int(e.argmax()); P.append(i/SR); e[max(0, i-ns(sep)):i+ns(sep)] = 0
    return P
put = lambda y, t, g: place(M.F, y, t, g)
cama("pajaros", [(0,.3),(8.5,.3),(14.4,0),(27.0,0),(28.5,.6),(32.3,.2),(36.8,0),(40.0,.9),(66.5,.7),(67.8,0),(150.0,0),(150.8,.7),(154.7,.5)], -33)
cama("orilla", [(8.3,0),(9.2,.6),(13.5,.5),(14.6,0),(86.8,0),(88.0,1),(108.0,.8),(121.0,.7),(122.6,.2),(125.8,.2),(126.6,.9),(138.0,.7),(144.6,.3),(145.2,0)], -29)
cama("fuego", [(8.4,0),(8.9,1),(14.2,1),(14.7,0),(67.4,0),(68.2,.3),(86.5,.3),(87.2,0),(104.6,0),(105.2,.8),(109.6,.7),(110.2,1),(112,.7),(121.0,.8),(121.5,1.2),(126.0,1.2),(128.6,.4),(132.0,.2),(136.2,.6),(138.0,0)], -31)
M.golpe((0,.5),(6.0,.3),(16.85,.5),(20.7,.5),(23.9,.35),(60.8,.4),(71.2,.4),(94.8,.4),(126.1,.3),(144.9,.4),(148.05,.45))
M.latidos(11.2,2,.9,.24); M.latidos(74.6,2,.9,.24); M.latidos(110.2,2,.9,.24)
for t in (20.9,57.5,61.0,71.4,84.6,126.3,133.6,151.0): M.brillo(t,.07)
# sonidos reales: el temblor y la piedra (protagonistas), monedas, puerta, agua, remos
put(real("terremoto", 4, 10.2, .25, 1.6), T[9]-.1, .62); put(real("terremoto", 11, 13.5, .2, 1.2), 0, .4)
put(real("piedra", 0, 3.6, .04, .6), .05, .55); put(real("piedra", 0, 4.2, .04, .9), T[12]-.25, .62)
put(real("bolsa", 0, None, .01, .2), T[4]+.05, .4); put(real("bolsa", 0, None, .01, .2), T[17]-.05, .45)
put(real("puerta", 0, None, .01, .2), T[34]+.35, .5)
put(real("remo", 3, 6.2, .3, .6), T[43], .35); put(real("remo", 12, 13.8, .2, .4), T[44]+.05, .25)
sp = picos("salto", 1)[0]; print("salto", sp)
put(real("salto", max(0, sp-.25), sp+1.7, .03, .7), T[51]+SPL-min(.25, sp), .75); put(real("salto", max(0, sp-.05), sp+1.0, .02, .5), T[47]+.05, .45)
put(real("salto", sp, sp+.9, .02, .5), T[68]+.2, .2)
# la música baja (sin cortarse) para que se oigan el temblor y el salto
b = curve(M.N, [(0,1),(18.6,1),(18.85,.55),(20.5,.55),(20.8,1),(M.T,1)]); M.x = M.x*b
M.guarda()
