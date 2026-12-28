"""The app's icon: Tess in a brass frame. appicon.py GAME_FOLDER"""
import sys, os, math, numpy as np; from PIL import Image, ImageDraw, ImageFilter
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); N = 2048; c = N / 2
def rr(d, r, w=N): m = Image.new('L', (N, N)); ImageDraw.Draw(m).rounded_rectangle([d, d, N - d, N - d], r, 255); return m
y, x = np.mgrid[0:N, 0:N].astype(float); a = np.arctan2(y - 1700, x - c); q = np.hypot(x - c, y - 900) / 1100; ray = (np.floor(a / math.pi * 36) % 2)[..., None]
k = np.clip(q, 0, 1)[..., None]; bg = (1 - k) * np.array([84, 150, 142.]) + k * np.array([9, 34, 38.]); bg += ray * (1 - k) * np.array([44, 34, 8.]); im = Image.fromarray(np.clip(bg, 0, 255).astype(np.uint8)).convert('RGBA')
f = Image.open(H + '/out/tess-face.png'); s = 1.62; f = f.resize((int(1080 * s), int(1200 * s)), Image.LANCZOS); sh = Image.new('RGBA', f.size, (0, 0, 0, 0)); sh.putalpha(f.getchannel('A').filter(ImageFilter.GaussianBlur(26)).point(lambda v: int(v * .6))); p = (int(c - f.width / 2 + 10), 1848 - f.height + 110); im.alpha_composite(sh, (p[0] + 26, p[1] + 26)); im.alpha_composite(f, (p[0], max(0, p[1]))) if p[1] >= 0 else im.alpha_composite(f.crop((0, -p[1], f.width, f.height)), (p[0], 0))
g = np.clip(.55 + .45 * np.sin((x + y) / 330 + 1.2), 0, 1)[..., None]; gold = Image.fromarray(((1 - g) * np.array([122, 80, 30.]) + g * np.array([246, 212, 132.])).astype(np.uint8)).convert('RGBA')
def ring(o, i, r):
    m = Image.composite(Image.new('L', (N, N), 0), rr(o, r), rr(i, max(10, r - (i - o)))); return m
im.paste(gold, (0, 0), ring(200, 236, 370)); im.paste(Image.new('RGBA', (N, N), (7, 22, 25, 255)), (0, 0), ring(236, 262, 334)); im.paste(gold, (0, 0), ring(262, 272, 308))
out = Image.new('RGBA', (N, N), (0, 0, 0, 0)); out.paste(im, (0, 0), rr(200, 370)); out.resize((1024, 1024), Image.LANCZOS).save(sys.argv[1] + '/build/icon.png', optimize=True)
