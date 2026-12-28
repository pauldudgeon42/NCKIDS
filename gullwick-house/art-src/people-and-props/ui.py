"""Seamless paper and felt for the interface. ui.py GAME_FOLDER"""
import sys, numpy as np; from PIL import Image
def nz(n, lo, hi, seed, p=1.0):
    r = np.random.RandomState(seed); f = np.hypot(*np.meshgrid(np.fft.fftfreq(n) * n, np.fft.fftfreq(n) * n)); a = np.where((f >= lo) & (f <= hi), 1 / np.maximum(f, 1) ** p, 0); x = np.fft.ifft2(np.fft.fft2(r.normal(size=(n, n))) * a).real; x -= x.mean(); return x / x.std()
def put(a, name, q): Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(f'{sys.argv[1]}/img/ui/{name}.webp', 'WEBP', quality=q, method=6)
n = 640; b = np.array([228, 213, 176.]); m = nz(n, 1, 7, 1, 1.2); f = nz(n, 30, 200, 2, .4); t = nz(n, 2, 22, 3, 1.1); st = np.clip(t - 1.35, 0, 1) * 1.0; ring = np.exp(-((t - 1.35) / .10) ** 2) * .5
put(b + (m * 4.5)[..., None] * [1, 1.05, 1.3] + (f * 2.2)[..., None] - (st * 26)[..., None] * [.6, .9, 1.3] - (ring * 14)[..., None] * [.7, 1, 1.3], 'paper', 62)
b = np.array([22, 52, 54.]); g = nz(n, 60, 300, 5, .1); m = nz(n, 1, 9, 6, 1.1); put(b + (g * 3.4)[..., None] + (m * 4)[..., None] * [.6, 1, 1], 'felt', 58)
