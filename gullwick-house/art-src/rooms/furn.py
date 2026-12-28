"""Furniture and fittings of Gullwick House."""
from kit import *
def palm(x, y, z, h=1.5, n=11, seed=0, c=(.03, .11, .05), pot=None, droop=1.0, wid=.055):
    """An arching palm: ribs with paired leaflets."""
    r = np.random.RandomState(seed); m = leaf(c); co = []; fv = []
    if pot: turn(x, y, z, [(0, 0), (.13, 0), (.16, .05), (.2, .25), (.23, .3), (.23, .33), (.2, .33), (.19, .28), (0, .28)], pot, 32); z = z + .28
    for i in range(n):
        a = 2 * math.pi * i / n + r.uniform(-.25, .25); L = h * r.uniform(.75, 1.1); up = r.uniform(.55, 1.25); P = []
        for t in np.linspace(0, 1, 16): q = L * t; P.append([x + math.cos(a) * q * .75 * (.4 + .6 * t), y + math.sin(a) * q * .6 * (.4 + .6 * t), z + q * up - droop * .75 * L * t ** 2.4])
        P = np.array(P); rod(P, [.009, .002], m, 6); T_ = np.gradient(P, axis=0)
        for k in range(3, 16):
            t = k / 15; d = T_[k] / np.linalg.norm(T_[k]); sd = np.cross(d, [0, 0, 1]); sd /= np.linalg.norm(sd) + 1e-6
            for s in (-1, 1): l = L * .34 * math.sin(math.pi * min(1, t * .92 + .1)) + .04; b = P[k]; e = b + (sd * s * .8 + d * .55) * l + [0, 0, -.28 * l]; w = d * wid * .5 * (h / 1.5); mid = (b + e) / 2 + [0, 0, .05 * l]; j = len(co); co += [b, mid + w, e, mid - w]; fv.append([j, j + 1, j + 2, j + 3])
    mesh(co, fv, m, sharp=180)
@once
def leaf(c=(.03, .11, .05)): m = material('leaf', c, .38, spec=.5); return m
def broad(x, y, z, h=.9, n=9, seed=0, c=(.025, .10, .045), w=.22, spread=.8):
    """Big plain leaves, like an aspidistra."""
    r = np.random.RandomState(seed); m = leaf(c)
    for i in range(n):
        a = 2 * math.pi * i / n + r.uniform(-.3, .3); L = h * r.uniform(.7, 1.1); rows = []; o = r.uniform(.5, 1.1) * spread
        for t in np.linspace(0, 1, 9):
            p = np.array([x + math.cos(a) * L * o * .55 * t ** 1.4, y + math.sin(a) * L * o * .45 * t ** 1.4, z + L * (t - .38 * o * t ** 3)]); k = w * h * math.sin(math.pi * min(1, max(0, (t - .12) / .88)) ** .8) * .5 + .006; s = np.array([-math.sin(a), math.cos(a) * .8, 0]); rows.append([p - s * k + [0, 0, .05 * k], p, p + s * k + [0, 0, .05 * k]])
        sheet(rows, m, .003, 1)
def column(x, y, h=4.6, r=.2, dark=True): fluted(x, y, h, r, marble((.02, .055, .05), (.12, .2, .17), .2) if dark else marble(), brass(.32))
def sconce(x, z, y=0, power=26, k=1.0, color=(1, .60, .27)):
    """A deco wall light: a stepped fan of glass on a brass bracket."""
    g = glow((1, .66, .30), 5)
    for i, (w, h) in enumerate(((.34, .16), (.25, .26), (.14, .36))): slab([(x - w * k / 2, z), (x + w * k / 2, z), (x + w * k * .62, z + h * k), (x - w * k * .62, z + h * k)], y - .05 - .022 * i, .02, g, .006)
    box(x, y - .07, z - .05 * k, .36 * k, .14, .05 * k, brass(), .008); box(x, y - .06, z - .1 * k, .22 * k, .1, .05 * k, brass(), .008); slab([(x - .06 * k, z - .1 * k), (x + .06 * k, z - .1 * k), (x, z - .3 * k)], y - .04, .05, brass(), .006); lamp((x, y - .25, z + .2 * k), power, color, .1, .55, 1.0)
