# Efectos (viento, agua, truenos, latidos, golpes) sobre sound/mix.wav -> mismo archivo a -14 LUFS
import os, sys, json
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, "..", "..", "_kit", "motor_sonido"))
from dsp import *  # noqa
sr, _ = None, None
x, sr = read_wav(H+"/sound/mix.wav"); x = st(x); N = x.shape[1]; T = N/SR; r = rng(27); F = np.zeros((2, N))
def bed(y, pts, lufs):
    y = widen(y, r, 13, .8); y = norm_to(y, lufs, "integrated"); return y * curve(N, [(0, pts[0][1])]+[tuple(p) for p in pts]+[(T, pts[-1][1])])
white = r.standard_normal(N)
wind = bp(white, 180, 700, 2)*(.35+smooth_noise(N, r, .5))+.4*bp(r.standard_normal(N), 700, 1600, 2)*np.abs(smooth_noise(N, r, .8))
F += bed(wind, [(0, .9), (15.6, .9), (16.2, 0), (45, 0), (46, 1), (68.3, 1), (69, 1.3), (96.3, 1.1), (96.9, .35), (101, .35), (101.6, 1.4), (105.5, 1), (108, .3), (111.6, 0)], -33)
water = bp(r.standard_normal(N), 500, 3500, 2)*(.4+np.abs(smooth_noise(N, r, 5)))+.6*bp(r.standard_normal(N), 250, 700, 2)*np.abs(smooth_noise(N, r, 2))
F += bed(water, [(0, 0), (15.7, 0), (16.2, 1), (44.8, 1), (45.6, 0), (128.4, 0), (129, .8), (132, .8), (132.4, 0)], -35)
def put(y, at, g): place(F, st(y), at, g)
def whoosh(d=.9, lo=300, hi=2500):
    n = ns(d); t = np.arange(n)/n; y = r.standard_normal(n); return (bp(y, lo, lo*2.5, 2)*(1-t)+bp(y, hi*.4, hi, 2)*t)*np.sin(np.pi*t)**2
def boom(d=2.2, f=48):
    t = np.arange(ns(d))/SR; return np.sin(2*np.pi*(f*t+14*(1-np.exp(-t*9))/9*2))*np.exp(-t*2.6)+.15*lp(r.standard_normal(len(t)), 300)*np.exp(-t*7)
def thunder(d=3.6):
    n = ns(d); t = np.arange(n)/SR; return lp(r.standard_normal(n), 140, 3)*3*(np.exp(-t*1.1))*(.5+np.abs(smooth_noise(n, r, 6)))*np.minimum(1, t/.08)
def splash(d=1.6):
    n = ns(d); t = np.arange(n)/SR; return bp(r.standard_normal(n), 600, 6000, 2)*np.exp(-t*3.4)*np.minimum(1, t/.03)*(.5+np.abs(smooth_noise(n, r, 18)))
pk = lambda y, g: y/np.abs(y).max()*g
for a in (8.35, 45.2, 68.3, 85.1, 104.35): put(pk(whoosh(), .13), a, 1)
put(pk(splash(), .16), 31.25, 1); put(pk(splash(1.1), .08), 17.4, 1)
put(pk(whoosh(2.4, 200, 5000), .10), 31.9, 1)
for a, g in ((57.0, .30), (75.9, .16), (101.33, .42), (133.65, .26)): put(pk(boom(), g), a, 1)
for a, g in ((69.6, .16), (76.6, .20), (109.9, .16)): put(pk(thunder(), g), a, 1)
for k in range(4):   # latidos en "Silencio"
    for d, g in ((0, .30), (.26, .20)): put(pk(boom(.45, 52), g), 97.35+k*1.0+d, 1)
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
