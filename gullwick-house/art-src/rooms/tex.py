"""Painted textures: skies, wallpapers, rugs, papers, faces of clocks."""
import os, math, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.environ.get('GULLWICK_ART', os.path.join(os.path.expanduser('~'), 'gullwick-art')); OUT = HERE + '/tex/'
FONTS = '/usr/share/fonts/truetype/'
def path(n): os.makedirs(OUT, exist_ok=True); return OUT + 'r-' + n + '.png'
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
    k = np.clip((.062 - m) * w / 3, 0, 1)[..., None]; im = im * (1 - k) + np.array([240, 238, 206]) * k * (1.06 - .42 * steps(np.clip((noise(h, w, 46, seed + 9, 4) - .45) * 3, 0, 1), 3))[..., None]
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
def portrait(name, src, back=((16, 24, 26), (74, 66, 48)), shape=.8, zoom=1.0):
    """Put one of the characters in oils. shape: width over height. zoom above 1 comes closer to the face."""
    p = OUT + 'face-' + src + '.png'; q = HERE + '/out/' + src + '.png'; (os.path.exists(q) and (not os.path.exists(p) or os.path.getmtime(q) > os.path.getmtime(p))) and Image.open(q).convert('RGBA').save(p); f = Image.open(p); b = f.getchannel('A').getbbox(); hh = (b[3] - b[1]) / .93 / zoom; ww = hh * shape; cx = (b[0] + b[2]) / 2; f = f.crop((int(cx - ww / 2), int(b[1] - hh * .07), int(cx + ww / 2), int(b[1] - hh * .07 + hh))).resize((int(560 * shape), 560), Image.LANCZOS); w, h = f.size; yy, xx = np.mgrid[0:h, 0:w]; t = np.clip(1.25 - np.hypot((xx / w - .42) * 1.1, yy / h - .4) * 1.7, 0, 1) * (.7 + .6 * noise(h, w, 60, 4)); b = np.array(back[0]) + (np.array(back[1]) - np.array(back[0])) * np.clip(t, 0, 1)[..., None]; im = Image.fromarray(np.clip(b, 0, 255).astype(np.uint8)); im.paste(f, (0, 0), f); return oil(name, im)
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

# ---------- walls that have seen better days ----------
def flat(name, c, seed=0, w=512, var=.2): a = np.ones((w, w, 3)) * np.array(c) * (1 - var / 2 + var * noise(w, w, 90, seed, 5))[..., None]; return keep(name, Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)))
def blob(h, w, cx, cy, rx, ry, seed, rough=.55):
    """1 inside a ragged patch, fading to 0 outside it."""
    yy, xx = np.mgrid[0:h, 0:w]; d = np.hypot((xx - cx) / rx, (yy - cy) / ry); return np.clip((1.15 - d + rough * 2 * (noise(h, w, max(8, min(rx, ry) * .9), seed, 6) - .5)) * 4, 0, 1)
def soft(m, s): return cv2.GaussianBlur(m.astype(np.float32), (0, 0), s)
def crack(im, x, y, L, ang, seed, w=2, c=(18, 16, 14)):
    r = np.random.RandomState(seed); d = ImageDraw.Draw(im); P = [(x, y)]
    while L > 0: s = r.uniform(8, 26); ang += r.normal(0, .5); x += math.cos(ang) * s; y += math.sin(ang) * s; L -= s; P.append((x, y)); (L > 60 and r.uniform() < .16) and crack(im, x, y, L * .45, ang + r.choice([-1, 1]) * r.uniform(.5, 1.1), r.randint(9999), max(1, w - 1), c)
    d.line(P, c, w)
