"""Painted textures: skies, wallpapers, rugs, papers, faces of clocks."""
import os, math, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); OUT = HERE + '/tex/'
FONTS = '/usr/share/fonts/truetype/'
def path(n): return OUT + n + '.png'
def keep(n, im): im.convert('RGB').save(path(n)); return path(n)
def noise(h, w, cell, seed, oct=5, stretch=1.0):
    r = np.random.RandomState(seed); v = np.zeros((h, w), np.float32); a = 1; t = 0
    for i in range(oct):
        g = r.uniform(size=(max(2, int(h / cell) + 3), max(2, int(w / (cell * stretch)) + 3))).astype(np.float32); v += a * cv2.resize(g, (w, h), interpolation=cv2.INTER_CUBIC); t += a; a *= .5; cell = max(2, cell / 2)
    return v / t
def ramp(v, stops):
    """Colour by value, in clear steps with soft edges: skies and seas painted like the rest of the picture."""
    x = np.array([s[0] for s in stops]); c = np.array([s[1] for s in stops], float); return np.stack([np.interp(v, x, c[:, i]) for i in range(3)], -1)
def steps(v, n, soft=.25): q = v * n; f = np.floor(q); t = np.clip((q - f - .5 + soft) / (2 * soft), 0, 1); return (f + t * t * (3 - 2 * t)) / n
def sky(name='sky', w=1200, h=1400, seed=3, sea=.0, moon=(.62, .3), house=False, light=False):
    n = noise(h, w, 260, seed, 6, 2.2); y = np.linspace(0, 1, h)[:, None]; yy, xx = np.mgrid[0:h, 0:w]; m = np.hypot(xx - moon[0] * w, yy - moon[1] * h) / w
    v = np.clip(.18 + (n - .35) * 1.35 + .28 * np.exp(-(m / .28) ** 2) + .1 * y, 0, 1); im = ramp(steps(v, 6), [(0, (6, 14, 26)), (.35, (16, 40, 58)), (.6, (40, 84, 104)), (.85, (118, 168, 172)), (1, (206, 226, 210))])
    k = np.clip((.062 - m) * w / 3, 0, 1)[..., None]; im = im * (1 - k) + np.array([240, 238, 206]) * k
    if sea:
        s = int(h * (1 - sea)); n2 = noise(h - s, w, 40, seed + 1, 5, 6); t = np.linspace(0, 1, h - s)[:, None]; g = np.exp(-((np.linspace(0, 1, w)[None] - moon[0]) / (.05 + .2 * t)) ** 2); v = np.clip(n2 * .55 + g * .45 * (n2 > .45) - .1 + .1 * t, 0, 1); im[s:] = ramp(steps(v, 6), [(0, (5, 18, 28)), (.5, (18, 52, 66)), (.8, (70, 122, 130)), (1, (190, 214, 198))])
        if light:
            I = Image.fromarray(im.astype(np.uint8)); d = ImageDraw.Draw(I, 'RGBA'); x = int(w * .8); a = h / 900; d.polygon([(x - 130 * a, s + 6), (x - 60 * a, s - 26 * a), (x + 80 * a, s - 34 * a), (x + 190 * a, s + 6)], (8, 16, 24)); top = s - 250 * a
            d.polygon([(x, top + 10 * a), (-200, top - 190 * a), (-200, top + 60 * a)], (255, 236, 176, 60)); d.polygon([(x, top + 10 * a), (-200, top - 130 * a), (-200, top + 10 * a)], (255, 236, 176, 60))
            d.polygon([(x - 26 * a, s - 20 * a), (x - 16 * a, top + 26 * a), (x + 16 * a, top + 26 * a), (x + 26 * a, s - 20 * a)], (190, 196, 186)); d.polygon([(x + 4 * a, s - 20 * a), (x + 3 * a, top + 26 * a), (x + 16 * a, top + 26 * a), (x + 26 * a, s - 20 * a)], (92, 112, 118))
            for q in (.28, .62): yq = top + (s - top) * q; d.rectangle([x - 20 * a, yq, x + 20 * a, yq + 34 * a], (134, 38, 40))
            d.rectangle([x - 20 * a, top + 18 * a, x + 20 * a, top + 28 * a], (22, 26, 34)); d.rectangle([x - 12 * a, top - 6 * a, x + 12 * a, top + 18 * a], (255, 232, 160)); d.polygon([(x - 18 * a, top - 6 * a), (x, top - 26 * a), (x + 18 * a, top - 6 * a)], (134, 38, 40)); im = np.array(I).astype(float)
    return keep(name, Image.fromarray(np.clip(im, 0, 255).astype(np.uint8)))
