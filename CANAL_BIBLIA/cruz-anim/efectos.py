import os, sys; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); sys.path.insert(0, H+"/../_motor/serie"); from fx import *  # noqa
import json
Mezcla.suave = 1.4
M = Mezcla(H, 71); T = {str(a): b for a, b in json.load(open(H+"/times.json"))}; T = {int(k) if k.isdigit() else k: v for k, v in T.items()}; L = json.load(open(H+"/voice/lineas.json"))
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
cama("gente", [(0,.9),(6,.7),(7,0),(13.6,0),(14.5,.5),(18.4,.4),(19.0,.1),(21.4,.5),(25.0,.5),(33.0,1),(35.5,.4),(38.0,.8),(47.0,1),(52.0,.6),(54.0,1),(61.0,.8),(63.0,.2),(64.0,0),(82.2,0),(83.2,.3),(86.2,.2),(88.2,0),(93.7,.5),(96.2,.5),(98.2,0),(132.77,0),(133.77,.4),(136.57,.2),(137.27,0)], -30)
cama("viento", [(0,.4),(6,.8),(8.3,0),(37.0,.1),(61.0,.3),(62.5,1),(81.2,.9),(93.2,.8),(97.2,1),(106.2,1),(114.77,.7),(117.77,.5),(122.77,.3),(123.77,0),(158.77,0),(160.77,.5),(163.77,.5),(168.77,.3)], -31)
M.golpe((0,.5),(6.3,.45),(13.9,.3),(27.9,.34),(37.75,.5),(53.4,.5),(73.0,.45),(93.7,.5),(106.9,.5),(131.17,.45),(137.37,.45),(160.17,.34),(162.77,.5))
M.latidos(17.0,2,.8,.3); M.latidos(35.6,2,1.0,.24); M.latidos(62.9,2,.75,.32); M.latidos(100.0,2,1.0,.24); M.latidos(115.77,2,.9,.26)
M.brillo(74.4,.07); M.brillo(91.7,.07); M.brillo(117.67,.07); M.brillo(133.57,.07); M.brillo(165.97,.07)
# truenos, terremoto, tela, madera: grabaciones reales
tp = picos("trueno", 1)[0]
put(real("trueno", tp-.15, tp+4, .05, 2), .15, .5); put(real("trueno", tp-.15, tp+3.2, .05, 1.8), T[4]-.1, .4); put(real("trueno", tp-.15, tp+4.5, .05, 2.5), T[42]+.1, .5); put(real("trueno", tp-.15, tp+3, .05, 2), T[49], .5)
put(real("terremoto", 6, 12.2, .3, 1.4), T[49]-.15, .6); put(real("terremoto", 8, 11.2, .3, 1.5), T[5]+.1, .22); put(real("terremoto", 12, 14.6, .3, 1), T[71]-.1, .4)
put(real("tela", 2.85, 4.9, .03, .1), T[58]+.1, .5)
for i, a, d, g in ((2, 1, 2.0, .16), (19, 3, 3.6, .3), (26, 6, 3.4, .16), (63, 9, 2.6, .24)): put(real("arrastre", a, a+d, .15, .4), T[i]+.05, g)
mp = sorted(picos("madero", 6, 1.2))
for (i, dt, g), p in zip(((18, .5, .55), (24, .55, .55), (33, .3, .4), (60, .7, .5), (64, .3, .22)), mp): put(real("madero", max(0, p-.05), p+.7, .01, .3), T[i]+dt, g)
put(real("llanto", 1.0, 4.2, .2, .6), T[11]+.1, .16); put(real("llanto", 6.0, 9.0, .2, .6), T[22]+.1, .15); put(real("llanto", 9.5, 11.7, .2, .6), T[35], .12)
# sonidos protagonistas, solos (sin voz encima): 3 latigazos y 3 martillazos reales; la música baja pero no se corta
AZ = [19.15, 19.95, 20.75]; MA = [64.95, 65.6, 66.35]
b = curve(M.N, [(0,1),(18.75,1),(18.95,.4),(21.2,.4),(21.7,1),(64.3,1),(64.6,.35),(69.2,.35),(69.7,1),(M.T,1)]); M.F = M.F*b
M.x = M.x*curve(M.N, [(0,1),(18.9,1),(19.05,.5),(21.05,.5),(21.2,1),(64.4,1),(64.6,.45),(69.25,.45),(69.38,1),(M.T,1)])
lp_ = sorted(picos("latigo", 3)); hp = sorted(picos("martillo", 6, .6))[-3:]; print("picos", lp_, hp)
for t, p in zip(AZ, lp_): put(real("latigo", max(0, p-.2), p+.5, .01, .15), t-.2, .75)
for t, p in zip(MA, hp): put(real("martillo", p-.04, p+.42, .004, .15), t-.04, .8)
# voces de dolor (sin palabras): quejidos en los azotes, el grito de Jesús al clavarlo y el llanto de María
put(real("jq1", .1, .7, .02, .1), 19.34, .3); put(real("jq1", 1.28, 1.85, .02, .1), 20.14, .38); put(real("jq1", 2.45, 3.0, .02, .15), 20.94, .36)
put(real("jq1", 4.83, 6.45, .02, .12), 66.05, .6); put(real("mq", 1.55, 3.45, .03, .25), 67.72, .5)
M.guarda()