def wall(name, tile, rep, w=8.0, h=4.6, ppm=256, seed=0, damp=(), peel=(), soot=(), ghost=(), cracks=0, under=(150, 138, 112), grime=.45, dado=1.15, tint=(.42, .46, .34)):
    """Paper a whole wall, then let the damp in. Metres: x from the middle, z from the floor.
    damp: (x, width, how far down from the ceiling). peel: (x, z, width, height). soot: (x, z, size) over lamps. ghost: (x, z, w, h) where a picture used to hang."""
    W, H = int(w * ppm), int(h * ppm); t = Image.open(tile).convert('RGB').resize((int(rep * ppm),) * 2, Image.LANCZOS); im = Image.new('RGB', (W, H))
    for i in range(0, W, t.width):
        for j in range(0, H, t.height): im.paste(t, (i, j))
    a = np.array(im).astype(np.float32); X = lambda x: (x + w / 2) * ppm; Y = lambda z: (h - z) * ppm; yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    g = np.ones((H, W, 3), np.float32) * np.array(under, np.float32) * (.55 + .7 * noise(H, W, 60, seed + 3, 6))[..., None]; n2 = noise(H, W, 200, seed + 5, 6); a *= (1 - grime * .75 * np.clip((n2 - .38) * 3, 0, 1))[..., None]
    for k, (x, z, gw, gh) in enumerate(ghost): m = soft((np.abs(xx - X(x)) < gw * ppm / 2) & (np.abs(yy - Y(z)) < gh * ppm / 2), 3)[..., None]; e = soft((np.abs(xx - X(x)) < gw * ppm / 2 + 5) & (np.abs(yy - Y(z)) < gh * ppm / 2 + 5), 4)[..., None] - m; a = a * (1 + .55 * m) * (1 - .45 * np.clip(e, 0, 1))
    P = np.zeros((H, W), np.float32)
    for k, (x, z, pw, ph) in enumerate(peel): P = np.maximum(P, blob(H, W, X(x), Y(z), pw * ppm / 2, ph * ppm / 2, seed + 31 * k))
    if len(peel): e = np.clip(soft(cv2.dilate(P, np.ones((9, 9))), 1.5) - P, 0, 1)[..., None]; s = np.clip(soft(np.roll(1 - P, (7, 3), (0, 1)), 6) * P, 0, 1)[..., None]; a = a * (1 - P[..., None]) + g * P[..., None]; a = a * (1 - .8 * e) + np.array((206, 192, 158)) * .8 * e; a *= 1 - .75 * s
    for k, (x, dw, dp) in enumerate(damp):
        m = blob(H, W, X(x), 0, dw * ppm / 2, dp * ppm, seed + 77 * k + 5, .8); st = np.clip(noise(H, W, 30, seed + k, 4, .12) * 1.6 - .35, 0, 1); m = np.clip(m * (.55 + .6 * st), 0, 1); q = soft(m, 3); edge = np.clip(np.abs(cv2.Sobel(soft(m > .35, 4), cv2.CV_32F, 1, 0)) + np.abs(cv2.Sobel(soft(m > .35, 4), cv2.CV_32F, 0, 1)), 0, 1)
        a = a * (1 - q[..., None] * (1 - np.array(tint, np.float32))) ; a *= (1 - .55 * np.clip(edge * 3, 0, 1) * (.4 + .6 * st))[..., None]
    for x, z, r in soot: d = np.hypot((xx - X(x)) / (r * ppm), np.maximum(0, (yy - Y(z)) * 2.4) / (r * ppm) + np.maximum(0, (Y(z) - yy)) * .45 / (r * ppm)); a *= (1 - .62 * np.exp(-d * d * 1.6) * (.7 + .5 * noise(H, W, 40, seed + 9, 4)))[..., None]
    low = np.exp(-np.maximum(0, Y(dado) - yy) / (.22 * ppm)); top = np.exp(-yy / (.5 * ppm)); cn = np.exp(-np.minimum(xx, W - xx) / (.5 * ppm)); a *= (1 - .45 * grime * (low + top + cn) * (.6 + .8 * n2))[..., None]
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)); r = np.random.RandomState(seed)
    for k in range(cracks): crack(im, r.uniform(0, W), r.uniform(0, H * .5), r.uniform(200, 520), r.uniform(.6, 2.5), seed + 100 + k)
    return keep(name, im)
def web(name='web', w=512, seed=0, quarter=True):
    """A cobweb for the corner at the top left of the picture."""
    S = 2; im = Image.new('L', (w * S, w * S), 0); d = ImageDraw.Draw(im); r = np.random.RandomState(seed); n = 8; A = np.linspace(.02, math.pi / 2 - .02, n) + np.append(0, np.append(r.uniform(-.07, .07, n - 2), 0)); R = [w * S * r.uniform(.72, .99) for _ in A]
    for a, q in zip(A, R): d.line([(0, 0), (math.cos(a) * q, math.sin(a) * q)], 190, 3)
    for k in range(3, 15):
        t = (k / 15) ** 1.15
        for i in range(n - 1):
            if r.uniform() < .16: continue
            p, q = np.array([math.cos(A[i]) * R[i] * t, math.sin(A[i]) * R[i] * t]), np.array([math.cos(A[i + 1]) * R[i + 1] * t, math.sin(A[i + 1]) * R[i + 1] * t]); c = (p + q) / 2 * .90; d.line([tuple((1 - u) ** 2 * p + 2 * u * (1 - u) * c + u * u * q) for u in np.linspace(0, 1, 10)], int(150 * r.uniform(.5, 1)), 2)
    m = np.array(im.resize((w, w), Image.LANCZOS)).astype(np.float32); dust = noise(w, w, 60, seed, 4); m = np.clip(m * (.5 + dust) + 34 * np.clip(1 - np.hypot(*np.mgrid[0:w, 0:w]) / (w * .75), 0, 1) * dust * 2, 0, 255); o = np.zeros((w, w, 4), np.uint8); o[..., :3] = (176, 180, 172); o[..., 3] = m.astype(np.uint8); Image.fromarray(o).save(path(name)); return path(name)
def tiles(name, c=(38, 108, 104), alt=None, w=8.0, h=4.6, ppm=256, size=.15, seed=0, missing=.012, cracked=.05, band=None, grout=(20, 26, 24), damp=(), soot=(), grime=.5):
    """A glazed tile wall, some of it cracked, some of it on the floor."""
    W, H = int(w * ppm), int(h * ppm); r = np.random.RandomState(seed); s = size * ppm; im = Image.new('RGB', (W, H), grout); d = ImageDraw.Draw(im)
    for j in range(int(H / s) + 1):
        for i in range(int(W / s) + 2):
            x = i * s - (s / 2 if j % 2 else 0); y = H - (j + 1) * s; b = np.array(band[1] if band and any(abs(z - (j + .5) * size) < size / 2 for z in band[0]) else (alt if alt is not None and (i + j) % 2 else c)) * r.uniform(.78, 1.16)
            if r.uniform() < missing: d.rectangle([x + 2, y + 2, x + s - 2, y + s - 2], tuple(int(q * r.uniform(.7, 1)) for q in (92, 84, 68))); [d.line([x + 4, y + s * k / 5, x + s - 4, y + s * k / 5 + 3], (62, 56, 46), 2) for k in range(1, 5)]; continue
            t = tuple(int(min(255, q)) for q in b); d.rounded_rectangle([x + 2, y + 2, x + s - 2, y + s - 2], 4, t); d.line([x + 5, y + 5, x + s - 6, y + 5], tuple(int(min(255, q * 1.5 + 14)) for q in b), 2); d.line([x + 5, y + s - 5, x + s - 5, y + s - 5], tuple(int(q * .6) for q in b), 2)
            if r.uniform() < cracked: crack(im, x + r.uniform(4, s - 4), y + 3, s * r.uniform(.8, 1.6), r.uniform(1.0, 2.1), r.randint(99999), 2, (16, 18, 16))
    p = keep(name + '-t', im); return wall_over(name, im, damp, soot, seed, grime, w, h, ppm)
