"""The clues: marks the thief left, letters, timers, and the other things Tess turns up."""
from props import *; from pk import _nodes
rot2 = lambda x, y, a: (x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a))
def many(name, values, elev=18, az=-24, roll=0, k=1.0):
    def d(f):
        for v in values: PROPS[f'{name}_{v}'] = ((lambda v: lambda: f(v))(v), elev, az, roll, k)
        return f
    return d
# ---------- marks the thief left ----------
def pillow(w, d, h, mat, z=0, n=28, dent=0):
    g = []; 
    for s in (1, -1):
        rows = []
        for i in range(n):
            for j in range(n):
                u, v = 2 * j / (n - 1) - 1, 2 * i / (n - 1) - 1; k = (max(0, (1 - u ** 4) * (1 - v ** 4))) ** .55; pin = 1 - .09 * (abs(u * v)) ** 3 * -1 - .10 * (1 - abs(u)) * v * v * 0; x = u * w / 2 * (1 - .07 * (1 - v * v) * abs(u) ** 6); y = v * d / 2 * (1 - .07 * (1 - u * u) * abs(v) ** 6); dd = dent * math.exp(-((u - .05) ** 2 + (v + .05) ** 2) * 5) if s > 0 else 0; rows.append((x, y, z + h / 2 + s * h / 2 * k - dd * h))
        g.append(mesh(rows, [[i * n + j, i * n + j + 1, (i + 1) * n + j + 1, (i + 1) * n + j][::s] for i in range(n - 1) for j in range(n - 1)], mat, sub=1, sharp=180))
    e = [(u, -1) for u in np.linspace(-1, 1, 24)] + [(1, v) for v in np.linspace(-1, 1, 24)] + [(u, 1) for u in np.linspace(1, -1, 24)] + [(-1, v) for v in np.linspace(1, -1, 24)]; return [(u * w / 2 * (1 - .07 * (1 - v * v) * abs(u) ** 6), v * d / 2 * (1 - .07 * (1 - u * u) * abs(v) ** 6), z + h / 2) for u, v in e]
@many('hair', ['dark', 'red', 'silver'], 40, -18)
def _(v):
    edge = pillow(1.0, .84, .30, stuff('velvet', (.20, .008, .018), 'plain', rough=.62, scale=.05), dent=.18); rod(edge, .017, gold(), 8)
    for sx in (-1, 1):
        for sy in (-1, 1):
            x, y = sx * .485, sy * .405; ball(x * 1.05, y * 1.05, .15, .035, gold(), n=12)
            for i in range(9): a = math.atan2(sy, sx) + (i - 4) * .16; rod(spline([(x * 1.06, y * 1.06, .14), (x * 1.06 + .06 * math.cos(a), y * 1.06 + .06 * math.sin(a), .11), (x * 1.06 + .12 * math.cos(a), y * 1.06 + .12 * math.sin(a), .03)], 8), .010, gold(), 6)
    c = {'dark': (.006, .004, .005), 'red': (.95, .22, .04), 'silver': (.92, .92, .90)}[v]; m = material('hair', c, .3, spec=.8, emit=0 if v == 'dark' else .35)
    # one long hair, curled on the pile, and a pool of lamplight under it so it can be seen
    P = spline([(-.36, -.10, 0), (-.20, .12, 0), (.02, .16, 0), (.17, .02, 0), (.06, -.12, 0), (-.08, -.02, 0), (.04, .12, 0), (.26, .06, 0), (.38, -.16, 0)], 160); h = .30
    def top(x, y): u, w = 2 * x, 2 * y / .84; k = max(0, (1 - u ** 4) * (1 - w ** 4)) ** .55; return h / 2 + h / 2 * k - .18 * h * math.exp(-((u - .05) ** 2 + (w + .05) ** 2) * 5)
    with noink(): rod([(x, y, top(x, y) + .012) for x, y, _ in P], .0060 if v != 'dark' else .0068, m, 6)
def clapper():
    b = brass(.25); rod([(0, 0, .30), (0, 0, .95)], .026, iron((.10, .10, .11), .35), 14); turn(0, 0, 0, [(0, 0), (.05, .005), (.15, .06), (.18, .14), (.15, .23), (.06, .30), (.035, .34), (0, .34)], b, 40); rod([(.055 * math.cos(t), 0, 1.0 + .055 * math.sin(t)) for t in np.linspace(0, 6.3, 30)], .020, iron((.10, .10, .11), .35), 10); turn(0, 0, .13, [(.178, 0), (.186, .01), (.178, .02)], gold(), 40)
