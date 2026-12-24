import os, sys; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); sys.path.insert(0, H+"/../_motor/serie"); from fx import *  # noqa
import json
Mezcla.suave = 1.4
M = Mezcla(H, 61); T = dict(map(tuple, json.load(open(H+"/times.json")))); L = json.load(open(H+"/voice/lineas.json"))
def real(f, a=0, b=None, fi=.01, fo=.06):   # trozo de una grabación real
    y, _ = read_wav(f"{H}/sound/{f}.wav"); y = st(y)[:, ns(a):ns(b) if b else None].copy(); i, o = ns(fi), ns(fo); y[:, :i] *= np.linspace(0, 1, i); y[:, -o:] *= np.linspace(1, 0, o); return y/np.abs(y).max()
def cama(f, pts, lufs):   # grabación larga repetida con cruce suave
    y = real(f, .5, None, 2, 2); n = y.shape[1]; s = n-ns(2); z = np.zeros((2, M.N+n)); k = 0
    while k < M.N: z[:, k:k+n] += y; k += s
    c = uniform_filter1d(curve(M.N, [(0, pts[0][1])]+pts+[(M.T, pts[-1][1])]), ns(1.2), mode="nearest"); M.F += norm_to(z[:, :M.N], lufs, "integrated")*c
# ambientes: patio (fogata real), noche, plaza (multitud real), viento, tormenta del final
cama("fogata", [(0,1),(5.3,1),(6,0),(28.8,0),(30,1),(42,1),(43,.15),(55.2,.15),(56.2,1),(71.5,1),(73,.4),(78,.4),(80.5,.2),(82,0)], -31)
cama("gente", [(0,0),(100.2,0),(101.3,.35),(106.5,.35),(108.3,.8),(110.2,1),(113,.8),(115,.4),(117.2,0),(125.6,0),(126.3,.2),(128.5,.1),(130,0)], -30)
M.viento([(0,.3),(5.5,.4),(9.2,.3),(12.7,0),(24.7,.6),(29.6,.5),(42.2,.2),(58,.4),(75,.4),(80,.7),(88,.7),(92,.4),(100,.5),(117,.3),(131,.4),(140,1),(149,.9),(152,.6)])
M.grillos([(0,.8),(5.3,.6),(6,0),(12.5,0),(24.5,.6),(29.5,1),(42,1),(43,0),(55.6,0),(56.5,1),(71,.5),(72.5,0)])
M.agua([(0,0),(127.4,0),(128,.7),(130.5,.5),(131.5,0),(136.7,0),(137.3,.3),(139.6,.2),(140.5,0)], -36)
# golpes graves y latidos: tensión
M.golpe((0,.5),(1.9,.3),(3.6,.36),(5.5,.3),(9.2,.3),(36.4,.36),(40.9,.42),(58.6,.34),(70.0,.5),(88.0,.4),(104.3,.36),(108.5,.44),(110.9,.44),(133.1,.32),(135.0,.32),(137.0,.32),(140.2,.46))
M.latidos(2.0,2,.8,.3); M.latidos(30.0,3,.9,.26); M.latidos(47.6,2,.9,.28); M.latidos(59.6,3,.9,.32); M.latidos(68.0,2,.8,.32); M.latidos(126.2,2,.85,.3)
M.brillo(9.9,.08); M.brillo(50.4,.07); M.brillo(83.9,.07); M.brillo(117.6,.07); M.brillo(148.0,.07); M.brillo(150.0,.05)
M.madera((36.5,.2),(47.0,.2),f=95); M.tela(81.3,.5,.05)
put = lambda y, t, g: place(M.F, y, t, g)
put(real("cadena", 6.0, 6.8), 105.2, .30); put(real("cadena", 6.9, 8.3), T[50]-.1, .42); put(real("cadena", 5.2, 5.75), T[45]+.9, .2); put(real("cadena", .5, .85), T[51]+.5, .14)
put(real("agua", 1.2, 3.6, .1, .3), T[56]-.05, .32); put(real("agua", 2.4, 3.6, .1, .4), T[57]+.9, .10); put(real("agua", .1, 1.0, .1, .3), T[61]+.3, .14)
put(real("trueno", .1, 4.5, .02, 2), T[64]-.05, .42); put(real("trueno", 5.0, 7.5, .05, 1), 144.0, .16)
# canto de gallo REAL + aleteo a la vez, sin voz encima; la música baja pero no se corta
g0 = next(b for w, a, b in L if w == "N" and 72 < b < 74)+.02; fin = g0+2.2
b = curve(M.N, [(0,1),(g0-.4,1),(g0,.38),(fin-.1,.38),(fin+.7,1),(M.T,1)])
V, _ = read_wav(H+"/voice/voice_full48.wav"); M.F = M.F*b; M.x = M.x*curve(M.N, [(0,1),(g0-.15,1),(g0+.05,.5),(fin-.2,.5),(fin-.02,1),(M.T,1)])
put(real("gallo", 3.85, 6.12, .01, .08), g0, .95)
for t, g in json.load(open(H+"/aleteo.json")): put(real("alas", *((.08,.32) if int(t*10) % 2 else (6.08,6.32)), .008, .06), T[30]-.34+t, g)
M.guarda()