def wall_over(name, im, damp=(), soot=(), seed=0, grime=.5, w=8.0, h=4.6, ppm=256, tint=(.50, .52, .34)):
    a = np.array(im).astype(np.float32); H, W = a.shape[:2]; yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); X = lambda x: (x + w / 2) * ppm; Y = lambda z: (h - z) * ppm; n2 = noise(H, W, 170, seed + 5, 6); st = np.clip(noise(H, W, 26, seed + 2, 4, .10) * 1.8 - .5, 0, 1); a *= (1 - grime * .8 * np.clip((n2 - .4) * 3, 0, 1) * (.5 + .5 * st))[..., None]
    for k, (x, dw, dp) in enumerate(damp): m = soft(blob(H, W, X(x), 0, dw * ppm / 2, dp * ppm, seed + 7 * k, .8) * (.5 + .6 * st), 3)[..., None]; a *= 1 - m * (1 - np.array(tint, np.float32))
    for x, z, r in soot: d = np.hypot((xx - X(x)) / (r * ppm), np.maximum(0, (yy - Y(z)) * 2.4) / (r * ppm) + np.maximum(0, (Y(z) - yy)) * .45 / (r * ppm)); a *= (1 - .8 * np.exp(-d * d * 1.4) * (.7 + .5 * n2))[..., None]
    top = np.exp(-yy / (.5 * ppm)); cn = np.exp(-np.minimum(xx, W - xx) / (.5 * ppm)); low = np.exp(-(H - yy) / (.3 * ppm)); a *= (1 - .5 * grime * (top + cn + low) * (.6 + .8 * n2))[..., None]; return keep(name, Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)))
def scrap(name='scrap', seed=0):
    im = Image.new('RGB', (190, 260), (206, 194, 158)); d = ImageDraw.Draw(im); r = np.random.RandomState(seed)
    for k in range(15): y = 24 + k * 15; d.line([16, y, 16 + r.randint(90, 158), y], (70, 58, 48), 2)
    a = np.array(im) * (.75 + .4 * noise(260, 190, 60, seed, 4))[..., None]; return keep(name, Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)))
def deco(name, base, line, kind='papyrus', w=512, seed=0, k=5):
    """Geometric papers and inlays of the thirties: papyrus, diamonds, arches, chevrons, waves."""
    S = 2; Z = w * S; im = Image.new('RGB', (Z, Z), base); d = ImageDraw.Draw(im); lo = tuple(int(b + (l - b) * .38) for b, l in zip(base, line)); hi = line
    def fan(x, y, r, n=7, a0=200, a1=340):
        for i in range(n + 1): a = math.radians(a0 + (a1 - a0) * i / n); d.line([(x, y), (x + r * math.cos(a), y + r * math.sin(a))], lo if i % 2 else hi, k)
        d.arc([x - r, y - r, x + r, y + r], a0, a1, hi, k + 1); d.arc([x - r * .62, y - r * .62, x + r * .62, y + r * .62], a0, a1, lo, k)
    if kind == 'papyrus':
        for i in range(2):
            for j in range(-1, 3):
                x = Z * (.25 + .5 * i); y = Z * (.5 * j + (.25 if i else 0)) + Z * .22; d.line([(x, y), (x, y + Z * .36)], hi, k + 1); d.line([(x - 12, y + 10), (x - 12, y + Z * .30)], lo, k); d.line([(x + 12, y + 10), (x + 12, y + Z * .30)], lo, k); fan(x, y, Z * .19); fan(x, y + Z * .36, Z * .085, 5, 20, 160)
        for i in (0, .5, 1): d.line([(Z * i, 0), (Z * i, Z)], lo, k)
    if kind == 'diamonds':
        n = 4; c = Z / n
        for i in range(-1, n + 1):
            for j in range(-1, 2 * n + 1):
                x = (i + (.5 if j % 2 else 0)) * c + c / 2; y = j * c / 2
                for q, col in ((1, hi), (.72, lo), (.36, hi)): P = [(x, y - c / 2 * q), (x + c / 2 * q, y), (x, y + c / 2 * q), (x - c / 2 * q, y)]; d.line(P + [P[0]], col, k)
    if kind == 'arches':
        n = 4; c = Z / n
        for i in range(-1, n + 1):
            for j in range(-1, n + 2):
                x = (i + (.5 if j % 2 else 0)) * c + c / 2; y = j * c
                for q, col in ((.94, hi), (.72, lo), (.5, hi), (.28, lo)): r = c / 2 * q; d.arc([x - r, y - r, x + r, y + r], 180, 360, col, k); d.line([(x - r, y), (x - r, y + c * .5)], col, k); d.line([(x + r, y), (x + r, y + c * .5)], col, k)
    if kind == 'chevrons':
        n = 4; c = Z / n
        for i in range(n * 2):
            for j in range(-2, 12): y = j * Z / 8; s = 1 if i % 2 else -1; d.line([(i * c / 2, y + s * c / 4), ((i + 1) * c / 2, y - s * c / 4)], hi if j % 2 else lo, k)
    im = im.resize((w, w), Image.LANCZOS); a = np.array(im).astype(float) * (.86 + .28 * noise(w, w, 120, seed, 4))[..., None]; return keep(name, Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)))
