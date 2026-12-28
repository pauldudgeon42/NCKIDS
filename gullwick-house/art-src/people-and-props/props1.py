"""Tools, hiding places, treasures and gadgets."""
from props import *; from pk import _nodes
import pfurn as Fu, prooms as Ro
# ---------- tools ----------
@prop('hatpin', 0, 0)
def _():
    with group((0, 0, 0), 0):
        rod([(-.50, 0, -.44), (.17, 0, .22)], [.004, .013, .015], silver(), 12); d = np.array([.71, 0, .70])
        q = lambda t, r: turn(.17 + d[0] * t, 0, .22 + d[2] * t, [(0, 0), (r, 0), (r * 1.15, .012), (r, .024), (0, .024)], gold(), 24, tilt=(0, 45)); q(0, .035); q(.03, .055)
        for i in range(9): a = 2 * math.pi * i / 9; ball(.17 + d[0] * .075 + .072 * math.cos(a) * .71, .072 * math.sin(a), .22 + d[2] * .075 - .072 * math.cos(a) * .71, .017, pearl(), n=12)
        turn(.17 + d[0] * .17, 0, .22 + d[2] * .17, [(0, -.12), (.07, -.09), (.115, -.02), (.115, .015), (.075, .08), (.035, .10), (0, .10)], jewel((.52, .02, .07)), 9, sharp=1, tilt=(0, 45)); 
        for i in range(3): a = 2 * math.pi * i / 3 + .5; rod([(.17 + d[0] * .06 + .07 * math.cos(a) * .71, .07 * math.sin(a), .22 + d[2] * .06 - .07 * math.cos(a) * .71), (.17 + d[0] * .15 + .115 * math.cos(a) * .71, .115 * math.sin(a), .22 + d[2] * .15 - .115 * math.cos(a) * .71)], .009, gold(), 8)
@prop('poker', 0, 0)
def _():
    m = iron((.07, .072, .08), .38); a, b = np.array([-.62, 0, -.60]), np.array([.40, 0, .42]); L = b - a
    n = 40; rod([a, a + L * .62], [.004, .026, .028, .028], m, 14); r = [a + L * (.62 + .24 * t) + np.array([-.71, 0, .71]) * 0 for t in np.linspace(0, 1, n)]
    for s in (0, math.pi): rod([p + .020 * (np.array([-.71, 0, .71]) * math.cos(s + 14 * i / n) + np.array([0, 1, 0]) * math.sin(s + 14 * i / n)) for i, p in enumerate(r)], .017, m, 8)
    rod(spline([a + L * .10, a + L * .13 + np.array([-.06, 0, .06]), a + L * .07 + np.array([-.15, 0, .15]), a + L * -.01 + np.array([-.15, 0, .15])], 24), [.024, .022, .006], m, 12)
    for t, k in ((.86, .042), (.885, .05), (.91, .042)): p = a + L * t; turn(p[0], 0, p[2], [(0, 0), (k, 0), (k, .024), (0, .024)], dull(), 24, tilt=(0, 45))
    p = a + L * .93; turn(p[0], 0, p[2], [(0, 0), (.036, 0), (.030, .04), (.050, .10), (.056, .17), (.040, .24), (.022, .26), (.045, .29), (.048, .32), (.028, .355), (0, .36)], brass(.22), 28, tilt=(0, 45))
@prop('palette', 0, 0)
def _():
    g = np.array([.71, 0, .71]); s = np.array([-.71, 0, .71])
    turn(-.44, 0, -.44, [(0, 0), (.035, .004), (.052, .04), (.056, .13), (.044, .24), (.046, .32), (.034, .37), (0, .37)], wood((.26, .10, .035), 'z', .3), 28, tilt=(0, 45)); p = g * .36 + [-.44, 0, -.44]; turn(p[0], 0, p[2], [(0, 0), (.034, 0), (.036, .05), (.026, .09), (0, .09)], brass(.25), 24, tilt=(0, 45))
    q = g * .44 + [-.44, 0, -.44]; rod(spline([q, q + g * .07, q + g * .10 + s * .05, q + g * .17 + s * .07], 16), [.018, .014, .016], silver(), 10); o = q + g * .15 + s * .07; pts = [(0, -.022), (.10, -.05), (.28, -.068), (.44, -.06), (.56, -.03), (.60, 0), (.56, .03), (.44, .06), (.28, .068), (.10, .05), (0, .022)]; c = spline([(u, 0, v) for u, v in pts], 50)
    slab([(o[0] + .71 * a - .71 * b, o[2] + .71 * a + .71 * b) for a, _, b in c], -.0, .012, silver(), .004)
    r = np.random.RandomState(4)
    for (u, v, k, col) in ((.40, .0, .045, (.02, .24, .24)), (.47, -.012, .034, (.02, .24, .24)), (.34, .022, .03, (.62, .30, .04)), (.52, .01, .022, (.62, .30, .04)), (.44, .03, .02, (.55, .05, .04))): w = o + g * u + s * v; ball(w[0], -.012, w[2], k, paint(col, .25), (1.25, .4, .8), 16)
@prop('icepick', 0, 0)
def _():
    g = np.array([.62, 0, .785]); a = np.array([-.42, 0, -.52]); tl = (0, math.degrees(math.atan2(.62, .785)))
    rod([a, a + g * .82], [.0015, .013, .0145, .015], silver(), 14); p = a + g * .80; turn(p[0], 0, p[2], [(0, 0), (.036, 0), (.044, .02), (.044, .07), (.036, .09), (0, .09)], steel(), 26, tilt=tl); p = a + g * .88; turn(p[0], 0, p[2], [(0, 0), (.036, 0), (.054, .05), (.062, .13), (.052, .22), (.038, .27), (.050, .32), (.056, .37), (.040, .415), (0, .42)], wood((.36, .16, .055), 'z', .35), 28, tilt=tl)
    p = a + g * 1.02; 
    for t in (.12, .145): turn(*(p + g * t), [(0, 0), (.0625, 0), (.0625, .012), (0, .012)], paint((.45, .04, .03), .4), 26, tilt=tl)
    m = material('ice', (.62, .84, .92), .08, spec=1, emit=.10); r = np.random.RandomState(3)
    for x, y, k in ((-.22, .02, .10), (-.05, -.10, .075), (.08, .03, .055), (-.36, -.16, .05), (.18, -.12, .035)): v = r.uniform(-1, 1, (14, 3)); v = v / np.linalg.norm(v, axis=1)[:, None] * k * [1, 1, .75]; from scipy.spatial import ConvexHull; h = ConvexHull(v); mesh(v + [x, y, -.50 + k * .5], h.simplices, m, sharp=1, bevel=.004)
@prop('key', 0, 0)
def _():
    m = worn('old iron', (.42, .34, .25), .32, 1, (.14, .06, .03)); g = np.array([.74, 0, -.67]); s = np.array([.67, 0, .74]); o = np.array([-.24, 0, .24])
    P = lambda u, v: o + g * u + s * v
    th = np.linspace(0, 2 * math.pi, 40)
    for c in ((-.02, .13), (-.02, -.13), (-.20, 0)): rod([P(c[0] + .105 * math.cos(t), c[1] + .105 * math.sin(t)) for t in th], .030, m, 12)
    ball(*P(-.055, 0), .055, m); rod([P(.03, 0), P(.82, 0)], [.036, .034, .034], m, 18)
    for u, k in ((.07, .062), (.105, .05), (.14, .062), (.66, .046)): turn(*P(u - .012, 0), [(0, 0), (k, 0), (k, .024), (0, .024)], m, 24, tilt=(0, 132))
    bit = [(.70, 0), (.80, 0), (.80, -.22), (.765, -.22), (.765, -.15), (.745, -.15), (.745, -.22), (.70, -.22), (.70, -.13), (.725, -.13), (.725, -.08), (.70, -.08)]; q = [P(u, v) for u, v in bit]; slab([(p[0], p[2]) for p in q], 0, .035, m, .005); turn(*P(.81, 0), [(0, 0), (.034, 0), (.026, .03), (0, .034)], m, 18, tilt=(0, 132))
