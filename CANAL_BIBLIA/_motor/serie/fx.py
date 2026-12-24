"""Efectos comunes de la serie. En cada capítulo: from fx import *; M = Mezcla(carpeta, semilla); M.cama(...); M.golpe(...); M.guarda()"""
import os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_kit", "motor_sonido"))
from dsp import *  # noqa
from scipy.ndimage import minimum_filter1d, uniform_filter1d
pk = lambda y, g: y/np.abs(y).max()*g
class Mezcla:
    mapa = staticmethod(lambda t: t); suave = 0   # mapa: pasa los tiempos de una versión anterior a la nueva; suave: segundos en que entran y salen los ambientes
    def __init__(s, H, seed):
        s.H = H; x, sr = read_wav(H+"/sound/mix.wav"); s.x = st(x); s.N = s.x.shape[1]; s.T = s.N/SR; s.r = rng(seed); s.F = np.zeros((2, s.N)); s.tt = np.arange(s.N)/SR
    # camas continuas: pts = [(t, volumen 0..1)]
    def _bed(s, y, pts, lufs): y = norm_to(widen(y, s.r, 13, .8), lufs, "integrated"); c = curve(s.N, [(0, pts[0][1])]+[(s.mapa(p[0]), p[1]) for p in pts]+[(s.T, pts[-1][1])]); s.F += y*(uniform_filter1d(c, ns(s.suave), mode="nearest") if s.suave else c)
    def viento(s, pts, lufs=-36):
        N, r = s.N, s.r; s._bed(bp(r.standard_normal(N), 180, 700, 2)*(.35+smooth_noise(N, r, .5))+.4*bp(r.standard_normal(N), 700, 1600, 2)*np.abs(smooth_noise(N, r, .8)), pts, lufs)
    def agua(s, pts, lufs=-34):
        N, r = s.N, s.r; s._bed(bp(r.standard_normal(N), 500, 3500, 2)*(.4+np.abs(smooth_noise(N, r, 5)))+.6*bp(r.standard_normal(N), 250, 700, 2)*np.abs(smooth_noise(N, r, 2)), pts, lufs)
    def grillos(s, pts, lufs=-46): s._bed(np.sin(2*np.pi*4300*s.tt)*np.maximum(0, np.sin(2*np.pi*21*s.tt))**2*(np.sin(2*np.pi*.8*s.tt) > .1), pts, lufs)
    def fuego(s, pts, lufs=-40):
        N, r = s.N, s.r; c = (r.random(N) > .9997)*r.uniform(.3, 1, N); k = np.exp(-np.arange(ns(.02))/SR*300); y = bp(np.convolve(c, k)[:N]*r.standard_normal(N), 800, 7000, 2)*6+.3*lp(r.standard_normal(N), 250); s._bed(y, pts, lufs)
    # sonidos sueltos
    def put(s, y, at, g): place(s.F, st(pk(y, g)), s.mapa(at), 1)
    def paso(s, *ats, g=.12, d=.9):   # soplido de cambio de escena
        for at in ats:
            n = ns(d); t = np.arange(n)/n; y = s.r.standard_normal(n); s.put((bp(y, 300, 750, 2)*(1-t)+bp(y, 1000, 2500, 2)*t)*np.sin(np.pi*t)**2, max(0, at), g)
    def _boom(s, d=2.2, f=48):
        t = np.arange(ns(d))/SR; return np.sin(2*np.pi*(f*t+14*(1-np.exp(-t*9))/9*2))*np.exp(-t*2.6)+.15*lp(s.r.standard_normal(len(t)), 300)*np.exp(-t*7)
    def golpe(s, *p):
        for at, g in p: s.put(s._boom(), at, g)
    def latidos(s, at, n, cada=1.0, g=.30):
        for k in range(n):
            for d, h in ((0, g), (.26, g*.67)): s.put(s._boom(.45, 52), at+k*cada+d, h)
    def trueno(s, *p, d=3.6):
        for at, g in p: n = ns(d); t = np.arange(n)/SR; s.put(lp(s.r.standard_normal(n), 140, 3)*np.exp(-t*1.1)*(.5+np.abs(smooth_noise(n, s.r, 6)))*np.minimum(1, t/.08), at, g)
    def temblor(s, a, b, g=.3):
        n = ns(b-a); t = np.arange(n)/SR; s.put(lp(s.r.standard_normal(n), 95, 3)*(.4+np.abs(smooth_noise(n, s.r, 9)))*np.minimum(1, t/.4)*np.minimum(1, (b-a-t)/.7), a, g)
    def chapoteo(s, *p):
        for at, g in p: n = ns(1.6); t = np.arange(n)/SR; s.put(bp(s.r.standard_normal(n), 600, 6000, 2)*np.exp(-t*3.4)*np.minimum(1, t/.03)*(.5+np.abs(smooth_noise(n, s.r, 18))), at, g)
    def moneda(s, d=.5):
        t = np.arange(ns(d))/SR; b = s.r.uniform(3200, 5200); return sum(np.sin(2*np.pi*b*k*t)*np.exp(-t*(9+6*n))/(n+1) for n, k in enumerate((1, 1.52, 2.31)))
    def monedas(s, at, n, dur, g):
        for k in range(n): s.put(s.moneda(), at+dur*k/n+s.r.uniform(0, dur/n), g*s.r.uniform(.5, 1))
    def madera(s, *p, f=130):   # mesa, puerta, piedra pequeña
        for at, g in p:
            n = ns(.7); t = np.arange(n)/SR; s.put(sum(np.sin(2*np.pi*f*k*t+k)*np.exp(-t*(14+7*i))/(i+1) for i, k in enumerate((1, 1.63, 2.41, 3.9)))+.6*bp(s.r.standard_normal(n), 300, 2600, 2)*np.exp(-t*26), at, g)
    def alas(s, at, dur, g):   # palomas que levantan vuelo
        n = ns(dur); t = np.arange(n)/SR; y = np.zeros(n)
        for k in range(7): f = s.r.uniform(8, 13); y += bp(s.r.standard_normal(n), 500, 3200, 2)*np.maximum(0, np.sin(2*np.pi*f*t+s.r.uniform(0, 6)))**3*np.exp(-((t-s.r.uniform(.1, .7)*dur)/(dur*.35))**2)
        s.put(y*np.minimum(1, t/.05)*np.minimum(1, (dur-t)/.3), at, g)
    def gallo(s, at, g):
        t = np.arange(ns(1.9))/SR; f = np.interp(t, [0, .12, .2, .32, .42, .6, 1.3, 1.9], [520, 760, 700, 900, 780, 1080, 980, 560]); e = np.interp(t, [0, .03, .14, .19, .22, .33, .38, .44, .6, 1.3, 1.85, 1.9], [0, .8, .7, .1, .8, .8, .15, .9, 1, .8, .1, 0])
        ph = 2*np.pi*np.cumsum(f*(1+.012*np.sin(2*np.pi*27*t)))/SR; s.put(sum(np.sin(k*ph)/k**.7 for k in range(1, 9))*e+.12*bp(s.r.standard_normal(len(t)), 900, 4000, 2)*e, at, g)
    def tela(s, at, dur, g):   # cortina que se rasga
        n = ns(dur); t = np.arange(n)/SR; s.put(bp(s.r.standard_normal(n), 900, 7000, 2)*(np.abs(smooth_noise(n, s.r, 45))+.25)*np.interp(t/dur, [0, .05, .8, 1], [0, .7, 1, 0]), at, g)
    def piedra(s, at, dur, g):   # roca que rueda
        n = ns(dur); t = np.arange(n)/SR; s.put(bp(s.r.standard_normal(n), 60, 500, 2)*(np.abs(smooth_noise(n, s.r, 14))+.15)*np.interp(t/dur, [0, .1, .85, 1], [0, 1, .9, 0]), at, g)
    def brillo(s, at, g):   # milagro
        for k, f in enumerate((1175, 1480, 1760, 2349, 2960)): t = np.arange(ns(1.8))/SR; s.put(np.sin(2*np.pi*f*t)*np.exp(-t*2.6), at+k*.08, g)
    def guarda(s):
        mix = norm_to(s.x+s.F, -14, "integrated")
        for _ in range(3):   # limitador con anticipación y nivel final -14 LUFS
            g = np.minimum(1, .88/np.maximum(np.abs(mix).max(0), 1e-9)); mix = mix*uniform_filter1d(minimum_filter1d(g, ns(.012)), ns(.006)); d = -14-integrated(mix)
            if abs(d) < .15: break
            mix = mix*10**(d/20)
        g = np.minimum(1, .89/np.maximum(np.abs(mix).max(0), 1e-9)); mix = mix*uniform_filter1d(minimum_filter1d(g, ns(.012)), ns(.006))
        fo = ns(.8); mix[:, -fo:] *= np.linspace(1, 0, fo); write_wav(s.H+"/sound/mix.wav", mix); print("LUFS", round(integrated(mix), 1), "pico", round(float(np.abs(mix).max()), 2))