def writing(name, lines, bg=(30, 34, 36), ink=(216, 220, 210), w=520, h=360, f='gochi', size=70, rub=0, smear=True, seed=0):
    """Chalk on a slate, or ink on a card."""
    a = np.ones((h, w, 3)) * np.array(bg); n = noise(h, w, 120, seed, 5, 3); a = a + (np.array(ink) - a) * (.05 + .20 * np.clip(n - .42, 0, 1) * (2.2 if smear else 0) + rub * np.clip(n - .3, 0, 1))[..., None]; im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)); L = Image.new('L', (w, h), 0); d = ImageDraw.Draw(L); y = (h - len(lines) * size * .98) / 2
    for t in lines: d.text((w / 2, y + size * .5), t, 255, font=font(f, size), anchor='mm'); y += size * .98
    m = np.array(L).astype(float) / 255 * (.55 + .6 * noise(h, w, 5, seed + 1, 2)); a = np.array(im) * (1 - m[..., None]) + np.array(ink) * m[..., None]; return keep(name, Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)))
def suds(name, seed=0, w=1024, h=640):
    yy, xx = np.mgrid[0:h, 0:w]; r = np.random.RandomState(seed); m = np.zeros((h, w), np.float32); n = noise(h, w, 90, seed, 5)
    for k in range(6):       # the sweep of the mop, in arcs
        cx, cy = w * r.uniform(.25, .75), h * r.uniform(1.2, 1.9); d = np.hypot((xx - cx) * .8, yy - cy) + (n - .5) * 60; m = np.maximum(m, np.clip(1 - np.abs((d / 46) % 1 - .5) * 9, 0, 1) * .55 * (np.abs(d - h * 1.05) < 150))
    for k in range(260): x, y, q = r.uniform(.06, .94) * w, r.uniform(.08, .92) * h, r.uniform(4, 22); d = np.hypot(xx - x, yy - y); m = np.maximum(m, np.clip(1 - np.abs(d - q) / 2.2, 0, 1) * r.uniform(.4, .95))
    e = np.clip(1.25 - np.hypot((xx / w - .5) * 2.05, (yy / h - .5) * 2.05) + (n - .5) * .9, 0, 1); m = np.clip(m + .20 * n, 0, 1) * np.clip(e * 3, 0, 1); o = np.zeros((h, w, 4), np.uint8); o[..., :3] = (206, 214, 206); o[..., 3] = np.clip(m * 215, 0, 255).astype(np.uint8); Image.fromarray(o).save(path(name)); return path(name)
def gingham(name, a=(150, 44, 40), b=(196, 184, 150), n=6, w=480):
    c = w // (2 * n); i, j = np.mgrid[0:w, 0:w] // c % 2; m = (i + j) / 2; m = m * (.9 + .2 * noise(w, w, 40, 1, 4)); return keep(name, Image.fromarray(np.clip(np.array(b) + (np.array(a) - np.array(b)) * m[..., None], 0, 255).astype(np.uint8)))
