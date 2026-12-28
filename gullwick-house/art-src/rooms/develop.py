"""From render to picture: clean each lamp circuit, settle the light into cel steps, ink the edges, then stack the circuits
   so that the game can lay them over one another with 'screen' and get exactly the finished picture when all are lit."""
import numpy as np, cv2, json, OpenEXR, oidn
from PIL import Image
def srgb(x): x = np.clip(x, 0, None); return np.where(x <= .0031308, x * 12.92, 1.055 * np.power(x, 1 / 2.4) - .055)
def lum(x): return x @ np.array([.2126, .7152, .0722], np.float32)
def smooth(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def film(x): return np.clip((x * (2.51 * x + .03)) / (x * (2.43 * x + .59) + .14), 0, 1)
def steps(L, n, soft): s = np.log2(np.maximum(L, 1e-4)) * n; f = np.floor(s); return np.exp2((f + smooth(.5 - soft, .5 + soft, s - f)) / n)
class Shot:
    def __init__(s, o, k, haze=(.030, .062, .072)):
        s.info = json.load(open(o + '.json')); s.k = k; ch = {}
        for part in OpenEXR.File(o + '.exr').parts:
            for n, c in part.channels.items(): ch[n.split('.', 1)[1]] = c.pixels.astype(np.float32)
        s.alb = ch['Denoising Albedo'][..., :3]; dn = np.stack([ch['Denoising Normal.' + c] for c in 'XYZ'], -1); s.z = ch['Depth.Z']; s.nor = np.stack([ch['Normal.' + c] for c in 'XYZ'], -1); s.dif = ch['Diffuse Color'][..., :3]; s.emit = ch['Emission'][..., :3] if 'Emission' in ch else None
        s.g = {g: oidn.clean(ch['Combined_' + g][..., :3], s.alb, dn) for g in s.info['groups']}
        s.H, s.W = s.z.shape; s.u = max(1, k * 1.2); s.px = 1.2 * k; s.o = s.info['crop'][:2] if s.info.get('crop') else (0, 0); s.haze = haze
        zz = np.where(s.z > 1e4, 60, s.z).astype(np.float32); K = np.ones((3, 3), np.uint8); lap = np.abs(cv2.Laplacian(zz, cv2.CV_32F, ksize=3)) / np.maximum(zz, .1); d = sum(np.abs(cv2.Sobel(s.nor[..., i], cv2.CV_32F, 1, 0, ksize=3)) + np.abs(cv2.Sobel(s.nor[..., i], cv2.CV_32F, 0, 1, ksize=3)) for i in range(3)) / 8
        e = np.maximum(smooth(.010, .045, lap), smooth(.4, .95, d) * .75); e = cv2.dilate(e.astype(np.float32), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2, 2))) if k > .8 else e; s.ink = np.clip(cv2.GaussianBlur(e.astype(np.float32), (0, 0), .55 * s.u), 0, 1)[..., None]; s.zz = zz
        yy, xx = np.mgrid[0:s.H, 0:s.W].astype(np.float32); s.yy = yy; s.gx, s.gy = xx / s.px + s.o[0], yy / s.px + s.o[1]
    def poly(s, P, blur): m = np.zeros((s.H, s.W), np.float32); P = np.array([[(x - s.o[0]) * s.px, (y - s.o[1]) * s.px] for x, y in P]); cv2.fillPoly(m, [np.round(P * 16).astype(np.int32)], 1.0, cv2.LINE_AA, 4); return (cv2.GaussianBlur(m, (0, 0), blur) if blur else m), P
    def overlay(s, groups):
        out = np.zeros((s.H, s.W, 3), np.float32)
        for poly, c, a, g in s.info['shafts']:
            if g not in groups: continue
            m, P = s.poly(poly, 9 * s.px); top = P[:, 1].min(); bot = P[:, 1].max(); m *= np.clip(1.05 - (s.yy - top) / max(1, bot - top), .0, 1) ** .8; q = (s.gx + s.gy * .35); out += (m * (.82 + .18 * np.sin(q * .045) * np.sin(q * .021 + 1)))[..., None] * np.array(c) * a * .22
        if 'base' in groups:
            for poly, c, a, g in s.info['sheen']: out += s.poly(poly, .8 * s.px)[0][..., None] * np.array(c) * a * .35
        for (x, y), q, c, k, r, g in s.info['glow']:
            if g in groups: d = np.hypot(s.gx - x, s.gy - y) / (r * q); out += (np.exp(-(d * 1.6) ** 2 * 2) * .5 + np.exp(-(d * 5) ** 2) * .5)[..., None] * np.array(c) * k * .35
        return out
    def picture(s, groups, amount=.62, expose=1.15, sat=1.14):
        rgb = sum(s.g[g] for g in groups)
        if 'bolt' in groups and s.emit is not None:
            m = np.zeros((s.H, s.W), np.float32)
            for P in s.info['skies']: m = np.maximum(m, s.poly(P, 0)[0])
            rgb = rgb + (s.emit * m[..., None]) * np.array((1.2, 1.25, 1.4))
        base = np.maximum(s.dif, .02); light = rgb / (base + .03); L = lum(light); Ls = cv2.bilateralFilter(np.log2(np.maximum(L, 1e-4)).astype(np.float32), 9, .55, 4 * s.u); q = steps(np.exp2(Ls), .95, .2); cel = rgb * (q / np.maximum(L, 1e-4))[..., None]; spec = np.maximum(rgb - cel * 1.7, 0) * .6; x = rgb * (1 - amount) + (cel + spec) * amount
        air = np.clip((s.zz - 6.5) / 5, 0, 1)[..., None] * np.array(s.haze, np.float32) * .55; x = x * (1 - s.ink * .9) + air + s.overlay(groups)
        br = np.minimum(np.maximum(x - .9, 0), 3); x = x + .10 * cv2.GaussianBlur(br, (0, 0), 14 * s.px) + .10 * cv2.GaussianBlur(br, (0, 0), 40 * s.px)
        g = lum(x)[..., None]; x = np.maximum(g + (x - g) * sat, 0); img = srgb(film(x * expose)).astype(np.float32); p = cv2.bilateralFilter(img, 7, .07, 3 * s.u); img = p + (img - p) * .4
        return np.clip(img * (1 - .38 * np.clip(np.hypot((s.gx - 800) / 1000, (s.gy - 430) / 620) - .45, 0, 1)[..., None] ** 1.3), 0, 1)
    def stack(s, order=None):
        """[(name, picture)]: the base, then one 'screen' layer for each circuit. Lightning comes last and is left out of the finished picture."""
        gs = [g for g in (order or s.info['groups']) if g not in ('base', 'bolt') and g in s.g]; on = ['base']; S = s.picture(on); out = [('base', S)]
        for g in gs: on.append(g); N = np.maximum(s.picture(on), S); out.append((g, screen(S, N))); S = N
        full = S
        if 'bolt' in s.g: out.append(('bolt', screen(S, np.maximum(s.picture(on + ['bolt']), S))))
        return full, out
def screen(a, b): L = np.clip(1 - (1 - b) / np.maximum(1 - a, .004), 0, 1); return L * np.clip((.985 - a) / .03, 0, 1)
def save(path, img, a=None, quality=84):
    x = (np.clip(img, 0, 1) * 255 + .5).astype(np.uint8); x = np.dstack([x, (np.clip(a, 0, 1) * 255 + .5).astype(np.uint8)]) if a is not None else x; Image.fromarray(x).save(path, **({'quality': quality, 'method': 6} if path.endswith('webp') else {}))