@prop('height_tall', 14, -20)
def _():
    with group((0, 0, .18), 0) as g: g.rotation_euler = (math.radians(6), math.radians(62), 0); clapper()
    # the bracket it hung from, high on the wall: a hook and a torn screw
    rod(spline([(1.0, .05, .62), (1.03, .04, .72), (1.10, .03, .76), (1.16, .03, .70), (1.14, .03, .62)], 20), .016, iron(), 10)
@prop('height_short', 26, -20)
def _():
    m = stuff('cover', (.52, .44, .28), 'linen', scale=.04); st = stuff('stripe', (.34, .05, .06), 'linen', scale=.04); n = 40; g = []
    for i in range(n):
        for j in range(n): u, v = 2 * j / (n - 1) - 1, 2 * i / (n - 1) - 1; x, y = u * .62, v * .44; r = T_noise(u, v); g.append((x + .02 * math.sin(v * 5), y + .02 * math.sin(u * 6), .03 + .05 * r + .10 * math.exp(-((y - .16) / .10) ** 2) * (abs(u) < .9) * .9))
    p = T.path('p-cover'); W, H = 1300, 920; im = Image.new('RGB', (W, H), (206, 186, 142)); d = ImageDraw.Draw(im); [d.line([(x, 0), (x, H)], (150, 60, 54), 9) for x in range(40, W, 118)]; d.rectangle([12, 12, W - 12, H - 12], None, (120, 40, 40), 14); im = im.convert('RGBA'); 
    def shoe(x, y, a, s): t = Image.new('RGBA', (400, 760), (0, 0, 0, 0)); q = ImageDraw.Draw(t); c = (52, 40, 36, 225); o = spline([(200, 20, 0), (300, 70, 0), (318, 220, 0), (270, 380, 0), (262, 470, 0), (150, 470, 0), (112, 330, 0), (78, 200, 0), (110, 70, 0), (200, 20, 0)], 80); q.polygon([(k[0], k[1]) for k in o], c); q.rounded_rectangle([140, 510, 272, 690], 54, c); al = np.array(t).astype(float); al[..., 3] *= .35 + .75 * (T.noise(760, 400, 26, int(x), 4) > .47); t = Image.fromarray(np.clip(al, 0, 255).astype(np.uint8), 'RGBA'); t = t.rotate(a, expand=True, resample=Image.BICUBIC); t = t.resize((int(t.width * s), int(t.height * s))); im.paste(t, (x, y), t)
    shoe(270, 300, 14, .72); shoe(640, 330, -8, .72); im.convert('RGB').save(p); mesh(g, [[i * n + j, i * n + j + 1, (i + 1) * n + j + 1, (i + 1) * n + j] for i in range(n - 1) for j in range(n - 1)], paper(p, .9, spec=.1), solid=.012, sub=1, uv=[(j / (n - 1), i / (n - 1)) for i in range(n) for j in range(n)])
    with group((-.56, .20, .20), 0) as e: e.rotation_euler = (math.radians(3), math.radians(84), math.radians(4)); clapper()
def T_noise(u, v): return .5 + .5 * math.sin(u * 7 + v * 3) * math.sin(v * 8 - u * 2)
@many('hand', ['left', 'right'], 34, -8)
def _(v):
    s = -1 if v == 'left' else 1; m = stuff('cord', (.62, .36, .09), 'knit', scale=.5); b = gold()
    # an overhand knot in thick gold cord with tasselled ends: the two hands tie it as mirror images
    K = [(-.80, .04, .06), (-.52, .02, .06), (-.26, -.06, .07), (.02, -.17, .17), (.24, -.02, .10), (.16, .19, .05), (-.08, .20, .16), (-.21, .02, .20), (-.10, -.18, .07), (.12, -.16, .04), (.22, .08, .19), (.40, .10, .10), (.62, .02, .06), (.84, -.04, .06)]; P = spline([(x * s, y, z) for x, y, z in K], 150); rod(P, .052, m, 14)
    Tn = np.gradient(P, axis=0); 
    for k in range(3):    # the twist in the cord
        co = []
        for i, (p, t) in enumerate(zip(P, Tn)): t = t / np.linalg.norm(t); u = np.cross(t, [0, 0, 1]); u /= np.linalg.norm(u) + 1e-9; w = np.cross(u, t); a = s * i * .55 + k * 2.094; co.append(p + (u * math.cos(a) + w * math.sin(a)) * .040)
        rod(co, .026, m, 8)
    for e, d in ((P[0], P[0] - P[3]), (P[-1], P[-1] - P[-4])):
        d = d / np.linalg.norm(d); a = math.degrees(math.atan2(d[1], d[0])); ball(*(e + d * .03), .072, b, n=20)
        for i in range(22): t = 2 * math.pi * i / 22; o = np.array([0, math.cos(t), math.sin(t)]) * (.020 + .030 * (i % 2)); o = np.array([-o[1] * d[1], o[1] * d[0], o[2]]); q = e + d * .08 + o; rod([q, q + d * .10 + o * .6, q + d * .22 + o * 1.0 - [0, 0, .03]], .011, m, 6)