def wreck(name, n, w=1500, h=880, seed=6):
    """The Wreck of the Patience, in oils, with exactly n gulls."""
    p = sky(name + '-s', w, h, seed, .40, (.24, .20)); im = np.array(Image.open(p)).astype(float); yy, xx = np.mgrid[0:h, 0:w]; r = np.random.RandomState(seed); s = int(h * .60)
    for k in range(7):      # heavy waves, one behind another
        y0 = s + 14 + k * k * 7; A = 9 + k * 6; L = 190 + k * 70; ph = r.uniform(0, 6); crest = y0 + A * np.sin(xx[0] / L * 6.28 + ph) + A * .5 * np.sin(xx[0] / L * 15 + ph * 2); below = yy > crest[None]; dep = np.clip((yy - crest[None]) / (30 + 14 * k), 0, 1); c = np.array((16, 58, 66)) * (.62 + .13 * k); g = c * (1.75 - 1.1 * dep[..., None]); im = np.where(below[..., None], g * (.8 + .4 * noise(h, w, 40, k, 4, 4))[..., None], im)
    I = Image.fromarray(np.clip(im, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(I)
    X, Y = w * .60, s + 48; d.polygon([(X - 250, Y - 74), (X - 190, Y + 14), (X + 160, Y + 60), (X + 262, Y - 96), (X + 200, Y - 62), (X - 60, Y - 40)], (30, 18, 14)); d.line([(X - 250, Y - 74), (X - 60, Y - 40), (X + 200, Y - 62), (X + 262, Y - 96)], (120, 82, 46), 7)
    for a, b, k in (((X - 110, Y - 44), (X - 190, Y - 330), 13), ((X + 60, Y - 44), (X + 20, Y - 384), 14), ((X + 190, Y - 60), (X + 300, Y - 250), 11)): d.line([a, b], (38, 24, 18), k); m = (a[0] + (b[0] - a[0]) * .7, a[1] + (b[1] - a[1]) * .7); d.line([(m[0] - 84, m[1] + 26), (m[0] + 84, m[1] - 10)], (38, 24, 18), 8); d.polygon([(m[0] - 76, m[1] + 30), (m[0] + 40, m[1] + 6), (m[0] + 18, m[1] + 96), (m[0] - 24, m[1] + 70), (m[0] - 58, m[1] + 112)], (128, 112, 84))
    for a, b in (((X - 190, Y - 330), (X + 20, Y - 384)), ((X + 20, Y - 384), (X + 262, Y - 96)), ((X - 190, Y - 330), (X - 250, Y - 74))): d.line([a, b], (30, 20, 16), 3)
    for k in range(3): x0 = -60 + k * 620; pts = [(x0 + 34 * i, h - 86 + 34 * math.sin(i * .7 + k * 2) + 16 * (k % 2)) for i in range(24)]; d.polygon(pts + [(x0 + 34 * 23, h), (x0, h)], (10, 34, 42)); d.line(pts, (150, 176, 168), 7)
    a = np.array(I).astype(float); g = noise(h, w, 9, 2, 3, .4); a = cv2.bilateralFilter(np.clip(a, 0, 255).astype(np.uint8), 9, 40, 9) * (.86 + .28 * g)[..., None] * np.array([1.04, .98, .86]); I = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(I)
    P = [(.10, .46, 1.0, -8), (.33, .33, 1.05, 10), (.86, .22, 1.1, -12), (.17, .13, .95, 14), (.47, .12, .9, -6), (.93, .50, 1.0, 8), (.22, .60, .9, -14), (.70, .10, .95, 6)]
    for (x, y, k, a) in P[:n]: gull(d, x * w, y * h, 62 * k, a)
    I.save(path(name)); return path(name)
def gull(d, x, y, s, a):
    """A white gull with black wing tips, big enough to count."""
    t = math.radians(a); R = lambda u, v: (x + (u * math.cos(t) - v * math.sin(t)) * s, y + (u * math.sin(t) + v * math.cos(t)) * s); W = [(-.98, -.12), (-.62, -.40), (-.22, -.10), (0, -.04), (.22, -.10), (.62, -.40), (.98, -.12), (.60, -.18), (.24, .10), (0, .16), (-.24, .10), (-.60, -.18)]; d.polygon([R(*q) for q in W], (16, 22, 26)); d.polygon([R(q[0] * .80, q[1] * .92 - .005) for q in W], (238, 236, 220)); d.ellipse([R(0, 0)[0] - .13 * s, R(0, 0)[1] - .12 * s, R(0, 0)[0] + .13 * s, R(0, 0)[1] + .20 * s], (244, 242, 228), (30, 34, 36), 2); q = R(0, .20); d.polygon([(q[0] - .035 * s, q[1]), (q[0] + .035 * s, q[1]), (q[0], q[1] + .11 * s)], (220, 150, 40))
def moths(name='moths', w=640, h=480, seed=2):
    im = Image.new('RGB', (w, h), (196, 186, 152)); d = ImageDraw.Draw(im); r = np.random.RandomState(seed)
    for i in range(4):
        for j in range(3):
            x, y = 90 + i * 153, 88 + j * 150; c = [(92, 62, 36), (70, 78, 62), (116, 92, 58), (62, 44, 50)][(i + j) % 4]; k = r.uniform(.8, 1.1)
            if (i, j) == (2, 1): d.rectangle([x - 26, y + 40, x + 26, y + 52], (222, 214, 186)); d.line([x - 3, y - 4, x + 3, y + 4], (90, 80, 60), 2); continue      # one has gone
            for s in (-1, 1): d.polygon([(x, y - 12 * k), (x + s * 56 * k, y - 34 * k), (x + s * 48 * k, y + 6 * k), (x, y + 8 * k)], c, (30, 22, 16)); d.polygon([(x, y), (x + s * 38 * k, y + 8 * k), (x + s * 26 * k, y + 34 * k), (x, y + 18 * k)], tuple(int(q * 1.3) for q in c), (30, 22, 16)); d.ellipse([x + s * 34 * k - 6, y - 18 * k, x + s * 34 * k + 6, y - 8 * k], (220, 190, 120), (30, 22, 16))
            d.ellipse([x - 5, y - 18, x + 5, y + 24], (44, 32, 24)); d.rectangle([x - 26, y + 40, x + 26, y + 52], (222, 214, 186))
    return keep(name, im)
def globe(name='globe', w=1400, h=700, seed=8):
    n = noise(h, w, 210, seed, 6); n = np.minimum(n, 1); n2 = np.concatenate([n[:, :w // 2], n[:, :w // 2][:, ::-1]], 1); a = np.where((n2 > .52)[..., None], np.array((172, 132, 74)) * (.8 + .5 * noise(h, w, 40, 3, 4))[..., None], np.array((38, 84, 82)) * (.8 + .4 * noise(h, w, 60, 4, 4))[..., None]); e = np.abs(cv2.Laplacian((n2 > .52).astype(np.float32), cv2.CV_32F)) > .1; a[cv2.dilate(e.astype(np.uint8), np.ones((3, 3))) > 0] = (50, 34, 20); im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im); [d.line([i * w / 24, 0, i * w / 24, h], (96, 74, 46), 2) for i in range(24)]; [d.line([0, i * h / 12, w, i * h / 12], (96, 74, 46), 2) for i in range(12)]; return keep(name, im)
def stripes(name, a, b, n=9, w=512, h=256, seed=0): j = (np.arange(w) * n * 2 // w % 2)[None, :, None]; m = np.where(j, np.array(a), np.array(b)) * np.ones((h, 1, 1)) * (.8 + .35 * noise(h, w, 50, seed, 5))[..., None]; return keep(name, Image.fromarray(np.clip(m, 0, 255).astype(np.uint8)))
def daub(name='daub', w=640, h=480, seed=5):
    """An unfinished oil of a gull who would not keep still."""
    a = np.array(Image.open(sky(name + '-s', w, h, seed, .45, (.75, .22)))).astype(float); n = noise(h, w, 60, seed, 5); m = np.clip((np.linspace(1.3, -.5, w)[None] + (n - .5) * 1.4) * 4, 0, 1)[..., None]; a = a * m + np.array((196, 184, 150)) * (.85 + .2 * n)[..., None] * (1 - m); im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im); d.ellipse([250, 210, 420, 320], (226, 224, 212), (60, 60, 60), 3); d.ellipse([370, 150, 440, 220], (232, 230, 218), (60, 60, 60), 3); d.polygon([(434, 178), (486, 192), (436, 200)], (210, 140, 40)); d.ellipse([408, 172, 418, 182], (20, 20, 20)); d.line([300, 318, 296, 372], (190, 120, 40), 6); d.line([340, 320, 342, 374], (190, 120, 40), 6); d.polygon([(250, 262), (170, 236), (256, 292)], (120, 126, 130)); [d.line([210 + 22 * i, 380, 230 + 22 * i, 396], (90, 70, 50), 2) for i in range(12)]; return oil(name, im)
def planks(name, c, w, h, pw, seed=0, ppm=256, damp=(), vertical=True, gap=5, nails=True, paintc=None):
    """Old boards, one unlike the next."""
    W, H = int(w * ppm), int(h * ppm); r = np.random.RandomState(seed); a = np.zeros((H, W, 3), np.float32); L = int(pw * ppm); x = 0
    while x < (W if vertical else H):
        k = int(L * r.uniform(.85, 1.15)); q = min(k, (W if vertical else H) - x); g = noise(H if vertical else W, max(q, 4), 12, r.randint(9999), 5, 1); g = cv2.resize(noise(60, max(q, 4), 9, r.randint(9999), 4), (max(q, 4), H if vertical else W), interpolation=cv2.INTER_CUBIC) * .7 + g * .3; col = np.array(c) * r.uniform(.72, 1.2); b = (col * (.5 + .95 * g[..., None]))[:, :q]; b[:, :gap] *= .16; b[:, gap:gap + 2] *= 1.25
        if paintc is not None: m = np.clip((noise(b.shape[0], q, 40, r.randint(9999), 6, .5) - .42) * 7, 0, 1)[..., None]; b = b * (1 - m) + np.array(paintc) * r.uniform(.85, 1.1) * (.8 + .3 * g[:, :q, None]) * m
        if nails: 
            for z in range(int(ppm * .3), b.shape[0], int(ppm * .9)): b[z - 3:z + 3, q // 4 - 3:q // 4 + 3] *= .25; b[z - 3:z + 3, 3 * q // 4 - 3:3 * q // 4 + 3] *= .25
        if vertical: a[:, x:x + q] = b
        else: a[x:x + q] = b.transpose(1, 0, 2)
        x += k
    return wall_over(name, Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)), damp, (), seed, .45, w, h, ppm, (.42, .52, .46))
def garden(name='garden', w=2048, h=1150, seed=61, cols=16, rows=(.16, .37, .58, .79), low=.80):
    """The storm seen through dirty panes: clouds, a black hedge of wind-blown trees, moss in the corners, two panes gone."""
    a = np.array(Image.open(sky(name + '-s', w, h, seed, 0, (.73, .20)))).astype(np.float32) * .92; yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); n = noise(h, w, 90, seed + 2, 6); r = np.random.RandomState(seed)
    for k, (b, c, q) in enumerate(((.60, (10, 30, 36), 170), (.68, (6, 20, 24), 110), (.76, (3, 11, 13), 70))): line = h * b + (noise(4, w, q, seed + 5 + k, 6)[0] - .5) * h * .42; m = np.clip((yy - line[None] + (n - .5) * 46) / 3, 0, 1)[..., None]; a = a * (1 - m) + np.array(c) * m
    I = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(I)
    for x0 in (.09, .30, .93): 
        x = x0 * w; y = h * .74; L = h * .5
        def br(x, y, L, t, k): 
            X, Y = x + math.cos(t) * L, y - math.sin(t) * L; d.line([(x, y), (X, Y)], (4, 13, 16), max(1, int(k)))
            if L > 22: [br(X, Y, L * r.uniform(.62, .8), t + s * r.uniform(.2, .55) - .10, k * .66) for s in (-1, 1)]
        br(x, y, L * .32, 1.45, 15)
    a = np.array(I).astype(np.float32); cw = w / cols; ys = [0] + [int(q * h) for q in rows] + [h]
    for i in range(cols):
        for j in range(len(ys) - 1):
            x0, x1, y0, y1 = int(i * cw), int((i + 1) * cw), ys[j], ys[j + 1]; q = a[y0:y1, x0:x1]; k = r.uniform(.72, 1.16); u = np.minimum(np.minimum(xx[y0:y1, x0:x1] - x0, x1 - xx[y0:y1, x0:x1]), y1 - yy[y0:y1, x0:x1]) / 26; g = np.clip(1 - u + (n[y0:y1, x0:x1] - .5) * 2.2, 0, 1)[..., None]; q = q * k + (6 if k > 1.05 else 0); q = q * (1 - .72 * g) + np.array((20, 34, 16)) * .72 * g; st = np.clip(noise(y1 - y0, x1 - x0, 14, r.randint(9999), 3, .12) - .55, 0, 1)[..., None]; a[y0:y1, x0:x1] = q * (1 - .5 * st)
            if (i, j) in ((13, 2), (4, 2)): I = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(I); d.polygon([(x0 + 10, y0 + 6), (x1 - 8, y0 + 20), (x1 - 16, y0 + (y1 - y0) * .5), (x0 + cw * .6, y0 + (y1 - y0) * .42), (x0 + cw * .42, y1 - 16), (x0 + 8, y0 + (y1 - y0) * .6)], (3, 10, 14)); d.line([(x0 + 10, y0 + 6), (x1 - 8, y0 + 20), (x1 - 16, y0 + (y1 - y0) * .5), (x0 + cw * .6, y0 + (y1 - y0) * .42), (x0 + cw * .42, y1 - 16), (x0 + 8, y0 + (y1 - y0) * .6), (x0 + 10, y0 + 6)], (84, 118, 118), 2); a = np.array(I).astype(np.float32)
            elif r.uniform() < .09: I = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)); crack(I, x0 + r.uniform(8, cw - 8), y0 + 4, 190, r.uniform(1.1, 2), r.randint(9999), 1, (92, 126, 126)); a = np.array(I).astype(np.float32)
    return keep(name, Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)))