def fans(name, base, line, w=512, r=128, shade=.12, seed=0):
    """Deco scallops, for wallpaper."""
    S = 2; im = Image.new('RGB', (w * S, w * S), base); d = ImageDraw.Draw(im); R = r * S; c = np.array(base); k = 0
    for row in range(-1, int(w * S / (R / 2)) + 3):
        for col in range(-1, int(w * S / R) + 2):
            x = col * R + (R / 2 if row % 2 else 0); y = row * R / 2
            for q, f in ((1.0, 1.0), (.82, 1 + shade), (.62, 1.0), (.42, 1 + shade), (.2, 1.0)):
                a = q * R / 2 * 1.0; d.ellipse([x - a, y - a, x + a, y + a], tuple(int(min(255, v * f)) for v in c), line, 3 if q == 1 else 2)
    im = im.resize((w, w), Image.LANCZOS); a = np.array(im).astype(float); a *= (.86 + .28 * noise(w, w, 120, seed, 4))[..., None]; return keep(name, Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)))
def damask(name, base, ink, w=512, seed=0):
    S = 2; im = Image.new('RGB', (w * S, w * S), base); d = ImageDraw.Draw(im); u = w * S / 2
    def motif(x, y, k):
        for a in range(-60, 61, 20): t = math.radians(a - 90); L = k * (1 - abs(a) / 160); p = (x + math.cos(t) * L, y + math.sin(t) * L); m = ((x + p[0]) / 2, (y + p[1]) / 2); n = (-math.sin(t) * k * .09, math.cos(t) * k * .09); d.polygon([(x, y), (m[0] + n[0], m[1] + n[1]), p, (m[0] - n[0], m[1] - n[1])], ink)
        d.ellipse([x - k * .1, y - k * .02, x + k * .1, y + k * .18], ink); d.arc([x - k * .55, y - k * .1, x, y + k * .5], 0, 180, ink, 5); d.arc([x, y - k * .1, x + k * .55, y + k * .5], 0, 180, ink, 5)
    for i in range(-1, 3):
        for j in range(-1, 3): motif(i * u + (u / 2 if j % 2 else 0), j * u, u * .42)
    im = im.resize((w, w), Image.LANCZOS); a = np.array(im).astype(float) * (.84 + .3 * noise(w, w, 130, seed, 4))[..., None]; return keep(name, Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)))
def rug(name, field, edge, line, w=1200, h=700, seed=5, steps_=0):
    im = Image.new('RGB', (w, h), edge); d = ImageDraw.Draw(im); d.rectangle([14, 14, w - 14, h - 14], None, line, 5); d.rectangle([64, 64, w - 64, h - 64], field, line, 7)
    for i in range(18):
        x = 64 + (w - 128) * (i + .5) / 18
        for y in (39, h - 39): d.polygon([(x - 18, y), (x, y - 14), (x + 18, y), (x, y + 14)], line)
    for i in range(10):
        y = 64 + (h - 128) * (i + .5) / 10
        for x in (39, w - 39): d.polygon([(x - 14, y), (x, y - 18), (x + 14, y), (x, y + 18)], line)
    cx, cy = w / 2, h / 2
    for q, c in ((1, line), (.93, edge), (.7, line), (.64, field), (.36, line), (.3, edge)): d.polygon([(cx - 330 * q, cy), (cx - 150 * q, cy - 170 * q), (cx + 150 * q, cy - 170 * q), (cx + 330 * q, cy), (cx + 150 * q, cy + 170 * q), (cx - 150 * q, cy + 170 * q)], c)
    for sx in (-1, 1):
        for sy in (-1, 1):
            for q in (120, 95, 60, 30): x, y = cx + sx * (w / 2 - 64), cy + sy * (h / 2 - 64); d.pieslice([x - q, y - q, x + q, y + q], 0, 360, line if q in (120, 60) else edge)
    d.rectangle([64, 64, w - 64, h - 64], None, line, 7); m = Image.new('L', (w, h), 0); a = np.array(im).astype(float) * (.7 + .55 * noise(h, w, 60, seed, 5))[..., None] * (.92 + .16 * np.random.RandomState(1).uniform(size=(h, w, 1))); return keep(name, Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)))
