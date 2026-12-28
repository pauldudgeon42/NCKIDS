"""Every clue, tool, treasure and gadget, modelled to match what its text says, on its own with nothing behind it."""
import sys, os, time, math, contextlib; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pk import *; from pk import _nodes; import pk, ptex as T, finish as Fin, numpy as np, traceback
from PIL import Image, ImageDraw, ImageFilter
PROPS = {}; FOCUS = []
def prop(name, elev=18, az=-24, roll=0, k=1.0):
    def d(f): PROPS[name] = (f, elev, az, roll, k); return f
    return d
gold = lambda: brass(.2, (.86, .56, .18)); silver = lambda: worn('silver', (.82, .84, .87), .18, 1); dull = lambda: brass(.4, (.58, .38, .15))
def loft(P, A, B, mat, n=28, up=(0, 0, 1), sharp=180, cap=True):
    """A soft body: ellipses (half width A, half height B) strung along a line."""
    P = np.array(P, float); Tn = np.gradient(P, axis=0); co = []
    for p, t, a, b in zip(P, Tn, A, B):
        t = t / np.linalg.norm(t); u = np.cross(t, up); u /= np.linalg.norm(u) + 1e-9; v = np.cross(u, t); co += [p + u * a * math.cos(q) + v * b * math.sin(q) for q in np.linspace(0, 2 * math.pi, n, endpoint=False)]
    m = len(P); f = [[i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j] for i in range(m - 1) for j in range(n)]
    if cap: f += [list(range(n))[::-1], [(m - 1) * n + j for j in range(n)]]
    return mesh(co, f, mat, sharp=sharp)
def spline(pts, n=40): return smoothline(np.array(pts, float), n)
def gem(x, y, z, r, c, flat=.7, n=8, tilt=(90, 0)): turn(x, y, z, [(0, -r * .75 * flat), (r * .7, -r * .2 * flat), (r, 0), (r * .72, r * .34 * flat), (0, r * .36 * flat)], jewel(c), n, sharp=1, tilt=tilt)
@once
def jewel(c): m = material('jewel', c, .06, spec=1); p = m.node_tree.nodes['Principled BSDF']; p.inputs['Emission Color'].default_value = (*c, 1); p.inputs['Emission Strength'].default_value = .22; return m
@once
def pearl(): return material('pearl', (.86, .82, .76), .16, spec=.9, sheen=.4)
@once
def flat(c, rough=.7, emit=0): return material('flat', c, rough, emit=emit, spec=.25)
# ---------- paper ----------
INK, RED, BLUE = (38, 28, 30), (164, 28, 30), (34, 58, 104)
def sheetpic(name, w, h, draw, base=(226, 208, 168), rag=5, seed=0, folds=(), stain=.5, square=False):
    """Old paper, drawn at twice the size: torn edges, stains and folds."""
    im = Image.new('RGB', (w, h), base); d = ImageDraw.Draw(im); draw(im, d); a = np.array(im).astype(float); g = T.noise(h, w, 170, seed + 5, 5); f = T.noise(h, w, 5, seed + 6, 2); yy, xx = np.mgrid[0:h, 0:w]; e = np.minimum(np.minimum(xx, w - xx), np.minimum(yy, h - yy)) / min(w, h)
    k = (1 - stain * .42 * np.clip(g * 1.7 - .55, 0, 1)) * (.93 + .12 * f) * (1 - .32 * np.exp(-e * 22)); a *= k[..., None] * np.array([1, .98 , .93]) ** (stain * 1.2)
    for ax, q in folds: c = (yy / h if ax == 'h' else xx / w) - q; a *= (1 - .30 * np.exp(-(c * 420) ** 2) + .10 * np.exp(-((c - .006) * 260) ** 2) - .07 * (c > 0) * np.exp(-c * 5))[..., None]
    al = np.full((h, w), 255.)
    if not square: n1 = T.noise(h, w, 26, seed + 9, 4) * rag * 3.2; al = np.clip((np.minimum(np.minimum(xx, w - xx), np.minimum(yy, h - yy)) - n1) * 1.4, 0, 1) * 255
    im = Image.fromarray(np.dstack([np.clip(a, 0, 255), al]).astype(np.uint8), 'RGBA'); p = T.path('p-' + name); im.save(p); return p
def text(d, xy, s, f='fell', size=60, c=INK, anchor='mm', w=None, stroke=0):
    q = T.font(f, size)
    while w and d.textlength(s, font=q) > w: size -= 2; q = T.font(f, size)
    d.text(xy, s, c, font=q, anchor=anchor, stroke_width=stroke); return size