def sunburst(x, z, r, mat, y=-.02, n=17, a0=0, a1=180, inner=.22):
    for i in range(n):
        t = math.radians(a0 + (a1 - a0) * i / (n - 1)); L = r * (1 if i % 2 == 0 else .74); rod([(x + inner * r * math.cos(t), y, z + inner * r * math.sin(t)), (x + L * math.cos(t), y, z + L * math.sin(t))], [.012, .02], mat, 8)
    slab([(x + inner * r * math.cos(t), z + inner * r * math.sin(t)) for t in np.linspace(math.radians(a0), math.radians(a1), 18)] + ([(x, z)] if a1 - a0 < 360 else []), y, .04, mat, .006)
def gramophone(x, y, top=True):
    w = wood((.10, .04, .018), 'z', .3); d = wood((.045, .02, .012), 'x', .3); b = brass(.2)
    box(x, y, 0, .74, .56, .08, d, .012); box(x, y, .08, .66, .5, .68, w, .012); box(x, y, .76, .74, .57, .05, d, .014); hollow(rect(x, .16, .5, .52), rect(x, .22, .38, .4), y - .26, .03, d, .008)
    for i in range(5): box(x - .15 + .075 * i, y - .262, .23, .012, .02, .38, brass(.35), .003)
    box(x, y, .81, .5, .46, .12, w, .012); rod([(x + .25, y - .05, .87), (x + .34, y - .05, .87), (x + .35, y - .05, .80), (x + .40, y - .05, .80)], .010, b, 8)
    turn(x, y, .935, [(0, 0), (.2, 0), (.205, .008), (.2, .016), (0, .016)], paint((.05, .012, .012), .5), 40); turn(x, y, .953, [(0, 0), (.185, 0), (.185, .006), (0, .006)], paint((.008, .008, .010), .2), 48); turn(x, y, .960, [(0, 0), (.06, 0), (.06, .002), (0, .002)], paint((.35, .05, .04), .5), 24)
    rod([(x + .1, y + .2, .93), (x + .1, y + .2, 1.06)], .022, b, 12); rod([(x + .1, y + .2, 1.06), (x + .16, y + .08, 1.07), (x + .10, y - .04, 1.02), (x + .06, y - .08, .975)], .012, b, 10, 16); ball(x + .055, y - .085, .975, .028, b)
    # the horn: a flower of brass panels
    P = smoothline([(x + .1, y + .2, 1.06), (x + .13, y + .24, 1.2), (x + .08, y + .2, 1.36), (x - .04, y + .02, 1.52), (x - .16, y - .22, 1.62)], 30); R = .018 + .32 * np.linspace(0, 1, 30) ** 2.6; Tn = np.gradient(P, axis=0); n = 72; co = []
    for i, (p, t, r) in enumerate(zip(P, Tn, R)):
        t = t / np.linalg.norm(t); u = np.cross(t, [0, 0, 1]); u /= np.linalg.norm(u); v = np.cross(u, t); q = i / 29
        for k in range(n): a = 2 * math.pi * k / n; f = 1 + .10 * q ** 4 * abs(math.cos(a * 4.5)) ** .6; co.append(p + (u * math.cos(a) + v * math.sin(a)) * r * f + t * (.03 * q ** 6 * abs(math.cos(a * 4.5))))
    mesh(co, [[i * n + k, i * n + (k + 1) % n, (i + 1) * n + (k + 1) % n, (i + 1) * n + k] for i in range(29) for k in range(n)], b, solid=.004, sharp=35)
