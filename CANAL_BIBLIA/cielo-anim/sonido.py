"""Mezcla del cap. 9: voces + música de orquesta (ElevenLabs) + sonidos reales. python3 sonido.py -> sound/mix.wav"""
import os, sys; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H+"/../_motor/serie"); from fx import *  # noqa
import json
T = {str(a): b for a, b in json.load(open(H+"/times.json"))}; TOT = T["end"]; N = ns(TOT)
rd = lambda f: st(read_wav(f)[0])
V = np.zeros((2, N)); v = rd(H+"/voice/voice_full48.wav"); L = min(N, v.shape[1]); V[:, :L] = v[:, :L]
mu = rd(H+"/sound/musica.wav")[:, :N]; mu = np.pad(mu, ((0, 0), (0, N-mu.shape[1])))
# la música se empareja (ni desaparece ni tapa) y se agacha bajo la voz
e = np.sqrt(uniform_filter1d((mu**2).mean(0), ns(4), mode="nearest"))+1e-4; mu = mu*np.clip((np.median(e)/e)**.55, .5, 2.2)
mu = mu*np.minimum(1, (TOT-np.arange(N)/SR)/.8+.0)
ev = uniform_filter1d(np.abs(V).max(0), ns(.3)); d = uniform_filter1d(1-.45*np.clip(ev/(np.percentile(ev, 95)*.3), 0, 1), ns(.25))
mu = norm_to(mu, -21, "integrated")*d*curve(N, [(0, 1.15), (68.5, 1), (69.5, .55), (71.2, .55), (71.6, 1.2), (72.8, 1), (TOT, 1)])
os.makedirs(H+"/sound", exist_ok=True); write_wav(H+"/sound/mix.wav", norm_to(V, -16, "integrated")*1.0+mu)
Mezcla.suave = 1.2; M = Mezcla(H, 91)
def real(f, a=0, b=None, fi=.01, fo=.1):
    y = rd(f"{H}/sound/{f}.wav")[:, ns(a):ns(b) if b else None].copy(); i, o = ns(fi), ns(fo); y[:, :i] *= np.linspace(0, 1, i); y[:, -o:] *= np.linspace(1, 0, o); return y/np.abs(y).max()
def cama(f, pts, lufs):
    y = real(f, 0, None, 2, 2); n = y.shape[1]; z = np.zeros((2, N+n)); k = 0
    while k < N: z[:, k:k+n] += y; k += n-ns(2)
    c = uniform_filter1d(curve(N, [(0, pts[0][1])]+pts+[(TOT, pts[-1][1])]), ns(1.2), mode="nearest"); M.F += norm_to(z[:, :N], lufs, "integrated")*c
put = lambda y, t, g: place(M.F, y, max(0, t), g)
cama("monte", [(11.2, .3), (12, 1), (47.5, 1), (49.6, .0), (120.0, 0), (121, .5), (130, .7), (138, .5), (139, 0), (145.8, 0), (147, .7)], -30)
cama("mercado", [(79.5, 0), (82.2, .9), (92.6, .9), (95.6, .4), (103.5, .5), (106.2, .4), (109.5, .6), (120.2, .5), (121, 0)], -30)
M.viento([(29.5, 0), (31.5, 1), (43.5, .6), (46, .1), (64, 0), (66, .5), (69, 1), (72.3, .3), (75, 0), (138.7, 0), (139.5, .8), (145.5, .8), (146.2, 0)], -33)
M.fuego([(71, 0), (71.8, 1), (81, .7), (82, 0)], -38)
M.grillos([(49.5, 0), (50.5, 1), (64.5, 1), (65.6, 0)], -46)
# protagonista: el huracán dentro de la casa (69,81–72,7 sin voz)
put(real("huracan", .4, 6.2, .8, .9), T["25"]-.9, .42); h = real("huracan", 1.0, 5.2, .3, 1.0); h = np.tanh(h*3.2); put(h, 69.7, .5); put(real("puerta", 0, 1.0), 70.35, .55); put(real("puerta", 0, 1.0), 70.95, .4)
put(real("trueno", 0, 4.5, .01, 1.5), T["28"], .6); put(real("fuego", .9, 4.2, .1, .8), T["28"]+.1, .7)
put(real("fuego", 1.0, 3.6, .15, .8), T["3"]+1.3, .4); put(real("trueno", 0, 3, .01, 1.5), T["3"]+1.75, .3)
put(real("puerta", 0, 1.6), 50.95, .55)
put(real("agua", 0, None, .01, .4), T["42"]+.25, .6); put(real("alegria", .4, 4.6, .2, 1.4), T["42"]+.35, .32); put(real("alegria", .4, 4.6, .2, 1.4), T["44"]+.1, .55); put(real("alegria", .4, 4.4, .3, 1.4), 119.2, .3)
put(real("trueno", 0, 4.8, .01, 1.5), T["53"], .75); put(real("trueno", 0, 3, .01, 1.5), T["52"]-.05, .3)
M.golpe((0, .55), (2.43, .4), (6.12, .35), (31.5, .4), (39.1, .4), (71.31, .6), (99.4, .4), (116.8, .5), (130.8, .4), (138.7, .5), (142.0, .5), (145.95, .4))
M.latidos(57.3, 3, .95, .2); M.latidos(64.9, 1, .9, .22); M.latidos(115.0, 2, .85, .3)
for t in (1.3, 29.9, 44.4, 73, 117, 123.1): M.brillo(t, .06)
M.guarda()