def oil(name, im, k=9):
    """Turn a drawing or a render into something painted in oils."""
    a = np.array(im.convert('RGB')); a = cv2.stylization(a, sigma_s=k * 3, sigma_r=.35) if False else cv2.bilateralFilter(a, 9, 40, k); g = noise(a.shape[0], a.shape[1], 9, 2, 3, .4); a = np.clip(a * (.86 + .28 * g)[..., None] * np.array([1.04, .98, .86]), 0, 255); return keep(name, Image.fromarray(a.astype(np.uint8)))
def portrait(name, src, back=((16, 24, 26), (74, 66, 48)), crop=None):
    f = Image.open(HERE + '/out/' + src + '.png').convert('RGBA'); f = f.crop(crop) if crop else f; w, h = f.size; yy, xx = np.mgrid[0:h, 0:w]; t = np.clip(1.25 - np.hypot((xx / w - .42) * 1.1, yy / h - .4) * 1.7, 0, 1) * (.7 + .6 * noise(h, w, 60, 4)); b = np.array(back[0]) + (np.array(back[1]) - np.array(back[0])) * np.clip(t, 0, 1)[..., None]; im = Image.fromarray(np.clip(b, 0, 255).astype(np.uint8)); im.paste(f, (0, 0), f); return oil(name, im)
def font(n, s):
    import glob
    p = glob.glob(HERE + f'/../fonts/{n}.ttf'); return ImageFont.truetype(p[0], s) if p else ImageFont.truetype(FONTS + 'dejavu/DejaVuSerif.ttf', s)
def clock(name, w=512, hour=9.5):
    im = Image.new('RGB', (w, w), (222, 208, 172)); d = ImageDraw.Draw(im); c = w / 2; R = w * .48; d.ellipse([c - R, c - R, c + R, c + R], (228, 216, 184), (60, 42, 22), 8); d.ellipse([c - R * .62, c - R * .62, c + R * .62, c + R * .62], None, (120, 92, 50), 3); f = font('fell', int(w * .1))
    for i, t in enumerate(['XII', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI']):
        a = math.radians(i * 30 - 90); L = Image.new('L', (160, 100), 0); ImageDraw.Draw(L).text((80, 50), t, 255, font=f, anchor='mm', stroke_width=1); L = L.rotate(-i * 30, expand=True, resample=Image.BICUBIC); im.paste((30, 22, 16), (int(c + math.cos(a) * R * .8 - L.width / 2), int(c + math.sin(a) * R * .8 - L.height / 2)), L)
    for i in range(60): a = math.radians(i * 6); d.line([c + math.cos(a) * R * .97, c + math.sin(a) * R * .97, c + math.cos(a) * R * (.9 if i % 5 == 0 else .94), c + math.sin(a) * R * (.9 if i % 5 == 0 else .94)], (40, 28, 18), 4 if i % 5 == 0 else 2)
    for a, L, k in ((hour * 30, .48, 12), ((hour % 1) * 360, .74, 8)): t = math.radians(a - 90); d.line([c, c, c + math.cos(t) * R * L, c + math.sin(t) * R * L], (14, 10, 10), k)
    d.ellipse([c - 14, c - 14, c + 14, c + 14], (160, 120, 50), (20, 14, 10), 3); return keep(name, im)
def label(name, text, bg, ink, sub=None, w=700, h=300, f='fell', size=None):
    im = Image.new('RGB', (w, h), bg); d = ImageDraw.Draw(im); d.rectangle([14, 14, w - 14, h - 14], None, ink, 4); s = size or int(h * .27)
    while d.textlength(text, font=font(f, s)) > w - 70: s -= 2
    d.text((w / 2, h * (.40 if sub else .5)), text, ink, font=font(f, s), anchor='mm')
    if sub: d.text((w / 2, h * .70), sub, ink, font=font(f, int(h * .17)), anchor='mm')
    return keep(name, im)