def piano(x, y, rot=0, circuit='candle'):
    bl = paint((.010, .010, .013), .10, .7); b = brass(.25); gold = worn('gold', (.7, .42, .12), .35, .9)
    with group((x, y, 0), rot):
        # origin: middle of the keyboard, body runs back along +y
        W, L = 1.46, 1.75; O = [(-W / 2, 0), (W / 2, 0), (W / 2, .55), (W / 2 - .04, .9), (W / 2 - .28, 1.2), (W / 2 - .52, 1.42), (W / 2 - .66, 1.65), (-W / 2 + .36, 1.78), (-W / 2 + .12, 1.74), (-W / 2, 1.55)]
        c = smoothline(np.array([(p[0], p[1], 0) for p in O[2:] ]), 40)[:, :2]; out = [O[0], O[1]] + [tuple(q) for q in c]; out = [(max(-W / 2, min(W / 2, a)), d) for a, d in out]
        slab([(a, d + .22) if d < .01 else (a, d) for a, d in out], .84, .30, bl, .012, 'xy'); slab([(a * .93, .3 + (d - .3) * .95) for a, d in out if d > .01] , 1.0, .02, gold, .004, 'xy')
        for i in range(26): t = i / 25; a = -W / 2 * .85 + W * .80 * t; e = 1.55 - 1.1 * t ** 1.4; rod([(a, .4, 1.016), (a - .06, max(.5, e), 1.016)], .0022, b, 5)
        box(0, .11, .66, W, .3, .10, bl, .01); box(0, .25, .76, W, .05, .21, bl, .008)
        for s in (-1, 1): box(s * (W / 2 - .035), .10, .76, .07, .32, .10, bl, .02)
        k = 36; wk = (W - .16) / k
        for i in range(k): box(-W / 2 + .08 + wk * (i + .5), .09, .762, wk * .93, .20, .022, paint((.78, .74, .62), .25), .002)
        for i in range(k):
            if i % 7 in (0, 1, 3, 4, 5): box(-W / 2 + .08 + wk * (i + 1), .125, .78, wk * .5, .13, .022, paint((.012, .012, .014), .2), .003)
        # lid, raised
        a = math.radians(38); hx = -W / 2; lid = [(p[0] - hx, p[1]) for p in out if p[1] > .3 or True]; lid = [(p, max(q, .34)) for p, q in lid]; m = np.array([[hx + p * math.cos(a), q, 1.01 + p * math.sin(a)] for p, q in lid]); nr = np.array([-math.sin(a), 0, math.cos(a)]) * .022; k2 = len(m); mesh(np.concatenate([m, m + nr]), [list(range(k2))[::-1], [i + k2 for i in range(k2)]] + [[i, (i + 1) % k2, (i + 1) % k2 + k2, i + k2] for i in range(k2)], bl, bevel=.004)
        rod([(W / 2 - .10, .75, 1.0), (hx + (W - .28) * math.cos(a), .72, 1.0 + (W - .28) * math.sin(a))], .012, bl, 8)
        box(0, .34, 1.0, .62, .03, .30, bl, .008, 0, 14); pane(-.13, .305, 1.03, .23, .28, paper(sheetmusic(), .8), 0, 14); pane(.11, .305, 1.03, .23, .28, paper(sheetmusic(1), .8), 0, 14)
        for q in ((-W / 2 + .14, .22), (W / 2 - .14, .22), (-W / 2 + .3, 1.45)): turn(q[0], q[1], 0, [(0, 0), (.03, 0), (.032, .05), (.045, .06), (.04, .1), (.055, .3), (.075, .6), (.08, .69), (0, .69)], bl, 16); turn(q[0], q[1], 0, [(0, 0), (.034, 0), (.034, .05), (0, .05)], b, 14)
        for s in (-.07, .07): rod([(s, .42, .7), (s * 1.5, .42, .12)], .014, bl, 8)
        box(0, .42, .1, .26, .06, .05, bl, .01)
        for s in (-.06, 0, .06): box(s, .36, .1, .035, .1, .012, b, .003)
        with lit(circuit):
            for i, dx in enumerate((-.09, 0, .09)): candle(W / 2 - .2 + dx, .3, 1.12 + (.05 if i == 1 else 0), .15 - .04 * (i == 2), .014, True, 24, cup=b)
        rod([(W / 2 - .29, .3, 1.09), (W / 2 - .27, .3, 1.05), (W / 2 - .2, .3, 1.04), (W / 2 - .13, .3, 1.05), (W / 2 - .11, .3, 1.09)], .008, b, 8, 20); turn(W / 2 - .2, .3, .99, [(0, 0), (.055, 0), (.05, .012), (.012, .02), (.012, .12), (0, .12)], b, 20)