def pollen(name, clean_=(), full=1.0, w=1024, h=512, seed=3, streak=False):
    """Yellow dust, with clean places where somebody has been sitting."""
    r = np.random.RandomState(seed); yy, xx = np.mgrid[0:h, 0:w]; n = noise(h, w, 50, seed, 6); m = np.clip(.52 + (n - .45) * 1.5, 0, 1) * full; sp = cv2.GaussianBlur((r.uniform(size=(h, w)) > .972).astype(np.float32), (0, 0), 1.6) * 5; m = np.clip(m * .82 + sp * .4 * (full > .3) + sp * .25 * full, 0, 1)
    for c, q in clean_: d = np.hypot((xx / w - c) / q, (yy / h - .46) / .60); d = np.minimum(d, np.hypot((np.abs(xx / w - c) - q * .48) / (q * .46), (yy / h - .15) / .50)); k = np.clip((d - .92 + (n - .5) * .22) * 9, 0, 1); m *= .03 + .97 * k; m = np.clip(m + .35 * np.exp(-((d - 1.12) / .07) ** 2) * n, 0, 1)
    if streak: m *= np.clip((noise(h, w, 40, seed + 4, 4, 9) - .42) * 3, 0, 1)
    o = np.zeros((h, w, 4), np.uint8); o[..., :3] = np.clip(np.array((226, 172, 28)) * (.72 + .5 * n)[..., None], 0, 255); o[..., 3] = (m * 235).astype(np.uint8); Image.fromarray(o).save(path(name)); return path(name)