@many('shoes', ['hobnail', 'smooth', 'rubber'], 52, -14)
def _(v):
    W, H = 1500, 760; b = np.zeros((H, W)) + 118; im = Image.new('L', (W, H), 128); d = ImageDraw.Draw(im); d.rectangle([34, 34, W - 34, H - 34], None, 200, 12); 
    text(d, (W / 2, 190), 'THE GULLWICK', size=150, c=30); text(d, (W / 2, 350), 'COLLECTION', size=150, c=30); d.line([(330, 455), (1170, 455)], 40, 6); text(d, (W / 2, 560), 'PLEASE DO NOT TOUCH', size=82, c=40)
    h = np.array(im).astype(float); pr = Image.new('L', (620, 1500), 0); q = ImageDraw.Draw(pr); sole = spline([(310, 20, 0), (470, 90, 0), (530, 300, 0), (480, 560, 0), (430, 780, 0), (450, 900, 0), (180, 900, 0), (190, 760, 0), (120, 540, 0), (90, 300, 0), (160, 90, 0), (310, 20, 0)], 120); S = [(p[0], p[1]) for p in sole]; heel = [150, 1010, 480, 1400]
    mask = Image.new('L', pr.size, 0); mq = ImageDraw.Draw(mask); mq.polygon(S, 255); mq.rounded_rectangle(heel, 130, 255)
    if v == 'hobnail':
        M = np.array(mask); [q.ellipse([x - 22, y - 22, x + 22, y + 22], 255) for r, y in enumerate(range(100, 1390, 88)) for x in range(130 + (r % 2) * 45, 520, 90) if M[min(1499, y), x] and M[max(0, y - 34), x] and M[y, min(619, x + 28)] and M[y, max(0, x - 28)]]; q.arc([165, 1030, 465, 1385], 10, 170, 255, 34)
    elif v == 'rubber': [q.line([(x, 0), (x + 1500, 1500)], 255, 16) for x in range(-1500, 700, 82)]; [q.line([(x, 0), (x - 1500, 1500)], 255, 16) for x in range(0, 2200, 82)]; pr = Image.composite(pr, Image.new('L', pr.size, 0), mask); q = ImageDraw.Draw(pr); q.line(S + S[:1], 255, 16); q.rounded_rectangle(heel, 130, None, 255, 16)
    else: a = np.array(mask).astype(float); a = cv2.GaussianBlur(a, (0, 0), 9) * (.62 + .5 * cv2.GaussianBlur(np.random.RandomState(1).uniform(size=(1500, 620)), (0, 0), sigmaX=2, sigmaY=60)[..., ] * 1.0); pr = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    pr = pr.rotate(64, expand=True, resample=Image.BICUBIC); k = 1.02; pr = pr.resize((int(pr.width * k * .92), int(pr.height * k * .92))); F_ = Image.new('L', (W, H), 0); F_.paste(pr, (int(W / 2 - pr.width / 2), int(H / 2 - pr.height / 2))); f = np.array(F_).astype(float) / 255; col = np.array([190, 134, 58]) * (.72 + .5 * T.noise(H, W, 130, 3, 5))[..., None]; ink = np.clip((128 - h) / 90, 0, 1)[..., None]; col = col * (1 - ink) + np.array([34, 20, 12]) * ink; ri = np.clip((h - 128) / 72, 0, 1)[..., None]; col = col * (1 + .25 * ri)
    if v == 'smooth': col = col * (1 - .72 * f[..., None]) + np.array([58, 42, 32]) * .72 * f[..., None]
    else: g = cv2.GaussianBlur(f, (0, 0), 3); sx, sy = cv2.Sobel(g, cv2.CV_64F, 1, 0), cv2.Sobel(g, cv2.CV_64F, 0, 1); em = np.clip((sx + sy) * 3.2, -1, 1)[..., None]; col = col * (1 - .74 * g[..., None]); col = col * (1 - .3 * np.clip(em, 0, 1)) + np.array([255, 214, 140]) * np.clip(-em, 0, 1) * .75
    p = T.path('p-plate-' + v); Image.fromarray(np.clip(col, 0, 255).astype(np.uint8)).save(p); w, d_ = 1.0, .507; box(0, 0, 0, w, d_, .035, brass(.3), .010); pane(0, -d_ / 2 + .006, .0365, w - .012, d_ - .012, paper(p, .42, metal=.35, spec=.6), tilt=90)
    for x in (-.46, .46):
        for y in (-.215, .215): ball(x, y, .036, .017, brass(.2), (1, 1, .5), 12); box(x, y, .042, .026, .004, .003, paint((.05, .03, .02)), 0, 30)