def sheetmusic(seed=0):
    from PIL import Image, ImageDraw
    p = T.path(f'music{seed}'); im = Image.new('RGB', (300, 380), (226, 214, 180)); d = ImageDraw.Draw(im); r = np.random.RandomState(seed)
    for k in range(5):
        y = 40 + k * 66
        for i in range(5): d.line([20, y + i * 8, 280, y + i * 8], (60, 45, 35), 1)
        for i in range(13): x = 40 + i * 18; q = y + r.randint(0, 9) * 4; d.ellipse([x - 5, q - 4, x + 5, q + 4], (20, 14, 12)); d.line([x + 5, q, x + 5, q - 26], (20, 14, 12), 2)
    im.save(p); return p
def stool(x, y, h=.5, seat=(.22, .02, .03), r=.2):
    turn(x, y, h - .1, [(0, 0), (r * .9, 0), (r, .03), (r * 1.04, .07), (r * .95, .12), (r * .6, .14), (0, .145)], cloth(seat, 'velvet'), 32)
    turn(x, y, .1, [(0, 0), (.03, 0), (.03, .1), (.045, .14), (.03, .2), (.028, h - .2), (0, h - .2)], paint((.012, .012, .014), .2), 16)
    for i in range(4): a = math.pi / 4 + math.pi / 2 * i; rod([(x, y, .2), (x + .1 * math.cos(a), y + .1 * math.sin(a), .16), (x + .2 * math.cos(a), y + .2 * math.sin(a), .015)], [.02, .014], paint((.012, .012, .014), .2), 10, 12)
def stanchion(x, y, h=.95): turn(x, y, 0, [(0, 0), (.15, 0), (.15, .02), (.11, .045), (.03, .06), (.024, .1), (.024, h - .1), (.036, h - .09), (.036, h - .06), (.024, h - .05), (.03, h - .02), (.045, h + .01), (.03, h + .05), (0, h + .06)], brass(.2), 28)
def swag(a, b, drop, mat, r=.022): rod([(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t - drop * 4 * t * (1 - t)) for t in np.linspace(0, 1, 24)], r, mat, 12)
def case(x, y, mark='', full=None):
    """The display case, just as the thief left it."""
    w = wood((.10, .042, .018), 'z', .28); d = wood((.05, .022, .012), 'x', .28); b = brass(.2); W, D = 1.2, .66
    box(x, y, 0, W + .16, D + .14, .10, d, .012); box(x, y, .1, W + .08, D + .06, .06, w, .012); box(x, y, .16, W, D, .62, w, .01); box(x, y, .78, W + .12, D + .1, .07, d, .016); box(x, y, .85, W + .04, D + .04, .03, b, .006)
    for s in (-1, 1): hollow(rect(x + s * .3, .24, .46, .46), rect(x + s * .3, .29, .36, .36), y - D / 2 - .012, .025, d, .006)
    box(x, y - D / 2 - .02, .40, .30, .02, .13, b, .004); pane(x, y - D / 2 - .032, .405, .28, .12, paper(T.label('plaque', 'The Gullwick Treasures', (182, 134, 58), (40, 24, 10), 'Please do not touch'), .4, metal=.5))
    # cushion with a dent where the treasure sat
    n = 25; g = []
    for i in range(n):
        for j in range(n): u, v = i / (n - 1) * 2 - 1, j / (n - 1) * 2 - 1; h = .11 * (1 - abs(u) ** 4) ** .5 * (1 - abs(v) ** 4) ** .5 - .062 * math.exp(-((u * 2.6) ** 2 + (v * 1.9) ** 2)); g.append([x + u * .33, y + v * .22, .885 + h])
    mesh(g, [[i * n + j, (i + 1) * n + j, (i + 1) * n + j + 1, i * n + j + 1] for i in range(n - 1) for j in range(n - 1)], cloth((.36, .02, .035), 'velvet'), sub=1)
    for sx in (-1, 1):
        for sy in (-1, 1): rod([(x + sx * .32, y + sy * .21, .90), (x + sx * .37, y + sy * .235, .885), (x + sx * .385, y + sy * .24, .882)], [.013, .02], b, 8)
    z0, z1 = .88, 1.68; X, Y_ = W / 2 - .02, D / 2 - .02; t = .034
    for sx in (-1, 1):
        box(x + sx * X, y + Y_, z0, t, t, z1 - z0, b, .005)
        if not (mark == 'prised' and sx == 1): box(x + sx * X, y - Y_, z0, t, t, z1 - z0, b, .005)
        box(x + sx * X, y, z1 - t / 2, t, 2 * Y_, t, b, .005)
    box(x, y + Y_, z1 - t / 2, 2 * X, t, t, b, .005); sheen(x, y - Y_, z0, 2 * X, z1 - z0, .09)
    box(x, y, z1 + .012, W + .05, D + .05, .02, b, .006); turn(x, y, z1 + .03, [(0, 0), (.09, 0), (.08, .02), (.03, .03), (.025, .06), (.045, .09), (.02, .12), (0, .125)], b, 24)
    with spot('mark'):
        if mark == 'prised':       # the front corner post and rail are bent outward
            P = [(x + X, y - Y_, z0), (x + X + .02, y - Y_ - .03, z0 + .25), (x + X + .10, y - Y_ - .13, z0 + .46), (x + X + .05, y - Y_ - .07, z0 + .62), (x + X, y - Y_, z1)]; rod(P, t * .55, b, 10, 30); rod([(x - X, y - Y_, z1), (x + .1, y - Y_, z1), (x + X - .12, y - Y_ - .05, z1 - .05), (x + X, y - Y_, z1)], t * .5, b, 10, 24)
            for k in range(4): rod([(x + X - .02 + .02 * k, y - Y_ - .06 - .018 * k, z0 + .30 + .05 * k), (x + X + .06 + .015 * k, y - Y_ - .13 - .01 * k, z0 + .33 + .05 * k)], .004, paint((.95, .85, .6), .2), 5)
        else:
            box(x, y - Y_, z1 - t / 2, 2 * X, t, t, b, .005)
            a = -26                # the door stands open
            with group((x - X, y - Y_, 0), a): c = 2 * X; hollow(rect(c / 2, z0 + .015, c - .02, z1 - z0 - .05), rect(c / 2, z0 + .05, c - .09, z1 - z0 - .12), -.005, .022, b, .004); lock(c - .05, -.02, z0 + .38, b, mark)