def featherink(im, x, y, s, rot=-30, c=(24, 24, 32), a=235):
    """The magpie's feather, drawn in ink."""
    S = 700; t = Image.new('RGBA', (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(t); L = []; R = []
    for i in range(61): q = i / 60; k = 92 * math.sin(math.pi * min(1, q * .96 + .02)) ** .62 * (1 - .15 * q); L.append((S / 2 - k * .8, 40 + 480 * q)); R.append((S / 2 + k, 40 + 480 * q))
    d.polygon(L + R[::-1], (*c, a)); cl = (0, 0, 0, 0)
    d.polygon([(S / 2 + 14, 150), (S / 2 + 58, 190), (S / 2 + 66, 330), (S / 2 + 44, 440), (S / 2 + 12, 470)], cl)
    for q, side, k in ((.24, -1, 60), (.5, 1, 80), (.62, -1, 66), (.8, 1, 60)): yy = 40 + 480 * q; d.polygon([(S / 2, yy + 30), (S / 2 + side * 130, yy - k * .5), (S / 2 + side * 130, yy - k * .5 + 16)], cl)
    d.line([(S / 2, 70), (S / 2, 660)], (*c, 255), 9); t = t.rotate(rot, resample=Image.BICUBIC).resize((s, s), Image.LANCZOS); im.paste(t, (int(x - s / 2), int(y - s / 2)), t)
def scrawl(d, x, y, w, n, gap, c=(70, 58, 60), k=4, seed=0):
    r = np.random.RandomState(seed)
    for i in range(n): L = w * (r.uniform(.5, .8) if i == n - 1 else r.uniform(.9, 1)); X = np.arange(0, L, 7); d.line([(x + q, y + i * gap + math.sin(q * .16 + r.uniform(0, 6)) * 5 * r.uniform(.3, 1)) for q in X], c, k)
def leaf_(tex, w, h, x=0, y=0, z=.004, rot=0, curl=.05, sag=0, seed=0, n=22, emit=0):
    """A sheet of paper lying down, its corners lifting."""
    r = np.random.RandomState(seed); m = paper(tex, .85, alpha=True, spec=.15, emit=emit); g = []; c = r.uniform(.4, 1, 4)
    for i in range(n):
        for j in range(n):
            u, v = j / (n - 1), i / (n - 1); X, Y = (u - .5) * w, (v - .5) * h; e = [(1 - u) * (1 - v), u * (1 - v), (1 - u) * v, u * v]; lift = sum(c[q] * max(0, e[q] - .45) ** 1.5 * 5 for q in range(4)); Z = z + curl * lift + sag * math.sin(u * math.pi) + .006 * math.sin(u * 9 + v * 6 + seed); t = math.radians(rot); g.append([x + X * math.cos(t) - Y * math.sin(t), y + X * math.sin(t) + Y * math.cos(t), Z])
    uv = [(j / (n - 1), i / (n - 1)) for i in range(n) for j in range(n)]; return mesh(g, [[i * n + j, i * n + j + 1, (i + 1) * n + j + 1, (i + 1) * n + j] for i in range(n - 1) for j in range(n - 1)], m, uv=uv, sharp=180)
def feather(x, y, z, L=.6, rot=0, tilt=0, seed=0, w=.2):
    """A magpie's feather: white, edged in black, with a green and blue shine."""
    p = T.path('p-feather3')
    if not os.path.exists(p):
        W, H = 420, 1200; S = np.zeros((H, W, 4)); yy, xx = np.mgrid[0:H, 0:W]; q = yy / H; u = (xx - W * .45) / (W * .5); k = np.sin(np.pi * np.clip(q * .99 + .015, 0, 1)) ** .55 * np.where(q > .8, np.clip((1 - q) / .2, 0, 1) ** .8, 1); lim = np.where(u < 0, .72, 1.0) * k; b = np.sin((yy + np.abs(u) * 210) * .33) * .5 + .5; g = T.noise(H, W, 30, 3, 4)
        white = (u > .05) & (u < lim * .78) & (q > .16) & (q < .84); blk = np.array([14, 16, 26]) * (.7 + .6 * b[..., None]); sh = np.exp(-((u + .22) / .2) ** 2)[..., None] * np.clip(1.4 - np.abs(q - .42)[..., None] * 3, 0, 1) * np.array([5, 26, 32]) + np.exp(-((u - .86 * lim) / .12) ** 2)[..., None] * np.array([10, 14, 34]) * (q[..., None] < .7); col = blk + sh; wc = np.array([236, 234, 226]) * (.86 + .14 * b[..., None]); wm = cv2.GaussianBlur(white.astype(np.float32), (0, 0), 5)[..., None]; col = col * (1 - wm) + wc * wm
        ed = np.clip((lim - np.abs(u)) * 60 - g * 5 * (b > .7), 0, 1); 
        for q0, s, dd in ((.30, 1, .05), (.55, -1, .05), (.66, 1, .06), (.82, -1, .06)): t = q - q0 + np.abs(u) * .16; ed *= 1 - np.clip(1.2 - np.abs(t) / (.010 * np.abs(u) * 2 + 1e-4), 0, 1) * (np.sign(u) == s) * (np.abs(u) > .25)
        Image.fromarray(np.dstack([np.clip(col, 0, 255), ed * 255]).astype(np.uint8), 'RGBA').save(p)
    with group((x, y, z), rot, tilt):
        n = 20; g = [[(v - .45) * w * 1.0, u * L, .05 * L * math.sin(u * 2.6) + .02 * L * (abs(v - .45) * 2) ** 2] for u in np.linspace(0, 1, n) for v in np.linspace(0, 1, 9)]; mesh(g, [[i * 9 + j, i * 9 + j + 1, (i + 1) * 9 + j + 1, (i + 1) * 9 + j] for i in range(n - 1) for j in range(8)], paper(p, .75, alpha=True, spec=.12), uv=[(v, 1 - u) for u in np.linspace(0, 1, n) for v in np.linspace(0, 1, 9)], sharp=180)
        rod([(0, u * L, .05 * L * math.sin(u * 2.6) + .004) for u in np.linspace(.03, 1.26, 24)], [.0025, .007], flat((.62, .58, .5), .4), 8)
import cv2
def holes(img, a, c, k, glow_=False):
    """Glass: whatever is closed in by the frame gets a clear tint."""
    m = (a < .35).astype(np.uint8); m = np.pad(m, 1, constant_values=1); f = m.copy(); cv2.floodFill(f, None, (0, 0), 2); h = cv2.GaussianBlur(cv2.dilate((f == 1).astype(np.float32)[1:-1, 1:-1], np.ones((3, 3))), (0, 0), .8); H, W = a.shape; yy, xx = np.mgrid[0:H, 0:W] / H
    t = np.ones((H, W)) * k
    if glow_: q = np.argwhere(h > .5); cy, cx = q.mean(0) / H; t = k * (.35 + .9 * np.exp(-(((xx - cx) / .13) ** 2 + ((yy - cy) / .18) ** 2)))
    else: t = t * (.75 + .5 * (xx + yy) / 2)
    m = np.clip(h * t, 0, 1) * (1 - a); na = a + m; return (img * a[..., None] + np.array(c) * m[..., None]) / np.maximum(na, 1e-4)[..., None], na
def lens(img, a):
    """A close-up, as if seen through the magnifying glass: a round view in a brass ring."""
    H, W = a.shape; yy, xx = np.mgrid[0:H, 0:W]; u, v = (xx - W / 2 + .5) / (W / 2), (yy - H / 2 + .5) / (H / 2); r = np.hypot(u, v); px = 2 / W; bg = np.array([.035, .075, .085]) * (1.3 - .6 * r)[..., None]; im = img * a[..., None] + bg * (1 - a[..., None]); im = im * (1 - .55 * np.clip((r - .55) / .4, 0, 1) ** 2)[..., None]
    g = np.exp(-(((u + .42) * .7 + (v + .62) * .7) / .16) ** 2) * np.exp(-((r - .74) / .07) ** 2) * .55; im = im + g[..., None] * np.array([.9, 1, 1]); t = np.clip((r - .875) / .10, 0, 1); lit = np.clip(.62 - .55 * (u * .6 + v * .8) * np.cos(np.pi * t) * 1.0, 0, 1.2); ring = np.array([.86, .60, .24]) * (.30 + .85 * lit)[..., None]; q = np.where(lit > .75, 1.18, np.where(lit > .45, 1.0, .72))[..., None]; ring = ring * q
    k = np.clip((r - .875) / px / 2 + .5, 0, 1)[..., None]; im = im * (1 - k) + ring * k; ink = np.maximum(np.exp(-((r - .875) / (1.6 * px)) ** 2), np.exp(-((r - .985) / (2 * px)) ** 2))[..., None]; im = im * (1 - ink * .85); return np.clip(im, 0, 1), np.clip((.995 - r) / px + .5, 0, 1)
@contextlib.contextmanager
def noink():
    """Fine things (hairs, jets, petals) keep their own colour instead of being inked over."""
    b = set(bpy.context.scene.objects); yield
    for o in bpy.context.scene.objects:
        if o not in b: o.pass_index = 1
# ---------- the camera, the light and the finish ----------
def setup(elev, az, roll, k):
    dg = bpy.context.evaluated_depsgraph_get(); dg.update(); P = []
    for o in bpy.context.scene.objects:
        if o.type != 'MESH' or o.get('ghost'): continue
        e = o.evaluated_get(dg); m = e.to_mesh(); v = np.zeros(len(m.vertices) * 3); m.vertices.foreach_get('co', v); M = np.array(e.matrix_world); P.append(v.reshape(-1, 3) @ M[:3, :3].T + M[:3, 3]); e.to_mesh_clear()
    P = np.concatenate(P); e, a = math.radians(elev), math.radians(az); D = np.array([math.sin(a) * math.cos(e), -math.cos(a) * math.cos(e), math.sin(e)]); R = np.array([math.cos(a), math.sin(a), 0]); U = np.cross(R, -D); U = -U if U[2] < 0 else U
    q = math.radians(roll); R, U = R * math.cos(q) + U * math.sin(q), U * math.cos(q) - R * math.sin(q); u, v, w = P @ R, P @ U, P @ D; c = R * (u.min() + u.max()) / 2 + U * (v.min() + v.max()) / 2 + D * (w.min() + w.max()) / 2; S = max(u.max() - u.min(), v.max() - v.min()) * 1.07 / k
    if FOCUS: S = FOCUS[2]; c = c + R * ((np.array([FOCUS[0], 0, FOCUS[1]]) - c) @ R) + U * ((np.array([FOCUS[0], 0, FOCUS[1]]) - c) @ U)
    from mathutils import Matrix
    cam = bpy.data.cameras.new('c'); cam.type = 'ORTHO'; cam.ortho_scale = S; cam.clip_end = 100 * S + 100; o = bpy.data.objects.new('c', cam); bpy.context.scene.collection.objects.link(o); M = Matrix([[R[0], U[0], D[0], 0], [R[1], U[1], D[1], 0], [R[2], U[2], D[2], 0], [0, 0, 0, 1]]); M.translation = Vector(c + D * 6 * S); o.matrix_world = M; bpy.context.scene.camera = o
    at_ = lambda x, y, z: tuple(c + (R * x + U * y + D * z) * S); s2 = S * S
    world((.16, .18, .20), .7); light('AREA', at_(-1.1, 1.3, 1.5), tuple(c), 62 * s2, (1, .84, .62), .8 * S); light('AREA', at_(1.5, .5, -.7), tuple(c), 95 * s2, (.30, .76, .86), .9 * S); light('AREA', at_(-1.0, .9, -1.2), tuple(c), 34 * s2, (1, .78, .5), .7 * S); light('AREA', at_(1.3, -.5, 2.0), tuple(c), 15 * s2, (.7, .8, .95), 1.6 * S)
def human_images():
    import human
    for k, v in vars(human).items():
        if isinstance(v, dict) and v and all(type(q).__name__ in ('Image', 'bpy_struct') for q in list(v.values())[:1]): v.clear()
def make(name, size=512, samples=56, after=None):
    t = time.time(); f, elev, az, roll, k = PROPS[name]; fresh(); reset(); FOCUS.clear(); pk._group.clear(); human_images(); pk.clear(); extra = f(); setup(elev, az, roll, k); o = T.HERE + '/out/props/' + name; os.makedirs(T.HERE + '/out/props', exist_ok=True); bpy.context.scene.cycles.volume_bounces = 0; render(o + '.exr', size, size, samples, bounces=5)
    img, a = Fin.finish(o + '.exr', amount=.62, per=1.0, width=2 if size >= 400 else 1, expose=1.12, sat=1.16, paint=False, bare=True)
    if extra: img, a = extra(img, a)
    Fin.save(o + '.png', img, a); os.remove(o + '.exr'); print('PROP', name, round(time.time() - t, 1), flush=True)
def sheetof(names, out, k=200, cols=8, bg=(52, 44, 40)):
    rows = -(-len(names) // cols); S = Image.new('RGB', (cols * k, rows * (k + 18)), bg); d = ImageDraw.Draw(S)
    for i, n in enumerate(names):
        p = T.HERE + f'/out/props/{n}.png'; x, y = i % cols * k, i // cols * (k + 18)
        if os.path.exists(p): im = Image.open(p).resize((k - 12, k - 12), Image.LANCZOS); S.paste(im, (x + 6, y + 2), im)
        d.text((x + 6, y + k), n, (230, 220, 200))
    S.save(out)
if __name__ == '__main__':
    import props1, props2, props3, props4, dog  # noqa: they fill PROPS
    a = [q for q in sys.argv[1:] if q[0] != '-' and '/' not in q or q.endswith('.png')]; big = '--big' in sys.argv
    if '--sheet' in sys.argv: sheetof([n for n in sys.modules['props'].PROPS if not a[1:] or any(n.startswith(q) for q in a[1:])], a[0]); sys.exit()
    P = sys.modules['props']; names = [n for n in P.PROPS if any(n == q or (q.endswith('*') and n.startswith(q[:-1])) for q in a)] or (list(P.PROPS) if not a else []); 
    if '--part' in sys.argv: i, n = map(int, sys.argv[sys.argv.index('--part') + 1].split('/')); names = names[i::n]
    for n in names:
        try: P.make(n, 512 if big else 200, 72 if big else 14)
        except Exception: print('FAILED', n); traceback.print_exc(limit=-3)