def cloth_lump(mat, w=1.0, seed=0):
    r = np.random.RandomState(seed); n = 60; g = []; ph = r.uniform(0, 6, 8)
    for i in range(n):
        for j in range(n):
            u, v = 2 * j / (n - 1) - 1, 2 * i / (n - 1) - 1; q = math.hypot(u, v); a = math.atan2(v, u); f = 1 + .13 * math.sin(a * 5 + ph[0]) + .08 * math.sin(a * 9 + ph[1]); x, y = u * w * .5 * f, v * w * .40 * f; z = .34 * math.exp(-(q / .62) ** 2) * (1 + .22 * math.sin(a * 7 + ph[2])) + .055 * abs(math.sin(a * 6 + ph[3] + q * 2)) * min(1, q * 2) + .02; g.append((x, y, max(.012, z)))
    return mesh(g, [[i * n + j, i * n + j + 1, (i + 1) * n + j + 1, (i + 1) * n + j] for i in range(n - 1) for j in range(n - 1)], mat, solid=.012, sub=1, sharp=180)
def smell(img, a, name, c, seed=0):
    """What it smells of, half seen in the wisps above it."""
    H, W = a.shape; yy, xx = np.mgrid[0:H, 0:W] / H; m = np.zeros((H, W)); y0, h = .66, .60
    for i, o in enumerate((-.16, 0, .16)): t = np.clip((y0 - yy) / h, 0, 1); cx = .5 + o * (1 + .5 * t) + .05 * np.sin(t * 7.5 + i * 2.1 + seed) * (.3 + t); m = np.maximum(m, np.exp(-((xx - cx) / (.014 + .022 * t)) ** 2) * np.sin(np.pi * np.clip(t, 0, 1)) ** .6 * (yy < y0))
    m = m * .75 * (1 - a * .75); na = a + m * (1 - a); img = (img * (a * (1 - m))[..., None] + np.array(c) * m[..., None]) / np.maximum(na, 1e-4)[..., None]; a = na; k = int(H * .52); g = Image.open(T.HERE + f'/out/props/{name}.png').resize((k, k), Image.LANCZOS); g = np.array(g).astype(float) / 255; x, y = int(W * .5 - k / 2), int(H * .0); b = g[..., 3] * .84; na = a.copy(); na[y:y + k, x:x + k] = b + a[y:y + k, x:x + k] * (1 - b); out = img * a[..., None]; out[y:y + k, x:x + k] = g[..., :3] * b[..., None] + out[y:y + k, x:x + k] * (1 - b[..., None]); return out / np.maximum(na, 1e-4)[..., None], na
@prop('z_pipe', 6, 0)
def _():
    w = wood((.20, .07, .03), 'z', .22); turn(-.26, 0, 0, [(0, 0), (.08, .005), (.12, .05), (.13, .14), (.115, .27), (.10, .29), (.085, .28), (.08, .20), (0, .20)], w, 32); loft(spline([(-.20, 0, .06), (.0, 0, .07), (.20, 0, .17), (.36, 0, .27)], 20), np.linspace(.055, .030, 20), np.linspace(.055, .026, 20), w); loft(spline([(.34, 0, .258), (.44, 0, .315), (.54, 0, .335)], 14), np.linspace(.030, .045, 14), np.linspace(.026, .013, 14), paint((.02, .018, .016), .15)); turn(-.26, 0, .235, [(0, 0), (.082, 0)], glow((1, .32, .08), 3), 24); turn(.335, 0, .245, [(0, 0), (.036, 0), (.036, .03), (0, .03)], gold(), 20, tilt=(0, 58))