@prop('magnet', 8, -18)
def _():
    w = wood((.24, .12, .05), 'z', .5); rd = paint((.50, .035, .03), .32); st = steel(); rp = stuff('rope', (.50, .38, .22), 'knit', scale=1.4)
    g = np.array([.55, 0, .83]); a = np.array([.06, 0, .16]); rod([a, a + g * 1.0], .030, w, 16); rod([a - g * .08, a + g * .10], .042, brass(.3), 16)
    with group((.0, 0, -.06), 0, 0) as e:
        e.rotation_euler = (0, math.radians(-10), 0); th = np.linspace(math.pi, 0, 22); arc = [(.17 * math.cos(t), .17 * math.sin(t)) for t in th]; 
        def bar(pts, m, w_=.062, d=.11):
            P = np.array([(p[0], 0, p[1]) for p in pts]); Tn = np.gradient(P, axis=0); co = []
            for p, t in zip(P, Tn): t = t / np.linalg.norm(t); n = np.array([t[2], 0, -t[0]]); co += [p + n * w_ + [0, -d / 2, 0], p + n * w_ + [0, d / 2, 0], p - n * w_ + [0, d / 2, 0], p - n * w_ + [0, -d / 2, 0]]
            k = len(P); mesh(co, [[i * 4 + j, i * 4 + (j + 1) % 4, i * 4 + 4 + (j + 1) % 4, i * 4 + 4 + j] for i in range(k - 1) for j in range(4)] + [[3, 2, 1, 0], [k * 4 - 4, k * 4 - 3, k * 4 - 2, k * 4 - 1]], m, bevel=.008, sharp=35)
        bar([(-.17, -.20), (-.17, -.1)] + arc + [(.17, -.1), (.17, -.20)], rd); bar([(-.17, -.36), (-.17, -.20)], st, .063, .112); bar([(.17, -.36), (.17, -.20)], st, .063, .112); box(0, 0, .16, .13, .15, .09, iron(), .01); rod([(0, 0, .24), (0, 0, .30)], .02, iron(), 10)
        for x, z, L in ((-.20, -.38, .07), (-.13, -.40, .09), (.16, -.39, .08), (.21, -.375, .05)): rod([(x, -.03, z + .02), (x + .01, -.05, z - L)], [.009, .009, .003], steel(), 8); turn(x, -.03, z + .012, [(0, 0), (.018, 0), (.018, .008), (0, .008)], steel(), 10)
    c = np.array([a[0] + g[0] * .55, 0, a[2] + g[2] * .55]); rod([c + np.array([.043 * math.cos(t), .043 * math.sin(t), 0]) + g * t * .0075 for t in np.linspace(0, 26, 110)], .013, rp, 8); rod(spline([c + g * .195 + [.04, 0, 0], c + [.18, -.05, .0], c + [.26, -.05, -.22], c + [.20, -.05, -.42], c + [.30, -.05, -.5]], 30), .013, rp, 8)
# ---------- hiding places ----------
@prop('clock', 6, -20)
def _(): Ro.longclock(0, 0)
@prop('horn', 8, 34)
def _():
    Fu.gramophone(0, 0)
    for o in list(bpy.context.scene.objects):
        if o.type == 'MESH':
            v = np.zeros(len(o.data.vertices) * 3); o.data.vertices.foreach_get('co', v)
            if v.reshape(-1, 3)[:, 2].max() < .8: bpy.data.objects.remove(o)
@prop('kettle', 14, -14)
def _():
    c = copper(); b = brass(.22); turn(0, 0, 0, [(0, 0), (.36, 0), (.40, .02), (.44, .10), (.45, .22), (.41, .36), (.30, .47), (.19, .52), (.18, .54), (0, .54)], c, 64); turn(0, 0, .02, [(.405, 0), (.42, .01), (.42, .03), (.41, .04)], b, 64)
    turn(0, 0, .53, [(0, 0), (.20, 0), (.20, .02), (.16, .05), (.06, .075), (0, .08)], c, 48); turn(0, 0, .60, [(0, 0), (.022, 0), (.022, .03), (.045, .05), (.045, .075), (.02, .095), (0, .10)], b, 24)
    P = spline([(.36, 0, .16), (.52, 0, .22), (.60, 0, .40), (.72, 0, .52)], 24); loft(P, np.linspace(.095, .036, 24), np.linspace(.12, .034, 24), c); turn(.715, 0, .505, [(.036, 0), (.045, .01), (.045, .02), (.036, .03)], b, 20, tilt=(0, 48))
    for s in (-1, 1): rod(spline([(s * .30, 0, .44), (s * .36, 0, .60), (s * .30, 0, .80), (s * .14, 0, .90)], 24), [.020, .018, .022], c, 12); ball(s * .30, 0, .45, .04, b, (1, 1.1, 1), 16)
    rod([(-.15, 0, .90), (.15, 0, .90)], [.026, .036, .036, .026], wood((.10, .04, .02), 'x', .3), 18)
    for i in range(12): t = 2 * math.pi * i / 12; ball(.452 * math.cos(t), .452 * math.sin(t), .21, .010, b, n=8)
@prop('atlas', 30, -22)
def _():
    lea = stuff('leather', (.045, .13, .17), 'leather', scale=.05); w, d, h = 1.0, .74, .26; pg = paint((.72, .62, .42), .8)
    box(.01, 0, .03, w - .06, d - .06, h - .06, pg, .004)
    for i in range(9): box(.012, 0, .045 + i * .022, w - .055, d - .055, .004, paint((.46, .36, .22), .9), 0)
    box(0, 0, 0, w, d, .032, lea, .012); box(0, 0, h - .032, w, d, .032, lea, .012); rod([(-w / 2 + .01, -d / 2 + .012, h / 2), (-w / 2 + .01, d / 2 - .012, h / 2)], h / 2 + .004, lea, 26)
    for y in (-.22, 0, .22): rod([(-w / 2 + .01, y - .012, h / 2), (-w / 2 + .01, y + .012, h / 2)], h / 2 + .016, gold(), 26)
    z = h + .002; b = gold()
    for sx in (-1, 1):
        for sy in (-1, 1): x, y = sx * (w / 2 - .005) + (.03 if sx < 0 else 0), sy * (d / 2 - .005); slab([(x, y), (x - sx * .14, y), (x, y - sy * .14)], z, .012, b, .003, 'xy')
    hollow_ = [(math.cos(t), math.sin(t)) for t in np.linspace(0, 2 * math.pi, 48, endpoint=False)]; rod([(.03 + .245 * a, .245 * c, z) for a, c in hollow_ + hollow_[:1]], .008, b, 8); rod([(.03 + .19 * a, .19 * c, z) for a, c in hollow_ + hollow_[:1]], .004, b, 8)
    for i in range(16): t = math.pi * i / 8; L = .235 if i % 4 == 0 else .17 if i % 2 == 0 else .11; k = .036; slab([(.03 + L * math.cos(t), L * math.sin(t)), (.03 + k * math.cos(t + .39), k * math.sin(t + .39)), (.03, 0), (.03 + k * math.cos(t - .39), k * math.sin(t - .39))], z + .004, .012 + (.006 if i % 4 == 0 else 0), b if i % 2 == 0 else paint((.55, .06, .04), .4), .002, 'xy')
    pane(.03, -.325, z + .001, .42, .085, paper(T.label('atlasname', 'ATLAS OF THE WORLD', (18, 44, 56), (214, 168, 84), w=900, h=182, size=74), .5), tilt=90)