def lock(x, y, z, b, mark):
    slab([(x - .035, z - .055), (x + .035, z - .055), (x + .035, z + .055), (x - .035, z + .055)], y - .004, .012, b, .003); turn(x, y - .012, z + .012, [(0, 0), (.009, 0), (.009, .004), (0, .004)], paint((.005, .005, .005), .9), 14, axis='y'); slab([(x - .004, z - .02), (x + .004, z - .02), (x + .003, z + .01), (x - .003, z + .01)], y - .013, .004, paint((.005, .005, .005), .9), 0)
    if mark == 'picked':
        r = np.random.RandomState(3); m = glow((1, .93, .72), 1.6)
        for k in range(16): a = r.uniform(0, 6.28); q = r.uniform(.012, .02); L = r.uniform(.018, .042); rod([(x + q * math.cos(a), y - .014, z + .01 + q * math.sin(a)), (x + (q + L) * math.cos(a + .25), y - .014, z + .01 + (q + L) * math.sin(a + .25))], .0016, m, 5)

# ---------- music room ----------
def harp(x, y, h=1.75, rot=0):
    g = worn('gold', (.72, .44, .13), .34, .9); b = brass(.3)
    with group((x, y, 0), rot):
        box(0, 0, 0, .46, .34, .07, g, .015); box(0, 0, .07, .36, .26, .05, g, .012); post = [(-.38, 0, .12), (-.38, 0, h * .9)]; rod([(-.10, 0, .1), (-.30, 0, .12), (-.38, 0, .3), (-.38, 0, h * .55), (-.38, 0, h * .92)], [.05, .045, .034, .03, .036], g, 16, 24)
        for k in range(5): turn(-.38, 0, h * .62 + .05 * k, [(0, 0), (.040 + .003 * k, 0), (.044 + .003 * k, .02), (.036, .04), (0, .04)], g, 16)
        body = smoothline([(.12, 0, .12), (.22, 0, .55), (.27, 0, 1.0), (.26, 0, h * .80)], 20); rod(body, np.linspace(.13, .035, 20), wood((.16, .07, .025), 'z', .22), 16)
        neck = smoothline([(.26, 0, h * .80), (.15, 0, h * .92), (-.02, 0, h * .86), (-.22, 0, h * .90), (-.36, 0, h * 1.02), (-.44, 0, h * .98), (-.42, 0, h * .91)], 40); rod(neck, np.interp(np.linspace(0, 1, 40), [0, .5, .9, 1], [.034, .03, .036, .012]), g, 14); turn(-.38, 0, h * .97, [(0, 0), (.05, 0), (.065, .03), (.03, .07), (.02, .11), (0, .13)], g, 18)
        for i in range(21):
            t = i / 20; p = body[int(1 + t * 17)]; q = neck[int(3 + t * 30)]
            if i in (4, 13): rod([q, (q[0] + .02, -.03, q[2] - .12), (q[0] - .02, -.05, q[2] - .2), (q[0] + .03, -.05, q[2] - .27)], .0022, b, 5, 14); continue      # two strings have snapped
            rod([p, q], .0024, b if i % 7 else paint((.3, .02, .02)), 5)