@prop('z_lavender', 0, 0)
def _():
    st = flat((.22, .34, .16)); pu = flat((.36, .22, .62), .6)
    for x0, x1, h in ((-.05, -.24, .86), (.0, .0, 1.0), (.05, .23, .88), (-.02, -.12, .70), (.03, .13, .72)):
        P = spline([(x0, 0, 0), ((x0 + x1) / 2 * .7, 0, h * .5), (x1, 0, h)], 30); rod(P[:28], .011, st, 8)
        for i in range(8):
            p = P[17 + int(i * 1.5)]
            for s in (-1, 0, 1): ball(p[0] + s * .030 * (1 - i * .07), -.02 * (s == 0), p[2] + .012 * (s == 0), .028 * (1 - i * .055), pu, (1, 1, 1.35), 10)
    rod([(.075 * math.cos(t), .05 * math.sin(t), .13) for t in np.linspace(0, 6.3, 24)], .022, paint((.70, .60, .40), .6), 8)
@prop('z_peppermint', 0, 0)
def _():
    W = 700; yy, xx = np.mgrid[0:W, 0:W]; u, v = (xx - W / 2) / (W / 2), (yy - W / 2) / (W / 2); r = np.hypot(u, v); s = np.sin((np.arctan2(v, u) + r * 1.5) * 6) > 0; c = np.where(s[..., None], np.array([196, 28, 36]), np.array([246, 240, 226])); p = T.path('p-mint'); Image.fromarray(c.astype(np.uint8)).save(p); m = paper(p, .15, spec=.9); wr = material('wrap', (.80, .90, .92), .15, spec=1)
    def mint(x, z, k): 
        turn(x, 0, z, [(0, -.35 * k), (.75 * k, -.30 * k), (k, 0), (.75 * k, .30 * k), (0, .35 * k)], paint((.92, .88, .80), .2), 40, axis='y', sharp=180); pane(x, -.36 * k, z - .84 * k, 1.68 * k, 1.68 * k, m, poly=[(.84 * k * math.cos(t), .84 * k + .84 * k * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 40, endpoint=False)])
        for s in (-1, 1): sheet([[(x + s * (k * (.95 + .75 * a)), .02 * math.sin(b * 14), z + k * b * (.22 + .75 * a)) for b in np.linspace(-1, 1, 15)] for a in np.linspace(0, 1, 6)], wr, .006, 1)
    mint(0, 0, .25); mint(.34, -.38, .17)
@many('scent', ['pipe smoke', 'lavender', 'peppermint'], 24, -16)
def _(v):
    cloth_lump(stuff('duster', (.78, .56, .16), 'linen', (.70, .46, .10), scale=.05), seed=3); ball(0, -.9, 0, .001, flat((0, 0, 0))); bpy.context.scene.objects[-1]
    pane(0, .02, .0, .01, 1.05, material('none', (0, 0, 0), alpha=False)) if False else None
    e = mesh([(0, 0, 0), (0, 0, 1.12), (.001, 0, 1.12)], [[0, 1, 2]], flat((.78, .56, .16)))
    n = {'pipe smoke': 'z_pipe', 'lavender': 'z_lavender', 'peppermint': 'z_peppermint'}[v]; c = {'pipe smoke': (.62, .64, .68), 'lavender': (.62, .52, .82), 'peppermint': (.70, .90, .84)}[v]; return lambda i, a: smell(i, a, n, c)