@prop('globe', 12, -18)
def _():
    d = wood((.13, .05, .02), 'z', .25); b = brass(.2); p = T.path('p-globe'); W, H = 1400, 700; n = T.noise(H, W, 260, 12, 6); n = (n + np.roll(n, W // 2, 1)) / 2; land = n > .535; im = np.where(land[..., None], np.array([168, 132, 76]) * (.75 + .5 * T.noise(H, W, 60, 3, 4))[..., None], np.array([36, 86, 92]) * (.8 + .35 * T.noise(H, W, 120, 5, 3))[..., None]); e = cv2.morphologyEx(land.astype(np.uint8), cv2.MORPH_GRADIENT, np.ones((5, 5), np.uint8)) > 0; im[e] = (56, 38, 26); yy, xx = np.mgrid[0:H, 0:W]; im[(xx % (W // 18) < 3) | (yy % (H // 9) < 3)] *= .72; Image.fromarray(np.clip(im, 0, 255).astype(np.uint8)).save(p)
    r = .40; c = (0, 0, 1.02); k = 48; mrow = 25; co = []; uv = []
    for i in range(mrow):
        a = -math.pi / 2 + math.pi * i / (mrow - 1)
        for j in range(k + 1): t = 2 * math.pi * j / k; co.append((r * math.cos(a) * math.cos(t), r * math.cos(a) * math.sin(t), r * math.sin(a))); uv.append((j / k, i / (mrow - 1)))
    with group(c, 40) as g: g.rotation_euler = (0, math.radians(23), math.radians(30)); mesh(co, [[i * (k + 1) + j, i * (k + 1) + j + 1, (i + 1) * (k + 1) + j + 1, (i + 1) * (k + 1) + j] for i in range(mrow - 1) for j in range(k)], paper(p, .3, spec=.5), uv=uv, sharp=180)
    s, q = math.sin(math.radians(23)), math.cos(math.radians(23)); R = r + .035; rod([(R * math.sin(t + math.radians(23)), 0, c[2] + R * math.cos(t + math.radians(23))) for t in np.linspace(0, 2 * math.pi, 64)], .016, b, 10); ball(R * s, 0, c[2] + R * q, .035, b); ball(-R * s, 0, c[2] - R * q, .035, b)
    turn(0, 0, 1.0, [(r + .02, 0), (r + .13, 0), (r + .13, .035), (r + .02, .035), (r + .02, 0)], d, 64); rod([((r + .075) * math.cos(t), (r + .075) * math.sin(t), 1.036) for t in np.linspace(0, 2 * math.pi, 64)], .006, b, 6)
    for i in range(4): t = math.pi / 4 + math.pi * i / 2; x, y = (r + .09) * math.cos(t), (r + .09) * math.sin(t); turn(x, y, 0, [(0, 0), (.03, 0), (.034, .05), (.022, .10), (.032, .3), (.040, .5), (.024, .56), (.04, .62), (.04, .7), (.028, .8), (.034, 1.0), (0, 1.0)], d, 16); rod([(x, y, .22), (0, 0, .26)], .02, d, 10)
    turn(0, 0, .20, [(0, 0), (.06, 0), (.08, .05), (.05, .12), (0, .13)], b, 24)
def water(c=(.02, .06, .07)): return material('water', c, .03, spec=1)
@prop('bath', 20, -20)
def _():
    m = worn('tin', (.46, .50, .53), .32, 1, (.20, .15, .10)); dk = worn('tin in', (.24, .27, .29), .4, 1); n = 64; th = np.linspace(0, 2 * math.pi, n, endpoint=False)
    def ring_(a, b, z, tip=0): return [(a * math.cos(t), b * math.sin(t), z + tip * max(0, math.cos(t)) ** 3) for t in th]
    def skin(R, mat, flip=False): co = [p for r in R for p in r]; f = [[i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j] for i in range(len(R) - 1) for j in range(n)]; mesh(co, [q[::-1] for q in f] if flip else f, mat, sharp=60)
    skin([ring_(.46, .22, .06), ring_(.52, .26, .10), ring_(.60, .31, .30), ring_(.66, .35, .48, .10), ring_(.70, .38, .50, .11), ring_(.70, .38, .52, .11), ring_(.65, .34, .515, .11), ring_(.58, .30, .30), ring_(.5, .25, .12)], m); mesh(ring_(.632, .328, .43), [list(range(n))], water())
    for q in (.16, .20, .37, .41): skin([ring_(.545 + (q - .16) * .39 + .0, .278 + (q - .16) * .2, q - .008), ring_(.560 + (q - .16) * .39, .292 + (q - .16) * .2, q), ring_(.545 + (q - .16) * .39, .278 + (q - .16) * .2, q + .008)], m)
    for x, y in ((-.36, -.17), (.36, -.17), (-.36, .17), (.36, .17)): turn(x, y, 0, [(0, 0), (.04, 0), (.05, .025), (.03, .05), (.05, .10), (0, .11)], m, 16)
    for s in (-1, 1): rod(spline([(s * .60, -.10, .36), (s * .70, -.09, .33), (s * .70, .09, .33), (s * .60, .10, .36)], 18), .015, iron(), 8)
    dr = material('drop', (.55, .82, .90), .05, spec=1, emit=.25)
    turn(.06, 0, .70, [(0, 0), (.028, .012), (.034, .035), (.022, .07), (.006, .115), (0, .125)], dr, 18, sharp=180)
    for r in (.06, .11, .165): rod([(.06 + r * math.cos(t), r * .8 * math.sin(t), .433) for t in np.linspace(0, 2 * math.pi, 40)], .0045, dr, 6)
@prop('fountain', 20, -10)
def _():
    s = plaster((.42, .46, .42), .8, .5, 3); lf = material('pad', (.035, .15, .06), .3, spec=.6); wt = water((.02, .09, .08))
    turn(0, 0, 0, [(0, 0), (.60, 0), (.60, .05), (.54, .07), (.54, .20), (.60, .24), (.62, .24), (.62, .29), (.54, .29), (.52, .24), (0, .24)], s, 8, a0=22.5, a1=382.5, sharp=20); turn(0, 0, 0, [(.0, .258), (.53, .258)], wt, 40)
    turn(0, 0, .2, [(0, 0), (.13, 0), (.14, .06), (.09, .10), (.07, .2), (.09, .32), (.07, .36), (0, .36)], s, 24); turn(0, 0, .54, [(0, 0), (.08, 0), (.20, .05), (.30, .11), (.32, .14), (.32, .165), (.27, .165), (.2, .14), (0, .14)], s, 16, sharp=20); turn(0, 0, .54, [(0, .15), (.28, .15)], wt, 32); turn(0, 0, .68, [(0, 0), (.04, 0), (.05, .06), (.03, .10), (.04, .14), (.0, .20)], s, 18)
    r = np.random.RandomState(2)
    def pad(x, y, z, k, a): slab([(x, y)] + [(x + k * math.cos(t), y + k * math.sin(t)) for t in np.linspace(a + .25, a + 2 * math.pi - .25, 20)], z, .010, lf, .003, 'xy')
    def lily(x, y, z, k):
        for i in range(16): t = 2 * math.pi * i / 16; w = 1 if i % 2 else .7; q = np.array([math.cos(t), math.sin(t), 0]); o = np.array([x, y, z]); loft([o, o + q * k * .35 * w + [0, 0, k * .22], o + q * k * .75 * w + [0, 0, k * (.5 if i % 2 else .8)], o + q * k * .92 * w + [0, 0, k * (.72 if i % 2 else 1.05)]], [k * .05, k * .18, k * .13, .001], [.004] * 4, flat((.88, .80, .82), .5), 8)
        ball(x, y, z + k * .3, k * .2, flat((.9, .62, .12)))
    for x, y, k, a in ((-.38, -.16, .115, 1), (-.20, -.36, .13, 2), (.08, -.40, .10, 4), (.27, -.30, .13, .4), (.42, -.08, .10, 3), (-.42, .10, .09, 5), (.30, .28, .12, 2), (-.2, .34, .12, 1)): pad(x, y, .268, k, a)
    with noink():
        lily(-.22, -.35, .275, .10); lily(.28, -.29, .275, .085); pad(-.16, -.12, .695, .07, 1); pad(.15, -.14, .695, .06, 4)
        g = material('jet', (.50, .84, .86), .1, spec=1, emit=.35)
        for i in range(10): t = 2 * math.pi * i / 10 + .2; c, q = math.cos(t), math.sin(t); rod(spline([(0, 0, .88), (.08 * c, .08 * q, .98), (.17 * c, .17 * q, .92), (.23 * c, .23 * q, .70)], 18), [.004, .007, .006], g, 6)
        for i in range(12): t = 2 * math.pi * i / 12; c, q = math.cos(t), math.sin(t); rod(spline([(.31 * c, .31 * q, .705), (.36 * c, .36 * q, .67), (.385 * c, .385 * q, .5), (.39 * c, .39 * q, .26)], 14), [.006, .008, .005], g, 6)
@prop('engine', 22, -28)
def _():
    m = worn('grey', (.23, .31, .32), .42, .5, (.20, .10, .05)); st = steel(); b = brass(.25); gr = paint((.02, .018, .016), .15)
    box(0, 0, 0, 1.0, .62, .46, m, .02); box(0, 0, .46, 1.05, .67, .07, m, .02); box(0, .02, .53, .72, .40, .03, m, .014)
    for x in (-.24, -.16, -.08, 0, .08): box(x, -.315, .10, .035, .02, .24, paint((.012, .012, .012), .6), .008); box(x + .02, -.325, .10, .012, .022, .24, m, .004, 0, 0)
    for s in (-1, 1): box(s * .40, -.33, .34, .10, .03, .16, st, .01); rod([(s * .40 - .05, -.355, .44), (s * .40 + .05, -.355, .44)], .017, st, 12); rod(spline([(s * .40, -.36, .44), (s * .40, -.40, .38), (s * .40, -.37, .30)], 12), .014, st, 10)
    pane(.29, -.3115, .10, .30, .12, paper(T.label('engine', 'MARINE ENGINE', (150, 108, 48), (30, 20, 14), 'NO. 9', w=700, h=280), .35, metal=.6)); hollow(rect(.29, .09, .32, .14), rect(.29, .10, .30, .12), -.312, .012, b, .002)
    for sx in (-1, 1):
        for z in (.05, .24, .42): ball(sx * .475, -.31, z, .013, st, n=10)
    rod([(-.26, 0, .60), (-.26, 0, .63), (.26, 0, .63), (.26, 0, .60)], .02, st, 10); r = np.random.RandomState(1)
    for x, L in ((-.44, .20), (-.32, .10), (.38, .16), (.46, .24), (.10, .07)): rod([(x, -.342, .47), (x + .004, -.345, .47 - L * .6), (x, -.340, .47 - L)], [.014, .009, .015], gr, 8)
    turn(.30, -.36, .004, [(0, 0), (.15, 0), (.145, .006), (0, .008)], gr, 24, squash=.5)
# ---------- treasures ----------
def plinth(r=.26, h=.10, z=0): mb = marble((.03, .035, .04), (.3, .3, .28), .12, 3); turn(0, 0, z, [(0, 0), (r, 0), (r, h * .5), (r * .88, h * .55), (r * .88, h), (0, h)], mb, 8, a0=22.5, a1=382.5, sharp=20); rod([(r * .9 * math.cos(t), r * .9 * math.sin(t), z + h * .54) for t in np.linspace(math.radians(22.5), math.radians(382.5), 9)], .010, gold(), 8)
@once
def moonstone():
    m = material('moonstone', (.62, .74, .86), .12, spec=1, sss=.0); n, l, p = _nodes(m); tc = n.new('ShaderNodeTexCoord'); a = n.new('ShaderNodeTexNoise'); a.inputs['Scale'].default_value = 2.6; a.inputs['Detail'].default_value = 4; a.inputs['Distortion'].default_value = 1.4; l.new(tc.outputs['Object'], a.inputs[0]); r = n.new('ShaderNodeValToRGB'); e = r.color_ramp.elements; e[0].position, e[1].position = .34, .66; e[0].color = (.20, .42, .72, 1); e[1].color = (.86, .90, .92, 1); q = e.new(.5); q.color = (.52, .70, .88, 1); l.new(a.outputs['Fac'], r.inputs[0]); l.new(r.outputs[0], p.inputs['Base Color']); l.new(r.outputs[0], p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value = .18; return m
@prop('gull', 8, -14)
def _():
    m = moonstone(); P = spline([(-.40, 0, .44), (-.30, 0, .47), (-.14, 0, .42), (.06, 0, .37), (.26, 0, .34), (.40, 0, .33)], 40); u = np.linspace(0, 1, 40); A = np.interp(u, [0, .10, .22, .45, .72, 1], [.045, .075, .085, .135, .085, .012]); B = np.interp(u, [0, .10, .22, .45, .72, 1], [.045, .072, .085, .125, .065, .010]); loft(P, A, B, m)
    loft(spline([(-.43, 0, .445), (-.49, 0, .435), (-.545, 0, .40)], 10), np.linspace(.028, .003, 10), np.linspace(.026, .004, 10), gold(), 14); 
    for s in (-1, 1): ball(-.385, s * .058, .465, .012, paint((.01, .01, .02), .05))
    for s in (-1, 1):    # wings, raised and swept back
        g = []
        for t in np.linspace(0, 1, 14):
            lead = np.array([-.10 - .02 * t + .20 * t ** 2.2 - .12 * math.sin(t * math.pi) * .5, s * (.09 + .30 * t), .46 + .50 * t - .10 * t * t]); ch = .30 * (1 - t) ** .55 * (1 - .15 * t) + .02; g.append([lead + np.array([ch * q, s * .02 * math.sin(q * 3), -.05 * q + .035 * math.sin(math.pi * q)]) for q in np.linspace(0, 1, 9)])
        sheet(g, m, .026, 2)
        for q in (.30, .5, .7): rod([np.array(g[i][int(q * 8)]) + [0, -.004, .016] for i in range(1, 12)], .0035, silver(), 6)
    sheet([[(.34 + .16 * t, k * (.03 + .09 * t), .335 + .012 * t - .02 * abs(k) * t) for k in np.linspace(-1, 1, 7)] for t in np.linspace(0, 1, 6)], m, .02, 1)
    loft(spline([(0, 0, .10), (.02, 0, .16), (.0, 0, .24), (-.02, 0, .30)], 20), np.interp(np.linspace(0, 1, 20), [0, .3, 1], [.17, .09, .05]), np.interp(np.linspace(0, 1, 20), [0, .3, 1], [.12, .07, .06]), silver()); plinth(.27, .11)
@prop('astrolabe', 4, -20)
def _():
    b = gold(); d = brass(.45, (.34, .19, .07)); th = np.linspace(0, 2 * math.pi, 73); R = .42; c = .46
    turn(0, 0, c, [(0, 0), (R, 0), (R, .05), (0, .05)][::-1], d, 72, axis='y'); 
    for r, k in ((.42, .020), (.355, .008), (.17, .006)): rod([(r * math.cos(t), -.008, c + r * math.sin(t)) for t in th], k, b, 10)
    for i in range(72): t = math.radians(i * 5); a = .36 if i % 6 else .325; rod([(a * math.cos(t), -.010, c + a * math.sin(t)), (.405 * math.cos(t), -.010, c + .405 * math.sin(t))], .0032 if i % 6 else .006, b, 5)
    rod([(.115 + .185 * math.cos(t) * .98, -.03, c + .03 + .185 * math.sin(t)) for t in th], .011, b, 8); rod([(.245 * math.cos(t), -.026, c + .245 * math.sin(t)) for t in th], .010, b, 8)
    for a, L in ((20, .29), (75, .32), (118, .27), (160, .30), (205, .31), (252, .28), (300, .33), (340, .27)):
        t = math.radians(a); o = np.array([.18 * math.cos(t), -.034, c + .18 * math.sin(t)]); e = np.array([L * math.cos(t + .25), -.034, c + L * math.sin(t + .25)]); loft(spline([o, (o + e) / 2 + [.02 * math.sin(t), 0, -.02 * math.cos(t)], e], 10), np.linspace(.016, .002, 10), [.006] * 10, b, 8); ball(*o, .012, jewel((.05, .16, .5)), n=10)
    with group((0, -.06, c), 0) as g:
        g.rotation_euler = (0, math.radians(-33), 0); slab([(-.44, -.014), (-.40, -.03), (-.05, -.03), (0, -.05), (.05, -.03), (.40, -.03), (.44, -.014), (.44, .014), (.40, .012), (.05, .012), (0, .05), (-.05, .012), (-.40, .012), (-.44, .014)], 0, .016, brass(.14, (.95, .66, .26)), .003)
        for s in (-1, 1): box(s * .32, -.03, -.03, .012, .05, .06, b, .003)
    ball(0, -.07, c, .034, jewel((.55, .03, .04)), n=20); slab([(-.13, c + .40), (.13, c + .40), (.07, c + .53), (-.07, c + .53)], .02, .05, b, .01); rod([(.055 * math.cos(t), .02, c + .565 + .055 * math.sin(t)) for t in th], .012, b, 8); rod([(.08 * math.cos(t), .02 + .05 * math.sin(t), c + .665 + .06 * math.sin(t)) for t in th], .011, b, 8)
@prop('bird', 8, -16)
def _():
    m = silver(); b = gold(); P = spline([(-.30, 0, .62), (-.22, 0, .60), (-.13, 0, .50), (.02, 0, .40), (.18, 0, .33), (.32, 0, .29)], 44); u = np.linspace(0, 1, 44); loft(P, np.interp(u, [0, .08, .2, .3, .55, .8, 1], [.05, .095, .10, .105, .145, .08, .03]), np.interp(u, [0, .08, .2, .3, .55, .8, 1], [.05, .09, .095, .105, .14, .07, .02]), m)
    loft(spline([(-.31, 0, .618), (-.38, 0, .618), (-.45, 0, .600)], 10), np.linspace(.045, .003, 10), np.linspace(.034, .003, 10), b, 14)
    for s in (-1, 1): ball(-.255, s * .082, .635, .019, jewel((.02, .10, .22)), n=14); rod([(-.255 + .026 * math.cos(t), s * .080, .635 + .026 * math.sin(t)) for t in np.linspace(0, 6.3, 20)], .005, b, 6)
    r = np.random.RandomState(1)
    for s in (-1, 1):        # wings of overlapping plates
        for row, (n, x0, z0, L) in enumerate(((7, .20, .36, .30), (6, .10, .41, .22), (5, .01, .46, .15))):
            for i in range(n): t = i / (n - 1); o = np.array([x0 - .17 * t, s * (.150 - .012 * row + .012), z0 + .05 * t + .015 * row]); e = o + np.array([L * (1 - .28 * t), s * -.03, -.13 * (1 - .9 * t)]); loft(spline([o, (o + e) / 2 + [0, s * .012, 0], e], 10), [.004] * 10, np.interp(np.linspace(0, 1, 10), [0, .4, .8, 1], [.020, .034, .028, .004]), m if (i + row) % 2 else worn('silver2', (.55, .60, .66), .2, 1), 10)
    for i in range(5): k = (i - 2) / 2; loft(spline([(.28, k * .03, .30), (.42, k * .06, .25), (.58, k * .10, .22)], 10), np.interp(np.linspace(0, 1, 10), [0, .7, 1], [.018, .034, .004]), [.006] * 10, m, 10)
    # the works show through a window in its breast, and there's a key in its side
    turn(.0, -.118, .375, [(0, 0), (.085, 0), (.085, .03), (0, .03)][::-1], paint((.03, .02, .02), .4), 32, axis='y'); rod([(.085 * math.cos(t), -.150, .375 + .085 * math.sin(t)) for t in np.linspace(0, 6.3, 36)], .010, b, 8)
    def gear(x, z, k, n): P = [(x + (k if (i % 4) < 2 else k * .8) * math.cos(2 * math.pi * i / (4 * n)), z + (k if (i % 4) < 2 else k * .8) * math.sin(2 * math.pi * i / (4 * n))) for i in range(4 * n)]; slab(P, -.153, .012, b, .001); ball(x, -.160, z, k * .25, jewel((.5, .03, .05)), n=10)
    gear(-.028, .395, .040, 9); gear(.034, .350, .034, 8)
    rod([(.13, -.13, .36), (.15, -.24, .36)], .010, b, 8)
    for s in (-1, 1): rod([(.15 + .034 * math.cos(t), -.245, .36 + s * .040 + .034 * math.sin(t)) for t in np.linspace(0, 6.3, 20)], .010, b, 8)
    for s in (-1, 1): rod([(.03, s * .05, .29), (.02, s * .05, .17)], .011, b, 8); [rod([(.02, s * .05, .17), (.02 + .05 * math.cos(a), s * .05 + .035 * math.sin(a), .150)], .009, b, 6) for a in (math.pi, math.pi - .7, math.pi + .7, 0)]
    rod(spline([(-.26, 0, .13), (-.1, 0, .15), (.08, 0, .14), (.28, 0, .17)], 20), .020, b, 12); turn(0, 0, 0, [(0, 0), (.20, 0), (.20, .025), (.15, .04), (.03, .06), (.022, .14), (0, .14)], b, 32)
@prop('lantern', 8, -20)
def _():
    b = brass(.22); f = glow((.20, .52, 1), 14); turn(0, 0, 0, [(0, 0), (.30, 0), (.31, .03), (.29, .06), (.29, .13), (.25, .16), (.25, .19), (0, .19)], b, 48); turn(0, 0, .62, [(0, 0), (.25, 0), (.27, .02), (.27, .05), (.20, .11), (.13, .13), (.13, .17), (.16, .19), (.10, .23), (0, .24)], b, 48)
    for i in range(6): t = math.pi * i / 3 + .3; c, s = math.cos(t), math.sin(t); rod([(.265 * c, .265 * s, .17), (.275 * c, .275 * s, .40), (.265 * c, .265 * s, .64)], .011, b, 8)
    for z in (.31, .50): rod([(.272 * math.cos(t), .272 * math.sin(t), z) for t in np.linspace(0, 6.3, 48)], .010, b, 8)
    turn(0, 0, .19, [(0, 0), (.09, 0), (.08, .05), (.035, .06), (.035, .08), (0, .08)], b, 24); turn(0, 0, .27, [(.001, 0), (.045, .04), (.060, .085), (.045, .15), (.020, .22), (.001, .28)], f, 20, sharp=180); turn(0, 0, .285, [(.001, 0), (.022, .03), (.026, .06), (.012, .11), (.001, .14)], glow((.85, .95, 1), 22), 14, sharp=180); light('POINT', (0, 0, .42), None, 9, (.25, .55, 1), .06)
    rod(spline([(-.17, 0, .74), (-.20, 0, .90), (0, 0, 1.06), (.20, 0, .90), (.17, 0, .74)], 40), .014, b, 10)
    return lambda i, a: holes(i, a, (.16, .42, .78), .62, glow_=True)
@prop('tiara', 16, 0)
def _():
    m = silver(); R = .46; A = np.radians(np.linspace(-172, -8, 60)); q = lambda a, z, k=0: np.array([(R + k) * math.cos(a), (R + k) * math.sin(a) * .8, z]); rod([q(a, 0) for a in A], .016, m, 10); rod([q(a, .06) for a in A], .010, m, 8)
    c = [math.radians(d) for d in (-150, -130, -110, -90, -70, -50, -30)]; H = [.14, .21, .30, .44, .30, .21, .14]
    for i in range(24): a = math.radians(-168 + 156 * i / 23); ball(*q(a, .03, .012), .015, pearl(), n=12)
    for a, h in zip(c, H):
        w = math.radians(10)
        for s in (-1, 1): rod(spline([q(a + s * w, .06), q(a + s * w * .95, .06 + h * .40), q(a + s * w * .35, .06 + h * .78), q(a, .06 + h)], 20), .009, m, 8)
        for s in (-1, 1): rod(spline([q(a + s * w * .5, .06), q(a + s * w * .4, .06 + h * .3), q(a, .06 + h * .5)], 12), .006, m, 6)
        p = q(a, .06 + h * .34, .012); k = .030 + .045 * h; e = math.degrees(a) + 90
        with group(tuple(p), e): turn(0, 0, 0, [(0, .012), (k * .75, .008), (k, 0), (k * .8, -.012), (0, -.016)][::-1], jewel((.02, .08, .46)), 10, axis='y', sharp=1, squash=1); [ball((k + .012) * math.cos(t), -.004, (k + .012) * math.sin(t), .0085, jewel((.75, .85, .9)), n=8) for t in np.linspace(0, 2 * math.pi, 12, endpoint=False)]
        ball(*(q(a, .06 + h + .022)), .020 + .03 * h, pearl(), n=18)
    for i in range(6): a = math.radians(-140 + 20 * i); turn(*q(a, .075, .016), [(0, 0), (.016, .012), (.013, .04), (0, .07)], jewel((.72, .84, .92)), 8, sharp=1)
@prop('egg', 8, -18)
def _():
    n, k = 36, 56; e = material('enamel', (.30, .60, .74), .10, spec=.9); co = []; sv = silver(); b = gold(); prof = lambda t: (.27 * math.sin(t) * (1 - .14 * math.cos(t)), .50 + .36 * -math.cos(t) + .02)
    turn(0, 0, 0, [(max(.0005, prof(t)[0]), prof(t)[1]) for t in np.linspace(.001, math.pi - .001, n)], e, k, sharp=180); L = lambda a, t, o=.006: np.array([(prof(t)[0] + o) * math.cos(a), (prof(t)[0] + o) * math.sin(a), prof(t)[1]])
    for i in range(12):       # a lattice of frost
        for s in (-1, 1): rod([L(2 * math.pi * i / 12 + s * u * 1.05, .35 + 2.35 * u) for u in np.linspace(0, 1, 30)], .0050, sv, 6)
    for z, m, r in ((1.50, b, .013), (1.62, b, .013), (.36, b, .010), (2.70, b, .010)): rod([L(a, z) for a in np.linspace(0, 2 * math.pi, 60)], r, m, 8)
    d = jewel((.80, .92, .97)); 
    for i in range(24): a = 2 * math.pi * i / 24; p = L(a, 1.56, .012); ball(*p, .012, d if i % 2 else jewel((.55, .78, .95)), n=8)
    for i in range(24):
        for j, t in enumerate((.35 + 2.35 * .25, .35 + 2.35 * .125 * 5.0)): 
            a = 2 * math.pi * i / 24 + (0 if j == 0 else 0); p = L(a, t, .010); ball(*p, .010, d, n=8)
    def flake(a, t, r):
        for s in range(6): q = math.pi * s / 3; rod([L(a, t, .012), L(a + r * math.cos(q) / .27, t + r * math.sin(q) / .36, .010)], .006, d, 6); w = .62; [rod([L(a + r * w * math.cos(q) / .27, t + r * w * math.sin(q) / .36, .012), L(a + r * (w * math.cos(q) + .30 * math.cos(q + v)) / .27, t + r * (w * math.sin(q) + .30 * math.sin(q + v)) / .36, .010)], .0045, d, 6) for v in (-.9, .9)]
        ball(*L(a, t, .014), .014, d, n=10)
    flake(math.radians(-108), 2.08, .085); flake(math.radians(-52), .96, .07); flake(math.radians(-150), 1.02, .06)
    ball(0, 0, .90, .034, d, n=10); turn(0, 0, .858, [(0, 0), (.05, 0), (.035, .02), (0, .02)], b, 20)
    turn(0, 0, 0, [(0, 0), (.19, 0), (.19, .02), (.15, .035), (.05, .06), (.04, .09), (.10, .13), (.16, .19), (.15, .20), (.09, .15), (0, .14)], b, 40)
    for i in range(4): t = math.pi / 4 + math.pi * i / 2; ball(.17 * math.cos(t), .17 * math.sin(t), .014, .03, b, n=12)
# ---------- gadgets ----------
@prop('glass', 0, 0)
def _():
    b = brass(.18); g = np.array([.69, 0, -.72]); th = np.linspace(0, 2 * math.pi, 65); c = np.array([-.16, 0, .16]); r = .30
    rod([c + [r * math.cos(t), 0, r * math.sin(t)] for t in th], .034, b, 14); rod([c + [(r - .03) * math.cos(t), -.02, (r - .03) * math.sin(t)] for t in th], .010, gold(), 8); 
    fl = flat((1, 1, 1), .5, .8); [slab([(c[0] + q * math.cos(t), c[2] + q * math.sin(t)) for t in np.linspace(a, b_, 12)] + [(c[0] + w * math.cos(t), c[2] + w * math.sin(t)) for t in np.linspace(b_, a, 12)], -.025, .002, fl, 0) for q, w, a, b_ in ((.235, .20, 2.0, 2.9), (.235, .20, 3.02, 3.2))]
    p = c + g * (r + .02); rod([p, p + g * .10], [.026, .020], b, 14); p = p + g * .09; tl = (0, 136); turn(*p, [(0, 0), (.036, 0), (.040, .03), (.032, .05), (0, .05)], gold(), 24, tilt=tl); turn(*(p + g * .05), [(0, 0), (.034, 0), (.050, .10), (.054, .24), (.044, .36), (.030, .40), (0, .41)], wood((.16, .045, .025), 'z', .22), 28, tilt=tl); turn(*(p + g * .44), [(0, 0), (.034, 0), (.036, .02), (.02, .04), (0, .045)], gold(), 24, tilt=tl)
    return lambda i, a: holes(i, a, (.62, .84, .86), .30)
def steam(img, a, x=.5, y=.3, w=.12, h=.3, c=(.92, .95, .95), k=.55, seed=0):
    """Wisps drawn over the finished picture. x, y: where they start (0..1 from the top left)."""
    H, W = a.shape; yy, xx = np.mgrid[0:H, 0:W] / H; m = np.zeros((H, W))
    for i, o in enumerate((-.6, 0, .6)): t = np.clip((y - yy) / h, 0, 1); cx = x + w * o * (.5 + .5 * t) + .035 * np.sin(t * 7 + i * 2 + seed) * (.3 + t); m = np.maximum(m, np.exp(-((xx - cx) / (.010 + .018 * t)) ** 2) * np.sin(np.pi * np.clip(t * 1.0, 0, 1)) ** .7 * (yy < y))
    m = np.clip(m * k, 0, 1); na = a + m * (1 - a); img = (img * (a * (1 - m))[..., None] + np.array(c) * m[..., None]) / np.maximum(na, 1e-4)[..., None]; return img, na
@prop('cocoa', 10, -18, k=.86)
def _():
    rd = paint((.42, .03, .035), .25); cr = paint((.72, .62, .44), .4); s = silver(); turn(0, 0, 0, [(0, 0), (.17, 0), (.18, .015), (.18, .66), (.165, .70), (.12, .74), (0, .74)], rd, 48); turn(0, 0, .015, [(.183, 0), (.186, .01), (.186, .03), (.183, .04)], s, 48); turn(0, 0, .655, [(.183, 0), (.186, .01), (.186, .03), (.183, .04)], s, 48); turn(0, 0, .74, [(0, 0), (.12, 0), (.125, .02), (.125, .15), (.115, .17), (0, .17)], s, 40)
    p = T.label('cocoa', 'COCOA', (222, 204, 160), (92, 24, 22), 'ONE PINT, PIPING HOT', w=900, h=420, size=170); th = np.radians(np.linspace(-160, -30, 24)); mesh([[.1825 * math.cos(t), .1825 * math.sin(t), z] for z in (.24, .46) for t in th], [[i, i + 1, 25 + i, 24 + i] for i in range(23)], paper(p, .5), uv=[(i / 23, v) for v in (0, 1) for i in range(24)], sharp=180)
    for z in (.225, .475): turn(0, 0, z, [(.183, 0), (.1845, .004), (.183, .008)], gold(), 48)
    with group((.36, -.14, 0), 0): turn(0, 0, 0, [(0, 0), (.075, 0), (.095, .02), (.115, .17), (.118, .19), (.108, .19), (.10, .165), (0, .165)], s, 40); turn(0, 0, 0, [(0, .168), (.104, .168)], paint((.12, .045, .02), .12), 32); rod(spline([(.105, 0, .15), (.17, 0, .14), (.165, 0, .07), (.09, 0, .05)], 16), .012, s, 10)
    [ball(.36 + x, -.14 + y, .172, .022, flat((.9, .86, .8)), (1, 1, .7), 12) for x, y in ((-.03, -.02), (.03, .02), (.01, -.05))]
    return lambda i, a: steam(i, a, .82, .60, .06, .36)
@prop('quiet', 26, -34)
def _():
    cv = stuff('felt', (.075, .15, .20), 'wool', scale=.10); lin = stuff('lining', (.50, .10, .08), 'wool', scale=.1); so = paint((.66, .58, .42), .7)
    def shoe(x, y, rot):
        with group((x, y, 0), rot):
            o = [(-.0, -.10), (.08, -.115), (.105, .0), (.09, .14), (.115, .32), (.10, .46), (.04, .54), (-.03, .53), (-.085, .44), (-.09, .30), (-.075, .14), (-.09, .0), (-.07, -.10)]; c = spline([(a, b, 0) for a, b in o + o[:1]], 60)[:-1]; slab([(p[0] * 1.06, .22 + (p[1] - .22) * 1.03) for p in c], .020, .035, so, .010, 'xy')
            rows = []; n = len(c); cen = np.array([0, .22])
            for z, k in ((.035, 1.0), (.07, 1.02), (.11, .98)): rows.append([(p[0] * k, .22 + (p[1] - .22) * k, z) for p in c])
            top = [(p[0] * .80, .22 + (p[1] - .22) * .86, .165 if p[1] < .24 else .165 - .06 * ((p[1] - .24) / .3)) for p in c]; rows.append(top); co = [q for r in rows for q in r]; mesh(co, [[i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j] for i in range(3) for j in range(n)], cv, sub=1)
            # the toe is closed over, the heel end is open
            toe = [p for p in top if p[1] > .20]; toe = sorted(toe, key=lambda p: p[0]); hump = []
            for v in np.linspace(.20, .50, 9):
                L = [p for p in top if abs(p[1] - v) < .045]; w = max([abs(p[0]) for p in L] or [.01]); z0 = .165 - .06 * max(0, (v - .24) / .3); hump.append([(w * u, v + .02 * (1 - u * u) * (v > .45), z0 + (.045 - .05 * (v - .2)) * (1 - u * u)) for u in np.linspace(-1, 1, 11)])
            sheet(hump, cv, .012, 1); mesh([(p[0] * .97, p[1], p[2] - .055) for p in top], [list(range(n))], lin); rod([(p[0], p[1], p[2] + .004) for p in top if p[1] <= .215] if False else [(q[0], q[1], q[2] + .006) for q in sorted([p for p in top if p[1] < .23], key=lambda p: math.atan2(p[0], .23 - p[1]))], .014, lin, 8)
            rod([(u * .085, .205, .175 + .043 * (1 - u * u)) for u in np.linspace(-1, 1, 14)], .014, lin, 8); ball(0, .27, .225, .042, stuff('pompom', (.72, .60, .38), 'knit', scale=.1), n=16)
    shoe(-.17, 0, 8); shoe(.17, -.05, -10)
@prop('picks', 40, -16)
def _():
    lea = stuff('roll', (.17, .065, .03), 'leather', scale=.05); s = silver(); st = flat((.62, .48, .28))
    sheet([[(x, y, .012 + .03 * math.exp(-((x + .52) / .06) ** 2) + .006 * math.sin(x * 9 + y * 5)) for x in np.linspace(-.55, .5, 24)] for y in np.linspace(-.34, .36, 14)], lea, .022, 1); rod([(-.55, -.34, .07), (-.55, .36, .07)], .075, lea, 20); sheet([[(x, y, .040 + .012 * abs(math.sin((x + .42) * 19.5))) for x in np.linspace(-.42, .48, 60)] for y in np.linspace(-.335, -.02, 8)], lea, .012, 1)
    for i in range(6): x = -.34 + i * .148; rod([(x - .074, y, .058) for y in np.linspace(-.32, -.03, 14)], .0035, st, 6)
    tips = [[(0, 0), (0, .06), (.05, .09)], [(0, 0), (.03, .03), (.0, .06), (.03, .09)], [(0, 0), (-.03, .05), (.02, .09), (.05, .06)], [(0, 0), (0, .08), (-.05, .08)], [(0, 0), (.035, .04), (0, .08), (-.035, .04), (0, 0)], [(0, 0), (-.02, .05), (.03, .10)]]
    for i, t in enumerate(tips): x = -.34 + i * .148; L = .20 + .03 * (i % 3); slab([(x - .024, -.26), (x + .024, -.26), (x + .020, .06), (x + .009, .09), (x + .009, L), (x - .009, L), (x - .009, .09), (x - .020, .06)], .066, .014, s, .003, 'xy'); rod([(x + a, L + b, .066) for a, b in t], .009, s, 8)
    rod(spline([(-.62, 0, .10), (-.70, -.10, .02), (-.62, -.24, .01), (-.70, -.36, .01)], 20), .010, st, 8)
@prop('candle', 10, -20)
def _():
    b = brass(.2); turn(0, 0, 0, [(0, 0), (.24, 0), (.27, .02), (.30, .06), (.31, .07), (.29, .07), (.25, .04), (.09, .03), (.075, .05), (.06, .10), (.075, .13), (.075, .17), (0, .17)], b, 56); rod(spline([(.28, 0, .05), (.40, 0, .10), (.42, 0, .02), (.33, 0, .0)], 20), .014, b, 10); w = paint((.80, .72, .54), .45); turn(0, 0, .16, [(0, 0), (.055, 0), (.056, .40), (.050, .415), (.03, .405), (0, .40)], w, 32)
    for a, L in ((-2.0, .20), (-1.2, .12), (-.5, .26), (1, .1), (2.4, .2)): c, s = math.cos(a), math.sin(a); rod([(.052 * c, .052 * s, .565), (.060 * c, .060 * s, .55), (.060 * c, .060 * s, .56 - L)], [.010, .010, .014], w, 8)
    rod([(0, 0, .56), (.004, 0, .605)], .006, paint((.02, .02, .02)), 8); turn(0, 0, .59, [(.001, 0), (.030, .035), (.036, .07), (.024, .13), (.009, .19), (.001, .23)], glow((1, .55, .14), 9), 20, sharp=180); turn(0, -.005, .60, [(.001, 0), (.016, .025), (.017, .05), (.006, .10), (.001, .12)], glow((1, .9, .55), 16), 14, sharp=180); light('POINT', (0, -.02, .70), None, 3, (1, .6, .25), .03)
@prop('torch', 0, 0)
def _():
    g = np.array([-.80, 0, .60]); o = np.array([.44, 0, -.33]); tl = (0, -53.1); s = silver(); r = paint((.03, .10, .11), .28); q = lambda t: tuple(o + g * t); turn(*q(0), [(0, 0), (.055, 0), (.075, .02), (.078, .05), (0, .05)], s, 32, tilt=tl); turn(*q(.05), [(0, 0), (.075, 0), (.075, .42), (0, .42)], r, 32, tilt=tl)
    for i in range(7): turn(*q(.09 + i * .05), [(.0755, 0), (.0785, .006), (.0785, .014), (.0755, .020)], s, 32, tilt=tl)
    turn(*q(.46), [(0, 0), (.078, 0), (.085, .03), (.13, .13), (.142, .15), (.142, .20), (.13, .21), (.12, .19), (0, .17)], s, 40, tilt=tl); turn(*q(.632), [(0, 0), (.122, 0), (.08, .02), (0, .03)], glow((1, .82, .45), 7), 32, tilt=tl); u = np.array([.6, 0, .8]); p = o + g * .30 + u * .078; box(p[0], -.03, p[2] - .02, .05, .05, .04, paint((.55, .04, .03), .3), .01)
    c = o + g * .66
    def beam(img, a):
        H, W = a.shape; yy, xx = np.mgrid[0:H, 0:W] / H; d = np.stack([xx - .135 * 1.0, yy], -1); return img, a
    return None
@prop('charm', 6, -14)
def _():
    s = silver(); b = gold(); c = .60; R = .30; W = 700; im = Image.new('RGB', (W, W), (70, 104, 108)); y, x = np.mgrid[0:W, 0:W]; a = np.zeros((W, W, 3)) + np.array([206, 152, 116]); a *= (1.08 - .38 * (np.hypot(x - 250, y - 230) / W))[..., None]; im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im, 'RGBA')
    up = [(150, 330), (230, 285), (300, 268), (350, 288), (400, 268), (470, 285), (560, 315), (520, 372), (440, 420), (350, 436), (260, 424), (190, 386)]; cur = spline([(p[0], p[1], 0) for p in up + up[:1]], 200); d.polygon([(p[0], p[1]) for p in cur], (168, 26, 36)); inn = [(192, 334), (270, 318), (350, 330), (430, 318), (520, 322), (450, 372), (350, 392), (250, 376)]; cur = spline([(p[0], p[1], 0) for p in inn + inn[:1]], 160); d.polygon([(p[0], p[1]) for p in cur], (246, 240, 226)); d.line([(200, 338), (350, 362), (512, 326)], (120, 60, 60, 120), 4); [d.line([(X, 320), (X, 388)], (150, 120, 110, 90), 3) for X in range(230, 500, 38)]; d.line([(270, 402), (350, 414), (430, 400)], (236, 120, 120), 9);
    im = im.filter(ImageFilter.GaussianBlur(1.2)); p = T.path('p-smile'); im.save(p); th = np.linspace(0, 2 * math.pi, 65); pane(0, -.012, c - .285, .57, .57, paper(p, .25, emit=.35, spec=.8), poly=[(.283 * math.cos(t), .285 + .283 * math.sin(t)) for t in th[:-1]]); turn(0, 0, c, [(0, 0), (R, 0), (R, .03), (0, .03)][::-1], s, 64, axis='y')
    rod([(R * math.cos(t), -.012, c + R * math.sin(t)) for t in th], .030, s, 14); 
    for i in range(28): t = 2 * math.pi * i / 28; ball(R * 1.085 * math.cos(t), 0, c + R * 1.085 * math.sin(t), .016, s, n=10)
    slab([(-.05, c - R - .02), (.05, c - R - .02), (.028, c - R - .16), (-.028, c - R - .16)], 0, .04, s, .008); turn(0, 0, 0, [(0, 0), (.02, .002), (.040, .03), (.042, .08), (.026, .14), (.036, .18), (0, .185)], s, 24); gem(0, -.03, c - R - .07, .026, (.03, .30, .20))
    fl = flat((1, 1, 1), .4, .9); slab([(-.20, c + .12), (-.12, c + .21), (-.09, c + .20), (-.19, c + .08)], -.017, .001, fl, 0)
@prop('handbook', 14, -26)
def _():
    pp = stuff('cover', (.10, .045, .17), 'leather', scale=.05); b = gold(); w, d, h = .62, .15, .86; box(0, 0, 0, w - .03, d - .03, h, paint((.74, .64, .46), .8), .004); [box(.004, 0, .02, w - .028, d - .05 - .02 * i, h - .036, paint((.5, .4, .26), .9), 0) for i in ()]
    for y in (-d / 2, d / 2): box(0, y, -.01, w, .018, h + .02, pp, .006)
    box(-w / 2, 0, -.01, .022, d + .018, h + .02, pp, .008); y = -d / 2 - .011; im = Image.new('RGB', (900, 1240), (44, 24, 66)); D = ImageDraw.Draw(im); g = (222, 172, 84); D.rectangle([40, 40, 860, 1200], None, g, 8); D.rectangle([60, 60, 840, 1180], None, g, 3)
    for q in range(-90, 91, 10): t = math.radians(q - 90); D.line([(450 + 210 * math.cos(t), 690 + 210 * math.sin(t)), (450 + 330 * math.cos(t), 690 + 330 * math.sin(t))], g, 7 if q % 20 == 0 else 3); D.line([(450 + 210 * math.cos(-t), 690 + 210 * math.sin(-t)), (450 + 300 * math.cos(-t), 690 + 300 * math.sin(-t))], g, 7 if q % 20 == 0 else 3)
    c = spline([(200, 690, 0), (320, 590, 0), (450, 555, 0), (580, 590, 0), (700, 690, 0)], 60); lo = [(p[0], 1380 - p[1]) for p in c[::-1]]; D.polygon([(p[0], p[1]) for p in c] + lo, (240, 226, 190), g); D.line([(p[0], p[1]) for p in c] + lo + [(c[0][0], c[0][1])], g, 12); D.ellipse([355, 595, 545, 785], (30, 110, 104)); D.ellipse([400, 640, 500, 740], (10, 10, 18)); D.ellipse([470, 640, 505, 675], (255, 255, 255)); text(D, (450, 170), 'THE', size=70, c=g); text(D, (450, 268), 'LIE-SPOTTER’S', size=118, c=g, w=740); text(D, (450, 1075), 'GUIDE', size=170, c=g); p = T.path('p-guide'); im.save(p); pane(0, y, 0, w - .02, h, paper(p, .45, spec=.4))
    rod([(-.10, -.02, h), (-.10, -.05, h + .03), (-.10, -.10, h - .02), (-.098, -.095, h - .16)], .008, paint((.5, .04, .05), .6), 8)