def cello(x, y, rot=0, lean=8, c=(.20, .065, .018)):
    w = wood(c, 'z', .16); d = paint((.012, .010, .010), .25); O = [(0, 0), (.14, .012), (.215, .085), (.222, .19), (.185, .275), (.118, .31), (.105, .37), (.122, .43), (.172, .475), (.172, .57), (.12, .66), (.03, .69)]; P = smoothline(np.array([(a, b, 0) for a, b in O]), 40)[:, :2]; out = [tuple(p) for p in P] + [(-a, b) for a, b in P[::-1]]; out = [q for i, q in enumerate(out) if i == 0 or np.hypot(q[0] - out[i - 1][0], q[1] - out[i - 1][1]) > 1e-4]
    with group((x, y, .1), rot, -lean):
        slab([(a, b) for a, b in out], 0, .15, w, .012); slab([(a * 1.03, (b - .345) * 1.02 + .345) for a, b in out], -.075, .012, wood(tuple(v * .5 for v in c), 'z', .2), .003)
        slab([(-.022, .30), (.022, .30), (.016, 1.02), (-.016, 1.02)], -.105, .012, d, .002); box(0, -.02, .69, .035, .03, .36, w, .008); ball(0, -.03, 1.10, .035, w, (.7, 1.1, 1.1), 14); slab([(-.035, .10), (.035, .10), (.02, .24), (-.02, .24)], -.10, .012, d, .003); box(0, -.11, .285, .075, .010, .05, wood((.2, .11, .045), 'x'), .004)
        for s in (-1, 1): rod([(s * .075, -.085, .30), (s * .06, -.085, .34), (s * .085, -.085, .39), (s * .07, -.085, .43)], .008, d, 6, 14); [rod([(s * .015, -.03, 1.0 + .03 * k), (s * .06, -.03, 1.0 + .03 * k)], .007, d, 8) for k in (0, 1.4)]
        for i in range(4): rod([(-.018 + .012 * i, -.122, .22), (-.014 + .0095 * i, -.117, 1.03)], .0020, brass(.2), 4)
        rod([(0, 0, 0), (0, 0, -.12)], .006, steel(), 8)
def musicstand(x, y, h=1.15, rot=0, sheets=True):
    b = worn('blackiron', (.03, .03, .032), .4, .6)
    with group((x, y, 0), rot):
        rod([(0, 0, .28), (0, 0, h)], .010, b, 10); [rod([(0, 0, .30), (.24 * math.cos(a), .24 * math.sin(a), .01)], .009, b, 8) for a in (.4, 2.5, 4.6)]
        with group((0, 0, h), 0, -22): box(0, 0, 0, .5, .012, .34, b, .004); box(0, -.025, 0, .5, .05, .012, b, .003); sheets and (pane(-.12, -.012, .015, .22, .29, paper(sheetmusic(), .8), 2), pane(.12, -.013, .015, .22, .29, paper(sheetmusic(1), .8), -4))
def metronome(x, y, z, tilt=18):
    w = wood((.13, .05, .02), 'z', .25); b = brass(.2); co = [(-.07, -.06, 0), (.07, -.06, 0), (.07, .06, 0), (-.07, .06, 0), (-.03, -.025, .24), (.03, -.025, .24), (.03, .025, .24), (-.03, .025, .24)]; mesh([(x + a, y + q, z + c) for a, q, c in co], [[3, 2, 1, 0], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]], w, bevel=.004); t = math.radians(tilt); rod([(x, y - .066, z + .03), (x + .2 * math.sin(t), y - .045, z + .03 + .2 * math.cos(t))], .003, b, 6); box(x + .13 * math.sin(t), y - .056, z + .02 + .13 * math.cos(t), .026, .01, .024, b, .003)