def mosaic(name, seed=0, w=1024, h=256):
    """A band of broken tile: waves and shells."""
    im = Image.new('RGB', (w, h), (18, 40, 38)); d = ImageDraw.Draw(im); r = np.random.RandomState(seed); c = 16
    for i in range(w // c):
        for j in range(h // c): x, y = i * c, j * c; u = (i * c / w * 8) % 1; v = j * c / h; q = math.hypot(u - .5, v - 1.02); k = int(q * 9) % 3; col = ((190, 160, 92), (28, 98, 90), (206, 200, 172))[k] if q < .62 else ((16, 62, 62) if (i + j) % 5 else (40, 120, 110)); col = tuple(int(t * r.uniform(.7, 1.1)) for t in col); r.uniform() < .03 or d.rectangle([x + 1, y + 1, x + c - 2, y + c - 2], col)
    return keep(name, im)
def seaview(name='seaview', w=1600, h=1250, seed=71, horizon=.52, lx=.80):
    """What you see from the boathouse: a heavy sea, a ragged headland and the lighthouse on the end of it."""
    a = np.array(Image.open(sky(name + '-s', w, h, seed, 0, (.40, .07)))).astype(np.float32); s = int(h * horizon); yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); r = np.random.RandomState(seed)
    I = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(I); X = lx * w; P = [(X - 330, s + 8)] + [(X - 330 + 26 * i, s - 6 - 62 * math.sin(min(1, i / 11) * 1.4) * (.75 + .25 * r.uniform()) - (18 if 11 < i < 16 else 0)) for i in range(26)] + [(X + 340, s + 8)]; d.polygon(P, (7, 17, 24)); base = s - 66; top = base - 210
    d.polygon([(X - 24, base + 6), (X - 15, top + 34), (X + 15, top + 34), (X + 24, base + 6)], (176, 184, 176)); d.polygon([(X + 3, base + 6), (X + 2, top + 34), (X + 15, top + 34), (X + 24, base + 6)], (84, 104, 112))
    for q in (.36, .70): y = top + 34 + (base - top - 34) * q; d.polygon([(X - 15 - 9 * q, y), (X + 15 + 9 * q, y), (X + 16 + 9 * (q + .1), y + 27), (X - 16 - 9 * (q + .1), y + 27)], (120, 34, 36))
    d.rectangle([X - 20, top + 24, X + 20, top + 34], (18, 24, 32)); d.rectangle([X - 11, top - 2, X + 11, top + 24], (236, 214, 150)); d.polygon([(X - 17, top - 2), (X, top - 24), (X + 17, top - 2)], (110, 30, 32)); a = np.array(I).astype(np.float32)
    n = noise(h, w, 60, seed + 3, 5, 5)
    for k in range(9): y0 = s + 2 + 5 * k + 5.2 * k * k; A = 2 + 3.4 * k; L = 120 + 60 * k; ph = r.uniform(0, 6.28); cr = y0 + A * np.sin(xx[0] / L * 6.28 + ph) + A * .6 * np.sin(xx[0] / L * 14.2 + ph * 3); m = yy > cr[None]; dep = np.clip((yy - cr[None]) / (10 + 9 * k), 0, 1); c = np.array((20, 58, 70)) * (.55 + .07 * k); g = c * (1.9 - 1.25 * dep[..., None]) * (.7 + .6 * n[..., None]); foam = (np.clip(1 - dep * 5, 0, 1) * (n > .53))[..., None]; g = g * (1 - .7 * foam) + np.array((150, 178, 176)) * .7 * foam; a = np.where(m[..., None], g, a)
    g = np.exp(-((xx / w - .40) / (.02 + .10 * np.clip(yy / h - horizon, 0, 1))) ** 2) * (yy > s) * (n > .5); a += g[..., None] * np.array((90, 110, 96)); return keep(name, Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)))