@many('glove', ['dusty', 'oily', 'damp'], 58, -10)
def _(v):
    p = T.path('p-glove-' + v); W = 1024; n = T.noise(W, W, 60, 3, 5); f = T.noise(W, W, 9, 4, 3); yy, xx = np.mgrid[0:W, 0:W] / W; base = np.array([232, 226, 210]) * (.88 + .16 * n)[..., None]; tip = np.clip((.40 + .10 * n - yy) / .10, 0, 1)      # y grows towards the wrist
    if v == 'dusty': tip = np.clip((.50 + .14 * n - yy) / .10, 0, 1); k = np.clip(tip * (.86 + .9 * (f - .4)), 0, 1)[..., None]; c = base * (1 - k) + np.array([104, 88, 66]) * (.8 + .4 * f[..., None]) * k
    elif v == 'oily': k = np.clip(tip * 1.5 * (n > .30) + .9 * (n > .66) * (yy < .62), 0, 1)[..., None]; c = base * (1 - k) + np.array([18, 15, 14]) * k
    else: k = np.clip((.90 + .05 * n - yy) / .04, 0, 1)[..., None]; c = base * (1 - k) + np.array([112, 142, 148]) * (.82 + .3 * n[..., None]) * k
    Image.fromarray(np.clip(c, 0, 255).astype(np.uint8)).save(p); m = paper(p, {'dusty': .95, 'oily': .55, 'damp': .16}[v], spec=.2 if v == 'dusty' else .7); m.node_tree.nodes['Principled BSDF'].inputs['Sheen Weight'].default_value = 0
    parts = []; uvm = lambda co: [(.5 + q[0] / 1.1, 1 - (.62 - q[1]) / 1.24) for q in co]
    def limb(P, A, B): o = loft(P, A, B, m, 20); parts.append(o)
    u = lambda n_: np.linspace(0, 1, n_)
    limb(spline([(0, -.56, .07), (0, -.36, .08), (.0, -.16, .09), (0, .02, .08), (0, .10, .05)], 24), np.interp(u(24), [0, .25, .5, .8, 1], [.20, .17, .245, .25, .17]), np.interp(u(24), [0, .3, .6, .9, 1], [.055, .055, .085, .06, .02]))
    for x, L, sp, k in ((-.185, .30, -.10, .050), (-.065, .42, -.03, .056), (.065, .45, .04, .056), (.185, .36, .12, .053)): limb(spline([(x, -.02, .075), (x + sp * .5, L * .5, .100), (x + sp * .9, L * .82, .085), (x + sp, L + .03, .05)], 20), np.interp(u(20), [0, .2, .85, .95, 1], [k * 1.1, k * 1.08, k, k * .72, .006]), np.interp(u(20), [0, .2, .85, .95, 1], [.05, .058, .050, .034, .006]))
    limb(spline([(-.16, -.28, .075), (-.33, -.14, .095), (-.42, .02, .085), (-.44, .13, .05)], 20), np.interp(u(20), [0, .2, .85, .95, 1], [.085, .076, .058, .04, .006]), np.interp(u(20), [0, .2, .85, .95, 1], [.055, .060, .052, .034, .006]))
    for o in parts:
        me = o.data; q = np.zeros(len(me.vertices) * 3); me.vertices.foreach_get('co', q); q = q.reshape(-1, 3); uv = np.array(uvm(q)); L = me.uv_layers.new(name='UV'); ix = np.zeros(len(me.loops), int); me.loops.foreach_get('vertex_index', ix); L.data.foreach_set('uv', uv[ix].astype(np.float32).ravel())
    tr = flat((.62, .58, .48)); [rod(spline([(x, -.08, .165), (x * 1.05, -.20, .172), (x * .9, -.32, .145)], 12), .006, tr, 6) for x in (-.09, 0, .09)]; rod([(.203 * math.cos(t), -.545, .07 + .06 * math.sin(t)) for t in np.linspace(0, 6.3, 40)], .012, m, 8)
    w = material('drip', (.60, .82, .88), .03, spec=1, emit=.12); bk = paint((.012, .010, .010), .06, .9)
    if v == 'damp':
        mesh([(-.03 + .54 * math.cos(t) * (1 + .10 * math.sin(3 * t)), -.14 + .50 * math.sin(t) * (1 + .08 * math.sin(4 * t)), .004) for t in np.linspace(0, 2 * math.pi, 60, endpoint=False)], [list(range(60))], material('pool', (.03, .09, .11), .04, spec=1)); [turn(x, y, z, [(0, 0), (.022, .004), (.018, .022), (0, .030)], w, 14, sharp=180) for x, y, z in ((.13, .30, .15), (-.09, .28, .16), (.0, -.10, .185), (.10, -.22, .16), (.42, -.30, .0), (-.38, -.40, 0), (.45, .18, 0))]
    if v == 'oily': [mesh([(x + k * math.cos(t) * (1 + .12 * math.sin(3 * t + x * 9)), y + k * .8 * math.sin(t), .004) for t in np.linspace(0, 2 * math.pi, 30, endpoint=False)], [list(range(30))], bk) for x, y, k in ((.10, .54, .10), (-.13, .50, .06), (.34, .50, .05), (-.48, .22, .05))]
    if v == 'dusty': r = np.random.RandomState(5); [ball(r.uniform(-.5, .5), r.uniform(.1, .62), .008, r.uniform(.006, .016), flat((.36, .31, .24)), n=6) for _ in range(46)]