def bust(x, y, z, h=.46, c=(.40, .39, .34), ped=None):
    """A plaster composer, chipped on the nose."""
    m = plaster(c, .6, .3, 4, .1); ped and (box(x, y, 0, .38, .34, .08, ped, .01), box(x, y, .08, .28, .26, z - .16, ped, .008), box(x, y, z - .08, .36, .32, .08, ped, .012)); turn(x, y, z, [(0, 0), (.10 * h / .46, 0), (.10 * h / .46, .03), (.055, .05), (.05, .08), (0, .08)], m, 28)
    k = h / .46; rod([(x, y, z + .07 * k), (x, y, z + .13 * k), (x, y, z + .20 * k), (x, y, z + .27 * k)], [.13 * k, .155 * k, .10 * k, .05 * k], m, 24, 16).data.transform(__import__('mathutils').Matrix.Identity(4)); ball(x, y - .012, z + .345 * k, .085 * k, m, (.86, .98, 1.18), 28); ball(x, y - .095 * k, z + .335 * k, .017 * k, m, (.8, 1.3, 1.3), 12); [ball(x + s * .034 * k, y - .083 * k, z + .372 * k, .016 * k, m, (1.3, .5, .6), 12) for s in (-1, 1)]
    R = np.random.RandomState(4)
    for i in range(34): a = R.uniform(0, 6.28); e = R.uniform(-.2, 1.3); p = np.array([math.cos(a) * math.cos(e), math.sin(a) * math.cos(e), math.sin(e)]); (p[1] > -.5 or p[2] > .72) and ball(x + p[0] * .085 * k, y + p[1] * .09 * k, z + .355 * k + p[2] * .095 * k, .030 * k * R.uniform(.8, 1.2), m, n=10)
def chair(x, y, rot=0, seat=(.20, .02, .035), c=None, fallen=False, h=.98):
    g = c or worn('gilt', (.6, .37, .12), .34, .9)
    with group((x, y, .22 if fallen else 0), rot, 90 if fallen else 0):
        [rod([(s * .19, q, .45), (s * (.20 if q < 0 else .19), q * 1.12, 0)], [.018, .012], g, 10) for s in (-1, 1) for q in (-.18, .18)]; box(0, 0, .43, .44, .42, .05, g, .015); turn(0, 0, .47, [(0, 0), (.19, 0), (.2, .02), (.17, .05), (0, .06)], cloth(seat, 'velvet'), 28)
        [rod([(s * .19, .18, .45), (s * .185, .21, .72), (s * .16, .25, h)], .015, g, 10, 12) for s in (-1, 1)]; rod([(-.16, .25, h), (0, .255, h + .06), (.16, .25, h)], .017, g, 10, 14)
        for i in range(5): rod([(0, .20, .55), ((i - 2) * .065, .243, h - .03 + .03 * (1 - abs(i - 2) / 2))], .007, g, 8)
def bucket(x, y, z=0, r=.15, h=.25, c=None, water=True):
    m = c or worn('zinc', (.30, .32, .33), .42, .8); turn(x, y, z, [(0, 0), (r * .74, 0), (r, h), (r * 1.04, h), (r * 1.04, h + .008), (r * .96, h + .008), (r * .72, .02), (0, .02)], m, 32); [turn(x, y, z + h * q, [(r * (.74 + .26 * q) + .001, 0), (r * (.74 + .26 * q) + .006, .005), (r * (.74 + .26 * q) + .003, .012)], m, 32) for q in (.3, .7)]; rod([(x - r, y, z + h * .95), (x - r * 1.05, y - .05, z + h * .6), (x, y - r * 1.12, z + h * .42), (x + r * 1.05, y - .05, z + h * .6), (x + r, y, z + h * .95)], .005, m, 8, 24)
    if water: turn(x, y, z + h * .72, [(0, 0), (r * .92, 0)], clean_(material('water', (.01, .03, .035), .02, spec=.8)), 28)
def clean_(m): m['clean'] = 1; return m