def gauge(name='gauge', w=120, h=960):
    im = Image.new('RGB', (w, h), (196, 188, 160)); d = ImageDraw.Draw(im)
    for i in range(6):
        y = h - (i + .5) * h / 6; d.text((w * .68, y), 'I II III IV V VI'.split()[i], (24, 26, 30), font=font('fell', 62), anchor='mm')
        for k in range(4): z = h - (i + k / 4) * h / 6; d.line([0, z, w * (.42 if k == 0 else .22), z], (24, 26, 30), 7 if k == 0 else 4)
    a = np.array(im).astype(float) * (.62 + .5 * noise(h, w, 40, 2, 5))[..., None]; k = np.clip((np.linspace(0, 1, h) - .66) * 9, 0, 1)[:, None, None]; a = a * (1 - .62 * k) + np.array((26, 46, 30)) * .62 * k; return keep(name, Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)))
def storm(name='storm', w=2560, h=1480, seed=83, horizon=.678, moon=(.655, .20)):
    """Sky and sea for the title: towering cloud, a tired moon, and a sea in a temper. Only the left is ever seen low down."""
    a = np.array(Image.open(sky(name + '-s', w, h, seed, 0, moon))).astype(np.float32) * .86; s = int(h * horizon); yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); r = np.random.RandomState(seed); n = noise(h, w, 60, seed + 3, 5, 5); a *= (1 - .25 * np.clip((yy / h - .3) / .4, 0, 1))[..., None]
    for k in range(11):
        y0 = s + 3 + 7 * k + 3.4 * k * k; A = 1.5 + 2.4 * k; L = 90 + 42 * k; ph = r.uniform(0, 6.28); cr = y0 + A * np.sin(xx[0] / L * 6.28 + ph) + A * .6 * np.sin(xx[0] / L * 14.2 + ph * 3); m = yy > cr[None]; dep = np.clip((yy - cr[None]) / (8 + 7 * k), 0, 1); c = np.array((18, 52, 64)) * (.62 + .05 * k); g = c * (1.8 - 1.2 * dep[..., None]) * (.7 + .6 * n[..., None]); foam = (np.clip(1 - dep * 4, 0, 1) * (n > .54))[..., None]; g = g * (1 - .7 * foam) + np.array((150, 178, 176)) * .7 * foam; a = np.where(m[..., None], g, a)
    return keep(name, Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)))
def heath(name='heath', w=2048, seed=90): n, m = noise(w, w, 70, seed, 6), noise(w, w, 300, seed + 1, 4); c = np.array((30, 44, 34)) * (1 - m[..., None]) + np.array((58, 52, 38)) * m[..., None]; return keep(name, Image.fromarray(np.clip(c * (.45 + 1.1 * n[..., None]), 0, 255).astype(np.uint8)))
def masonry(name='masonry', c=(96, 104, 98), w=16.0, h=16.0, ppm=96, seed=92):
    """Big weathered blocks with streaks running down from everything that sticks out."""
    W, H = int(w * ppm), int(h * ppm); r = np.random.RandomState(seed); n = noise(H, W, 60, seed, 6); a = np.ones((H, W, 3)) * np.array(c) * (.62 + .75 * n)[..., None]; b = int(.52 * ppm); L = int(1.15 * ppm)
    for i in range(H // b + 1):
        for j in range(-1, W // L + 1): x = j * L + (L // 2 if i % 2 else 0); q = r.uniform(.86, 1.1); a[i * b:(i + 1) * b, max(0, x):max(0, x + L)] *= q; a[i * b:(i + 1) * b, max(0, x):max(0, x + 2)] *= .55
        a[i * b:i * b + 2] *= .55
    st = np.clip(cv2.resize(noise(12, W, 26, seed + 2, 5), (W, H), interpolation=cv2.INTER_CUBIC) - .5, 0, 1) * 1.7; return keep(name, Image.fromarray(np.clip(a * (1 - .6 * st)[..., None], 0, 255).astype(np.uint8)))