@many('level', ['up', 'ground', 'out'], 44, -30)
def _(v):
    p = T.path('p-rug-' + v); r = Image.open(T.rug('prug-' + v, (112, 30, 34), (26, 48, 54), (206, 160, 84))).convert('RGB'); W, H = r.size; t = Image.new('L', (W, H), 0); d = ImageDraw.Draw(t); path_ = {'up': [(90, 560), (320, 470), (560, 350), (820, 300), (1110, 350)], 'out': [(90, 560), (320, 470), (560, 350), (820, 300), (1110, 350)], 'ground': [(90, 560), (330, 500), (600, 330), (800, 180), (720, 60)]}[v]; P = spline([(a, b, 0) for a, b in path_], 200); Tn = np.gradient(P, axis=0)
    for i in range(8, 196, 34):
        a = math.atan2(Tn[i][1], Tn[i][0]); s = 1 if (i // 34) % 2 else -1; x, y = P[i][0] - math.sin(a) * 52 * s, P[i][1] + math.cos(a) * 52 * s; L = 54 if v == 'up' else 86; q = [(x + (L * u) * math.cos(a) - (34 * w) * math.sin(a), y + (L * u) * math.sin(a) + (34 * w) * math.cos(a)) for u, w in [(math.cos(k), math.sin(k)) for k in np.linspace(0, 2 * math.pi, 24)]]; d.polygon(q, 235)
        if v != 'up': q = [(x + (-128 + 28 * math.cos(k)) * math.cos(a) - 25 * math.sin(k) * math.sin(a), y + (-128 + 28 * math.cos(k)) * math.sin(a) + 25 * math.sin(k) * math.cos(a)) for k in np.linspace(0, 6.3, 20)]; d.polygon(q, 235)
    k = (cv2.GaussianBlur(np.array(t).astype(np.float32), (0, 0), 3) / 255 * (.55 + .6 * T.noise(H, W, 14, 4, 4)))[..., None]; c = np.array(r).astype(float) * (1 - k) + np.array([250, 234, 196]) * k; Image.fromarray(np.clip(c, 0, 255).astype(np.uint8)).save(p); w, dp = 1.25, .73; pane(0, -dp / 2, .012, w, dp, paper(p, .95, spec=.1), tilt=90); box(0, 0, 0, w, dp, .011, stuff('edge', (.10, .16, .18), 'wool', scale=.1), .003)
    for s in (-1, 1): [rod([(s * w / 2, y, .008), (s * (w / 2 + .05), y + .006, .004)], .005, flat((.74, .62, .40)), 5) for y in np.linspace(-dp / 2 + .015, dp / 2 - .015, 40)]
    wd = wood((.17, .07, .03), 'x', .3)
    if v == 'up':
        for i in range(3): box(.80 + .19 * i + .09, .04, 0, .20, .74, .15 * (i + 1), wd, .008); box(.80 + .19 * i + .08, .04, .15 * (i + 1), .222, .40, .012, stuff('runner', (.30, .03, .04), 'wool', scale=.1), .003); rod([(.80 + .19 * i - .016, -.17, .15 * (i + 1) - .13), (.80 + .19 * i - .016, .25, .15 * (i + 1) - .13)], .007, gold(), 8)
        for i in range(3): rod([(.85 + .19 * i + .04, .38, .15 * (i + 1)), (.85 + .19 * i + .04, .38, .15 * (i + 1) + .42)], .013, wd, 8)
        rod([(.83, .38, .52), (1.32, .38, .90)], .026, wd, 12); turn(.76, .38, 0, [(0, 0), (.04, 0), (.045, .1), (.03, .2), (.04, .48), (.03, .52), (.055, .58), (.045, .64), (0, .67)], wd, 20)
    if v == 'out':
        fr = wood((.10, .035, .018), 'z', .3); box(.82, .40, 0, .10, .10, 1.02, fr, .01); box(.82, -.40, 0, .10, .10, 1.02, fr, .01); box(.82, 0, .94, .12, .92, .12, fr, .01); box(.80, 0, 0, .16, .74, .02, brass(.35), .004)
        with group((.86, .35, .02), -28): box(.0, -.345, 0, .045, .69, .92, wood((.22, .05, .035), 'z', .3), .008); [box(-.03, -.345, z, .012, .46, h, fr, .008) for z, h in ((.08, .30), (.46, .38))]; ball(-.055, -.62, .44, .030, gold(), n=14)
        dr = material('rain', (.62, .82, .88), .05, spec=1, emit=.3); rr = np.random.RandomState(4)
        with noink(): [rod([(x, y, z), (x - .05, y, z - .16)], .0035, dr, 5) for x, y, z in ((rr.uniform(.92, 1.5), rr.uniform(-.38, .40), rr.uniform(.2, .92)) for _ in range(46))]
        pl = material('pool', (.16, .26, .28), .03, spec=1); [mesh([(x + a * math.cos(t) * (1 + .12 * math.sin(3 * t)), y + b * math.sin(t), .016) for t in np.linspace(0, 2 * math.pi, 30, endpoint=False)], [list(range(30))], pl) for x, y, a, b in ((.56, .02, .10, .16), (.40, -.16, .07, .05), (.44, .16, .05, .06), (.27, .04, .04, .03))]; box(1.20, 0, -.012, .62, .80, .02, plaster((.16, .19, .20), .25, .4, 3), .004)
@many('mark', ['prised', 'picked', 'clean'], 6, -22)
def _(v):
    b = brass(.24); db = dull(); w = wood((.12, .045, .02), 'x', .25); P = lambda *a: None; box(0, .12, 0, 1.0, .42, .16, w, .012); box(0, .10, .16, .94, .36, .02, stuff('velvet', (.36, .02, .04), 'velvet', scale=.05), .006)
    box(-.44, -.06, .16, .06, .06, .74, b, .008); box(0, -.06, .84, .94, .07, .07, b, .010); box(-.44, .24, .16, .05, .05, .72, db, .008); box(.44, .24, .16, .05, .05, .72, db, .008); box(0, .24, .84, .92, .05, .06, db, .008); [box(s * .44, .09, .84, .05, .28, .06, db, .008) for s in (-1, 1)]; box(0, -.06, .16, .94, .06, .05, b, .008)
    box(0, .20, .18, .90, .02, .68, stuff('back', (.035, .10, .11), 'plain', scale=.05), .002); FOCUS[:] = [.36, .52, .62] if v != 'prised' else [.33, .55, .92]
    if v == 'prised':
        # the front upright is bent out from its corner, with the wood behind it split
        co = spline([(.44, -.06, .16), (.44, -.07, .34), (.47, -.13, .50), (.50, -.20, .60), (.475, -.12, .72), (.44, -.06, .86)], 40)
        for dx in (-.018, .018): rod(co + [dx, 0, 0], .024, b, 4)
        slab([(.415, .40), (.46, .40), (.475, .70), (.40, .70)], -.16, .012, b, .003); turn(.44, -.10, .52, [(0, 0), (.072, 0), (.072, .02), (0, .02)][::-1], gold(), 32, axis='y'); keyhole(.44, -.125, .52); [rod([(.36 + .03 * i, -.095, .60 + .02 * i), (.42 + .025 * i, -.13 - .02 * i, .66 + .012 * i)], .005, flat((1, .86, .52), .3, .5), 6) for i in range(3)]
        [slab([(x, z), (x + .05, z + .02), (x + .015, z + .055)], -.10, .012, flat((.62, .36, .16)), .002) for x, z in ((.34, .185), (.39, .20))]
    else:
        box(.44, -.06, .16, .08, .07, .72, b, .008); turn(.44, -.10, .52, [(0, 0), (.13, 0), (.13, .02), (.12, .03), (0, .03)][::-1], gold(), 48, axis='y'); rod([(.44 + .112 * math.cos(t), -.133, .52 + .112 * math.sin(t)) for t in np.linspace(0, 6.3, 40)], .008, gold(), 8); keyhole(.44, -.135, .52, 1.5)
        if v == 'picked':
            r = np.random.RandomState(7); m = flat((1, .95, .78), .2, 1.1)
            for i in range(15): a = r.uniform(0, 6.28); q = r.uniform(.040, .065); L = r.uniform(.04, .11); e = a + r.uniform(-.7, .7); rod([(.44 + q * math.cos(a), -.137, .52 + q * math.sin(a)), (.44 + q * math.cos(a) + L * math.cos(e), -.137, .52 + q * math.sin(a) + L * math.sin(e))], [.0055, .001], m, 5)
        else:       # the lock has simply opened, and the door stands ajar
            m = flat((1, .98, .85), .2, 1.6); [slab([(x, z + k), (x + k * .14, z + k * .14), (x + k, z), (x + k * .14, z - k * .14), (x, z - k), (x - k * .14, z - k * .14), (x - k, z), (x - k * .14, z + k * .14)], -.145, .004, m, 0) for x, z, k in ((.52, .62, .075), (.36, .43, .045))]
    return lens
def keyhole(x, y, z, k=1.0): m = flat((.008, .006, .006), .9); turn(x, y, z + .012 * k, [(0, 0), (.015 * k, 0), (.015 * k, .006), (0, .006)][::-1], m, 20, axis='y'); slab([(x - .008 * k, z + .008 * k), (x + .008 * k, z + .008 * k), (x + .016 * k, z - .034 * k), (x - .016 * k, z - .034 * k)], y - .003, .006, m, .001)
