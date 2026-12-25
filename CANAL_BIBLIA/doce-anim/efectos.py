# Efectos (viento, lago, grillos, monedas, latidos, golpes) sobre sound/mix.wav -> mismo archivo a -14 LUFS
import os, sys, json
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, "..", "..", "_kit", "motor_sonido"))
from dsp import *  # noqa
sys.path.insert(0, H); from seguido import F as FT, AV; from scipy.ndimage import uniform_filter1d as uf
sr, _ = None, None
x, sr = read_wav(H+"/sound/mix.wav"); x = st(x); N = x.shape[1]; T = N/SR; r = rng(27); F = np.zeros((2, N))
def bed(y, pts, lufs):
    y = widen(y, r, 13, .8); y = norm_to(y, lufs, "integrated"); return y * uf(curve(N, [(0, pts[0][1])]+[(FT(a) if a else 0, b) for a, b in pts]+[(T, pts[-1][1])]), ns(1.4), mode="nearest")   # entran y salen suave
white = r.standard_normal(N)
wind = bp(white, 180, 700, 2)*(.35+smooth_noise(N, r, .5))+.4*bp(r.standard_normal(N), 700, 1600, 2)*np.abs(smooth_noise(N, r, .8))
F += bed(wind, [(0, .25), (5, .3), (10.4, .8), (15.6, .8), (16, .2), (50, .2), (51.5, 0), (77, 0), (77.5, 1), (81.8, 1), (82.4, .5), (94, .6), (98, .8), (98.8, .3), (107, .3), (112, .7), (113.8, .1), (117.8, .1)], -36)
water = bp(r.standard_normal(N), 500, 3500, 2)*(.4+np.abs(smooth_noise(N, r, 5)))+.6*bp(r.standard_normal(N), 250, 700, 2)*np.abs(smooth_noise(N, r, 2))
F += bed(water, [(0, 0), (17.7, 0), (18.2, .8), (34.5, .8), (34.9, 1.7), (39, 1.7), (40, .8), (51.8, .7), (52.3, 0)], -34)
# grillos en las escenas de noche
tt = np.arange(N)/SR; cri = np.sin(2*np.pi*4300*tt)*np.maximum(0, np.sin(2*np.pi*21*tt))**2*(np.sin(2*np.pi*.8*tt) > .1)
F += bed(cri, [(0, 0), (10.4, 0), (10.8, 1), (15.6, 1), (16, 0), (67.7, 0), (68.1, .8), (70.3, .8), (72.6, 0), (77, 0), (77.5, 1), (81.6, 1), (82, 0), (104.3, 0), (104.6, 1), (106.8, 1), (107.1, 0)], -46)
def put(y, at, g, m=True): place(F, st(y), FT(at) if m and at else at, g)
def whoosh(d=.9, lo=300, hi=2500):
    n = ns(d); t = np.arange(n)/n; y = r.standard_normal(n); return (bp(y, lo, lo*2.5, 2)*(1-t)+bp(y, hi*.4, hi, 2)*t)*np.sin(np.pi*t)**2
def boom(d=2.2, f=48):
    t = np.arange(ns(d))/SR; return np.sin(2*np.pi*(f*t+14*(1-np.exp(-t*9))/9*2))*np.exp(-t*2.6)+.15*lp(r.standard_normal(len(t)), 300)*np.exp(-t*7)
def thunder(d=3.6):
    n = ns(d); t = np.arange(n)/SR; return lp(r.standard_normal(n), 140, 3)*3*(np.exp(-t*1.1))*(.5+np.abs(smooth_noise(n, r, 6)))*np.minimum(1, t/.08)
def splash(d=1.6):
    n = ns(d); t = np.arange(n)/SR; return bp(r.standard_normal(n), 600, 6000, 2)*np.exp(-t*3.4)*np.minimum(1, t/.03)*(.5+np.abs(smooth_noise(n, r, 18)))
pk = lambda y, g: y/np.abs(y).max()*g
def coin(d=.5):
    t = np.arange(ns(d))/SR; b = r.uniform(3200, 5200); return sum(np.sin(2*np.pi*b*k*t)*np.exp(-t*(9+6*n))/(n+1) for n, k in enumerate((1, 1.52, 2.31)))
def coins(at, n, span, g):
    for k in range(n): put(pk(coin(), g*r.uniform(.5, 1)), at+span*k/n+r.uniform(0, span/n), 1)
for a, g in ((19.8, .06), (24.6, .10), (34.75, .20), (35.9, .14), (37.5, .20), (39.9, .14)): put(pk(splash(), g), a, 1)
for a, g in ((0.0, .46), (3.28, .26), (9.5, .40), (70.45, .22), (89.45, .42), (100.6, .34), (119.1, .42)): put(pk(boom(), g), a, 1)
coins(57.2, 6, 2.8, .05); coins(63.0, 3, .5, .05); coins(100.7, 16, 2.2, .08); coins(105.3, 4, 1.0, .06); coins(1.0, 2, .4, .05)
for k in range(4):   # latidos: silencio de Jesús frente a Judas
    for d, g in ((0, .30), (.26, .20)): put(pk(boom(.45, 52), g), 94.5+k*1.0+d, 1)
def real(f, a, b, fo=.6):   # grabación real (mesas-anim/sound, no va al repositorio)
    y, _ = read_wav(f"{H}/../mesas-anim/sound/{f}.wav"); y = st(y)[:, ns(a):ns(b)].copy(); y[:, -ns(fo):] *= np.linspace(1, 0, ns(fo)); return y/np.abs(y).max()
for y, at, g in ((real("mesa", .3, 3.6), 120.8, .5), (real("monedas", .4, 3.0), 121.05, .36), (real("alas", 1.0, 5.4, 1.0), 121.2, .25)): put(y, at, g)
mix = norm_to(x+F, -14, "integrated")
from scipy.ndimage import minimum_filter1d, uniform_filter1d
for _ in range(3):   # limitador con anticipación (3 ms) y nivel final -14 LUFS
    g = np.minimum(1, .88/np.maximum(np.abs(mix).max(0), 1e-9)); g = uniform_filter1d(minimum_filter1d(g, ns(.012)), ns(.006)); mix = mix*g
    d = -14-integrated(mix)
    if abs(d) < .15: break
    mix = mix*10**(d/20)
g = np.minimum(1, .89/np.maximum(np.abs(mix).max(0), 1e-9)); mix = mix*uniform_filter1d(minimum_filter1d(g, ns(.012)), ns(.006))
fo = ns(.8); mix[:, -fo:] *= np.linspace(1, 0, fo)
write_wav(H+"/sound/mix.wav", mix); print("LUFS", round(integrated(mix), 1), "pico", round(float(np.abs(mix).max()), 2))
