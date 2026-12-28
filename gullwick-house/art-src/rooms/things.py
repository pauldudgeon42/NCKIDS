"""More furniture: hall, kitchen, library, study, attic, glasshouse, boathouse."""
from furn import *
from age import *
import kit, stage
def rot90(m): [q for q in m.node_tree.nodes if q.type == 'MAPPING'][0].inputs['Rotation'].default_value = (0, 0, math.pi / 2); return m
def wainscot(mat, h=1.15, w=8.0):
    k = w / 2; mesh([[-k, -.03, 0], [k, -.03, 0], [k, -.03, h], [-k, -.03, h]], [[0, 1, 2, 3]], mat); [mesh([[s * (k - .03), -9, 0], [s * (k - .03), 0, 0], [s * (k - .03), 0, h], [s * (k - .03), -9, h]], [[0, 1, 2, 3]], mat) for s in (-1, 1)]
def flat_rug(x, y, w, d, tex, z=.012): mesh([[x - w / 2, y - d / 2, z], [x + w / 2, y - d / 2, z], [x + w / 2, y + d / 2, z], [x - w / 2, y + d / 2, z]], [[0, 1, 2, 3]], clean(paper(tex, .95, bump=.4)), uv=[(0, 0), (1, 0), (1, 1), (0, 1)]); box(x, y, 0, w + .01, d + .01, .010, cloth((.10, .02, .02), 'velvet'), 0)
def telephone(x, y, z):
    bl = paint((.012, .012, .014), .12, .7); b = brass(.2); turn(x, y, z, [(0, 0), (.085, 0), (.085, .012), (.05, .03), (.02, .045), (.016, .22), (.026, .235), (.026, .25), (0, .25)], bl, 32); turn(x, y, z + .012, [(.086, 0), (.09, .004), (.086, .008)], b, 32)
    rod([(x, y, z + .25), (x, y - .03, z + .27)], .014, bl); turn(x, y - .03, z + .27, [(0, 0), (.02, 0), (.036, .055), (.038, .06), (.03, .06), (0, .03)], bl, 24, axis='y', tilt=(0, 0)) if False else turn(x, y - .03, z + .272, [(0, .0), (.02, .0), (.040, -.055), (.042, -.06), (.03, -.058), (0, -.03)], bl, 24, axis='y')
    rod([(x + .02, y, z + .205), (x + .075, y, z + .215)], .006, b); rod([(x + .085, y - .01, z + .10), (x + .085, y - .01, z + .23)], [.022, .016, .016, .03], bl, 16); rod([(x + .085, y - .01, z + .10), (x + .12, y - .04, z + .05), (x + .10, y - .08, z + .01), (x + .02, y - .10, z + .008), (x, y - .06, z + .01)], .005, paint((.03, .015, .01)), 6, 24)
def sidetable(x, y, w=.72, d=.42, h=.78, c=(.09, .038, .016), drawer=True):
    m = wood(c, 'x', .3); z = wood(c, 'z', .3); box(x, y, h - .04, w, d, .04, m, .01); box(x, y, h - .19, w - .08, d - .06, .15, m, .006)
    if drawer: hollow(rect(x, h - .165, w - .2, .105), rect(x, h - .155, w - .22, .085), y - d / 2 + .02, .012, m, .003); ball(x, y - d / 2 + .005, h - .11, .016, brass(.2))
    for a in (-1, 1):
        for b in (-1, 1): rod([(x + a * (w / 2 - .07), y + b * (d / 2 - .06), h - .19), (x + a * (w / 2 - .055), y + b * (d / 2 - .05), h * .4), (x + a * (w / 2 - .075), y + b * (d / 2 - .06), .03), (x + a * (w / 2 - .04), y + b * (d / 2 - .04), 0)], [.028, .024, .014, .02], z, 12, 16)
def longclock(x, y, h=2.75):
    w = wood((.115, .045, .018), 'z', .25); d = wood((.05, .02, .01), 'x', .25); b = brass(.2); box(x, y, 0, .72, .46, .12, d, .014); box(x, y, .12, .64, .40, .46, w, .01); box(x, y, .58, .70, .44, .05, d, .012); box(x, y, .63, .50, .33, 1.25, w, .01); box(x, y, 1.88, .66, .42, .05, d, .012); box(x, y, 1.93, .60, .37, .56, w, .01); slab(arch(x, 2.40, .70, .32, 24, .1), y, .42, d, .012); slab(arch(x, 2.36, .56, .30, 24, .1), y - .2, .06, w, .008)
    turn(x, y - .195, 2.23, [(0, 0), (.235, 0), (.235, .02), (0, .02)][::-1], b, 48, axis='y'); pane(x, y - .218, 2.02, .42, .42, paper(T.clock('dial'), .5, emit=.12), poly=[(.21 * math.cos(t), .21 + .21 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 40, endpoint=False)]); turn(x, y - .222, 2.23, [(.205, 0), (.235, 0), (.235, -.03), (.205, -.03), (.205, 0)], b, 48, axis='y')
    box(x, y - .166, .74, .34, .012, 1.02, paint((.012, .010, .010), .6), .004); hollow(rect(x, .70, .42, 1.1), rect(x, .76, .32, .98), y - .175, .03, d, .008)
    rod([(x, y - .19, 1.72), (x, y - .19, .98)], .007, b, 8); turn(x, y - .2, .95, [(0, .012), (.085, .008), (.09, 0), (0, 0)], b, 32, axis='y')
    for s, q in ((-.09, 1.25), (.09, 1.08)): rod([(x + s, y - .185, 1.72), (x + s, y - .185, q)], .003, b, 6); turn(x + s, y - .19, q - .2, [(0, 0), (.026, .01), (.028, .19), (.01, .2), (0, .2)], b, 18)
    for s in (-1, 1): turn(x + s * .3, y - .1, 2.50, [(0, 0), (.02, 0), (.03, .03), (.012, .07), (0, .10)], b, 14)
    turn(x, y - .1, 2.71, [(0, 0), (.03, 0), (.04, .04), (.014, .08), (0, .13)], b, 14)
def statue(x, y, z, h=.75, power=26):
    """A bronze figure holding up a glass globe."""
    b = bronze(); rod([(x, y, z), (x + .01, y, z + h * .30), (x - .01, y, z + h * .52), (x, y, z + h * .72), (x, y, z + h * .78)], [.11 * h, .10 * h, .085 * h, .10 * h, .035 * h], b, 20, 24); ball(x, y - .01, z + h * .86, .062 * h, b, (1, 1.05, 1.25)); turn(x, y, z - .02, [(0, 0), (.16 * h, 0), (.16 * h, .03), (.12 * h, .05), (0, .05)], b, 28)
    for s in (-1, 1): rod([(x + s * .09 * h, y, z + h * .70), (x + s * .20 * h, y - .02, z + h * .86), (x + s * .10 * h, y - .02, z + h * 1.06)], [.032 * h, .026 * h, .018 * h], b, 12, 14)
    ball(x, y - .02, z + h * 1.22, .17 * h, glow((1, .70, .34), 5)); turn(x, y - .02, z + h * 1.03, [(0, 0), (.07 * h, 0), (.10 * h, .03), (0, .03)], brass(.2), 24); lamp((x, y - .1 - .17 * h, z + h * 1.24), power, size=.08, glow_=.55, radius=.9)
def coatstand(x, y, gone):
    w = wood((.07, .03, .012), 'z', .3); b = brass(.2); turn(x, y, 0, [(0, 0), (.05, 0), (.05, .1), (.032, .14), (.026, .5), (.034, .52), (.026, .55), (.022, 1.9), (.04, 1.93), (.02, 2.0), (0, 2.04)], w, 20)
    for i in range(4): a = math.pi / 4 + i * math.pi / 2; rod([(x, y, .16), (x + .16 * math.cos(a), y + .16 * math.sin(a), .13), (x + .3 * math.cos(a), y + .3 * math.sin(a), .02)], [.026, .018], w, 10, 14)
    for a in (.2, 1.4, 2.7, 3.6, 5.1): rod([(x, y, 1.78), (x + .12 * math.cos(a), y + .12 * math.sin(a), 1.76), (x + .2 * math.cos(a), y + .2 * math.sin(a), 1.86), (x + .19 * math.cos(a), y + .19 * math.sin(a), 1.9)], .013, b, 10, 14)
    hangcoat(x - .17, y - .08, 1.80, 1.15, (.16, .10, .045), 'wool', 1); hangcoat(x + .17, y - .10, 1.80, .95, (.02, .09, .09), 'wool', 2); hangcoat(x + .02, y + .04, 1.84, 1.2, (.05, .05, .06), 'wool', 3)
    # Lady Gullwick's best hat, tipped towards us
    with group((x, y - .06, 2.04), 0, 24):
        f = cloth((.17, .025, .10), 'velvet'); turn(0, 0, 0, [(0, .13), (.10, .13), (.125, .11), (.13, .0), (.24, -.015), (.25, -.01), (.24, .0), (.135, .012)], f, 40, .92); turn(0, 0, .008, [(.132, 0), (.138, .02), (.132, .04)], cloth((.55, .30, .06), 'satin'), 40, .92)
        for i in range(5): a = i * 1.256; ball(-.10 + .03 * math.cos(a), -.11 + .012 * math.sin(a), .045 + .03 * math.sin(a), .024, cloth((.62, .30, .32), 'satin'), (1, .6, 1), 12)
        r = np.random.RandomState(1); veil = material('veil', (.5, .5, .52), .8)
        for i in range(9): u = -.2 + .05 * i; rod([(u, -.16, .02), (u * 1.1, -.24, -.04), (u * 1.15, -.26, -.11)], .0016, veil, 5, 8)
        for q in (.0, -.035, -.07): rod([(-.22 + .055 * i, -.17 - .09 * abs(q) / .07 - .02 * math.sin(i * .4), q) for i in range(9)], .0016, veil, 5, 20)
        if not gone: rod([(-.24, -.10, .085), (.27, -.13, .075)], .0042, steel(), 8); ball(-.25, -.10, .086, .020, paint((.75, .72, .66), .12), n=16); ball(-.25, -.10, .086, .011, paint((.75, .72, .66), .12), n=10)
        else:
            for u in (-.05, .06): turn(u, -.125, .06, [(0, .001), (.007, .001), (.007, 0), (0, 0)], paint((0, 0, 0), .9), 10, axis='y')
def hangcoat(x, y, z, L, c, kind, seed):
    n = 60; rows = []; r = np.random.RandomState(seed); ph = r.uniform(0, 6, 4)
    for i in range(16):
        t = i / 15; w = (.035 + .17 * min(1, t * 3.2) ** .7 + .06 * t); a = np.linspace(0, 2 * math.pi, n); f = 1 + .10 * np.sin(a * 5 + ph[0]) * min(1, t * 2) + .05 * np.sin(a * 9 + ph[1]) * t; rows.append([[x + w * f[j] * math.cos(a[j]), y + w * .48 * f[j] * math.sin(a[j]), z - L * t] for j in range(n)])
    sheet(rows, cloth(c, kind), .01, 1); s = 1 if seed % 2 else -1; rod([(x + s * .12, y - .02, z - .14), (x + s * .20, y - .05, z - .35), (x + s * .20, y - .07, z - .72)], [.05, .055, .05], cloth(c, kind), 14, 12); rod([(x + s * .20, y - .07, z - .66), (x + s * .20, y - .07, z - .73)], .056, cloth(tuple(q * .6 for q in c), kind), 14)
    slab([(x - .02, z - .06), (x + .02, z - .06), (x + .07, z - .16), (x + .015, z - .42), (x - .05, z - .2)], y - .115, .012, cloth(tuple(q * .7 for q in c), kind), .003)
    for k in range(3): turn(x + .01, y - .118 - .01 * k, z - .48 - .14 * k, [(0, 0), (.014, 0), (.014, .005), (0, .005)][::-1], brass(.3), 12, axis='y')
def umbrellas(x, y):
    b = brass(.2); turn(x, y, 0, [(0, 0), (.15, 0), (.16, .03), (.145, .05), (.16, .52), (.175, .56), (.16, .58), (.145, .56), (.14, .06), (0, .06)], worn('pot', (.03, .12, .13), .3, .2), 36); turn(x, y, .44, [(.162, 0), (.17, .015), (.166, .03)], b, 36)
    for i, (dx, dy, c, L) in enumerate(((-.07, .02, (.05, .05, .07), .98), (.03, .05, (.22, .02, .03), 1.02), (.09, -.02, (.02, .08, .11), .95))):
        P = lambda q: (x + dx * (.3 + q * 1.4), y + dy + .01, L * q); rod([P(.1), P(.5), P(.84)], [.04, .05, .012], cloth(c, 'satin'), 14, 10); rod([P(.84), P(1.0)], .008, wood((.09, .035, .012), 'z'), 8); e = np.array(P(1.0)); rod([e, e + [.0, 0, .05], e + [.03, 0, .085], e + [.07, 0, .07], e + [.075, 0, .03]], .013, wood((.12, .045, .015), 'z'), 10, 16)
    rod([(x - .02, y - .07, .1), (x - .10, y - .06, .88)], .012, wood((.3, .17, .07), 'z'), 10); rod([(x - .17, y - .06, .88), (x - .03, y - .06, .895)], .038, wood((.24, .11, .04), 'x'), 16)
def chandelier(x, y, z, n, total=8, r=.62):
    i = iron((.06, .058, .055), .4); b = brass(.3); rod([(x, y, z + .28), (x, y, z + 3)], .012, i, 8); turn(x, y, z - .16, [(0, 0), (.02, .01), (.035, .05), (.02, .09), (.05, .15), (.07, .22), (.04, .3), (.03, .44), (0, .46)], i, 24)
    for rr, h, t in ((r, 0, .016), (r * .52, .16, .012)): rod([(x + rr * math.cos(a), y + rr * math.sin(a), z + h) for a in np.linspace(0, 2 * math.pi, 49)], t, i, 8)
    for k in range(total):
        a = math.radians(11.25 + 360 / total * k); c, s = math.cos(a), math.sin(a); rod([(x + .03 * c, y + .03 * s, z - .02), (x + r * .45 * c, y + r * .45 * s, z - .13), (x + r * .85 * c, y + r * .85 * s, z - .08), (x + r * c, y + r * s, z)], .012, i, 8, 16); rod([(x + .02 * c, y + .02 * s, z + .24), (x + r * .52 * c, y + r * .52 * s, z + .16)], .008, i, 8)
        candle(x + r * c, y + r * s, z + .04, .17, .019, k in CH[:n], 13 * 5 / max(1, n), cup=b, glow_=.3)
CH = [6, 1, 3, 4, 0, 5, 2, 7]
# ---------- hall ----------
def tubes(x, z, n=3):
    """Speaking tubes to the rest of the house: brass horns on a board."""
    b = brass(.3); box(x, -.02, z - .16, .16 * n + .08, .03, .34, wood((.07, .028, .012), 'x', .3), .01)
    for i in range(n): u = x + (i - (n - 1) / 2) * .16; turn(u, -.04, z + .03, [(0, -.0), (.018, 0), (.018, -.05), (.03, -.08), (.052, -.10), (.054, -.105), (.045, -.103), (0, -.06)], b, 20, axis='y'); box(u, -.04, z - .11, .10, .01, .035, b, .003); rod([(u, -.03, z + .06), (u, -.03, z + .5), (u, -.03, z + 1.9)], .012, b, 8)
def barometer(x, z, r=.13):
    b = brass(.28); w = wood((.10, .04, .016), 'z', .25); slab([(x + r * 1.35 * math.cos(t), z + r * 1.35 * math.sin(t)) for t in np.linspace(math.pi / 8, 2 * math.pi + math.pi / 8, 8, endpoint=False)], -.03, .05, w, .01); turn(x, -.055, z, [(0, 0), (r, 0), (r * 1.06, -.012), (r, -.022), (r * .94, -.012), (0, -.012)], b, 36, axis='y'); m = T.path('baro'); im = T.Image.new('RGB', (256, 256), (214, 200, 164)); d = T.ImageDraw.Draw(im); [d.line([128 + 108 * math.cos(a), 128 + 108 * math.sin(a), 128 + 92 * math.cos(a), 128 + 92 * math.sin(a)], (40, 30, 20), 3) for a in np.linspace(2.4, 7.0, 25)]; [d.text((128 + 70 * math.cos(a), 128 + 70 * math.sin(a)), t, (50, 34, 22), font=T.font('fell', 26), anchor='mm') for a, t in ((2.7, 'Gale'), (3.9, 'Rain'), (5.5, 'Fair'))]; d.line([128, 128, 62, 176], (120, 20, 20), 7); d.ellipse([116, 116, 140, 140], (140, 100, 40)); im.save(m); pane(x, -.075, z - r * .95, r * 1.9, r * 1.9, paper(m, .4), poly=[(r * .95 * math.cos(t), r * .95 + r * .95 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 32, endpoint=False)])
def tablelamp(x, y, z, power=12, h=.42, shade=(.30, .10, .04)):
    """A little fan lamp, all brass and stained glass."""
    b = brass(.3); turn(x, y, z, [(0, 0), (.075, 0), (.075, .012), (.05, .02), (.022, .03), (.014, .05), (.014, h * .5), (.02, h * .52), (0, h * .52)], b, 24); g = glow((1, .60, .24), 5)
    for i, k in enumerate((1, .7, .4)): slab([(x, z + h * .44)] + [(x + .17 * k * math.cos(t), z + h * .44 + .19 * k * math.sin(t)) for t in np.linspace(.12, math.pi - .12, 14)], y - .012 - .010 * i, .010, g, .003)
    for t in np.linspace(.12, math.pi - .12, 6): rod([(x, y - .04, z + h * .44), (x + .172 * math.cos(t), y - .02, z + h * .44 + .192 * math.sin(t))], .003, b, 6)
    lamp((x, y - .14, z + h * .75), power, (1, .58, .24), .05, .4, .5)
def vase(x, y, z, h=.26, c=(.02, .07, .07), dead=True, seed=0):
    turn(x, y, z, [(0, 0), (.045, 0), (.05, .01), (.085, h * .45), (.06, h * .8), (.035, h * .9), (.05, h), (.04, h), (0, h * .8)], paint(c, .12, .7), 28); R = np.random.RandomState(seed); m = material('stem', (.09, .075, .03), .8); f = material('petal', (.20, .06, .05) if dead else (.6, .1, .12), .8)
    for i in range(7): a = R.uniform(0, 6.28); q = R.uniform(.08, .2); k = R.uniform(.1, .28); P = [(x, y, z + h * .9), (x + q * .5 * math.cos(a), y + q * .4 * math.sin(a), z + h + k), (x + q * math.cos(a), y + q * .7 * math.sin(a), z + h + k * (.8 if dead else 1.2))]; rod(P, .003, m, 6, 10); [ball(P[2][0] + .014 * math.cos(b), P[2][1] - .008, P[2][2] - .01 + .014 * math.sin(b), .013, f, n=8) for b in np.linspace(0, 6.28, 6)[:-1]]
def hall(v):
    """Grand Hall. Oxblood and black marble. Showpiece: the arched sea door under the candle wheel."""
    world((.05, .08, .10), .55); tile = T.deco('oxblood', (70, 16, 20), (190, 120, 62), 'papyrus', seed=4); wd = wood((.06, .023, .012), 'z', .32); wx = wood((.065, .025, .012), 'x', .32); b = brass(.28); bm = marble((.014, .018, .018), (.34, .26, .13), .14, 1.1, .022)
    old = oldwall(T.wall('oxold', tile, 1.05, seed=9, damp=((-3.0, .9, 1.0), (3.4, 1.9, 1.6), (1.35, .5, 1.3)), peel=((3.55, 2.25, .7, .9), (-2.75, 3.4, .7, .6), (1.6, 3.5, .4, .5)), soot=((1.17, 2.7, .5),), ghost=((-3.2, 2.9, .5, .4),), cracks=6, grime=.42))
    fl = chequer((.46, .43, .36), (.016, .020, .022), .62, .12, .85); shell(old, fl, side=paper(tile, .8, rep=(.95, .95), tint=(.7, .7, .68))); wainscot(wd); rail(0, SKIRT, wx); rail(1.12, DADO, b); panels(.32, .68, (-3.55, -2.75, -1.95, 1.15, 1.8), .62, wx, m=.05)
    # the front door, with the storm beyond its fanlight
    dx = -.32; sk = T.sky('sky2', seed=11, moon=(.5, .2))
    for q, (o, dep) in enumerate(((2.86, .26), (2.62, .20), (2.40, .14))): hollow(arch(dx, 0, o, 3.74 + (o - 2.2) * .5, 32), arch(dx, .001, o - .24, 3.74 + (o - 2.44) * .5, 32), -dep / 2, dep, bm if q % 2 == 0 else b, .012)
    wb = window(dx, .5, 2.06, 3.02, wx, sk, 4, 2, bright=1.4, bar=.05); box(dx, -.1, 0, 2.2, .14, .5, wd, .01); box(dx, -.15, 2.36, 2.2, .2, .12, wx, .014); box(dx, -.155, 0, 1.28, .12, 2.38, wx, .012); dr = paint((.018, .095, .088), .3)
    with spot('door'):
        box(dx, -.215, .02, 1.10, .05, 2.3, dr, .008); [hollow(rect(dx, .20 + .05 * i, 1.0 - .16 * i, 2.02 - .10 * i), rect(dx, .23 + .05 * i, .94 - .16 * i, 1.96 - .10 * i), -.245, .014, b if i % 2 == 0 else dr, .003) for i in range(3)]
        turn(dx + .46, -.29, 1.06, [(0, 0), (.036, .012), (.04, .035), (.02, .05), (.02, .07), (0, .07)], b, 24, axis='y'); rod([(dx + .075 * math.sin(a), -.275, 1.50 - .075 * math.cos(a) - .07) for a in np.linspace(.4, 5.9, 26)], .011, b, 10); ball(dx, -.265, 1.50, .035, b); box(dx, -.25, .98, .26, .02, .05, b, .004); box(dx, -.245, .03, 1.02, .015, .13, b, .003); sunburst(dx, 1.66, .34, b, -.248, 9, 20, 160, .3)
    sunburst(dx, 2.62, .52, b, -.19, 13, 12, 168, .3); moonlight(wb, 60, (.34, .70, .88), (-.4, -4.5, 0), -.45, .30, [(-1.6, -3.6, 0), (.9, -4.8, 0)], bolt_=16)
    box(dx, -.55, 0, 1.15, .5, .02, cloth((.10, .075, .045), 'tweed'), .006)
    with spot('post'): R = np.random.RandomState(5); [pane(dx - .35 + .13 * i, -.62 + .1 * R.uniform(-1, 1), .024 + .003 * i, .17, .11, paper(T.path('env') if os.path.exists(T.path('env')) else T.writing('env', ['Gullwick House'], (206, 194, 160), (60, 40, 40), 340, 220, 'fell-italic', 40, 0, False), .8), R.uniform(-40, 40), 90) for i in range(5)]
    # the telephone, half lost among everything else on its table
    sidetable(-3.05, -.62, .98, .46, .78)
    with spot('phone'): telephone(-3.10, -.66, .784)
    with spot('tubes'): tubes(-3.12, 1.62)
    with lit('buzz'): tablelamp(-2.72, -.62, .78, 15)
    with spot('vase'): vase(-3.42, -.60, .78, .24, seed=3)
    box(-2.92, -.78, .78, .22, .13, .035, paint((.10, .03, .03), .6), .004, 8); box(-2.90, -.78, .815, .20, .12, .03, paint((.03, .06, .07), .6), .004, -6); pane(-3.28, -.76, .786, .15, .1, paper(T.path('env'), .8), 20, 90)
    framed(-3.2, 2.62, .62, .44, paper(T.oil('pic2', T.Image.open(T.sky('sea2', 900, 640, 21, .5, (.3, .25))).convert('RGB')), .5), worn('gilt', (.6, .37, .12), .36, .9), .07)
    with spot('clock'): longclock(-2.10, -.5)
    with spot('fern'): turn(-2.62, -1.25, 0, [(0, 0), (.13, 0), (.17, .08), (.2, .22), (.18, .3), (.16, .3), (.15, .25), (0, .25)], b, 28); broad(-2.62, -1.25, .22, .72, 13, 4, (.045, .085, .03), .2)
    with spot('umbrella'): umbrellas(1.28, -.52)
    with spot('boots'): [(rod([(1.02 + .15 * i, -.40, .36), (1.02 + .15 * i, -.40, .08), (1.02 + .15 * i, -.52, .05)], [.062, .055, .045], paint((.014, .03, .024), .3), 16, 14)) for i in (0, 1)] if False else None; [rod([(-1.42 - .15 * i, -.42, .34), (-1.42 - .15 * i, -.42, .10), (-1.42 - .17 * i, -.56, .055)], [.066, .056, .046], paint((.016, .035, .028), .28), 16, 14) for i in (0, 1)]
    with spot('coats'): coatstand(1.86, -.66, v['gone'])
    with spot('barometer'): barometer(1.22, 1.72)
    # stairs
    x0, st, ri, d0, d1 = 2.22, .27, .172, -.10, -1.32; red = cloth((.22, .015, .022), 'velvet'); s2 = wood((.05, .02, .01), 'y', .35)
    for i in range(9):
        x = x0 + st * i; z = ri * i; box(x + st / 2 + .8, (d0 + d1) / 2, z, st + 1.6, d0 - d1, ri - .03, wd, 0); box(x + st / 2 - .012, (d0 + d1) / 2, z + ri - .03, st + .03, d0 - d1 + .03, .03, s2, .008); box(x + st / 2 - .018, (d0 + d1) / 2, z + ri, st + .02, .74, .012, red, .004); box(x - .022, (d0 + d1) / 2, z + .0, .012, .74, ri, red, .003); rod([(x - .034, (d0 + d1) / 2 - .4, z + .012), (x - .034, (d0 + d1) / 2 + .4, z + .012)], .008, b, 8)
        if i:
            for k in (0, 1): u = x + st * (.25 + .5 * k); hh = .72 + ri * (.25 + .5 * k); (i, k) not in ((4, 1),) and turn(u, d1 + .06, z + ri, [(0, 0), (.02, 0), (.010, .03), (.010, .28), (.020, .32), (.010, .36), (.010, hh), (0, hh)], b, 10)
    rod([(x0 + .1, d1 + .06, .96), (x0 + .45, d1 + .06, 1.10), (x0 + 3.0, d1 + .06, 1.10 + 2.55 * ri / st)], .034, wood((.10, .038, .015), 'x', .22), 14); turn(x0 + .02, d1 + .06, 0, [(0, 0), (.13, 0), (.13, .16), (.10, .2), (.085, .9), (.12, .94), (.12, 1.02), (.09, 1.05), (0, 1.05)], wood((.08, .03, .013), 'z', .25), 28)
    with lit('lamp'):
        with spot('statue'): statue(x0 + .02, d1 + .06, 1.07, .62, 44)
        light('SPOT', (2.85, -.8, 4.2), (2.85, 0, 2.85), 40, (1, .74, .44), .1, 50); sconce(1.22, 2.42, power=18, k=.8)
    with spot('admiral'): framed(2.85, 2.95, .92, 1.16, paper(T.portrait('admiral', 'admiral-face', shape=.8), .5, tint=(.9, .85, .75)), worn('gilt', (.6, .37, .12), .36, .9), .11)
    # luggage nobody has carried up yet
    with spot('bags'): suitcase(3.18, -2.05, 0, .72, .24, .46, (.16, .075, .03), 6); suitcase(3.10, -2.05, .47, .58, .2, .3, (.03, .07, .07), -5); turn(3.66, -2.3, 0, [(0, 0), (.17, 0), (.17, .2), (.176, .2), (.176, .26), (0, .27)], cloth((.2, .16, .10), 'linen'), 28)
    with spot('bucket'): bucket(2.42, -2.35, 0, .13, .22)
    rg = T.rug('hallrug', (74, 14, 20), (28, 34, 40), (176, 132, 62)); im = np.array(T.Image.open(rg)).astype(float); wear = T.blob(700, 1200, 620, 360, 330, 150, 3, .9)[..., None] * .34; T.keep('hallrugold', T.Image.fromarray(np.clip(im * (1 - wear) + np.array((104, 84, 62)) * wear * (.6 + .5 * T.noise(700, 1200, 6, 2, 3))[..., None], 0, 255).astype(np.uint8))); flat_rug(-.35, -3.15, 3.0, 1.45, T.path('hallrugold'))
    with spot('rug'):
        lv = v['level']; mud = dict(c=(.21, .15, .09), a=.82); prints([(-1.62, -3.48), (-1.2, -3.34), (-.62, -3.2)], toes=lv == 'up', **mud)
        if lv == 'ground': prints([(-.5, -2.95), (-.95, -2.72), (-1.5, -2.75), (-2.2, -3.05), (-3.1, -3.25)], **mud)
        elif lv == 'up': prints([(-.25, -3.06), (.7, -2.62), (1.5, -1.75), (1.95, -1.1)], toes=True, **mud)
        else: prints([(-.42, -2.9), (-.36, -2.0), (-.32, -1.0)], **mud); drops(-1.0, -3.2, .8, 60, 1); drops(-.4, -1.6, .8, 90, 2, .004)
    with spot('count'), lit('candle'): chandelier(-.20, -2.6, 2.62, v['n'])
    fluted(-3.76, -.28, 4.6, .19, bm, b); fills(120, 60)
    puddle(-.2, -1.25, .75, .22, 3); puddle(2.45, -2.45, .36, .2, 5); puddle(-2.9, -2.4, .4, .2, 6); rubble(3.6, -1.6, .25, 22, 4); leaves(-.3, -1.3, .9, 16, 3); leaves(1.1, -1.6, .5, 6, 4)
    cobweb(-3.55, -.3, 3.76, .9, seed=1); cobweb(1.10, -.02, 3.76, .7, seed=2); cobweb(-2.42, -.68, 1.86, .22, True, seed=3) ; cobweb(3.28, -.08, 2.32, .3, True, seed=4); strand((-.6, -2.6, 2.7), (-1.6, -.4, 3.5), .16); strand((2.0, -1.2, 1.9), (2.4, -.1, 2.4), .1)
    weather(.5, .4)
# ---------- kitchen ----------
def cooker(x, y, w=2.0, d=.62, h=.94):
    """The great black range, stepped like a cinema, with a fire in its belly."""
    i = iron((.030, .031, .034), .42); i2 = iron((.016, .017, .019), .5); b = brass(.3); f = y - d / 2
    box(x, y, 0, w + .06, d + .04, .10, i2, .01); box(x, y, .10, w, d, h - .16, i, .012); box(x, y, h - .06, w + .10, d + .08, .06, i2, .014); rod([(x - w / 2 - .02, f - .09, h - .10), (x + w / 2 + .02, f - .09, h - .10)], .016, b, 12); [rod([(x + s * w * .46, f, h - .10), (x + s * w * .46, f - .09, h - .10)], .012, b, 8) for s in (-1, 0, 1)]
    for s in (-1, 1):
        for k in range(3): hollow(rect(x + s * .66, .17 + .03 * k, .58 - .10 * k, .58 - .06 * k), rect(x + s * .66, .19 + .03 * k, .54 - .10 * k, .54 - .06 * k), f - .012 - .010 * k, .022, i if k % 2 == 0 else b, .003)
        rod([(x + s * .44, f - .05, .36), (x + s * .44, f - .05, .56)], .010, b, 8); sunburst(x + s * .66, .32, .20, b, f - .03, 7, 20, 160, .3)
    box(x, f + .02, .42, .60, .06, .40, paint((.004, .003, .003), .9), 0); hollow(rect(x, .38, .72, .46), rect(x, .43, .58, .36), f - .02, .035, i2, .008); hollow(rect(x, .365, .75, .49), rect(x, .38, .72, .46), f - .03, .018, b, .003); box(x, f - .02, .14, .62, .04, .19, i, .01); rod([(x - .16, f - .06, .24), (x + .16, f - .06, .24)], .009, b, 8)
    with lit('fire'):
        R = np.random.RandomState(2); g = glow((1, .30, .06), 9); g2 = glow((1, .55, .14), 14)
        for k in range(26): q = R.uniform(-.22, .22); ball(x + q, f - .005 + .02 * R.uniform(), .46 + .07 * R.uniform() * (1 - abs(q) * 2), R.uniform(.022, .042), g if k % 3 else g2, (1, .7, .8), 8)
        for k in range(7): q = -.2 + .066 * k; L = R.uniform(.08, .2); slab([(x + q - .028, .50), (x + q + .028, .50), (x + q + .018, .50 + L * .5), (x + q + .01 * math.sin(k * 2), .50 + L), (x + q - .02, .50 + L * .5)], f - .004, .004, g2 if k % 2 else g, .001)
        lamp((x, f - .16, .62), 40, (1, .42, .12), .16, .55, .8).visible_glossy = False   # the embers do the reflecting
    for k in range(6): rod([(x - .22 + .088 * k, f - .038, .43), (x - .22 + .088 * k, f - .038, .56)], .007, i2, 6)
    for q in (-.62, .0, .62): turn(x + q, y + .02, h, [(0, 0), (.20, 0), (.20, .006), (.17, .012), (0, .012)], i2, 32)
def cookerhood(x, w=2.1, z=2.0, d=.7):
    c = copper(); b = brass(.3); e = [(w, d, z), (w, d, z + .16), (w * .82, d * .84, z + .34), (w * .82, d * .84, z + .46), (w * .62, d * .66, z + .74), (w * .62, d * .66, z + .86), (w * .42, d * .5, z + 1.2), (w * .42, d * .5, 4.6)]
    for (w0, d0, z0), (w1, d1, z1) in zip(e[:-1], e[1:]): co = [(x + s * a / 2, y, q) for a, dd, q in ((w0, d0, z0), (w1, d1, z1)) for s, y in ((-1, 0), (-1, -dd), (1, -dd), (1, 0))]; mesh(co, [[1, 2, 6, 5], [0, 1, 5, 4], [2, 3, 7, 6]], c, bevel=.004)
    for ww, dd, zz in ((w, d, z), (w, d, z + .16), (w * .82, d * .84, z + .46), (w * .62, d * .66, z + .86)): rod([(x - ww / 2, 0, zz), (x - ww / 2, -dd, zz), (x - ww / 2 + .001, -dd, zz), (x + ww / 2, -dd, zz), (x + ww / 2, 0, zz)], .016, b, 8)
    for k in range(-6, 7): u = k / 6; rod([(x + u * w * .47, -d - .002, z + .02), (x + u * w * .47, -d - .002, z + .15)], .009, b, 6)
    sunburst(x, z + .47, .30, b, -d * .80, 11, 15, 165, .25)
def bigkettle(x, y, z, k=1.0):
    c = copper(); b = brass(.25); turn(x, y, z, [(0, 0), (.20 * k, 0), (.235 * k, .03 * k), (.25 * k, .12 * k), (.235 * k, .21 * k), (.17 * k, .29 * k), (.10 * k, .315 * k), (.095 * k, .33 * k), (0, .33 * k)], c, 48); turn(x, y, z + .325 * k, [(0, 0), (.10 * k, 0), (.09 * k, .02 * k), (.03 * k, .04 * k), (.012 * k, .05 * k), (.022 * k, .07 * k), (0, .085 * k)], c, 28); turn(x, y, z + .195 * k, [(.238 * k, 0), (.246 * k, .008), (.236 * k, .016)], b, 48)
    rod([(x + .20 * k, y - .02, z + .10 * k), (x + .31 * k, y - .03, z + .15 * k), (x + .36 * k, y - .03, z + .27 * k), (x + .42 * k, y - .03, z + .33 * k)], np.linspace(.055, .022, 20) * k, c, 16, 20); rod([(x - .15 * k, y, z + .30 * k), (x - .15 * k, y, z + .46 * k), (x, y, z + .53 * k), (x + .15 * k, y, z + .46 * k), (x + .15 * k, y, z + .30 * k)], .013 * k, b, 12, 26); rod([(x - .08 * k, y, z + .505 * k), (x, y, z + .53 * k), (x + .08 * k, y, z + .505 * k)], .022 * k, wood((.08, .03, .012), 'x', .3), 12, 12)
def saucepan(x, y, z, r=.13, h=.15, lidded=True, rot=-20, c=None):
    c = c or copper(); a = math.radians(rot); turn(x, y, z, [(0, 0), (r, 0), (r, h), (r * 1.05, h + .004), (r * .97, h + .004), (r * .96, .01), (0, .01)], c, 32); rod([(x + r * math.cos(a), y + r * math.sin(a), z + h * .8), (x + (r + .22) * math.cos(a), y + (r + .22) * math.sin(a), z + h * .95)], .010, iron(), 8)
    if lidded: turn(x, y, z + h, [(0, .02), (r * .6, .018), (r * 1.03, .002), (r * 1.03, -.002)][::-1], c, 32); ball(x, y, z + h + .032, .016, brass(.2), n=12)
def hangpan(x, z, r=.12, y=-.09, c=None, L=.24):
    c = c or copper(); turn(x, y, z - L - r, [(0, 0), (r * .92, 0), (r, -.05), (r * 1.03, -.05), (r * .95, .012), (0, .012)], c, 36, axis='y'); rod([(x, y, z - L), (x, y, z)], .008, iron(), 8); rod([(x, y - .01, z), (x, y - .02, z + .035), (x, y + .02, z + .04)], .005, iron(), 6, 8)
def pickles(x0, z, n, y=-.13):
    """The jars everybody has to count: tall, green, white eggs, brass lids, one gap wide enough to tell each from the next."""
    for i in range(n):
        x = x0 + .149 * i; jar(x, y, z, .235, .062, (.055, .085, .022), (.62, .40, .14), lab=True)
        R = np.random.RandomState(i)
        for k in range(5): a = -math.pi / 2 + (k % 3 - 1) * .62; ball(x + .057 * math.cos(a), y + .057 * math.sin(a), z + (.142 if k < 3 else .172), .017, paint((.80, .76, .62), .3), (1, .6, 1.25), 10) if k < 3 else None
def sinkunit(x, y=-.30, w=1.18, d=.58, h=.92, opened=False):
    p = paint((.60, .59, .52), .16); b = brass(.25); m = wood((.07, .045, .028), 'z', .5); f = y - d / 2
    for s in (-1, 1): box(x + s * (w / 2 - .06), y, 0, .12, d - .04, h - .26, m, .008)
    hollow(rect(x, h - .26, w, .26), rect(x, h - .22, w - .10, .18), f + .02, .001, p, 0) if False else None; box(x, f + .03, h - .27, w, .06, .27, p, .02); [box(x + s * (w / 2 - .03), y, h - .27, .06, d, .27, p, .02) for s in (-1, 1)]; box(x, y + d / 2 - .03, h - .27, w, .06, .30, p, .02); box(x, y, h - .27, w - .1, d - .1, .16, material('dish', (.03, .06, .055), .05, spec=.8), 0)
    for s in (-1, 1): rod([(x + s * .16, y + .27, h + .34), (x + s * .16, y + .12, h + .36), (x + s * .13, y + .02, h + .33), (x + s * .12, y - .02, h + .22)], .017, b, 12, 18); turn(x + s * .16, y + .24, h + .36, [(0, 0), (.018, 0), (.018, .03), (.045, .034), (.045, .05), (.012, .055), (0, .06)], b, 12); rod([(x + s * .16, y + .27, h + .34), (x + s * .16, y + .27, h + 1.0)], .012, worn('pipe', (.2, .13, .07), .45, .9), 8)
    rod([(x - w / 2 + .12, f + .02, h - .29), (x + w / 2 - .12, f + .02, h - .29)], .008, b, 8); box(x, y + .1, .0, w - .24, .02, h - .3, paint((.008, .008, .007), .9), 0)
    gm = T.path('gingham'); os.path.exists(gm) or T.gingham('gingham'); cl = paper(gm, .85, rep=(5, 3.2))
    if opened: curtain(x - w / 2 + .12, x - w / 2 + .42, .03, h - .28, cl, f + .03, 4, .035, seed=4, n=70, rows=12); curtain(x + w / 2 - .34, x + w / 2 - .12, .03, h - .28, cl, f + .03, 3, .035, seed=5, n=70, rows=12); bottle(x - .02, y - .02, 0, .3, .04, (.10, .05, .02)); bottle(x + .10, y - .06, 0, .24, .045, (.05, .10, .11)); bucket(x + .02, y + .02, 0, .1, .15) if False else None; box(x + .20, y - .1, 0, .16, .10, .09, paint((.5, .42, .2), .7), .004, 12); rod([(x, y + .08, .6), (x, y + .05, .42), (x + .12, y + .05, .34), (x + .14, y + .08, .5)], .035, worn('pipe', (.2, .13, .07), .45, .9), 12, 20)
    else: curtain(x - w / 2 + .12, x + w / 2 - .12, .03, h - .28, cl, f + .03, 9, .03, seed=6, n=150, rows=12)
    rod([(x + .30, f + .06, h + .02), (x + .24, f - .02, h + .16)], .009, wood((.35, .22, .10), 'z'), 8); ball(x + .305, f + .065, h, .028, wood((.35, .22, .10), 'z'), (1, .4, 1.5), 12)
def icebox(x, gone, y=-.36, w=1.02, d=.62, h=1.86):
    o = wood((.17, .085, .032), 'z', .3); ox = wood((.17, .085, .032), 'x', .3); b = brass(.25); f = y - d / 2; za, zb = .98, 1.62
    box(x, y, 0, w + .05, d + .03, .10, ox, .01); box(x, y, .10, w, d, .80, o, .01); box(x, y, .90, w + .02, d + .02, .05, ox, .008); box(x, y, zb + .04, w, d, h - zb - .04, o, .01); [box(x, y, h + .04 * k, w + .06 - .16 * k, d + .04 - .08 * k, .04, ox, .008) for k in range(3)]; [box(x + s * (w / 2 - .04), y, .95, .08, d, zb - .91, o, .006) for s in (-1, 1)]; box(x, y + d / 2 - .02, .95, w, .04, zb - .9, worn('zinc', (.34, .37, .38), .35, .8), 0); box(x, y, .945, w - .12, d - .04, .02, worn('zinc', (.34, .37, .38), .35, .8), 0)
    for s in (-1, 1): hollow(rect(x + s * .245, .16, .44, .68), rect(x + s * .245, .22, .32, .56), f - .012, .026, ox, .006); box(x + s * .06, f - .03, .46, .035, .03, .10, b, .004); box(x + s * .45, f - .03, .24, .04, .02, .07, b, .003); box(x + s * .45, f - .03, .70, .04, .02, .07, b, .003)
    ice = clean(material('ice', (.42, .60, .66), .08, spec=.8)); n, l, p = kit._nodes(ice); p.inputs['Emission Color'].default_value = (.30, .62, .72, 1); p.inputs['Emission Strength'].default_value = .035; R = np.random.RandomState(3); co = np.array([[a, q, c] for a in (-.29, .29) for q in (-.2, .2) for c in (0, .36)]) + R.uniform(-.018, .018, (8, 3)); ix, iy, iz = x - .06, y - .03, .965
    mesh(co + [ix, iy, iz], [[0, 1, 3, 2], [4, 6, 7, 5], [0, 4, 5, 1], [2, 3, 7, 6], [0, 2, 6, 4], [1, 5, 7, 3]], ice, bevel=.03); [rod([(ix + R.uniform(-.2, .2), iy - .205, iz + R.uniform(.05, .3)), (ix + R.uniform(-.2, .2), iy - .206, iz + R.uniform(.05, .3))], .0025, clean(material('ice2', (.75, .88, .9), .2)), 5) for _ in range(9)]
    with spot('pick'):
        px, pz = ix + .02, iz + .345
        if gone: turn(px, iy - .06, pz + .004, [(0, 0), (.020, 0), (.026, .004), (.030, .006)], clean(paint((.004, .010, .014), .3)), 20); rod([(px, iy - .207, pz + .01), (px + .004, iy - .207, pz - .2)], [.016, .007], clean(paint((.01, .04, .055), .2)), 8)
        else: rod([(px + .0, iy - .08, pz - .05), (px + .035, iy - .09, pz + .13)], .0055, steel(), 8); rod([(px + .034, iy - .09, pz + .125), (px + .060, iy - .095, pz + .245)], [.013, .020, .020, .014], wood((.30, .05, .03), 'z', .3), 12); turn(px + .034, iy - .09, pz + .12, [(0, 0), (.016, 0), (.016, .016), (0, .016)], b, 12)
    [jar(x + .33, y - .1 + .0, .965, .13, .05, (.40, .42, .40), (.3, .3, .3), lab=False)]; rod([(x - .42, y - .15, .985), (x - .24, y - .2, .985)], [.02, .045, .05, .02], worn('fish', (.32, .36, .38), .25, .4), 12, 12)
    with group((x + w / 2 - .02, f, 0), 62): c = -.47; box(c, -.02, .96, .92, .045, zb - .98 + .04, o, .01); hollow(rect(c, 1.02, .8, zb - 1.10), rect(c, 1.08, .68, zb - 1.22), -.05, .02, ox, .005); box(-.88, -.05, 1.24, .05, .03, .12, b, .004)
def bellboard(x, z, w=1.5):
    """Which room is ringing? One lamp has been stuck on since the war."""
    m = wood((.08, .032, .013), 'x', .3); b = brass(.28); names = ['Hall', 'Music', 'Library', 'Study', 'Attic', 'Glass', 'Boats']; box(x, -.04, z, w, .07, .40, m, .012); hollow(rect(x, z + .03, w - .06, .34), rect(x, z + .045, w - .09, .31), -.08, .012, b, .003); sunburst(x, z + .40, .26, b, -.05, 9, 15, 165, .3)
    for i, n in enumerate(names):
        u = x + (i - 3) * (w - .22) / 6.4; pane(u, -.082, z + .06, .165, .07, paper(T.label('bell' + n, n, (190, 172, 128), (40, 26, 14), w=330, h=140), .7)); turn(u, -.08, z + .25, [(.030, 0), (.044, 0), (.044, -.014), (.030, -.014)], b, 20, axis='y')
        if n == 'Boats':
            with lit('buzz'): turn(u, -.085, z + .25, [(0, -.014), (.02, -.010), (.032, 0)], glow((1, .10, .05), 9), 16, axis='y'); lamp((u, -.2, z + .25), 7, (1, .12, .06), .03, .5, .35)
        else: turn(u, -.085, z + .25, [(0, -.014), (.02, -.010), (.032, 0)], paint((.10, .016, .012), .1, .8), 16, axis='y')
def onions(x, z, y=-.12, n=9, seed=0, c=(.40, .17, .05)):
    R = np.random.RandomState(seed); rod([(x, y, z), (x + .01, y, z - .09 * n)], .014, material('straw', (.30, .22, .09), .9), 8); m = paint(c, .28); [ball(x + (.045 if i % 2 else -.045) + R.uniform(-.01, .01), y - .03, z - .06 - .075 * i, .044, m, (1, 1, .9), 14) for i in range(n)]
def slate(x, y, z, state, w=.44, h=.34, rot=0, tilt=24):
    S = {'empty': ['Floor mopped', 'ten to nine.', 'KEEP OFF', 'till quarter past.'], 'passed': ['Floor mopped', 'ten to nine.', 'KEEP OFF', 'till quarter past.'], 'occupied': ['9.00', 'one cocoa'], 'pair': ['9.00', 'two cocoas'], 'unclear': []}[state]; m = wood((.24, .13, .055), 'x', .5)
    with group((x, y, z), rot, -tilt): hollow(rect(0, 0, w + .06, h + .06), rect(0, .03, w, h), 0, .022, m, .005); pane(0, -.004, .03, w, h, paper(T.writing('slate-' + state, S, size=74 if len(S) > 2 else 104, rub=.35 if not S else 0), .75))
def mug(x, y, z, r=.042, h=.085, c=(.55, .52, .44), rot=0, cocoa=True):
    turn(x, y, z, [(0, 0), (r * .92, 0), (r, .01), (r, h), (r * .92, h), (r * .9, h * .8), (0, h * .8)], paint(c, .2), 24); turn(x, y, z + h * .35, [(r + .001, 0), (r + .001, h * .16)], paint((.05, .17, .17), .3), 24); a = math.radians(rot); rod([(x + (r + q) * math.cos(a), y + (r + q) * math.sin(a), z + k) for q, k in ((0, h * .82), (.026, h * .75), (.030, h * .4), (0, h * .2))], .007, paint(c, .2), 8, 14); cocoa and turn(x, y, z + h * .81, [(0, 0), (r * .9, 0)], paint((.08, .03, .012), .2), 20)
def loaf(x, y, z, rot=0):
    m = plaster((.36, .19, .07), .8, .5, 9, .4)
    with group((x, y, z), rot): box(0, 0, -.05, .36, .30, .02, wood((.26, .15, .07), 'x', .6), .008); ball(-.02, 0, .035, .11, m, (1.25, .85, .68), 28); [rod([(-.08 + .06 * i, -.07, .09), (-.06 + .06 * i, 0, .112), (-.05 + .06 * i, .06, .095)], .009, plaster((.52, .34, .16), .9, .3, 9), 8, 10) for i in range(3)]; box(.13, 0, -.03, .015, .12, .11, plaster((.55, .42, .26), .9, .3, 12), .02, 0, 80); box(.02, -.13, -.028, .3, .035, .004, steel(), 0, 6)
def kitchen(v):
    """Kitchen. Sea-green tiles and copper. Showpiece: the black range under its copper hood."""
    world((.05, .09, .10), .55); b = brass(.28); st = v['state']; TX, TY = -.94, -3.3
    wl = T.tiles('ktiles', (34, 104, 100), None, seed=3, band=((1.275, 1.425, 3.075), (196, 178, 134)), damp=((1.9, 1.4, 2.6), (3.7, .9, 2.2), (-3.9, .8, 1.6)), soot=((-1.35, 1.4, 1.3), (-1.35, 2.3, 1.2)), missing=.018, cracked=.09, grime=.5)
    fl = chequer((.36, .40, .36), (.030, .055, .056), .5, .13, .9, 'kfloor', 5); shell(oldwall(wl, rough=.16, spec=.6, bump=.3), fl); wx = wood((.07, .03, .014), 'x', .35); rail(0, SKIRT, paint((.02, .045, .045), .3))
    with spot('range'): cooker(-1.35, -.33)
    cookerhood(-1.35)
    with spot('kettle'): bigkettle(-.80, -.30, .955, .98)
    saucepan(-1.42, -.26, .955, .17, .24, True, 200); saucepan(-1.95, -.30, .955, .13, .15, True, -150); saucepan(-1.12, -.50, .955, .085, .09, False, -100) if False else None
    [turn(-2.02 + .32 * i, -.40, 2.46 if False else 2.005, [(0, 0), (.07, 0), (.075, .05), (.055, .09), (.03, .12), (0, .13)], copper(), 12, sharp=20) for i in range(0)]
    # beside the range: a scuttle, a log basket, a flour bin
    with spot('mat'): scuttle(-2.62, -.62)
    with spot('logs'): basket(-3.22, -1.05, .24, .26, logs=True)
    with spot('broom'): rod([(-2.44, -.14, .3), (-2.52, -.05, 1.55)], .013, wood((.3, .18, .08), 'z'), 8); rod([(-2.43, -.15, .34), (-2.42, -.17, .02)], [.03, .085, .10], material('bristle', (.28, .19, .07), .95), 12)
    # the pickle shelf
    box(-3.16, -.13, 1.90, 1.66, .27, .035, wx, .006); [slab([(0, 1.66), (0, 1.90), (-.22, 1.90)], -3.9 + 1.44 * i, .03, wx, .004, 'yz') for i in range(2)]
    with spot('count'): pickles(-3.90, 1.936, v['n'])
    box(-3.16, -.12, 2.52, 1.66, .24, .03, wx, .006); [turn(-3.8 + .30 * i, -.10, 2.70 + .0, [(0, 0), (.13, 0), (.14, -.012), (.10, -.012), (0, -.006)], paint(((.50, .47, .38), (.10, .25, .25))[i % 2], .2), 32, axis='y') for i in range(5)]
    onions(-2.18, 3.0, n=8, seed=1) if False else None
    # the table, cluttered, with the slate propped in among it
    tw = wood((.22, .125, .06), 'x', .55); box(TX, TY, .74, 1.46, .74, .055, tw, .008); [box(TX + s * .66, TY + q, 0, .08, .08, .74, wood((.17, .095, .045), 'z', .6), .008) for s in (-1, 1) for q in (-.29, .29)]; box(TX, TY - .31, .60, 1.26, .03, .13, tw, .004); box(TX - .1, TY - .335, .625, .5, .02, .085, wood((.19, .10, .05), 'x', .5), .004); ball(TX - .1, TY - .355, .668, .016, b, n=12)
    z = .796
    with spot('table'):
        slate(TX + .30, TY - .02, z + .012, st, .36, .27, -24, 57)
        if st in ('occupied', 'pair'): mug(TX + .62, TY - .10, z, rot=-20)
        if st == 'pair': mug(TX + .56, TY + .10, z, rot=200, c=(.46, .50, .44))
    with spot('bread'): loaf(TX - .34, TY - .05, z + .05, 12)
    turn(TX - .08, TY - .20, z, [(0, 0), (.055, 0), (.10, .055), (.105, .075), (.095, .075), (.05, .012), (0, .012)], paint((.50, .46, .36), .2), 28); [ball(TX - .08 + .045 * math.cos(a), TY - .20 + .04 * math.sin(a), z + .06, .034, paint((.52, .33, .19), .5), (1, 1, 1.2), 14) for a in (0, 2, 4)]
    bottle(TX - .62, TY + .18, z, .30, .042, (.02, .07, .035), label_=(.5, .42, .28)); bottle(TX - .52, TY + .24, z, .24, .036, (.12, .05, .015)); [ball(TX - .60 + .075 * i, TY - .20 + .03 * (i % 2), z + .035, .038, paint(((.34, .12, .10), (.42, .36, .26))[i % 2], .5), (1, 1, .88), 14) for i in range(3)]; jug(TX + .10, TY - .21, z, h=.21); turn(TX + .26, TY + .30, z, [(0, 0), (.06, 0), (.06, .13), (.064, .135), (.064, .15), (0, .16)], paint((.05, .13, .13), .3), 24); turn(TX + .42, TY + .29, z, [(0, 0), (.05, 0), (.05, .10), (.054, .105), (.054, .12), (0, .13)], paint((.42, .36, .22), .3), 24)
    # the sink under its window
    sk = T.sky('sky3', seed=17, moon=(.3, .2)); wb = window(1.82, 1.62, 1.16, 1.22, paint((.05, .11, .10), .4), sk, 4, 3, bright=1.3, sill=paint((.40, .42, .36), .35), flat=.45); moonlight(wb, 34, (.34, .72, .86), (1.2, -3.6, 0), shaft=.42, land=[(.4, -2.6, 0), (2.1, -3.6, 0)], bolt_=16)
    with spot('sink'): sinkunit(1.82, opened=v['open'] == 'sink')
    vase(1.42, -.17, 1.62, .13, (.10, .16, .15), True, 5); [bottle(2.12 + .1 * i, -.17, 1.62, .15 + .03 * i, .025, ((.02, .10, .12), (.10, .04, .015))[i], False) for i in range(2)]
    with spot('icebox'): icebox(3.12, v['gone'])
    with spot('bells'): bellboard(.42, 2.42, 1.3)
    rod([(-.10, -.09, 2.24), (.98, -.09, 2.24)], .012, iron(), 8)
    with spot('pans'): [hangpan(-.02 + .22 * i, 2.22, r) for i, r in enumerate((.09, .125, .07, .11, .06))]; whisk(.98, 2.20)
    onions(-3.55, 1.86, n=5, seed=2) if False else None; onions(2.52, 3.3, -.10, 10, 4); onions(2.60, 3.0, -.16, 6, 5, (.55, .50, .38))
    with lit('lamp'): pendant(-.75, -2.75, 2.36, 78, r=.21); light('AREA', (2.4, -3.6, 3.6), (2.2, -.6, .8), 34, (1, .66, .34), 1.0)
    # floor: suds, mop and bucket, a mouse's front door
    suds(1.25, -2.15, 1.25, .95)
    if st == 'passed':
        with spot('table2'): prints([(2.6, -3.1), (1.7, -2.35), (.95, -1.75)], c=(.03, .035, .035), z=.006, a=.6); prints([(1.12, -1.60), (1.9, -2.12), (2.8, -2.80)], c=(.03, .035, .035), z=.006, a=.6)
    if st in ('occupied', 'pair'): prints([(2.5, -2.9), (1.5, -2.4), (.3, -2.6)], c=(.03, .035, .035), z=.006, a=.5, seed=2); prints([(.4, -2.3), (1.0, -1.6), (1.6, -1.5), (.8, -2.0), (.2, -1.8)], c=(.03, .035, .035), z=.006, a=.5)
    with spot('bucket'): bucket(2.55, -1.55, 0, .17, .27); rod([(2.60, -1.52, .12), (2.86, -.80, 1.50)], .013, wood((.3, .18, .08), 'z'), 8)
    with spot('mouse'): slab(arch(.78, .0, .11, .13, 14), -.062, .012, paint((.004, .004, .004), .9), 0); hollow(arch(.78, .0, .15, .155, 14), arch(.78, .001, .11, .13, 14), -.066, .012, wx, .002)
    puddle(1.5, -1.0, .45, .16, 2); puddle(3.0, -2.0, .4, .2, 7); rubble(3.75, -1.0, .2, 14, 3, (.03, .10, .10)); rubble(-3.7, -.5, .15, 10, 6, (.03, .10, .10)); box(.62, -.6, 0, .4, .3, .04, cloth((.2, .06, .05), 'tweed'), .01) if False else None
    fills(100, 70); cobweb(-3.98, -.02, 3.76, .8, seed=1); cobweb(2.36, -.02, 3.0, .35, seed=2); cobweb(3.98, -.02, 3.76, .9, True, seed=3); cobweb(-2.34, -.1, 2.52, .3, True, seed=4); strand((-.2, -.06, 2.9), (-.4, -.7, 2.2), .1); weather(.4, .42, .5)
def scuttle(x, y, k=1.0):
    m = worn('scuttle', (.10, .09, .08), .4, .8, (.03, .03, .03)); b = brass(.32); co = []; n = 24; S = [(.105, 0), (.14, .06), (.19, .26), (.20, .32)]
    for r, h in S: co += [(x + r * math.cos(t) * k, y - (r * math.sin(t) * .8 + (.10 * h * max(0, math.sin(t)) * 2.2)) * k, (h + .10 * max(0, math.sin(t)) * (h / .32) * -.9 + (.10 * max(0, -math.sin(t)) * (h / .32))) * k + .03) for t in np.linspace(0, 2 * math.pi, n, endpoint=False)]
    mesh(co, [[i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j] for i in range(3) for j in range(n)] + [list(range(n))[::-1]], m, solid=.008); turn(x, y, 0, [(0, 0), (.12, 0), (.11, .03), (0, .03)], m, 24); rod([(x - .19 * k, y, .32 * k), (x - .16 * k, y + .02, .50 * k), (x, y + .03, .58 * k), (x + .16 * k, y + .02, .50 * k), (x + .19 * k, y, .32 * k)], .011, b, 10, 24); R = np.random.RandomState(2)
    for i in range(34): a, q = R.uniform(0, 6.28), .145 * R.uniform() ** .5; ball(x + q * math.cos(a), y + q * .8 * math.sin(a) - .02, .24 + .07 * (1 - q / .15) + R.uniform(-.01, .02), R.uniform(.028, .045), paint((.012, .012, .014), .28), (1, .9, .8), 6)
def basket(x, y, r=.22, h=.26, logs=False, paperballs=False, c=(.26, .15, .06)):
    m = wood(c, 'x', .8); d = wood(tuple(q * .6 for q in c), 'z', .8); n = 26; turn(x, y, 0, [(0, .01), (r * .8, .01), (r * .8, 0)], d, 24)
    for k in range(9): t = k / 8; q = r * (.80 + .20 * t); rod([(x + (q + .006 * (-1) ** (i + k)) * math.cos(a), y + (q + .006 * (-1) ** (i + k)) * math.sin(a), .012 + h * t) for i, a in enumerate(np.linspace(0, 2 * math.pi, n * 2 + 1))], .0145 * h / .26, m, 6)
    [rod([(x + r * .8 * math.cos(a), y + r * .8 * math.sin(a), 0), (x + r * math.cos(a), y + r * math.sin(a), h + .01)], .008, d, 6) for a in np.linspace(0, 2 * math.pi, n, endpoint=False)]; turn(x, y, h, [(r * .94, 0), (r * 1.05, 0), (r * 1.05, .02), (r * .94, .02)], m, 32); R = np.random.RandomState(1)
    if logs:
        for i in range(6): a = -.5 + .2 * i; rod([(x - .24 + .05 * (i % 3), y - .06 + .05 * (i % 2), h - .06 + .05 * (i // 2)), (x + .22 + .03 * (i % 2), y - .04 + .04 * (i % 3), h + .02 + .045 * (i // 2))], .042, plaster((.12, .075, .045), .95, .5, 8), 10); turn(x + .222 + .03 * (i % 2), y - .04 + .04 * (i % 3), h + .02 + .045 * (i // 2), [(0, .003), (.04, 0)], paint((.36, .24, .12), .8), 10, axis='x')
    if paperballs:
        for i in range(9): a, q = R.uniform(0, 6.28), r * .7 * R.uniform() ** .5; o = ball(x + q * math.cos(a), y + q * math.sin(a), h - .02 + R.uniform(0, .07), R.uniform(.045, .06), paint((.56, .52, .42), .85), n=8); o.data.shade_flat()
def jug(x, y, z, c=(.46, .45, .38), h=.24): turn(x, y, z, [(0, 0), (.06, 0), (.085, .06), (.08, .14), (.05, .20), (.06, h), (.052, h), (.04, .2), (0, .18)], paint(c, .2), 28); rod([(x - .055, y, z + .21), (x - .13, y, z + .20), (x - .12, y, z + .10), (x - .08, y, z + .07)], .010, paint(c, .2), 8, 16); turn(x, y, z + .10, [(.0845, 0), (.0835, .03)], paint((.05, .15, .16), .3), 28)
def whisk(x, z, y=-.09): s = steel(); rod([(x, y, z), (x, y, z - .16)], .010, wood((.2, .1, .05), 'z'), 8); [rod([(x, y, z - .16), (x + .05 * math.cos(a), y + .04 * math.sin(a), z - .30), (x, y, z - .38)], .002, s, 5, 12) for a in np.linspace(0, math.pi * 2, 8)[:-1]]
# ---------- library ----------
def bookcase(x0, x1, zs, d=.32, seed=0, wood_=(.075, .034, .016), top=4.4, odd=(), empty=()):
    """Shelves from the floor to out of sight. odd: (shelf, x, what) things put down among the books."""
    m = wood(wood_, 'z', .32); mx = wood(wood_, 'x', .32); w = x1 - x0; cx = (x0 + x1) / 2; b = brass(.32); box(cx, -.012, 0, w, .02, top, paint((.012, .010, .008), .9), 0)
    for x in (x0 + .025, x1 - .025): box(x, -d / 2, 0, .05, d, top, m, .006); [box(x + q, -d - .006, .16, .008, .012, top, b if q == 0 else m, .002) for q in (-.014, 0, .014)]
    box(cx, -d / 2 - .01, 0, w + .02, d + .03, .14, mx, .008); r = np.random.RandomState(seed)
    for i, z in enumerate(zs):
        box(cx, -d / 2, z - .03, w - .08, d - .02, .03, mx, .004); h = (zs[i + 1] if i + 1 < len(zs) else top) - z - .05
        if i in empty: continue
        gaps = [q for q in odd if q[0] == i]; a = x0 + .06
        for q in sorted(gaps, key=lambda q: q[1]): shelfbooks(a, q[1] - q[2], -d / 2 - .02, z, h, r.randint(9999), .2); a = q[1] + q[2]
        shelfbooks(a, x1 - .06, -d / 2 - .02, z, h, r.randint(9999), .2)
def ladder(x, w=.52, y0=-1.02, h=3.6, y1=-.40):
    m = wood((.17, .085, .032), 'z', .3); b = brass(.28); P = lambda z, s: (x + s * w / 2, y0 + (y1 - y0) * z / h, z)
    for s in (-1, 1): rod([P(.06, s), P(h, s)], .024, m, 10); turn(x + s * w / 2, y0 + .01, .04, [(0, -.02), (.04, -.02), (.04, .02), (0, .02)], b, 18, axis='x')
    for k in range(11): z = .3 + .30 * k; q = P(z, 0); box(x, q[1], z, w, .09, .024, wood((.17, .085, .032), 'x', .3), .004); [box(x + s * w / 2, q[1] - .03, z - .02, .014, .02, .06, b, .002) for s in (-1, 1)]
def fireplace(x, w=2.0, h=1.42, seed=1):
    """Stepped green marble with a brass sunrise over the fire."""
    g = marble((.030, .095, .075), (.30, .44, .32), .16, .9, .03); k = marble((.012, .014, .014), (.3, .28, .2), .14, 1, .02); b = brass(.28); o = 1.02; oh = .86
    for i in range(4):
        dd = .34 - .06 * i; ww = o + .24 + .22 * i; hh = oh + .10 + .12 * i; m = g if i % 2 == 0 else k; [box(x + s * (ww / 2 - .06), -dd / 2, 0, .13 + .02 * i, dd, hh, m, .006) for s in (-1, 1)]; box(x, -dd / 2, hh - .13, ww, dd, .13, m, .006)
    box(x, -.21, h - .02, w + .10, .44, .06, k, .012); box(x, -.23, h + .04, w + .22, .50, .035, g, .010); box(x, -.42, 0, w + .3, .95, .035, k, .012); [box(x, -.01, .035, o + .1, .02, oh, paint((.006, .005, .005), .95), 0)]
    sunburst(x, .50, .40, b, -.35, 13, 0, 180, .34) if False else None; [rod([(x + s * (o / 2 + .02), -.36, .04), (x + s * (o / 2 + .02), -.36, .86)], .012, b, 8) for s in (-1, 1)]; rod([(x - o / 2 - .02, -.36, .86), (x + o / 2 + .02, -.36, .86)], .012, b, 8); sunburst(x, .885, .30, b, -.37, 11, 8, 172, .3)
    i = iron((.02, .02, .022), .5); box(x, -.20, .10, .66, .24, .03, i, .004); [rod([(x - .30 + .1 * q, -.33, .05), (x - .30 + .1 * q, -.33, .28 - .02 * abs(q - 3))], .010, i, 8) for q in range(7)]; rod([(x - .34, -.33, .13), (x + .34, -.33, .13)], .012, i, 8); R = np.random.RandomState(seed)
    with lit('fire'):
        g1, g2 = glow((1, .28, .05), 8), glow((1, .56, .15), 15)
        for q in range(32): u = R.uniform(-.28, .28); ball(x + u, -.20 + R.uniform(-.09, .06), .14 + .10 * R.uniform() * (1 - abs(u) * 2), R.uniform(.026, .046), g1 if q % 3 else g2, (1, .8, .8), 8)
        for q in range(8): u = -.24 + .068 * q; L = R.uniform(.12, .32) * (1.2 - abs(u) * 2); slab([(x + u - .035, .20), (x + u + .035, .20), (x + u + .026, .20 + L * .5), (x + u + .02 * math.sin(q * 2), .20 + L), (x + u - .026, .20 + L * .45)], -.22 - .02 * (q % 2), .006, g2 if q % 2 else g1, .001)
        lamp((x, -.52, .42), 78, (1, .42, .13), .2, .5, 1.0)
    [rod([(x - .26 + .06 * q, -.25 + .03 * q, .22 + .04 * (q % 2)), (x + .22 + .02 * q, -.22 - .02 * q, .25 + .03 * (q % 2))], .036, plaster((.02, .014, .012), .9, .5, 9), 9) for q in range(3)]
def firetools(x, y, gone):
    """Tongs, brush, shovel and (usually) a poker, on a brass stand."""
    b = brass(.3); i = iron((.03, .03, .032), .5); turn(x, y, 0, [(0, 0), (.13, 0), (.13, .02), (.09, .035), (.02, .05), (.016, .62), (.035, .64), (.03, .67), (0, .69)], b, 28); [rod([(x - .11, y, .56), (x + .11, y, .56)], .008, b, 8), rod([(x, y - .09, .56), (x, y + .09, .56)], .008, b, 8)]
    for s in (-1, 1): rod([(x - .10 + s * .008, y - .02, .54), (x - .10 + s * .025, y - .02, .30), (x - .10 + s * .012, y - .02, .06)], .006, i, 8, 12)
    ball(x - .10, y - .02, .575, .018, b, n=10); rod([(x + .02, y + .09, .60), (x + .02, y + .09, .22)], .007, b, 8); rod([(x + .02, y + .09, .24), (x + .02, y + .09, .06)], [.03, .045], material('bristle', (.05, .035, .02), .95), 12); rod([(x + .02, y - .09, .58), (x + .02, y - .09, .20)], .006, i, 8); box(x + .02, y - .09, .05, .10, .015, .16, i, .004)
    if not gone:
        ash = material('ash', (.34, .33, .31), .95, spec=.1); rod([(x + .11, y - .03, .10), (x + .11, y - .03, .60)], .0095, ash, 10); rod([(x + .11, y - .03, .17), (x + .155, y - .04, .15), (x + .15, y - .04, .11)], .008, ash, 8, 10); turn(x + .11, y - .03, .60, [(0, 0), (.012, 0), (.022, .02), (.018, .05), (.006, .07), (0, .072)], b, 14)
def lectern(x, y, rot=0):
    m = wood((.10, .042, .018), 'z', .28); d = wood((.06, .026, .012), 'x', .28); b = brass(.28)
    with group((x, y, 0), rot):
        for i in range(3): box(0, 0, .05 * i, .56 - .10 * i, .46 - .08 * i, .05, d, .008)
        box(0, 0, .15, .22, .18, .66, m, .01); [box(s * .09, -.10, .17, .02, .02, .62, b, .003) for s in (-1, 0, 1)]; box(0, 0, .80, .5, .36, .04, d, .008)
def giantatlas(x, y, z=.86, rot=0):
    """As thick as a doorstep, shut, with brass corners."""
    with group((x, y, z), rot, -24):
        c = cloth((.05, .12, .10), 'leather'); b = brass(.28); box(0, .0, 0, .60, .17, .76, paint((.50, .43, .30), .8), .004); box(0, -.095, -.012, .63, .022, .785, c, .008); box(0, .095, -.012, .63, .022, .785, c, .008); box(-.312, 0, -.012, .024, .21, .785, c, .01); [box(-.316, -.0, .08 + .19 * k, .034, .215, .03, c, .008) for k in range(4)]
        for s in (-1, 1):
            for t in (0, 1): slab([(s * .315, -.012 + .785 * t), (s * .215, -.012 + .785 * t), (s * .315, -.012 + .785 * t + (.10 if t == 0 else -.10))], -.108, .008, b, .002)
        pane(0, -.1075, .30, .40, .22, paper(T.label('atlas', 'ATLAS', (30, 62, 54), (206, 160, 76), 'of Everywhere', 640, 350), .5)); rod([(.325, -.06, .38), (.325, .06, .38)], .014, b, 8); box(.31, -.10, .34, .05, .02, .08, b, .003)
def wingback(x, y, rot=0, c=(.16, .045, .018)):
    l = cloth(c, 'leather'); w = wood((.05, .02, .01), 'z', .3)
    with group((x, y, 0), rot):
        [turn(s * .30, q, 0, [(0, 0), (.018, 0), (.03, .14), (0, .14)], w, 12) for s in (-1, 1) for q in (-.28, .28)]; box(0, 0, .14, .74, .72, .22, l, .05); box(0, -.05, .34, .54, .60, .14, l, .06); box(0, .30, .34, .70, .16, .80, l, .07, 0, -8); [box(s * .33, -.02, .34, .13, .62, .26, l, .06) for s in (-1, 1)]; [box(s * .33, .22, .56, .09, .28, .46, l, .04, s * -10) for s in (-1, 1)]; [ball(-.21 + .14 * i, .235 + .02 * j - .035 * 0, .60 + .15 * j, .012, brass(.3), n=8) for i in range(4) for j in range(3)]
def standlamp(x, y, h=1.62, power=30, tilt=0):
    b = brass(.3); turn(x, y, 0, [(0, 0), (.17, 0), (.17, .025), (.12, .04), (.05, .06), (.018, .09), (.014, h - .2), (0, h - .2)], b, 28); g = glow((1, .55, .22), 3.2)
    with group((x, y, h - .22), 0, tilt): turn(0, 0, 0, [(.21, 0), (.20, .05), (.13, .20), (.09, .27)], g, 24, sharp=20); turn(0, 0, -.005, [(.215, 0), (.215, .012)], b, 24); [rod([(.21 * math.cos(a), .21 * math.sin(a), -.002), (.212 * math.cos(a), .212 * math.sin(a), -.06)], .0035, material('fringe', (.35, .16, .05), .9), 5) for a in np.linspace(0, 6.28, 40)[:-1]]
    lamp((x, y - .24, h - .12), power, (1, .56, .24), .08, .45, .7); light('POINT', (x, y, h - .30), None, power * .6, (1, .58, .26), .06)
def oillamp(x, y, z, k=1.0): b = brass(.3); turn(x, y, z, [(0, 0), (.07 * k, 0), (.07 * k, .012), (.025 * k, .03), (.02 * k, .08), (.06 * k, .11), (.075 * k, .15), (.06 * k, .19), (.03 * k, .21), (.032 * k, .235), (0, .235)], b, 28); turn(x, y, z + .235, [(.026 * k, 0), (.045 * k, .05), (.040 * k, .10), (.022 * k, .15), (.020 * k, .24)], material('lampglass', (.30, .34, .32), .08, spec=.9, alpha=False), 24)
def hourcandle(x, y, z, h, r=.022, seed=0):
    """A reading candle, marked off by the hour, put out."""
    b = brass(.3); turn(x, y, z, [(0, 0), (.055, 0), (.06, .008), (.05, .012), (.026, .014), (.026, .03), (0, .03)], b, 24); rod([(x + .055, y - .01, z + .01), (x + .085, y - .01, z + .02), (x + .07, y - .01, z + .04)], .004, b, 6, 8); candle(x, y, z + .02, h, r, False); [turn(x, y, z + .02 + h * q, [(r + .0008, 0), (r + .0008, .004)], paint((.30, .04, .03), .5), 16) for q in np.linspace(.15, .9, 5)]; rod([(x + r * .8, y - r * .5, z + .02 + h * .95), (x + r * 1.02, y - r * .55, z + .02 + h * .5)], [.005, .008], paint((.78, .72, .58), .5), 8)
def teacup(x, y, z): c = paint((.62, .60, .52), .15); turn(x, y, z, [(0, 0), (.05, 0), (.078, .012), (.08, .016), (0, .01)], c, 28); turn(x, y, z + .012, [(0, 0), (.024, 0), (.032, .02), (.044, .055), (.040, .055), (0, .045)], c, 24); turn(x, y, z + .055, [(0, 0), (.038, 0)], paint((.10, .045, .015), .1), 20); rod([(x + .040, y, z + .055), (x + .064, y, z + .052), (x + .060, y, z + .03), (x + .036, y, z + .028)], .004, c, 6, 12)
def pile(x, y, z, n, seed=0, w=.24, d=.18):
    R = np.random.RandomState(seed); h = z; C = [(.18, .03, .03), (.03, .10, .08), (.05, .06, .13), (.22, .13, .04), (.10, .05, .025), (.12, .03, .09)]
    for i in range(n): t = R.uniform(.025, .055); a = R.uniform(-22, 22); s = R.uniform(.8, 1.1); c = C[R.randint(6)]; box(x + R.uniform(-.015, .015), y, h, w * s, d * s, t, paint(c, .6), .005, a); box(x + .006, y - .004, h + .005, w * s * .985, d * s * .985, t - .010, paint((.5, .44, .32), .85), 0, a); h += t
    return h
def library(v):
    """Library. Bottle green and firelight. Showpiece: the stepped marble hearth under the wreck of the Patience."""
    world((.05, .09, .09), .55); b = brass(.28); st = v['state']; tile = T.deco('bottle', (18, 58, 46), (170, 128, 62), 'arches', seed=7); wx = wood((.06, .026, .012), 'x', .32); wz = wood((.06, .026, .012), 'z', .32); gilt = worn('gilt', (.6, .37, .12), .36, .9)
    old = oldwall(T.wall('bottleold', tile, .92, seed=21, damp=((1.4, 1.3, 2.4), (-1.35, .5, 1.6), (3.0, 1.2, 1.2)), peel=((1.75, 2.95, .5, .8), (-1.22, 3.5, .35, .6)), soot=((-.2, 1.7, 1.0),), cracks=6, grime=.45)); fl = floorboards((.085, .042, .020), .15, .2, 3, 'libfloor', .75); [q for q in fl.node_tree.nodes if q.type == 'MAPPING'][0].inputs['Rotation'].default_value = (0, 0, math.pi / 2)
    shell(old, fl, side=paper(tile, .8, rep=(1.09, 1.09), tint=(.6, .6, .6))); wainscot(wz); rail(0, SKIRT, wx); rail(1.12, DADO, b); zs = (.17, .56, .95, 1.36, 1.76, 2.16, 2.56, 2.96, 3.36)
    bookcase(-3.98, -2.52, zs, seed=1, odd=((3, -3.62, .16), (5, -2.9, .14), (1, -3.2, .2))); bookcase(-2.42, -1.42, zs, seed=2, odd=((4, -1.7, .16), (6, -2.1, .12))); bookcase(1.98, 3.98, zs, seed=5, odd=((4, 2.6, .18), (3, 3.5, .15), (6, 3.1, .16), (5, 2.3, .1)), empty=())
    # things put down among the books
    bust(-3.62, -.18, 1.36, .30); ship(-2.90, -.20, 2.16); turn(-3.2, -.2, .56, [(0, 0), (.07, 0), (.10, .10), (.05, .2), (.06, .24), (0, .24)], paint((.02, .09, .09), .1), 24)
    with spot('owl'): owl(2.60, -.20, 1.76, .30)
    [turn(3.5, -.2, 1.36 + 0, [(0, 0), (.08, 0), (.085, .14), (.07, .16), (0, .17)], worn('tin', (.25, .06, .04), .4, .6), 20)]; ship(3.10, -.2, 2.56); oillamp(-1.70, -.2, 1.76, .8); hourglass(-2.1, -.2, 2.56); hourglass(2.3, -.22, 2.16)
    rod([(-3.98, -.40, 3.02), (-1.42, -.40, 3.02)], .016, b, 10)
    with spot('ladder'): ladder(-3.02)
    with spot('steps'): steps(3.42, -.78)
    with spot('atlas'): giantatlas(-1.86, -.66, .85, 9)
    lectern(-1.86, -.62, 9); [box(-1.35, -.55, 0, .4, .3, .05, cloth((.04, .09, .12), 'leather'), .006, 14)]; pile(-2.46, -.80, 0, 7, 4, .30, .22); pile(-1.30, -.62, 0, 4, 5, .34, .26); pile(-3.62, -.95, 0, 9, 6, .28, .2)
    # chimney breast, fire and painting
    fireplace(-.2); [box(-.2 + s * .98, -.05, 1.47, .16, .10, 3, wz, .008) for s in (-1, 1)]; [box(-.2 + s * (.98 + q), -.105, 1.47, .012, .012, 3, b, .002) for s in (-1, 1) for q in (-.04, 0, .04)]
    with spot('count'): framed(-.2, 2.56, 1.60, .94, paper(T.wreck(f'wreck{v["n"]}', v['n']), .45, tint=(1.1, 1.06, .98)), gilt, .10)
    with lit('lamp'): rod([(-.2, -.02, 3.2), (-.2, -.22, 3.27), (-.2, -.34, 3.2)], .012, b, 8, 12); turn(-.46, -.35, 3.18, [(0, 0), (.026, 0), (.026, .52), (0, .52)], b, 14, axis='x'); light('AREA', (-.2, -.36, 3.17), (-.2, -.02, 2.4), 16, (1, .74, .44), .5, 160, .05).visible_camera = False
    with lit('candle'): [candle(-.2 + q, -.30, 1.50 + .03, h, .020, True, 13, cup=b) for q, h in ((-.90, .20), (-.80, .13), (.92, .17))]
    with spot('mclock'): mclock(-.2, -.24, 1.495)
    [turn(-.55, -.26, 1.495, [(0, 0), (.04, 0), (.055, .06), (.03, .13), (.045, .15), (0, .15)], paint((.22, .05, .02), .1), 20), box(.22, -.17, 1.495, .16, .02, .22, paint((.45, .38, .26), .8), .003, 8, 8), box(.32, -.18, 1.495, .13, .012, .17, paint((.5, .44, .32), .8), .002, -6, 10)]
    with spot('hearth'): firetools(1.12, -.46, v['gone'])
    with spot('bellows'): bellows(-1.36, -.36) if False else bellows(-.98, -.62)
    # a slim window, a reading table, a chair somebody slept in
    sk = T.sky('sky4', seed=23, moon=(.6, .25)); wb = window(1.46, 1.35, .74, 2.05, paint((.06, .11, .09), .4), sk, 2, 5, bright=1.4, sill=wx); moonlight(wb, 46, (.34, .72, .82), (.9, -4.0, 0), shaft=.5, land=[(.2, -2.9, 0), (1.5, -4.1, 0)], bolt_=15); g = cloth((.022, .085, .06), 'velvet'); curtain(.98, 1.16, .9, 3.75, g, -.16, 3, .05, None, -1, seed=8, n=50); curtain(1.78, 1.96, .9, 3.75, g, -.16, 3, .05, None, 1, seed=9, n=50)
    tx, ty, tz = 1.50, -1.02, .72; m = wood((.10, .042, .018), 'z', .25); turn(tx, ty, tz - .04, [(0, 0), (.36, 0), (.37, .02), (.36, .04), (0, .04)], wood((.13, .055, .022), 'x', .22), 48); turn(tx, ty, tz - .03, [(.372, 0), (.374, .018)], b, 48); turn(tx, ty, 0, [(0, 0), (.24, 0), (.24, .03), (.18, .05), (.18, .08), (.05, .10), (.045, .5), (.12, .66), (0, .69)], m, 8, sharp=20)
    pile(tx - .20, ty + .08, tz, 3, 9, .20, .15); oillamp(tx + .16, ty + .10, tz, .95); box(tx + .02, ty - .19, tz, .22, .15, .03, paint((.12, .03, .03), .6), .004, 18)
    with spot('teatable'):
        if st == 'occupied': hourcandle(tx - .06, ty - .12, tz + .0, .085)
        if st == 'pair': hourcandle(tx - .07, ty - .10, tz, .085); hourcandle(tx + .10, ty - .16, tz + .03, .08)
        if st == 'passed': hourcandle(tx - .06, ty - .12, tz, .20)
        if st == 'unclear': teacup(tx - .05, ty - .14, tz)
        if st == 'empty': ball(tx + .16, ty + .10, tz + .15, .001, b, n=6)
        turn(tx, ty, tz, [(0, 0), (.30, 0)], paint((.10, .042, .018), .25), 24).hide_render = True; box(tx, ty - .05, tz, .52, .3, .30, None, 0).hide_render = True
    wingback(2.52, -1.10, 24)
    with lit('buzz'), spot('standlamp'): standlamp(3.02, -.72, 1.66, 34)
    with spot('basket'): basket(2.98, -1.55, .19, .30, paperballs=True)
    [ball(2.70 + .17 * i, -1.86 - .05 * (i % 2), .045, .045, paint((.52, .47, .36), .85), n=7).data.shade_flat() for i in range(3)] if False else [ball(q, w, .045, .048, paint((.52, .47, .36), .85), n=7) for q, w in ((2.66, -1.9), (3.32, -1.92), (3.0, -2.2))]
    flat_rug(-.3, -2.35, 3.0, 1.35, T.rug('librug', (22, 54, 44), (16, 22, 24), (150, 112, 54), seed=8)); pages(-1.4, -2.9, .5, 6, 7); [box(q, w, 0, .22, .16, .035, paint(c, .6), .004, a) for q, w, c, a in ((1.02, -2.05, (.16, .03, .03), 25), (1.22, -2.25, (.03, .07, .10), -40), (-2.7, -2.0, (.14, .08, .03), 60))]
    puddle(1.35, -.55, .28, .10, 3); fills(95, 60); rubble(1.9, -.5, .18, 14, 3)
    cobweb(-1.40, -.02, 3.76, .5, seed=1); cobweb(1.94, -.36, 3.74, .7, seed=2) ; cobweb(-1.42, -.34, 2.55, .3, seed=3); cobweb(3.94, -.34, 3.74, .6, True, seed=4); strand((.66, -.2, 1.62), (1.05, -.1, 2.2), .1); strand((-2.4, -.35, 3.3), (-1.6, -.36, 2.96), .1); weather(.6, .42)
def ship(x, y, z, k=1.0):
    """A ship in a bottle."""
    turn(x, y, z + .06, [(0, -.12), (.055, -.12), (.055, .06), (.02, .10), (.02, .14), (0, .14)], material('bot', (.10, .17, .16), .05, spec=.9), 20, axis='x'); [box(x + s * .06, y, z, .02, .10, .03, wood((.1, .04, .02)), .003) for s in (-1, 1)]; slab([(x - .06, z + .045), (x + .05, z + .045), (x + .07, z + .06), (x - .07, z + .06)], y - .056, .004, paint((.30, .12, .05), .5), 0); [slab([(x + q, z + .062), (x + q + .03, z + .064), (x + q, z + .10)], y - .053, .003, paint((.7, .66, .54), .6), 0) for q in (-.045, -.01, .025)]
def owl(x, y, z, h=.3):
    m = plaster((.22, .15, .08), .9, .5, 14, .4); ball(x, y, z + h * .42, h * .30, m, (1, .85, 1.35), 24); ball(x, y - .01, z + h * .82, h * .25, m, (1.1, .9, .85), 24); [ball(x + s * h * .10, y - h * .20, z + h * .85, h * .085, paint((.80, .50, .08), .1), (1, .6, 1), 16) for s in (-1, 1)]; [ball(x + s * h * .10, y - h * .245, z + h * .85, h * .042, paint((.005, .005, .005), .05), (1, .6, 1), 12) for s in (-1, 1)]; slab([(x - .012, z + h * .80), (x + .012, z + h * .80), (x, z + h * .70)], y - h * .25, .02, paint((.05, .04, .03), .3), .002); [rod([(x + s * h * .16, y - .01, z + h * .98), (x + s * h * .22, y - .01, z + h * 1.1)], [.02, .004], m, 8) for s in (-1, 1)]; turn(x, y, z, [(0, 0), (.08, 0), (.08, .02), (0, .02)], wood((.07, .03, .012)), 20)
def hourglass(x, y, z, k=1.0): b = brass(.3); [turn(x, y, z + q, [(0, 0), (.045, 0), (.045, .012), (0, .012)], b, 18) for q in (0, .17)]; turn(x, y, z + .012, [(.034, 0), (.036, .03), (.006, .079), (.036, .128), (.034, .158)], material('hg', (.32, .34, .30), .06, spec=.9), 20); [rod([(x + .04 * math.cos(a), y + .04 * math.sin(a), z), (x + .04 * math.cos(a), y + .04 * math.sin(a), z + .18)], .004, b, 6) for a in (.5, 2.6, 4.7)]
def steps(x, y):
    m = wood((.15, .07, .028), 'x', .3); s2 = wood((.15, .07, .028), 'z', .3); [box(x, y + .20 * i, .22 * (i + 1) - .03, .42, .22, .03, m, .005) for i in range(3)]; [slab([(y - .11, 0), (y + .51, 0), (y + .51, .63), (y + .31, .63), (y + .31, .41), (y + .11, .41), (y + .11, .19), (y - .11, .19)], x + s * .20, .025, s2, .004, 'yz') for s in (-1, 1)]; rod([(x + .20, y + .5, .6), (x + .20, y + .5, 1.35)], .014, s2, 10); ball(x + .20, y + .5, 1.37, .026, brass(.25), n=14); pile(x - .02, y + .40, .66, 2, 3, .22, .16)
def mclock(x, y, z):
    """A stepped mantel clock that stopped years ago."""
    k = marble((.012, .014, .014), (.3, .28, .2), .14, 1, .02); b = brass(.28); [box(x, y, z + .035 * i, .44 - .07 * i, .12 - .012 * i, .035, k, .003) for i in range(2)]; box(x, y, z + .07, .20, .10, .19, k, .004); [box(x + s * (.12 + .035 * i), y, z + .07, .032, .09, .15 - .05 * i, k, .003) for s in (-1, 1) for i in range(2)]; turn(x, y - .05, z + .165, [(0, 0), (.066, 0), (.070, -.008), (.060, -.012), (0, -.008)], b, 32, axis='y'); p = T.path('dial2'); os.path.exists(p) or T.clock('dial2', hour=4.33); pane(x, y - .064, z + .107, .116, .116, paper(p, .5), poly=[(.058 * math.cos(t), .058 + .058 * math.sin(t)) for t in np.linspace(0, 6.28, 28, endpoint=False)])
def bellows(x, y):
    w = wood((.17, .08, .03), 'z', .3); O = [(0, 0), (.03, .02), (.035, .10), (.11, .2), (.13, .32), (.09, .43), (.03, .47), (.03, .60), (-.03, .60), (-.03, .47), (-.09, .43), (-.13, .32), (-.11, .2), (-.035, .10), (-.03, .02)]
    with group((x, y, .03), 10, -14): slab(O, -.03, .016, w, .004); slab(O, .03, .016, w, .004); slab([(a * .92, .02 + c * .93) for a, c in O], 0, .05, cloth((.14, .05, .02), 'leather'), .006); rod([(0, 0, .0), (0, 0, -.10)], [.016, .008], brass(.3), 10); sunburst(0, .24, .09, brass(.3), -.042, 9, 0, 360, .2)
# ---------- study ----------
def sunwindow(x, z, r, skytex, y=0, bright=1.6, uvc=None):
    """A round window with the sun's rays for glazing bars."""
    b = brass(.3); f = paint((.03, .05, .045), .35); t = np.linspace(0, 2 * math.pi, 72, endpoint=False); ring = lambda q: [(x + q * math.cos(a), z + q * math.sin(a)) for a in t]
    for i, (o, n, d, m) in enumerate(((r * 1.26, r * 1.16, .06, b), (r * 1.18, r * 1.06, .11, f), (r * 1.07, r, .16, b))): hollow(ring(o), ring(n), y - d / 2, d, m, .006)
    ub = fit(1, skytex, *(uvc or (.5, .4))); mesh([(x + r * math.cos(a), y - .012, z + r * math.sin(a)) for a in t], [list(range(72))], clean(paper(skytex, .5, emit=bright)), uv=[(ub[0] + (.5 + .5 * math.cos(a)) * (ub[2] - ub[0]), ub[1] + (.5 + .5 * math.sin(a)) * (ub[3] - ub[1])) for a in t])
    c = (x, z - r * .52); [rod([(c[0] + .26 * r * math.cos(a), y - .05, c[1] + .26 * r * math.sin(a)), (c[0] + q * math.cos(a), y - .05, c[1] + q * math.sin(a))], [.014, .024], f, 8) for a in np.radians(np.linspace(-14, 194, 15)) for q in [next(L for L in np.linspace(2.2 * r, .1, 400) if (c[0] + L * math.cos(a) - x) ** 2 + (c[1] + L * math.sin(a) - z) ** 2 < r * r)]]
    for q in (.26, .62, 1.0): rod([(c[0] + q * r * math.cos(a), y - .05, c[1] + q * r * math.sin(a)) for a in np.linspace(math.radians(-14), math.radians(194), 40) if (c[0] + q * r * math.cos(a) - x) ** 2 + (c[1] + q * r * math.sin(a) - z) ** 2 < r * r * 1.01], .016, f, 8)
    slab([(c[0] + .27 * r * math.cos(a), c[1] + .27 * r * math.sin(a)) for a in np.linspace(math.radians(-14), math.radians(194), 24)], y - .05, .03, b, .004); return (x - r, x + r, z - r, z + r)
def desk(x, y, w=2.9, d=.86, h=.78, opened=False):
    """A partners' desk with stepped, rounded ends, like an ocean liner."""
    m = wood((.115, .045, .018), 'x', .22); mz = wood((.115, .045, .018), 'z', .22); k = wood((.035, .016, .009), 'x', .22); b = brass(.26); f = y - d / 2
    def end(x0, r, z, hh, mt): pts = [(x0 + r * math.cos(a), y + d / 2 * math.sin(a)) for a in np.linspace(-math.pi / 2, math.pi / 2, 16)]; return pts
    top = [(x + w / 2 - .16 + .20 * math.cos(a), y + (d / 2 + .02) * math.sin(a)) for a in np.linspace(-math.pi / 2, math.pi / 2, 14)] + [(x - w / 2 + .16 - .20 * math.cos(a), y - (d / 2 + .02) * math.sin(a)) for a in np.linspace(-math.pi / 2, math.pi / 2, 14)]; slab(top, h - .025, .05, k, .010, 'xy'); slab([(x + (a - x) * .985, y + (q - y) * .95) for a, q in top], h - .068, .035, b, .003, 'xy')
    for s in (-1, 1):
        cx = x + s * (w / 2 - .46); O = [(cx + s * (.24 + .20 * math.cos(a)), y + (d / 2 - .03) * math.sin(a)) for a in np.linspace(-math.pi / 2, math.pi / 2, 14)] + [(cx - s * .46, y + d / 2 - .03), (cx - s * .46, y - d / 2 + .03)]; slab(O, (h - .09) / 2 + .03, h - .15, mz, .006, 'xy'); slab([(a + (.02 * np.sign(a - cx)), q * 1.0) for a, q in O], .035, .07, k, .006, 'xy')
        for q in (.12, .16, .20): slab([(a + .003 * np.sign(a - cx), y + (c - y) * 1.012) for a, c in O], q, .010, b, .001, 'xy')
        for i in range(2): z0 = .27 + .215 * i; q = cx - s * .12; bz = .19; pull = s == 1 and i == 1 and opened; dy = -.24 if pull else 0; box(q, f + .03 + dy, z0, .60, .03, bz, m, .004); hollow(rect(q, z0 + .015, .57, bz - .03), rect(q, z0 + .023, .554, bz - .046), f + .012 + dy, .006, b, .001); pull and [box(q + e * .285, f - .10, z0 + .01, .012, .26, bz - .03, wood((.2, .1, .05), 'y', .5), 0) for e in (-1, 1)] and box(q, f - .10, z0 + .01, .56, .26, .01, wood((.2, .1, .05), 'y', .5), 0); (s, i) != (1, 1) and slab([(q - .06, z0 + .10), (q + .06, z0 + .10), (q + .045, z0 + .075), (q - .045, z0 + .075)], f - .004, .03, b, .003)
    box(x, y + .02, h - .22, w - 1.2, d - .12, .12, m, .004); box(x, f + .10, h - .205, w - 1.36, .02, .10, k, .003); ball(x, f + .08, h - .155, .016, b, n=12); return dict(top=h, front=f, x=x + w / 2 - .46 - .12, z=.27 + .215)
def dials(x, y, z, shut=True):
    b = brass(.22); box(x, y - .006, z, .30, .014, .085, b, .003)
    for i in range(3): u = x - .075 + .075 * i; turn(u, y - .014, z + .0425, [(0, -.0), (.030, 0), (.030, -.012), (.024, -.016), (0, -.016)], paint((.06, .05, .045), .3), 20, axis='y'); p = T.path(f'num{i}'); os.path.exists(p) or T.label(f'num{i}', str((3, 0, 7)[i]), (222, 208, 172), (20, 14, 10), w=200, h=200, size=150); pane(u, y - .032, z + .020, .034, .044, paper(p, .5))
def typewriter(x, y, z, rot=0):
    k = paint((.014, .016, .018), .16, .7); b = brass(.25); s = steel()
    with group((x, y, z), rot):
        slab([(-.16, 0), (.16, 0), (.16, .05), (.05, .09), (.05, .155), (-.16, .155)], 0, .36, k, .012, 'yz') if False else None; mesh([(a, q, c) for a in (-.19, .19) for q, c in ((-.18, 0), (-.18, .035), (-.02, .085), (.0, .15), (.16, .16), (.16, 0))], [[0, 1, 2, 3, 4, 5], [11, 10, 9, 8, 7, 6], [0, 6, 7, 1], [1, 7, 8, 2], [2, 8, 9, 3], [3, 9, 10, 4], [4, 10, 11, 5], [5, 11, 6, 0]], k, bevel=.012)
        rod([(-.23, .09, .185), (.23, .09, .185)], .024, paint((.02, .02, .02), .4), 16); [turn(q * .235, .09, .185, [(0, -.02), (.028, -.02), (.028, .02), (0, .02)], b, 16, axis='x') for q in (-1, 1)]; rod([(-.24, .07, .20), (-.29, .04, .225)], .005, s, 6); pane(0, .115, .17, .23, .24, paper(T.writing('fox', ['the quick brown fox'] * 8, (214, 204, 172), (44, 36, 34), 460, 480, 'alegreya', 44, 0, False), .8), 0, 14)
        for r_ in range(4):
            for i in range(9): u = -.144 + .034 * i + .008 * r_; q = -.155 + .036 * r_; turn(u, q, .052 + .013 * r_, [(0, 0), (.013, 0), (.013, .006), (0, .006)], paint((.50, .46, .36), .3) if (i + r_) % 11 else paint((.4, .05, .04), .3), 12)
        [rod([(-.10 + .022 * i, .0, .10), (-.05 + .011 * i, .05, .155)], .003, s, 5) for i in range(10)]; box(0, -.182, .010, .16, .004, .02, b, 0)
def bankerslamp(x, y, z, power=36, rot=0):
    b = brass(.24)
    with group((x, y, z), rot):
        turn(0, 0, 0, [(0, 0), (.10, 0), (.10, .012), (.07, .022), (.022, .035), (.013, .06), (.013, .30), (0, .30)], b, 28); rod([(-.13, -.05, .30), (-.13, 0, .325), (.13, 0, .325), (.13, -.05, .30)], .007, b, 8); n = 18; co = []
        for u in (-.17, .17): co += [(u, -.05 + .085 * math.cos(a), .275 + .085 * math.sin(a)) for a in np.linspace(math.radians(10), math.radians(170), n)]
        mesh(co, [[i, i + 1, n + i + 1, n + i] for i in range(n - 1)], glow((.05, .42, .20), 1.5), solid=.006); [rod(co[q * n:(q + 1) * n], .006, b, 8) for q in (0, 1)]; rod([(-.12, -.05, .275), (.12, -.05, .275)], .014, glow((1, .78, .45), 20), 10); rod([(.05, -.02, .27), (.05, -.02, .20)], .002, b, 4)
    lamp((x, y - .14, z + .22), power, (1, .66, .32), .06, .4, .55)
def ledgers(x, y, z, n):
    """The tower everybody has to count: fat, pale-edged, each one turned a little from the last."""
    C = [(.20, .03, .03), (.03, .11, .10), (.24, .14, .04), (.05, .05, .14)]; R = np.random.RandomState(4)
    for i in range(n): a = R.uniform(-11, 11); dx = R.uniform(-.014, .014); h = z + .052 * i; c = paint(C[i % 4], .5); box(x + dx, y, h, .30, .22, .010, c, .003, a); box(x + dx + .004, y, h + .010, .285, .205, .030, paint((.62, .56, .42), .85), 0, a); box(x + dx, y, h + .040, .30, .22, .010, c, .003, a); w = math.radians(a); box(x + dx - .148 * math.cos(w), y - .148 * math.sin(w), h, .012, .22, .050, c, .004, a)
def worldglobe(x, y, r=.33, h=1.12):
    """A great standing globe with a seam round its middle and a well-greased axle."""
    w = wood((.12, .05, .02), 'z', .24); b = brass(.24); z = h; n = 48; co = []; uv = []; tilt = math.radians(22)
    for i in range(25):
        a = -math.pi / 2 + math.pi * i / 24
        for j in range(n + 1): t = 2 * math.pi * j / n; p = np.array([r * math.cos(a) * math.cos(t), r * math.cos(a) * math.sin(t), r * math.sin(a)]); p = np.array([p[0] * math.cos(tilt) + p[2] * math.sin(tilt), p[1], p[2] * math.cos(tilt) - p[0] * math.sin(tilt)]); co.append(p + [x, y, z]); uv.append((j / n + .2, i / 24))
    mesh(co, [[i * (n + 1) + j, i * (n + 1) + j + 1, (i + 1) * (n + 1) + j + 1, (i + 1) * (n + 1) + j] for i in range(24) for j in range(n)], paper(T.globe(), .3, spec=.6), uv=uv)
    R = lambda a, q: (x + q * math.cos(a) * math.cos(tilt), y + q * math.sin(a), z - q * math.cos(a) * math.sin(tilt)); rod([R(a, r + .002) for a in np.linspace(0, 6.284, 61)], .006, paint((.01, .008, .006), .8), 6); rod([R(a, r + .004) for a in np.linspace(0, 6.284, 61)], .0035, b, 6)
    ax = np.array([math.sin(tilt), 0, math.cos(tilt)]); rod([np.array((x, y, z)) - ax * (r + .06), np.array((x, y, z)) - ax * (r - .02)], .014, b, 10); rod([np.array((x, y, z)) + ax * (r - .02), np.array((x, y, z)) + ax * (r + .06)], .014, b, 10); ball(*(np.array((x, y, z)) + ax * (r + .07)), .024, b, n=14); per = np.array([math.cos(tilt), 0, -math.sin(tilt)]); rod([np.array((x, y, z)) + (ax * math.cos(a) + per * math.sin(a)) * (r + .045) for a in np.linspace(0, math.pi, 36)], .013, b, 8)
    turn(x, y, z - .035, [(r + .10, 0), (r + .17, 0), (r + .17, .05), (r + .10, .05), (r + .10, 0)], w, 48); turn(x, y, z + .016, [(r + .105, 0), (r + .165, 0)], b, 48); [rod([(x + (r + .13) * math.cos(a), y + (r + .13) * math.sin(a), z - .03), (x + (r + .02) * math.cos(a), y + (r + .02) * math.sin(a), .40), (x + (r + .10) * math.cos(a), y + (r + .10) * math.sin(a), .02)], [.026, .020, .028], w, 12, 16) for a in (.7, 2.4, 3.9, 5.5)]; turn(x, y, .34, [(0, 0), (r - .06, 0), (r - .04, .02), (r - .06, .04), (0, .04)], w, 32); ball(x, y, z - r - .16, .05, b, n=14)
def keyboard(x, z, gone, w=1.02, h=.84):
    """Rows of keys that all look much the same."""
    m = wood((.09, .036, .015), 'x', .3); b = brass(.26); i = iron((.10, .095, .085), .4); s = steel(); box(x, -.03, z, w, .05, h, m, .012); hollow(rect(x, z + .025, w - .05, h - .05), rect(x, z + .035, w - .07, h - .07), -.058, .010, b, .002); names = ['Hall', 'Cellar', 'Music', 'Pantry', 'Library', 'Linen', 'Attic', 'Clocks', '', 'Boats', 'Glass', 'Gate', 'Tea', 'Coal', 'Lost']
    for q, n in enumerate(names):
        c, r = q % 5, q // 5; u = x + (c - 2) * .19; v = z + h - .10 - .255 * r; sk = n == ''; lab = 'Skeleton' if sk else n; rod([(u, -.055, v), (u, -.09, v - .005), (u, -.095, v + .018)], .006, b, 6, 8); (pane(u, -.062, v - .225, .18, .075, paper(T.label('k-skel', 'Skeleton, for cases and cupboards.', (206, 190, 146), (60, 24, 16), 'Shrieks in the lock.', 480, 190), .8)) if sk else pane(u, -.060, v - .213, .12, .045, paper(T.label('k' + lab, lab, (196, 178, 132), (40, 26, 14), w=300, h=110), .8)))
        if n in ('Lost',): continue
        def key(m_, L=.125, k=1.0): turn(u, -.088, v - .022 * k, [(.013 * k, -.004), (.024 * k, -.004), (.024 * k, .004), (.013 * k, .004), (.013 * k, -.004)], m_, 18, axis='y'); rod([(u, -.088, v - .044 * k), (u + .003, -.088, v - L - .02)], .0055 * k, m_, 8); box(u + .013, -.088, v - L - .018, .022 * k, .006, .012, m_, 0); box(u + .011, -.088, v - L + .006, .018 * k, .006, .010, m_, 0)
        if sk:
            with spot('key'):
                turn(u, -.066, v - .08, [(.0, 0), (.0, 0)], b, 3) if False else None
                if not gone: key(iron((.055, .05, .048), .35), .135, 1.25); rb = cloth((.20, .05, .10), 'satin'); [rod([(u, -.098, v - .012), (u + e * .035, -.105, v + .016), (u + e * .045, -.105, v - .012), (u, -.10, v - .012)], .006, rb, 6, 12) for e in (-1, 1)]; [rod([(u, -.10, v - .012), (u + e * .018, -.105, v - .06), (u + e * .030, -.10, v - .105)], .0055, rb, 6, 10) for e in (-1, 1)]
                else: rod([(u, -.055, v), (u, -.09, v - .005), (u, -.095, v + .018)], .0062, b, 6, 8)
        else:
            key((b, i, s)[(q * 7) % 3], .10 + .012 * (q % 3), .95 + .1 * (q % 2)); n in ('Pantry', 'Gate') and [rod([(u, -.10, v - .012), (u + e * .016, -.105, v - .05), (u + e * .026, -.10, v - .09)], .005, cloth((.06, .13, .10) if n == 'Gate' else (.22, .14, .05), 'satin'), 6, 10) for e in (-1, 1)]
def dictaphone(x, y, z):
    """A dictating machine: a wax cylinder, a small horn, and a handle."""
    w = wood((.12, .048, .02), 'x', .24); b = brass(.22); box(x, y, z, .40, .26, .11, w, .010); box(x, y, z + .11, .43, .29, .018, w, .006); wax = paint((.10, .045, .02), .25); turn(x + .02, y - .03, z + .185, [(0, -.11), (.036, -.11), (.036, .06), (0, .06)], wax, 28, axis='x'); [turn(x + .02 + q, y - .03, z + .185, [(0, -.012), (.043, -.012), (.043, .008), (0, .008)], b, 24, axis='x') for q in (-.12, .075)]; [box(x + .02 + q, y - .03, z + .125, .014, .05, .06, b, .003) for q in (-.135, .095)]
    P = smoothline([(x - .01, y - .03, z + .232), (x + .02, y - .02, z + .32), (x - .06, y - .06, z + .41), (x - .17, y - .13, z + .46)], 22); rod(P, .010 + .085 * np.linspace(0, 1, 22) ** 2.4, b, 26); e = P[-1]; t = P[-1] - P[-2]; t /= np.linalg.norm(t); ball(*(e + t * .002), .001, b, n=6); rod([(x + .22, y, z + .07), (x + .27, y, z + .07), (x + .27, y - .0, z + .13), (x + .31, y, z + .13)], .007, b, 8); box(x - .14, y - .135, z + .03, .08, .01, .05, b, .002); rod([(x - .01, y - .03, z + .232), (x - .01, y + .10, z + .16)], .006, b, 6)
def wireless(x, y, z, k=1.0):
    """A cathedral wireless, warm behind its cloth and tuned to nothing."""
    w = wood((.14, .055, .022), 'z', .2); d = wood((.05, .02, .01), 'x', .2); b = brass(.25); slab(arch(x, z, .44 * k, .52 * k, 24), y, .24 * k, w, .010); slab(arch(x, z + .03 * k, .37 * k, .45 * k, 24), y - .125 * k, .012, d, .004); slab(arch(x, z + .19 * k, .30 * k, .26 * k, 20), y - .132 * k, .006, cloth((.26, .17, .07), 'linen'), 0); [rod([(x + .02 * q * k, y - .138 * k, z + .19 * k), (x + .075 * q * k, y - .138 * k, z + (.43 - .012 * q * q) * k)], .008 * k, d, 8) for q in range(-2, 3)]
    slab([(x + .075 * k * math.cos(t), z + .10 * k + .055 * k * math.sin(t)) for t in np.linspace(0, math.pi, 16)], y - .134 * k, .006, glow((1, .56, .18), 3), 0); rod([(x, y - .14 * k, z + .102 * k), (x + .035 * k, y - .14 * k, z + .148 * k)], .002, paint((.02, .01, .01)), 5); [turn(x + q * k, y - .13 * k, z + .065 * k, [(0, 0), (.018 * k, 0), (.016 * k, -.02 * k), (0, -.02 * k)], d, 14, axis='y') for q in (-.12, 0, .12)]; lamp((x, y - .2 * k, z + .12 * k), 2.2, (1, .5, .18), .03, .3, .25)
def filing(x, y, w=.56, d=.56, h=1.72, opened=False):
    m = worn('cabinet', (.045, .085, .075), .35, .35, (.10, .045, .02)); b = brass(.26); box(x, y, 0, w, d, h, m, .012); box(x, y, h, w + .04, d + .04, .03, m, .006); f = y - d / 2; L = ['A to F', 'G to M', 'N to R', 'S to Z']
    for i in range(4):
        z = h - .06 - .405 * (i + 1); q = -.30 if opened and i == 3 else (-.03 if i == 1 else 0); box(x, f - .008 + q, z, w - .06, .024, .375, m, .006); q < -.1 and (box(x, f + q / 2, z + .02, w - .1, abs(q), .30, m, 0), [box(x - .18 + .06 * k, f + q + .05 + .0, z + .20, .045, .012, .19, paint((.56, .46, .26), .85), .002, 0, 4) for k in range(7)], [box(x, f + q + .06 + .035 * k, z + .10, w - .14, .004, .27 + .012 * (k % 3), paint((.56 - .05 * (k % 2), .46, .26), .85), 0) for k in range(7)]); slab([(x - .07, z + .13), (x + .07, z + .13), (x + .055, z + .10), (x - .055, z + .10)], f - .034 + q, .03, b, .003); pane(x, f - .0215 + q, z + .20, .17, .075, paper(T.label('file' + str(i), L[i], (206, 190, 146), (40, 26, 14), w=360, h=160), .8)); hollow(rect(x, z + .19, .19, .095), rect(x, z + .20, .17, .075), f - .024 + q, .008, b, .001)
def study(v):
    """Study. Walnut and tobacco gold. Showpiece: the round sunrise window behind a desk like an ocean liner."""
    world((.05, .08, .09), .5); b = brass(.27); st = v['state']; tile = T.deco('tobacco', (74, 46, 22), (190, 132, 58), 'diamonds', seed=3); wx = wood((.10, .04, .016), 'x', .28); wz = wood((.10, .04, .016), 'z', .28); gilt = worn('gilt', (.6, .37, .12), .36, .9); X = -.55
    old = oldwall(T.wall('tobaccoold', tile, .86, seed=33, damp=((3.3, 1.4, 1.3), (-3.6, 1.2, 2.2), (.9, .5, 1.6)), peel=((-3.45, 2.9, .7, .8), (1.15, 3.4, .5, .5)), soot=((-2.15, 2.9, .5),), ghost=((1.12, 2.3, .42, .58),), cracks=5, grime=.45)); fl = floorboards((.10, .045, .02), .15, .18, 6, 'studyfloor', .7); [q for q in fl.node_tree.nodes if q.type == 'MAPPING'][0].inputs['Rotation'].default_value = (0, 0, math.pi / 2)
    shell(old, fl, side=paper(tile, .8, rep=(1.16, 1.16), tint=(.6, .6, .58))); wainscot(wz, 1.45); rail(0, SKIRT, wx); rail(1.42, DADO, b); panels(.30, .98, np.arange(-3.5, 3.9, .78), .64, wx, m=.06); [box(q, -.045, .36, .010, .01, .86, b, 0) for q in np.arange(-3.5, 3.9, .78)]
    [box(X + s * (1.34 + .10 * i), -.05 - .02 * (1 - i), 1.5, .09, .06, 3, wz if i % 2 == 0 else wx, .006) for s in (-1, 1) for i in range(2)]; wb = sunwindow(X, 2.52, .92, T.sky('sky5', 1300, 1300, seed=41, moon=(.70, .36)), bright=1.55); moonlight(wb, 70, (.34, .70, .84), (-.9, -4.4, 0), shaft=.5, land=[(-2.4, -3.3, 0), (.6, -4.7, 0)], bolt_=14)
    # the desk and everything on it
    D_ = desk(X, -1.35, opened=v['open'] == 'desk'); t = D_['top']
    with spot('desk'): dials(D_['x'], D_['front'] + .012 - (.24 if v['open'] == 'desk' else 0), D_['z'] + .052)
    with spot('count'): ledgers(-1.36, -1.42, t, v['n'])
    with spot('typewriter'): typewriter(-.52, -1.42, t, 6)
    with spot('lamp'), lit('lamp'): bankerslamp(.40, -1.36, t, 40, -12)
    [box(-.98 + .012 * i, -1.62 + .01 * i, t + .003 * i, .21, .29, .002, paint((.60 - .05 * (i % 2), .54, .40), .85), 0, 12 - 14 * i) for i in range(4)]; turn(-.02, -1.60, t, [(0, 0), (.035, 0), (.035, .05), (.018, .055), (.018, .07), (0, .07)], paint((.01, .015, .04), .05, .9), 18); rod([(-.02, -1.60, t + .05), (.10, -1.52, t + .24)], .004, paint((.6, .55, .45)), 6); slab([(.055, t + .13), (.115, t + .25), (.13, t + .27), (.10, t + .15)], -1.53, .003, paint((.52, .47, .36)), 0)
    with spot('sandwich'): turn(.72, -1.62, t, [(0, 0), (.07, 0), (.095, .012), (.09, .014), (0, .008)], paint((.55, .53, .45), .15), 28); mesh([(.66, -1.65, t + .012), (.78, -1.66, t + .012), (.72, -1.56, t + .012), (.66, -1.65, t + .06), (.78, -1.66, t + .06), (.72, -1.56, t + .06)], [[2, 1, 0], [3, 4, 5], [0, 1, 4, 3], [1, 2, 5, 4], [2, 0, 3, 5]], paint((.52, .38, .20), .9), bevel=.006)
    [box(-1.74 + .0, -1.34 + .045 * i, t, .20, .008, .13 - .02 * (i % 2), wood((.10, .04, .016), 'x', .3), .002) for i in range(3)]; [box(-1.74, -1.32 + .045 * i, t + .006, .17, .004, .15, paint((.55, .49, .36), .85), 0, 4 * i - 3) for i in range(2)]; [rod([(-.98, -1.28, t + .09), (-.98 + .04 * q, -1.27, t + .24)], .004, paint(((.3, .05, .02), (.04, .1, .1), (.3, .2, .05))[q], .4), 6) for q in range(3)]; turn(-.98, -1.28, t, [(0, 0), (.035, 0), (.04, .11), (.034, .11), (0, .02)], b, 18)
    with group((X, -.62, 0), 188): wingseat()
    # left side: the globe, moths, books on the wall
    with spot('globe'): worldglobe(-3.16, -.96)
    with spot('moths'): framed(-3.22, 2.52, .82, .60, paper(T.moths(), .5), wood((.05, .02, .01), 'x', .3), .06); sheen(-3.22, -.04, 2.22, .82, .6, .07)
    box(-2.28, -.13, 1.96, .72, .26, .03, wx, .005); shelfbooks(-2.62, -2.05, -.14, 1.99, .32, 14, .18); hourglass(-1.98, -.14, 1.99); box(-2.28, -.13, 2.46, .72, .26, .03, wx, .005); shelfbooks(-2.46, -1.94, -.14, 2.49, .30, 15, .18); bust(-2.55, -.14, 2.49, .22); box(-2.28, -.13, 2.94, .72, .26, .03, wx, .005); ship(-2.42, -.14, 2.97); pile(-2.10, -.13, 2.97, 3, 5, .2, .14)
    # right side
    with lit('lamp'), spot('radio'): wireless(1.42, -.32, .92, .92)
    sidetable(1.42, -.32, .62, .36, .92, (.075, .032, .014), False); pile(1.40, -.34, .30, 3, 8, .26, .2); box(1.42, -.32, .28, .5, .3, .02, wx, .003)
    sidetable(2.28, -.44, .78, .44, .76); 
    with spot('dictaphone'): dictaphone(2.34, -.46, .76)
    turn(2.02, -.50, .76, [(0, 0), (.035, 0), (.035, .10), (0, .10)], paint((.10, .045, .02), .3), 20); turn(2.02, -.50, .862, [(0, 0), (.037, 0), (.037, .03), (0, .03)], paint((.4, .32, .18), .7), 20); turn(1.99, -.36, .76, [(0, 0), (.035, 0), (.035, .13), (0, .13)], paint((.03, .06, .06), .5), 20)
    with spot('keys'): keyboard(2.26, 1.74, v['gone'])
    with lit('buzz'), spot('keylamp'): rod([(2.26, -.02, 2.70), (2.26, -.16, 2.78), (2.26, -.30, 2.72)], .010, b, 8, 12); turn(2.06, -.31, 2.705, [(0, 0), (.026, 0), (.026, .40), (0, .40)], b, 14, axis='x'); box(2.26, -.305, 2.676, .34, .02, .006, glow((1, .74, .40), 16), 0); a_ = light('AREA', (2.26, -.33, 2.66), (2.26, .0, 2.1), 15, (1, .70, .38), .4, 165, .05); a_.visible_camera = a_.visible_glossy = False; GLOW.append(((2.26, -.34, 2.62), (1, .70, .38), .35, .5, 'buzz')); lamp((2.26, -.52, 2.30), 7, (1, .68, .36), .1, .0, .1)
    with spot('cabinet'): filing(3.36, -.32, opened=v['open'] == 'cabinet')
    fan(3.36, -.32, 1.75); deadsconce(3.42, 2.60, .75); [box(3.06 + .01 * i, -.95, .0 + .06 * i, .36, .28, .058, paint(((.30, .22, .11), (.25, .18, .09))[i % 2], .85), .004, 6 * i - 5) for i in range(4)]
    with spot('bin'): basket(1.20, -1.62, .15, .26, paperballs=True) if False else basket(-2.28, -.66, .15, .28, paperballs=True)
    with spot('chart'): framed(1.12 + .0, 3.02, .01, .01, paper(T.path('scrap') if os.path.exists(T.path('scrap')) else T.scrap(), .9), b, .001) if False else None
    flat_rug(-.55, -2.75, 3.3, 1.5, T.rug('studyrug', (92, 48, 18), (24, 30, 32), (186, 140, 72), seed=12)); pages(1.35, -2.6, .5, 6, 9); pages(-2.6, -2.7, .4, 3, 4)
    with lit('lamp'): sconce(-1.70 + .0, 2.0 if False else 3.0, power=.01, k=.01) if False else light('AREA', (-3.0, -3.0, 3.6), (-2.8, -.5, 1.2), 42, (1, .64, .32), 1.0)
    fills(85, 55); cobweb(-3.98, -.02, 3.76, .8, seed=1); cobweb(3.98, -.02, 3.76, .9, True, seed=2); cobweb(-2.62, -.24, 2.94, .24, seed=3); cobweb(3.60, -.30, 1.70, .0001, seed=4); strand((-1.9, -.2, 3.0), (-1.5, -.1, 3.3), .08); strand((-3.4, -.7, 1.5), (-3.9, -.2, 2.0), .1); rubble(3.7, -1.1, .2, 14, 5); weather(.55, .4)
def wingseat():
    l = cloth((.05, .09, .065), 'leather'); w = wood((.05, .02, .01), 'z', .3); box(0, 0, .42, .62, .56, .12, l, .04); slab([(-.31, .5), (.31, .5), (.33, 1.12), (.24, 1.30), (-.24, 1.30), (-.33, 1.12)], .28, .10, l, .03); [ball(-.18 + .12 * i, .22, .72 + .16 * j, .013, brass(.3), n=8) for i in range(4) for j in range(3)]; turn(0, 0, .1, [(0, 0), (.04, 0), (.04, .32), (0, .32)], w, 14); [rod([(0, 0, .14), (.3 * math.cos(a), .3 * math.sin(a), .03)], .022, w, 8) for a in np.linspace(.3, 6.5, 6)[:-1]]
def fan(x, y, z): b = brass(.26); k = paint((.02, .05, .045), .25); turn(x, y, z, [(0, 0), (.09, 0), (.09, .02), (.03, .04), (.018, .12), (0, .12)], k, 24); turn(x, y, z + .20, [(0, .05), (.04, .05), (.045, -.02), (0, -.03)], k, 20, axis='y'); [rod([(x + .15 * math.cos(a), y - .05, z + .20 + .15 * math.sin(a)) for a in np.linspace(0, 6.284, 41)], .004, b, 6)]; [rod([(x + .02 * math.cos(a), y - .06, z + .20 + .02 * math.sin(a)), (x + .15 * math.cos(a), y - .06, z + .20 + .15 * math.sin(a))], .0022, b, 5) for a in np.linspace(0, 6.284, 13)[:-1]]; [slab([(x + .02 * math.cos(a), z + .20 + .02 * math.sin(a)), (x + .125 * math.cos(a - .35), z + .20 + .125 * math.sin(a - .35)), (x + .135 * math.cos(a), z + .20 + .135 * math.sin(a)), (x + .115 * math.cos(a + .30), z + .20 + .115 * math.sin(a + .30))], y - .04, .003, b, 0) for a in np.linspace(.3, 6.58, 5)[:-1]]
# ---------- attic ----------
def attic_shell(tim, tim2, floor, ax=.0, az=4.35, ez=1.30, front=-9.4):
    """Sloping roof, plank gable, rafters."""
    k = 4.0; mesh([[-k, 0, 0], [k, 0, 0], [k, 0, 4.6], [-k, 0, 4.6]], [[0, 1, 2, 3]], tim, uv=[(0, 0), (8, 0), (8, 4.6), (0, 4.6)]); mesh([[-k, front, 0], [k, front, 0], [k, 0, 0], [-k, 0, 0]], [[0, 1, 2, 3]], floor, uv=[(0, 0), (8, 0), (8, -front), (0, -front)])
    for s in (-1, 1):
        mesh([[s * k, front, 0], [s * k, 0, 0], [s * k, 0, ez], [s * k, front, ez]], [[0, 1, 2, 3]], tim2, uv=[(0, 0), (-front, 0), (-front, ez), (0, ez)]); mesh([[s * k, front, ez], [s * k, 0, ez], [ax, 0, az], [ax, front, az]], [[0, 1, 2, 3]], tim2, uv=[(0, 0), (-front, 0), (-front, 5), (0, 5)])
        beam = wood((.050, .044, .046), 'x', .8, dark=.5); d = np.array([ax - s * k, 0, az - ez]); L = np.linalg.norm(d); a = math.atan2(d[2], d[0])
        for y in (-.10, -1.45, -2.9): slab([(s * k + (0) * 1, ez - .16), (s * k, ez + .02), (ax, az + .02), (ax, az - .18)], y, .13, beam, .012)
    beam = wood((.050, .044, .046), 'x', .8, dark=.5); [box(0, y, 3.18, 5.0, .14, .17, beam, .012) for y in (-.12, -1.45)]
def roundwin(x, z, r, skytex, y=0, bright=1.7, uvc=(.5, .4)):
    f = wood((.055, .048, .050), 'x', .7); t = np.linspace(0, 2 * math.pi, 56, endpoint=False); ring = lambda q: [(x + q * math.cos(a), z + q * math.sin(a)) for a in t]; hollow(ring(r * 1.22), ring(r), y - .07, .15, f, .012); hollow(ring(r * 1.27), ring(r * 1.20), y - .10, .20, worn('lead', (.12, .13, .14), .5, .6), .006); ub = fit(1, skytex, *uvc)
    mesh([(x + r * math.cos(a), y - .012, z + r * math.sin(a)) for a in t], [list(range(56))], clean(paper(skytex, .5, emit=bright)), uv=[(ub[0] + (.5 + .5 * math.cos(a)) * (ub[2] - ub[0]), ub[1] + (.5 + .5 * math.sin(a)) * (ub[3] - ub[1])) for a in t]); [rod([(x + r * q * math.cos(a), y - .05, z + r * q * math.sin(a)) for a in np.linspace(0, 6.284, 40)], .014, f, 8) for q in (.34, .70)]; [rod([(x + r * .34 * math.cos(a), y - .05, z + r * .34 * math.sin(a)), (x + r * math.cos(a), y - .05, z + r * math.sin(a))], .016, f, 8) for a in np.linspace(math.pi / 8, 2 * math.pi + math.pi / 8, 9)[:-1]]; return (x - r, x + r, z - r, z + r)
def star(x, y, z, r=.62, rot=0, dead=(2, 7, 8), circuit='buzz'):
    """A star off some theatre front, half its bulbs gone, still plugged in."""
    red = worn('starred', (.30, .022, .018), .35, .3, (.10, .03, .015)); b = brass(.34); O = lambda q: [(q * (1 if i % 2 == 0 else .46) * math.sin(math.radians(36 * i)), q * (1 if i % 2 == 0 else .46) * math.cos(math.radians(36 * i))) for i in range(10)]
    with group((x, y, z), rot, -7):
        slab(O(r), 0, .10, red, .006); hollow(O(r * 1.05), O(r * .95), -.03, .10, b, .004); hollow(O(r * .62), O(r * .55), -.055, .02, b, .002); P = []; V_ = O(r * .78)
        for i in range(10): a, c = np.array(V_[i]), np.array(V_[(i + 1) % 10]); P += [a, (a + c) / 2]
        for i, p in enumerate(P):
            turn(p[0], -.055, p[1], [(0, 0), (.026, 0), (.026, -.018), (0, -.018)], b, 14, axis='y')
            if i in (2, 5, 6, 11, 12, 13, 17): i in (5, 12) or ball(p[0], -.092, p[1], .026, paint((.10, .09, .08), .1, .8), n=12); continue
            with lit(circuit): ball(p[0], -.092, p[1], .027, glow((1, .60, .22), 16), n=12)
        rod([(0, .06, -r * .4), (.2, .1, -r * 1.4)], .008, paint((.02, .02, .02)), 6)
    with lit(circuit): lamp((x, y - .34, z), 30, (1, .52, .20), .22, .45, .9)
def easel(x, y, gone):
    m = wood((.26, .15, .07), 'z', .55); mx = wood((.26, .15, .07), 'x', .55)
    for s in (-1, 1): rod([(x + s * .34, y - .16, 0), (x + s * .05, y + .04, 1.92)], .020, m, 8)
    rod([(x, y + .55, 0), (x, y + .06, 1.80)], .018, m, 8); box(x, y - .02, 1.62, .34, .03, .045, mx, .004); box(x, y - .12, .78, .80, .11, .035, mx, .005); box(x, y - .172, .78, .80, .014, .055, mx, .003); box(x, y + .0, 1.78, .05, .04, .22, m, .004)
    with group((x, y - .128, .815), 0, -5): box(0, .018, 0, .76, .025, .62, plaster((.40, .37, .29), .9), .003); pane(0, 0, .005, .75, .61, paper(T.daub(), .6))
    st = steel()
    # the groove: brushes, tubes, a jar of turpentine, and (usually) the palette knife stuck in a blob
    for i, (u, c, L) in enumerate(((-.33, (.35, .05, .03), .20), (-.29, (.08, .10, .20), .23), (-.255, (.30, .20, .06), .19))): rod([(x + u, y - .135, .82), (x + u + .02 * (i - 1), y - .12, .82 + L)], .0055, wood(c, 'z', .3), 8); rod([(x + u + .02 * (i - 1), y - .12, .82 + L), (x + u + .024 * (i - 1), y - .12, .82 + L + .045)], [.009, .004], material('bristle', (.05, .035, .02), .95), 8)
    jar(x - .15, y - .125, .815, .11, .036, (.13, .12, .07), (.3, .3, .3), lab=False); [rod([(x - .06 + .055 * i, y - .15, .828), (x - .01 + .055 * i, y - .11, .828)], [.012, .004], worn('tube', c, .3, .6), 8) for i, c in enumerate(((.5, .5, .48), (.45, .10, .06), (.06, .18, .25)))]
    with spot('knife'):
        ux = x + .26
        if not gone: rod([(ux - .10, y - .172, .838), (ux + .02, y - .178, .846)], .011, wood((.12, .04, .02), 'x', .3), 10); slab([(ux + .02, .840), (ux + .13, .836), (ux + .155, .846), (ux + .13, .858), (ux + .02, .852)], y - .18, .003, st, 0); [ball(ux + q, y - .184, .84 + w, s, paint(c, .35), (1.5, .5, .9), 12) for q, w, s, c in ((-.02, -.002, .026, (.44, .10, .05)), (.02, .008, .018, (.10, .20, .24)), (-.05, .006, .015, (.50, .36, .08)))]
        else: [ball(ux + q, y - .180, .832 + w, s, paint(c, .35), (1.5, .35, .7), 12) for q, w, s, c in ((-.03, 0, .014, (.44, .10, .05)), (.015, .004, .010, (.10, .20, .24)))]; box(ux + .02, y - .1805, .826, .16, .002, .014, paint((.02, .014, .010), .9), 0)
    slab([(x + .42 + .16 * math.cos(t) * (1 + .15 * math.sin(2 * t)), .30 + .22 * math.sin(t)) for t in np.linspace(0, 6.284, 28, endpoint=False)], y - .30, .008, wood((.24, .13, .06), 'x', .4), .002); [ball(x + .42 + .10 * math.cos(a), y - .308, .30 + .14 * math.sin(a), .022, paint(c, .35), (1, .3, .9), 10) for a, c in ((.4, (.5, .08, .05)), (1.3, (.5, .38, .08)), (2.2, (.08, .22, .30)), (3.1, (.50, .48, .42)), (4.0, (.06, .16, .08)))]
def tallmirror(x, y, w=.62, h=1.86, rot=0, tilt=-5):
    g = worn('gilt2', (.42, .25, .08), .45, .85, (.10, .08, .05)); m = material('mirror', (.13, .165, .175), .10, metal=1); m['clean'] = 1; n, l, p = kit._nodes(m); tc = n.new('ShaderNodeTexCoord'); a = n.new('ShaderNodeTexNoise'); a.inputs['Scale'].default_value = 4; a.inputs['Detail'].default_value = 6; l.new(tc.outputs['Object'], a.inputs[0]); q = n.new('ShaderNodeMapRange'); [setattr(q.inputs[k], 'default_value', v_) for k, v_ in (('From Min', .5), ('From Max', .8), ('To Min', .10), ('To Max', .45))]; l.new(a.outputs['Fac'], q.inputs[0]); l.new(q.outputs[0], p.inputs['Roughness'])
    with group((x, y, .10), rot, tilt):
        O = arch(0, .0, w + .16, h, 28, .3); I = arch(0, .08, w, h - .16, 28, .3); hollow(O, I, 0, .07, g, .010); mesh([(a, -.012, c) for a, c in I], [list(range(len(I)))], m); sunburst(0, h - .10, .22, g, -.04, 9, 15, 165, .3); [rod([(s * (w / 2 + .11), .02, -.10), (s * (w / 2 + .11), .02, h * .62)], .022, g, 10) for s in (-1, 1)]; [rod([(s * (w / 2 + .11), .26, -.10), (s * (w / 2 + .11), .02, .05), (s * (w / 2 + .11), -.24, -.10)], .018, g, 8, 10) for s in (-1, 1)]; rod([(-.18, -.018, h * .80), (.02, -.018, h * .62), (.16, -.018, h * .66)], .0016, paint((.02, .03, .03)), 4)
def dressdummy(x, y, c=(.30, .24, .16), waist=True, h=1.66):
    w = wood((.10, .042, .018), 'z', .35); m = cloth(c, 'linen'); turn(x, y, 0, [(0, 0), (.035, 0), (.03, .10), (.022, .2), (.028, .4), (.018, .6), (.018, .82), (0, .82)], w, 16); [rod([(x, y, .16), (x + .2 * math.cos(a), y + .2 * math.sin(a), .02)], .018, w, 8) for a in (.6, 2.7, 4.7)]
    prof = [(.0, .76), (.15, .77), (.185, .84), (.175, .94), (.135, 1.06), (.165, 1.20), (.185, 1.32), (.165, 1.42), (.09, 1.48), (.055, 1.52), (.052, 1.57), (0, 1.58)]; turn(x, y, 0, prof, m, 32, .68); ball(x, y, 1.615, .035, w, (1, 1, 1.2), 14)
    if waist:
        v = cloth((.13, .025, .035), 'satin'); v2 = cloth((.08, .07, .055), 'tweed'); [turn(x, y, 0, [(r + .010, z) for r, z in prof[2:8]], (v, v2)[i], 18, .70, a0=a0, a1=a1) for i, (a0, a1) in enumerate(((-86, 90), (90, 262)))]; [ball(x + .012, y - .138 + .012 * abs(k - 2), .92 + .11 * k, .011, brass(.3), n=8) for k in range(4)]; [rod([(x - .10 + .012 * i, y - .125, 1.02 + .03 * i), (x - .09 + .012 * i, y - .128, 1.035 + .03 * i)], .002, paint((.6, .58, .5)), 4) for i in range(9)]; rod([(x - .11, y - .12, 1.30), (x - .02, y - .20, 1.10), (x + .10, y - .16, .92), (x + .16, y - .14, .70)], .0045, paint((.55, .45, .12), .5), 5, 20)
def cotbed(x, y, state, w=1.55, d=.72):
    i = iron((.055, .058, .062), .45); b = brass(.36); z = .42
    for s in (-1, 1):
        H = 1.02 if s == 1 else .78; rod([(x + s * w / 2, y - d / 2, 0), (x + s * w / 2, y - d / 2, H - .08), (x + s * w / 2, y - d / 2 + .10, H), (x + s * w / 2, y + d / 2 - .10, H), (x + s * w / 2, y + d / 2, H - .08), (x + s * w / 2, y + d / 2, 0)], .017, i, 10, 34); [rod([(x + s * w / 2, y - d / 2 + d * k / 5, z), (x + s * w / 2, y - d / 2 + d * k / 5, H - .01)], .008, i, 8) for k in range(1, 5)]; [ball(x + s * w / 2, y + q * d / 2, H - .06, .03, b, n=12) for q in (-1, 1)]
    [rod([(x - w / 2, y + q * d / 2, z - .04), (x + w / 2, y + q * d / 2, z - .04)], .016, i, 8) for q in (-1, 1)]; box(x, y, z - .03, w - .06, d - .04, .14, cloth((.24, .22, .17), 'linen'), .03); R = np.random.RandomState(8); g = []; nx, ny = 64, 26; dents = {'occupied': [(-.05, 1)], 'pair': [(-.36, 1), (.22, 1)]}.get(state, [])
    for j in range(ny):
        v = j / (ny - 1) * 2.0 - .62; row = []
        for k in range(nx):
            u = (k / (nx - 1) - .5) * (w + .02); zz = z + .145; yy = y + d / 2 - max(0, v) * d if v > 0 else y + d / 2
            if v > 1: zz -= (v - 1) * d * .92; yy = y - d / 2 - .025 - .018 * math.sin(u * 22 + 1) * (v - 1) * 2
            elif v < 0: zz -= -v * d * .4; yy = y + d / 2 + .02
            for c, a in dents: q = ((u - c) / .17) ** 2 + ((min(max(v, 0), 1.1) - .62) / .30) ** 2; zz -= .085 * a * math.exp(-q) * (1 if v <= 1.02 else .3); zz += .016 * a * math.exp(-((q - 2.2) / .8) ** 2); zz += .010 * math.sin(math.atan2(v - .62, (u - c) * 2.4) * 9) * math.exp(-((q - 2.0) / 1.2) ** 2) * (v < 1.02)
            if state == 'unclear' and v > 0: zz += .030 * math.sin(u * 17 + 5 * v) * math.sin(v * 8 + u * 5) + .020 * math.sin(u * 31 - v * 12)
            row.append([x + u, yy, zz])
        g.append(row)
    sheet(g, material('dustsheet', (.44, .43, .38), .9, spec=.15), .006, 1)
    if state == 'unclear': cat(x + .22, y - .08, z + .16)
def cat(x, y, z, c=(.035, .032, .035)):
    m = cloth(c, 'wool'); ball(x, y, z + .075, .16, m, (1.25, .85, .62), 28); ball(x - .16, y - .07, z + .11, .078, m, (1.05, .95, .9), 20); [slab([(x - .16 + s * .025, z + .165), (x - .16 + s * .072, z + .155), (x - .16 + s * .062, z + .225)], y - .06, .012, m, .003) for s in (-1, 1)]; [ball(x - .16 + s * .030, y - .142, z + .122, .011, glow((.75, .75, .12), .8), (1.2, .5, .8), 10) for s in (-1, 1)]; ball(x - .16, y - .148, z + .098, .008, paint((.4, .14, .14)), n=8); rod([(x + .16, y - .06, z + .04), (x + .10, y - .16, z + .03), (x - .06, y - .175, z + .03), (x - .12, y - .165, z + .035)], [.030, .028, .024, .016], m, 12, 20)
def hatboxes(x, y, n):
    """Striped, round, brass-buckled, stacked any old how. No two the same."""
    C = [((150, 40, 44), (206, 190, 150)), ((34, 92, 92), (204, 190, 150)), ((190, 140, 60), (60, 34, 30)), ((92, 40, 84), (208, 184, 150)), ((40, 56, 92), (196, 180, 140)), ((170, 84, 40), (212, 196, 156)), ((60, 90, 50), (210, 192, 150))]; P = [(0, 0, 0, .24, .26), (.06, .0, .26, .21, .22), (-.04, .0, .48, .225, .24), (.03, .01, .72, .19, .20), (-.02, .0, .92, .20, .22), (.05, .0, 1.14, .165, .18), (-.01, .0, 1.32, .15, .17)]
    for i in range(n):
        dx, dy, z, r, h = P[i]; a, c = C[i]; k = 60; th = np.linspace(0, 2 * math.pi, k + 1); p = T.stripes(f'hat{i}', a, c, 8 + i % 3, seed=i); co = [(x + dx + r * math.cos(t), y + dy + r * math.sin(t), zz) for zz in (z, z + h * .74) for t in th]; mesh(co, [[j, j + 1, k + 1 + j + 1, k + 1 + j] for j in range(k)], paper(p, .7), uv=[(t / 6.2832, v) for v in (0, 1) for t in th]); turn(x + dx, y + dy, z + h * .72, [(0, 0), (r * 1.05, 0), (r * 1.05, h * .25), (r * .98, h * .285), (0, h * .285)], paint(tuple((q / 255) ** 2.2 * .8 for q in a), .6), 48); turn(x + dx, y + dy, z + h * .72, [(r * 1.052, h * .03), (r * 1.058, h * .06), (r * 1.052, h * .09)], brass(.35), 48); rod([(x + dx - r * .5, y + dy - r * .88, z + h * .74), (x + dx - r * .2, y + dy - r * 1.12, z + h * .55), (x + dx + r * .2, y + dy - r * 1.12, z + h * .55), (x + dx + r * .5, y + dy - r * .88, z + h * .74)], .006, cloth((.06, .03, .02), 'satin'), 8, 16)
def tinbath(x, y, w=1.42, d=.66, h=.42):
    m = worn('tin', (.42, .44, .44), .36, .85, (.16, .10, .06)); n = 56; th = np.linspace(0, 2 * math.pi, n, endpoint=False); L = lambda k, z, s=0: [(x + w / 2 * k * math.cos(t) * (1 + .06 * math.cos(t)), y + d / 2 * k * math.sin(t), z + s * .16 * max(0, math.cos(t)) ** 2) for t in th]; co = L(.80, .04) + L(.86, .12) + L(.97, h * .8, .6) + L(1.0, h, 1) + L(1.035, h + .012, 1) + L(1.03, h - .012, 1); mesh(co, [[i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j] for i in range(5) for j in range(n)] + [list(range(n))[::-1]], m); mesh([(x + w / 2 * .93 * math.cos(t) * (1 + .06 * math.cos(t)), y + d / 2 * .93 * math.sin(t), h * .72) for t in th], [list(range(n))], clean(material('darkwater', (.004, .012, .014), .015, spec=1.0))); [rod([(x + s * w / 2 * 1.0, y - .09, h * .8), (x + s * w / 2 * 1.10, y - .07, h * .72), (x + s * w / 2 * 1.10, y + .07, h * .72), (x + s * w / 2 * 1.0, y + .09, h * .8)], .010, m, 8, 14) for s in (-1, 1)]; [rod([(x + s * .42, y + q * .2, .05), (x + s * .46, y + q * .24, 0)], .03, m, 8) for s in (-1, 1) for q in (-1, 1)]; [turn(x + dx, y + dy, h * .72 + .002, [(r, 0), (r + .006, .0015), (r + .012, 0)], clean(material('ring', (.12, .2, .22), .02, spec=1)), 36, .5) for dx, dy, r in ((.06, 0, .05), (.06, 0, .11), (.06, 0, .19))]
def bigtrunk(x, y, w=1.06, d=.56, h=.50, opened=False):
    c = cloth((.055, .085, .075), 'leather'); b = brass(.30); m = wood((.16, .08, .032), 'x', .4); box(x, y, 0, w, d, h * .66, c, .012)
    def lid(z): box(0, -d / 2, z, w, d, h * .34, c, .03); [box(q, -d / 2, z - .004, .045, d + .02, h * .34 + .012, m, .006) for q in (-.32, 0, .32)]; [box(s * (w / 2 - .02), -d / 2 + t * (d / 2 - .02), z + h * .34 - .07, .06, .06, .075, b, .006) for s in (-1, 1) for t in (-1, 1)]
    [box(x + q, y, -.0, .045, d + .02, h * .66, m, .006) for q in (-.32, 0, .32)]; [box(x + s * (w / 2 - .02), y + t * (d / 2 - .02), 0, .06, .06, .09, b, .006) for s in (-1, 1) for t in (-1, 1)]; [box(x, y, z, w + .012, d + .012, .02, b, .002) for z in (h * .64, .03)]
    with group((x, y + d / 2, h * .66), 0, -72 if opened else 0): lid(0)
    if opened: box(x, y, h * .60, w - .08, d - .08, .04, cloth((.30, .03, .05), 'velvet'), .02); [ball(x - .30 + .16 * i, y - .05 + .05 * (i % 2), h * .70, .10, cloth(q, 'satin'), (1.1, 1, .6), 14) for i, q in enumerate(((.5, .32, .06), (.05, .14, .2), (.32, .04, .06), (.3, .3, .28)))]; [turn(x + .30, y, h * .76, [(0, .10), (.09, .09), (.10, 0), (.24, -.01), (.235, .01), (.11, .02)], cloth((.02, .02, .022), 'velvet'), 24, .8)]
    f = y - d / 2 - .012; box(x, f, h * .40, .22, .03, .14, b, .006)
    for i in range(2): turn(x - .048 + .096 * i, f - .016, h * .40 + .07, [(0, 0), (.036, 0), (.036, -.014), (.028, -.018), (0, -.018)], paint((.55, .50, .38), .4), 24, axis='y'); rod([(x - .048 + .096 * i, f - .036, h * .40 + .07), (x - .048 + .096 * i + .018, f - .036, h * .40 + .094)], .0035, paint((.2, .02, .02)), 6)
    [pane(x + q, f - .004, z, a, c_, paper(T.label('tr' + s, s, bg, ink, w=300, h=180), .8), 0, 0) for q, z, a, c_, s, bg, ink in ((-.24, .10, .17, .10, 'Paris', (176, 160, 116), (120, 30, 26)), (.25, .16, .15, .09, 'Leeds', (60, 100, 100), (226, 214, 176)))]
def birdcage(x, y, z, r=.2, h=.46): b = brass(.35); turn(x, y, z, [(0, 0), (r, 0), (r, .03), (0, .03)], b, 28); [rod([(x + r * math.cos(a), y + r * math.sin(a), z + .03), (x + r * math.cos(a), y + r * math.sin(a), z + h * .62), (x + r * .72 * math.cos(a), y + r * .72 * math.sin(a), z + h * .88), (x, y, z + h)], .0035, b, 5, 16) for a in np.linspace(0, 6.284, 19)[:-1]]; [turn(x, y, z + h * q, [(r, 0), (r + .006, .004), (r, .008)], b, 28) for q in (.34, .62)]; turn(x, y, z + h, [(.0, 0), (.02, 0), (.03, .03), (.0, .05)], b, 14)
def rockinghorse(x, y, rot=0, k=1.0):
    p = paint((.42, .40, .34), .4); r = paint((.26, .03, .03), .35); w = wood((.18, .08, .03), 'x', .4)
    with group((x, y, 0), rot, 0, k):
        ball(0, 0, .50, .155, p, (1.65, .78, .85), 28); rod([(.20, 0, .55), (.32, 0, .72), (.36, 0, .84)], [.115, .085, .07], p, 18, 14); rod([(.34, 0, .87), (.44, 0, .82), (.52, 0, .75)], [.075, .06, .045], p, 16, 12); [slab([(.31, .92), (.35, .92), (.345, 1.0)], s * .035, .015, p, .003) for s in (-1, 1)]; [ball(.405, s * .054, .855, .010, paint((.01, .01, .01), .1), n=8) for s in (-1, 1)]
        for s in (-1, 1): rod([(.16, s * .07, .44), (.32, s * .09, .30), (.40, s * .12, .10)], [.055, .035, .026], p, 12, 12); rod([(-.18, s * .07, .44), (-.30, s * .09, .30), (-.40, s * .12, .10)], [.06, .038, .026], p, 12, 12); rod([(-.62, s * .15, .16), (-.4, s * .15, .07), (0, s * .15, .03), (.4, s * .15, .07), (.62, s * .15, .16)], .020, r, 10, 30)
        [box(q, 0, .06, .05, .32, .025, r, .005) for q in (-.4, .4)]; box(-.02, 0, .59, .26, .24, .05, cloth((.24, .03, .04), 'leather'), .02); mane = material('mane', (.06, .04, .025), .95); [rod([(.22 + .025 * i, 0, .74 + .035 * i), (.17 + .025 * i, .05 * (-1) ** i, .66 + .035 * i)], [.022, .008], mane, 8) for i in range(6)]; rod([(-.25, 0, .55), (-.38, 0, .50), (-.42, 0, .30)], [.03, .045, .015], mane, 10, 12)
def ghostchair(x, y, rot=0):
    """Only furniture under a sheet. Probably."""
    m = material('dustsheet2', (.30, .31, .30), .92, spec=.12); g = []; n = 72; prof = [(0.02, 1.36), (.10, 1.35), (.19, 1.28), (.24, 1.12), (.27, .90), (.34, .72), (.42, .60), (.47, .34), (.51, .10), (.55, .015)]
    for i, (r, z) in enumerate(prof): t = i / (len(prof) - 1); a = np.linspace(0, 2 * math.pi, n); g.append([[x + r * (1 + .10 * t * math.sin(9 * q + 2) + .06 * t * math.sin(17 * q)) * math.cos(q), y + r * .82 * (1 + .10 * t * math.sin(9 * q + 2)) * math.sin(q) + .10 * (1 - t) * 1.0, z + .012 * math.sin(6 * q) * t] for q in a])
    sheet(g, m, .006, 1)
def mask(x, y, z, k, sad, c):
    m = plaster(c, .5, .3, 5); O = [(0, -.17), (.09, -.12), (.13, 0), (.13, .12), (.06, .17), (-.06, .17), (-.13, .12), (-.13, 0), (-.09, -.12)]; P = smoothline(np.array([(a, b, 0) for a, b in O + O[:1]]), 36)[:-1, :2]; slab([(x + a * k, z + b * k) for a, b in P], y, .05, m, .015); d = paint((.004, .004, .004), .9); f = y - .028; e = -1 if sad else 1; [slab([(x + s * .055 * k + .030 * k * math.cos(t), z + .055 * k + (.016 * math.sin(t) - e * .010 * s * math.cos(t) * s * -1) * k) for t in np.linspace(0, 6.284, 16, endpoint=False)], f, .006, d, 0) for s in (-1, 1)]; slab([(x + .070 * k * u, z + (-.075 + e * .035 * (u * u - .5) - .012) * k) for u in np.linspace(-1, 1, 12)] + [(x + .070 * k * u, z + (-.075 + e * .035 * (u * u - .5) + .012 * (1 - u * u)) * k) for u in np.linspace(1, -1, 12)], f, .006, d, 0)
def stormlantern(x, y, z, k=1.0, lit_=True, power=30, circuit='lamp', meter=False):
    b = worn('lantern', (.36, .22, .08), .35, .85, (.06, .10, .08)); turn(x, y, z, [(0, 0), (.085 * k, 0), (.09 * k, .015 * k), (.085 * k, .06 * k), (.05 * k, .075 * k), (0, .075 * k)], b, 28); turn(x, y, z + .075 * k, [(.045 * k, 0), (.066 * k, .05 * k), (.062 * k, .11 * k), (.04 * k, .16 * k)], glow((1, .66, .28), 7) if lit_ else material('lampglass2', (.16, .18, .16), .06, spec=.9), 24) if not lit_ else None; turn(x, y, z + .235 * k, [(0, 0), (.055 * k, 0), (.06 * k, .012 * k), (.035 * k, .035 * k), (.03 * k, .06 * k), (0, .065 * k)], b, 24); [rod([(x + .075 * k * s, y, z + .06 * k), (x + .085 * k * s, y, z + .15 * k), (x + .055 * k * s, y, z + .245 * k)], .006 * k, b, 8, 12) for s in (-1, 1)]; [rod([(x + .068 * k * math.cos(a), y + .068 * k * math.sin(a), z + .07 * k), (x + .064 * k * math.cos(a), y + .064 * k * math.sin(a), z + .20 * k)], .0025 * k, b, 5) for a in (-2.2, -1.57, -.9)]; rod([(x + .06 * k * math.cos(a), y + .0, z + .28 * k + .11 * k * math.sin(a)) for a in np.linspace(0, math.pi, 16)], .004 * k, b, 6)
    if lit_:
        with lit(circuit): turn(x, y, z + .08 * k, [(.0, 0), (.030 * k, .0), (.040 * k, .04 * k), (.030 * k, .09 * k), (.0, .13 * k)], glow((1, .64, .26), 18), 16); lamp((x, y - .12 * k, z + .15 * k), power, (1, .60, .26), .05, .5, .8)
    if meter: turn(x, y - .088 * k, z + .036 * k, [(0, 0), (.026 * k, 0), (.028 * k, -.008 * k), (.022 * k, -.010 * k), (0, -.008 * k)], brass(.2), 20, axis='y'); turn(x, y - .098 * k, z + .036 * k, [(0, 0), (.020 * k, 0)], paint((.60, .56, .44), .4), 20, axis='y'); rod([(x, y - .100 * k, z + .036 * k), (x + .011 * k, y - .100 * k, z + .046 * k)], .0016 * k, paint((.3, .02, .02)), 5)
def attic(v):
    """Attic. Slate blue timber and moonlight. Showpiece: the round window's one great beam, and a dying theatre star."""
    world((.05, .075, .12), .62); st = v['state']; tim = oldwall(T.planks('attwall', (74, 72, 84), 8, 4.6, .19, 5, damp=((-.9, 1.1, 2.6), (2.9, 1.2, 1.8), (-3.2, .9, 2.0))), rough=.85, spec=.25, bump=.5); tim2 = paper(T.planks('attside', (62, 60, 72), 8, 4.6, .19, 6), .88, rep=(1 / 4, 1 / 2.4), spec=.2, bump=.4); fl = floorboards((.075, .062, .060), .20, .42, 9, 'attfloor', .35); [q for q in fl.node_tree.nodes if q.type == 'MAPPING'][0].inputs['Rotation'].default_value = (0, 0, math.pi / 2); attic_shell(tim, tim2, fl)
    wb = roundwin(-.05, 2.12, .66, T.sky('sky6', 1200, 1200, seed=52, moon=(.42, .34))); moonlight(wb, 130, (.38, .68, .92), (-.3, -3.2, 0), shaft=.95, land=[(-1.35, -2.2, 0), (.65, -3.4, 0)], bolt_=8)
    with spot('star'): star(1.98, -.30, 2.02, .56, -8)
    with spot('knives'): pass
    with spot('easel'): easel(-2.78, -.72, v['gone'])
    with spot('mirror'): tallmirror(-1.72, -.42, rot=6)
    with spot('cage'): birdcage(-3.42, -1.35, .47); 
    suitcase(-3.42, -1.35, 0, .72, .34, .26, (.10, .05, .03), 8); suitcase(-3.40, -1.33, .27, .60, .32, .19, (.05, .08, .09), -4)
    with spot('masks'): mask(-1.02, -.06, 2.72, 1.0, False, (.42, .36, .24)); mask(-.98 + .26, -.06, 2.58 - .02, .92, True, (.22, .30, .30)) if False else mask(-1.24, -.07, 2.40, .92, True, (.24, .30, .30))
    with spot('bath'): tinbath(-.52, -1.75)
    with spot('dummy'): dressdummy(1.02, -.55)
    with spot('dummy2'): dressdummy(.62, -.22, (.16, .13, .16), False, 1.5) if False else None
    with spot('cot'): cotbed(2.18, -1.05, st)
    bx, by = 1.22, -1.30; crate(bx, by, 0, .40, .34, .42, (.12, .085, .06), 6)
    with spot('cot'): hourcandle(bx - .02, by - .03, .435, .24 if st in ('empty', 'passed', 'unclear') else .07, .022)
    box(bx + .12, by + .06, .435, .12, .09, .03, paint((.10, .03, .03), .6), .003, 20)
    with spot('trunk'): bigtrunk(1.62, -3.42, opened=v['open'] == 'trunk')
    with spot('count'): hatboxes(3.42, -1.55, v['n'])
    with spot('horse'): rockinghorse(-2.05, -2.75, -24, .92)
    with spot('ghost'): ghostchair(-3.50, -.42) if False else ghostchair(3.50, -.40)
    # rolled carpets, oars, a pram wheel, old frames
    [rod([(-1.05 + .13 * i, -.24, .02), (-1.12 + .15 * i, -.10, 1.30 - .16 * i)], .065, cloth(c, 'tweed'), 16) for i, c in enumerate(((.20, .05, .05), (.06, .12, .11)))]; [hollow(rect(-2.28 + .09 * i, .02, .62 - .1 * i, .80 - .14 * i), rect(-2.28 + .09 * i, .08, .50 - .1 * i, .68 - .14 * i), -.10 - .05 * i, .03, worn('gilt2', (.42, .25, .08), .45, .85, (.10, .08, .05)), .006) for i in range(2)]; rod([(2.95, -.12, 0), (3.02, -.08, 2.5)], .018, wood((.2, .12, .06), 'z', .6), 8); slab([(2.93, 0), (3.03, 0), (3.02, .55), (2.97, .62), (2.92, .55)], -.13, .018, wood((.2, .12, .06), 'z', .6), .004)
    pile(-1.46, -2.05, 0, 5, 12, .28, .2); pile(.42, -.38, 0, 8, 13, .26, .2); crate(.42, -.34, 0, .001, .001, .001) if False else None
    if st == 'passed':
        with spot('cot2'): prints([(-.1, -3.4), (.9, -2.4), (1.25, -1.85)], c=(.014, .013, .016), a=.78, z=.004); prints([(1.05, -1.75), (.5, -2.3), (-.4, -3.2)], c=(.014, .013, .016), a=.78, z=.004); [turn(1.50, -1.86, .003, [(0, .010), (.03, .008), (.045, 0)], paint((.75, .68, .52), .3), 18, .8), ball(1.545, -1.90, .006, .014, paint((.75, .68, .52), .3), (1, 1, .5), 10)]
    puddle(-.35, -2.32, .5, .16, 4); puddle(.25, -1.7, .25, .12, 5); puddle(-1.35, -1.55, .3, .12, 6); rubble(-.7, -.4, .25, 16, 3, (.10, .10, .11))
    with spot('lantern'): stormlantern(-2.32, -1.62, 2.62 - .30, 1.15, True, 58)
    rod([(-2.32, -1.62, 2.75), (-2.32, -1.62, 3.4)], .004, paint((.05, .05, .05)), 5); fills(60, 85, at=(-1.5, -7.0, 3.4)); light('AREA', (0, -.8, 3.6), (0, -3, 0), 26, (.42, .60, .85), 1.6).visible_camera = False
    for i, (x, y, z, s, f) in enumerate(((-3.98, -.1, 1.55, .8, False), (3.98, -.1, 1.55, .7, True), (-.80, -.14, 3.18, .62, True), (.78, -.14, 3.18, .55, False), (-2.12, -.40, 1.9, .3, True), (2.42, -.14, 2.74, .5, False), (1.24, -.6, 1.4, .2, False))): cobweb(x, y, z, s, f, seed=i % 5)
    strand((-2.3, -1.6, 3.2), (-1.0, -1.45, 3.2), .18); strand((1.0, -1.45, 3.2), (2.4, -.8, 2.4), .2); strand((-.6, -.2, 3.1), (.7, -.2, 3.0), .25); strand((3.4, -1.5, 1.6), (3.5, -.4, 1.4), .06); weather(.72, .40, .3, (.23, .23, .235))
# ---------- glasshouse ----------
def orchid(x, y, z, k=1.0, seed=0, c=(.62, .08, .34)):
    """A pot, two leaves and one arching spray: impossible to mistake for anything else on the shelf."""
    turn(x, y, z, [(0, 0), (.045 * k, 0), (.062 * k, .085 * k), (.067 * k, .085 * k), (.067 * k, .105 * k), (.058 * k, .105 * k), (0, .09 * k)], plaster((.42, .16, .075), .8, .35, 8), 24); m = leaf((.05, .16, .05)); s = 1
    for q in (-1, 1, .3): P = [(x, y, z + .10 * k), (x + q * .06 * k, y - .02, z + .17 * k), (x + q * .13 * k, y - .03, z + .13 * k)]; rod(P, [.005, .018 * k, .004], m, 8, 12)
    st = smoothline([(x, y, z + .10 * k), (x - s * .02 * k, y, z + .28 * k), (x + s * .03 * k, y - .02, z + .42 * k), (x + s * .11 * k, y - .03, z + .44 * k)], 20); rod(st, .0065, leaf((.12, .26, .08)), 6); pet = material('orchid', c, .45, sss=0); lip = material('lip', (.70, .52, .08), .4)
    for j, t in enumerate((9, 13, 16, 19)):
        p = st[t] + np.array([0, -.022, -.012]); R = .036 * k * (1.1 - .06 * j); [slab([(p[0] + R * .25 * math.cos(a) + R * (.55 + .5 * math.cos(b)) * math.cos(a) - R * .42 * math.sin(b) * math.sin(a), p[2] + R * .25 * math.sin(a) + R * (.55 + .5 * math.cos(b)) * math.sin(a) + R * .42 * math.sin(b) * math.cos(a)) for b in np.linspace(0, 6.284, 10, endpoint=False)], p[1] - .002 * i, .004, pet, 0) for i, a in enumerate(np.radians((90, 18, 162, 234, 306)))]; ball(p[0], p[1] - .014, p[2] - .004, .011 * k, lip, (1, .8, 1.2), 10)
def flowerpot(x, y, z, r=.07, h=.13, c=(.40, .16, .08), tip=0, n=1):
    m = plaster(c, .85, .45, 7)
    with group((x, y, z), 0, 0) as e:
        if tip: e.rotation_euler = (math.radians(78), 0, math.radians(tip)); e.location = (x, y, z + r)
        [turn(0, 0, .035 * i, [(0, 0), (r * .66, 0), (r * .95, h * .78), (r * 1.06, h * .78), (r * 1.06, h), (r * .93, h), (r * .8, h * .8), (0, h * .7)], m, 24) for i in range(n)]
def fountain(x, y):
    """Lily pads all over the pool, green light from underneath, a bronze heron with nothing better to do."""
    st = plaster((.30, .33, .28), .55, .45, 5, .25); b = bronze(); R = 1.02; H = .47; s8 = lambda r: [(r * math.cos(a), r * math.sin(a) * .82) for a in np.radians(np.arange(22.5, 382.5, 45))]; mo = paper(T.mosaic('mosaic'), .3)
    def ring(r0, r1, z0, z1, m): a, c = s8(r0), s8(r1); co = [(x + p[0], y + p[1], z) for q, z in ((a, z0), (a, z1), (c, z1), (c, z0)) for p in q]; mesh(co, [[8 * i + j, 8 * i + (j + 1) % 8, 8 * (i + 1) + (j + 1) % 8, 8 * (i + 1) + j] for i in range(3) for j in range(8)], m, bevel=.008)
    ring(R + .18, .2, 0, .09, st); ring(R + .08, .2, .09, .16, st); ring(R, R - .13, .16, H - .06, st); ring(R + .06, R - .16, H - .06, H, st); O = s8(R + .003)
    for j in range(8): p, q = O[j], O[(j + 1) % 8]; mesh([(x + p[0], y + p[1], .19), (x + q[0], y + q[1], .19), (x + q[0], y + q[1], H - .08), (x + p[0], y + p[1], H - .08)], [[0, 1, 2, 3]], mo, uv=[(j / 4, 0), ((j + 1) / 4, 0), ((j + 1) / 4, 1), (j / 4, 1)])
    w = clean(material('pool', (.010, .055, .035), .03, spec=1.0)); W = s8(R - .13); 
    with lit('pool'): n, l, p = kit._nodes(w); p.inputs['Emission Color'].default_value = (.05, .62, .30, 1); p.inputs['Emission Strength'].default_value = .55; mesh([(x + a, y + c, H - .055) for a, c in W], [list(range(8))], w); [lamp((x + .62 * math.cos(a), y + .5 * math.sin(a), H + .05), 5, (.22, 1, .55), .12, .22, .55) for a in (-2.4, -.75, 1.57)]; [setattr(o, 'visible_glossy', False) for o in bpy.context.scene.objects if o.type == 'LIGHT' and o.lightgroup == 'pool']
    Rn = np.random.RandomState(5); lf = leaf((.055, .20, .06)); lf2 = leaf((.10, .20, .05))
    for i in range(30):
        a = Rn.uniform(0, 6.284); q = (R - .24) * (.42 + .56 * Rn.uniform() ** .6); r = Rn.uniform(.055, .115); t0 = Rn.uniform(0, 6.28); u, v = x + q * math.cos(a), y + q * .80 * math.sin(a); mesh([(u, v, H - .048 + .001 * (i % 5))] + [(u + r * math.cos(t0 + t), v + r * math.sin(t0 + t), H - .044 + .001 * (i % 5) + .005 * math.sin(3 * t)) for t in np.linspace(.22, 6.06, 22)], [[0, j + 1, j + 2] for j in range(21)], (lf, lf2)[i % 3 == 0], sharp=180)
    for i, (a, q) in enumerate(((-2.35, .66), (-1.25, .74), (-.42, .62))): lily(x + q * math.cos(a), y + q * .8 * math.sin(a), H - .03)
    turn(x, y, H - .06, [(0, 0), (.17, 0), (.15, .06), (.075, .12), (.06, .30), (.09, .37), (.13, .40), (0, .40)], st, 8, sharp=20); turn(x, y, H + .32, [(0, 0), (.10, 0), (.30, .06), (.44, .13), (.47, .17), (.45, .18), (.40, .13), (0, .10)], st, 40); [slab([(x + .47 * math.cos(a) + .001, H + .49)] * 0 or [(x + .46 * math.cos(a) - .02, H + .44), (x + .46 * math.cos(a) + .02, H + .44), (x + .46 * math.cos(a), H + .36)], y + .46 * math.sin(a), .02, st, .003) for a in np.linspace(math.pi + .3, 2 * math.pi - .3, 7)]
    with lit('pool'): turn(x, y, H + .455, [(0, 0), (.43, 0)], w, 36)
    z = H + .44; rod([(x - .02, y, z), (x - .02, y, z + .26)], .010, b, 8); rod([(x + .05, y - .01, z), (x + .035, y - .01, z + .13), (x + .02, y, z + .26)], .010, b, 8, 8); ball(x + .01, y, z + .33, .095, b, (1.45, .75, .85), 24); rod([(x + .10, y, z + .36), (x + .19, y, z + .47), (x + .12, y, z + .60), (x + .17, y, z + .72)], [.050, .030, .022, .024], b, 14, 24); ball(x + .19, y, z + .735, .034, b, (1.2, .8, .9), 16); rod([(x + .21, y, z + .735), (x + .36, y, z + .700)], [.014, .003], b, 8); rod([(x + .16, y, z + .755), (x + .08, y, z + .775), (x + .02, y, z + .75)], [.012, .006, .002], b, 8, 10); slab([(x - .13, z + .36), (x + .03, z + .40), (x + .02, z + .30), (x - .24, z + .24)], y - .068, .02, b, .006)
    ws = clean(material('spout', (.30, .62, .52), .05, spec=1)); ws.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value = .55
    for a in np.linspace(math.pi + .35, 2 * math.pi - .35, 6): rod([(x + .46 * math.cos(a), y + .46 * math.sin(a), H + .455), (x + .52 * math.cos(a), y + .52 * math.sin(a), H + .40), (x + .55 * math.cos(a), y + .55 * math.sin(a), H + .18), (x + .56 * math.cos(a), y + .56 * math.sin(a), H - .05)], [.010, .007, .005, .004], ws, 8, 16)
def lily(x, y, z, k=1.0):
    p = material('lily', (.72, .70, .62), .5)
    for r_, n, up, L in ((0, 9, .35, .085), (.3, 7, .8, .070), (.1, 5, 1.2, .05)):
        for i in range(n): a = r_ + 6.284 * i / n; d = np.array([math.cos(a) * math.cos(up), math.sin(a) * math.cos(up), math.sin(up)]); rod([np.array((x, y, z)), np.array((x, y, z)) + d * L * k * .55, np.array((x, y, z)) + d * L * k], [.004, .016 * k, .002], p, 8, 8)
    ball(x, y, z + .035 * k, .014 * k, material('lilyheart', (.80, .55, .06), .6), n=8)
def nightlily(x, y, z, h=1.3, n=5, seed=0, dx=-.4):
    """Trumpets that open at nine and shed yellow over everything underneath."""
    R = np.random.RandomState(seed); g = leaf((.045, .14, .045)); p = material('trumpet', (.74, .70, .56), .5); y_ = clean(material('anther', (.85, .52, .03), .8))
    for i in range(n):
        t = (i + .5) / n; hx = dx * (.3 + t) + R.uniform(-.06, .06); top = h * R.uniform(.78, 1.05); P = smoothline([(x + .05 * R.uniform(-1, 1), y, z), (x + hx * .25, y - .02, z + top * .55), (x + hx * .7, y - .06, z + top * .95), (x + hx, y - .10, z + top * .93)], 24); rod(P, [.012, .005], g, 8); [sheet([[P[k] + np.array([s * L * q * .9 - .0, -.03 * q, L * (.55 * q - .9 * q * q)]) + np.array([0, w, 0]) for w in (-.016 * math.sin(math.pi * min(1, q + .08)), 0, .016 * math.sin(math.pi * min(1, q + .08)))] for q in np.linspace(0, 1, 7)], g, .002, 1) for k, s, L in ((4, -1, .30), (7, 1, .28), (10, -1, .24), (13, 1, .20))]
        e = P[-1]; d = np.array([np.sign(dx) * .55, -.55, -.62]); d /= np.linalg.norm(d); u = np.cross(d, [0, 0, 1]); u /= np.linalg.norm(u); v = np.cross(u, d); co = []; N = 36
        for q, r in ((0, .010), (.05, .018), (.11, .034), (.15, .060), (.165, .088)): co += [e + d * (q - (.03 * (.5 - .5 * math.cos(6 * a)) if q > .14 else 0)) + (u * math.cos(a) + v * math.sin(a)) * r * (1 + (.22 * math.cos(6 * a) if q > .14 else 0)) for a in np.linspace(0, 6.284, N, endpoint=False)]
        mesh(co, [[a * N + j, a * N + (j + 1) % N, (a + 1) * N + (j + 1) % N, (a + 1) * N + j] for a in range(4) for j in range(N)], p, solid=.003, sharp=60); [(rod([e + d * .05, e + d * .17 + (u * math.cos(a) + v * math.sin(a)) * .028], .0025, g, 5), ball(*(e + d * .175 + (u * math.cos(a) + v * math.sin(a)) * .029), .009, y_, (1, 1, 1.4), 8)) for a in np.linspace(0, 6.284, 6)[:-1]]
def ironbench(x, y, state, w=1.5, d=.52):
    m = worn('benchpaint', (.10, .22, .18), .42, .3, (.12, .055, .02)); 
    for s in (-1, 1): X = x + s * w / 2; rod([(X, y - d / 2, 0), (X, y - d / 2 + .02, .43), (X, y + d / 2 - .06, .43), (X, y + d / 2 + .05, .95)], .022, m, 10, 24) if False else None; [rod(q, .021, m, 10) for q in ([(X, y - d / 2, 0), (X, y - d / 2, .64)], [(X, y + d / 2, 0), (X, y + d / 2, .45), (X, y + d / 2 + .10, 1.02)], [(X, y - d / 2 - .04, .64), (X, y + d / 2 + .04, .66)], [(X, y - d / 2, .42), (X, y + d / 2, .42)])]; rod([(X, y + .16 * math.cos(a) , .22 + .15 * math.sin(a)) for a in np.linspace(0, 6.284, 28)], .010, m, 8)
    [box(x, y - d / 2 + .035 + (d - .07) * i / 5, .425, w, .068, .024, m, .005) for i in range(6)]; rod([(x - w / 2, y + d / 2 + .10, 1.02), (x, y + d / 2 + .10, 1.12), (x + w / 2, y + d / 2 + .10, 1.02)], .020, m, 10, 24); rod([(x - w / 2, y + d / 2 + .02, .58), (x + w / 2, y + d / 2 + .02, .58)], .014, m, 8)
    for s in (-1, 0, 1): c = x + s * w * .32; [rod([(c, y + d / 2 + .025, .59), (c + .21 * math.sin(a), y + d / 2 + .08, .59 + .42 * math.cos(a) * (1 - .1 * abs(s)))], .009, m, 8) for a in np.radians((-54, -36, -18, 0, 18, 36, 54))]; rod([(c + .115 * math.sin(a), y + d / 2 + .05, .59 + .23 * math.cos(a)) for a in np.radians(np.linspace(-60, 60, 14))], .008, m, 8)
    kw = dict(empty=((), 1), occupied=(((.46, .15),), 1), pair=(((.30, .135), (.64, .135)), 1), unclear=((), .16), passed=((), 1))[state]; p = clean(paper(T.pollen('pollen-' + state, kw[0], kw[1], streak=state == 'unclear'), .95, alpha=True, spec=0)); z = .4505; mesh([(x - w / 2 + .02, y - d / 2 + .004, z), (x + w / 2 - .02, y - d / 2 + .004, z), (x + w / 2 - .02, y + d / 2 - .01, z), (x - w / 2 + .02, y + d / 2 - .01, z)], [[0, 1, 2, 3]], p, uv=[(0, 0), (1, 0), (1, 1), (0, 1)]).visible_shadow = False
    f = clean(paper(T.pollen('pollen-floor', (), .55 if state != 'unclear' else .1, seed=9), .95, alpha=True, spec=0)); mesh([(x - 1.0, y - 1.0, .006), (x + .95, y - 1.0, .006), (x + .95, y + .5, .006), (x - 1.0, y + .5, .006)], [[0, 1, 2, 3]], f, uv=[(0, 0), (1, 0), (1, 1), (0, 1)]).visible_shadow = False
def wateringcan(x, y, z=0, k=1.0, rot=0, c=(.10, .24, .20)):
    m = worn('can', c, .4, .4, (.13, .06, .025))
    with group((x, y, z), rot, 0, k): turn(0, 0, 0, [(0, 0), (.13, 0), (.13, .02), (.125, .24), (.13, .25), (.10, .27), (.05, .275), (0, .24)], m, 32); [turn(0, 0, q, [(.128, 0), (.134, .006), (.128, .012)], m, 32) for q in (.06, .19)]; rod([(-.11, 0, .06), (-.24, 0, .16), (-.36, 0, .36)], [.032, .020, .014], m, 14, 16); turn(-.37, 0, .375, [(0, -.0), (.016, 0), (.050, .035), (.048, .042), (0, .046)], brass(.3), 20, tilt=(0, -38)); rod([(.12, 0, .22), (.24, 0, .24), (.24, 0, .08), (.12, 0, .05)], .010, m, 8, 18); rod([(-.09, 0, .26), (0, 0, .38), (.09, 0, .26)], .010, m, 8, 14)
def decolantern(x, y, z, power=34, k=1.0, c=(1, .62, .26), circuit='lamp', dead=False):
    """A hanging lantern in stepped green and amber glass."""
    b = brass(.32); g = material('deadl', (.10, .11, .07), .2, spec=.7) if dead else glow((1, .60, .22), 5); rod([(x, y, z + .46 * k), (x, y, z + 3)], .007, b, 6); turn(x, y, z + .34 * k, [(0, 0), (.16 * k, 0), (.13 * k, .035 * k), (.08 * k, .05 * k), (.06 * k, .09 * k), (.018 * k, .12 * k), (0, .12 * k)], b, 6, sharp=20); a0 = 0
    with lit(circuit): turn(x, y, z + .06 * k, [(.085 * k, 0), (.115 * k, .10 * k), (.135 * k, .28 * k)], g, 6, sharp=20); not dead and lamp((x, y - .24 * k, z + .2 * k), power, c, .1, .5, .85)
    turn(x, y, z, [(0, 0), (.02 * k, 0), (.05 * k, .03 * k), (.095 * k, .05 * k), (.095 * k, .065 * k), (0, .065 * k)], b, 6, sharp=20); [rod([(x + .088 * k * math.cos(a), y + .088 * k * math.sin(a), z + .06 * k), (x + .118 * k * math.cos(a), y + .118 * k * math.sin(a), z + .16 * k), (x + .138 * k * math.cos(a), y + .138 * k * math.sin(a), z + .34 * k)], .006 * k, b, 6) for a in np.linspace(0, 6.284, 7)[:-1]]
def vine(P, n=16, seed=0, k=1.0):
    R = np.random.RandomState(seed); Q = smoothline(P, 40); g = leaf((.035, .11, .035)); rod(Q, .006 * k, g, 6); co, fv = [], []
    for i in range(n): p = Q[R.randint(2, 39)]; a = R.uniform(0, 6.28); L = R.uniform(.05, .10) * k; d = np.array([math.cos(a), -.35, -.4 + .5 * math.sin(a)]); d /= np.linalg.norm(d); s = np.cross(d, [0, 1, .3]); s /= np.linalg.norm(s); j = len(co); co += [p, p + d * L * .45 + s * L * .36, p + d * L, p + d * L * .45 - s * L * .36]; fv.append([j, j + 1, j + 2, j + 3])
    mesh(co, fv, g, sharp=180)
def conservatory(v):
    """Glasshouse. Verdigris iron and drowned green light. Showpiece: the heron fountain, lit from under the lily pads."""
    world((.05, .11, .12), .75); b = brass(.3); st = v['state']; ir = worn('verdigris', (.16, .30, .25), .5, .35, (.10, .055, .025)); br = plaster((.13, .15, .13), .8, .5, 6, .3)
    fl = chequer((.25, .275, .225), (.035, .080, .066), .36, .14, .95, 'glassfloor', 8, True); k = 4.0; g = T.garden(); mesh([[-k, .02, .72], [k, .02, .72], [k, .02, 4.6], [-k, .02, 4.6]], [[0, 1, 2, 3]], clean(paper(g, .5, emit=1.25)), uv=[(0, 0), (1, 0), (1, 1), (0, 1)]); mesh([[-k, -9.4, 0], [k, -9.4, 0], [k, .05, 0], [-k, .05, 0]], [[0, 1, 2, 3]], fl, uv=[(0, 0), (8, 0), (8, 9.4), (0, 9.4)])
    side = clean(paper(g, .5, emit=.55)); [mesh([[s * k, -9.4, .72], [s * k, .02, .72], [s * k, .02, 4.6], [s * k, -9.4, 4.6]], [[0, 1, 2, 3]], side, uv=[(0, 0), (1.1, 0), (1.1, 1), (0, 1)]) for s in (-1, 1)]; [box(s * (k - .06), -4.7, 0, .14, 9.4, .74, br, 0) for s in (-1, 1)]; box(0, -.07, 0, 8, .16, .70, br, .01); box(0, -.10, .70, 8, .24, .05, plaster((.36, .38, .32), .5, .4, 5), .012); mo = paper(T.mosaic('mosaic'), .3); mesh([[-k, -.155, .42], [k, -.155, .42], [k, -.155, .62], [-k, -.155, .62]], [[0, 1, 2, 3]], mo, uv=[(0, 0), (6, 0), (6, 1), (0, 1)])
    # iron: slender bars, stout ribs, a sunrise over the middle bay
    [box(-4 + .5 * i, -.03, .74, .030 if i % 4 else .085, .07, 3.9, ir, .006) for i in range(17)]; [box(0, -.03, 4.6 - q * 3.88 - .015, 8, .06, .028 if j not in (1,) else .06, ir, .005) for j, q in enumerate((.16, .37, .58, .79))]
    [rod([(4.0 * math.cos(a), y, 1.55 + 3.0 * math.sin(a)) for a in np.linspace(0, math.pi, 50)], .055, ir, 8) for y in (-.12, -1.7, -3.4)]; [rod([(4.0 * math.cos(a), -.12, 1.55 + 3.0 * math.sin(a)), (4.0 * math.cos(a), -9, 1.55 + 3.0 * math.sin(a))], .026, ir, 8) for a in np.radians((18, 36, 54, 126, 144, 162))]; [rod([(s * 3.9, y, 0), (s * 3.9, y, 1.6)], .06, ir, 8) for s in (-1, 1) for y in (-.12, -1.7, -3.4)]
    ax, az, ar = -.05, 2.05, 1.30; [rod([(ax + q * math.cos(a), -.09, az + q * math.sin(a)) for a in np.linspace(0, math.pi, 44)], w, m, 8) for q, w, m in ((ar, .045, ir), (ar * .97, .012, b), (ar * .62, .018, ir), (ar * .28, .022, b))]; [rod([(ax + ar * .28 * math.cos(a), -.09, az + ar * .28 * math.sin(a)), (ax + ar * math.cos(a), -.09, az + ar * math.sin(a))], .015, ir, 8) for a in np.linspace(0, math.pi, 12)]; box(ax, -.08, az - .04, ar * 2 + .16, .10, .07, ir, .010); [box(ax + s * ar, -.08, .74, .10, .12, az - .74, ir, .012) for s in (-1, 1)]
    moonlight((-3.6, 3.6, .9, 3.6), 120, (.34, .72, .80), (0, -3.6, 0), shaft=0, bolt_=6); shaft([(-1.0, 0, 3.2), (-.1, 0, 3.3), (.2, -2.6, 0), (-1.3, -2.0, 0)], (.36, .74, .80), .42); shaft([(1.2, 0, 3.4), (1.9, 0, 3.4), (2.3, -2.8, 0), (1.2, -2.2, 0)], (.36, .74, .80), .30); SKIES.append([(-4, 0, .8), (4, 0, .8), (4, 0, 4), (-4, 0, 4)])
    with spot('fountain'): fountain(-.05, -1.25)
    # potting bench on the left, orchids on their shelf over it
    w = wood((.17, .11, .065), 'x', .75, dark=.4); wz = wood((.15, .095, .055), 'z', .75, dark=.4); bx, by = -2.86, -.55; box(bx, by, .74, 1.72, .56, .05, w, .008); [box(bx + s * .78, by + q, 0, .07, .07, .74, wz, .006) for s in (-1, 1) for q in (-.22, .22)]; box(bx, by, .22, 1.6, .5, .035, w, .006); [box(bx + s * .82, by + .20, .78, .05, .05, .62, wz, .004) for s in (-1, 1)]; box(bx, by + .14, 1.36, 1.78, .26, .035, w, .006)
    with spot('count'): [orchid(bx - .735 + .245 * i, by + .10, 1.396, .98, i, ((.62, .08, .34), (.60, .20, .46), (.48, .05, .26))[i % 3]) for i in range(v['n'])]
    pane(bx + .70, by - .0, 1.275, .22, .085, paper(T.label('sing', 'Do not sing', (206, 196, 160), (40, 60, 40), 'to them', 340, 130), .8))
    with spot('potting'): [flowerpot(bx - .62 + q, by + p, .79, r, h, n=n) for q, p, r, h, n in ((0, -.08, .075, .14, 4), (.20, .04, .085, .15, 2), (.38, -.10, .06, .11, 5), (.58, .05, .08, .15, 1))]; flowerpot(bx + .02, by - .20, .79, .055, .10, tip=70)
    ball(bx + .42, by - .02, .80, .13, plaster((.05, .032, .02), .95, .5, 12, .5), (1.4, 1, .45), 20); rod([(bx + .34, by - .10, .86), (bx + .50, by - .16, .86)], .011, wood((.3, .12, .05), 'x'), 8); slab([(bx + .50, .845), (bx + .60, .84), (bx + .64, .858), (bx + .60, .874), (bx + .50, .872)], by - .165, .006, steel(), .001); [flowerpot(bx - .55 + .28 * i, by - .05, .255, .09, .16, n=1 + i % 3) for i in range(5)]; turn(bx + .66, by, .79, [(0, 0), (.07, 0), (.075, .16), (.07, .2), (0, .19)], cloth((.24, .19, .12), 'linen'), 20)
    [rod([(bx - .70 + .1 * i, by + .24, 1.33), (bx - .70 + .1 * i, by + .22, 1.10)], [.006, .010], m, 8) for i, m in enumerate((wood((.3, .15, .06), 'z'), steel(), wood((.22, .05, .04), 'z')))]
    # the bench, the lilies and the can
    with spot('bench'): ironbench(2.62, -1.02, st)
    if st == 'passed':
        with spot('bench2'): prints([(1.0, -3.4), (1.7, -2.6), (2.1, -1.9)], c=(.62, .44, .05), a=.6, z=.008); prints([(2.3, -1.9), (2.1, -2.7), (1.5, -3.6)], c=(.62, .44, .05), a=.6, z=.008)
    turn(3.62, -.60, 0, [(0, 0), (.22, 0), (.27, .30), (.29, .34), (.25, .34), (.24, .28), (0, .28)], plaster((.34, .15, .08), .8, .4, 6), 32); nightlily(3.60, -.60, .30, 1.42, 7, 3, -1.05); nightlily(3.66, -.52, .30, 1.0, 3, 6, .22)
    with spot('door'): wateringcan(1.36, -1.42, 0, .95, 14)
    broad(1.62, -1.02, 0, .62, 12, 5, (.03, .10, .035), .22); turn(1.62, -1.02, 0, [(0, 0), (.12, 0), (.16, .17), (0, .17)], plaster((.34, .15, .08), .8, .4, 6), 24)
    with spot('gerald'): snail(-1.72, -1.05)
    with spot('gnome'): gnome(-3.62, -1.75)
    with spot('fern'): palm(-3.78, -2.55, 0, 1.5, 13, 5, pot=plaster((.30, .13, .07), .8, .4, 6), c=(.03, .11, .045))
    palm(3.85, -2.7, 0, 1.35, 12, 8, pot=b, c=(.03, .12, .05)); broad(-1.55, -.42, 0, 1.35, 11, 9, (.028, .10, .04), .28); broad(1.55, -.40, 0, 1.15, 9, 10, (.028, .10, .04), .28); palm(.0, -.30, .0, 1.9, 13, 11, c=(.02, .08, .035)) if False else None; broad(-3.9, -.2, .4, 1.5, 9, 12, (.02, .08, .03), .26)
    with spot('lanternl'): decolantern(-2.45, -1.55, 2.32, 44, 1.05, circuit='lamp')
    with spot('lanternr'): decolantern(2.72, -1.55, 2.42, 40, 1.05, circuit='buzz')
    vine([(-3.4, -.2, 3.5), (-2.9, -.25, 3.0), (-2.6, -.2, 2.5), (-2.7, -.2, 2.0)], 34, 1); vine([(-4.0, -.3, 2.6), (-3.6, -.2, 3.2), (-2.4, -.15, 3.6), (-1.5, -.15, 3.7)], 50, 2, 1.1); vine([(4.0, -.3, 2.4), (3.5, -.2, 3.1), (2.6, -.15, 3.5), (1.4, -.15, 3.75)], 50, 3, 1.1); vine([(1.42, -.18, 3.7), (1.48, -.2, 3.0), (1.36, -.2, 2.5), (1.44, -.2, 2.1)], 30, 4); vine([(-1.45, -.2, .7), (-1.38, -.2, 1.4), (-1.5, -.2, 2.0), (-1.40, -.2, 2.6)], 36, 5)
    puddle(.95, -2.4, .7, .28, 2); puddle(-1.6, -2.6, .55, .22, 7); puddle(3.0, -2.6, .45, .2, 4); leaves(-.9, -2.5, 1.2, 26, 3); leaves(2.0, -2.8, 1.1, 22, 5); rubble(1.55, -.75, .3, 16, 3, (.10, .16, .13)); fills(75, 100); cobweb(-3.82, -.2, 1.33, .28, seed=2) ; cobweb(-2.0, -.42, 1.35, .3, True, seed=3); strand((-3.0, -.4, 1.9), (-2.4, -1.5, 2.6), .06); weather(.24, .62, .6, (.10, .13, .07))
def snail(x, y, z=0): m = plaster((.30, .20, .09), .4, .4, 9); ball(x, y, z + .032, .030, m, (1.1, .7, 1), 16); rod([(x - .05, y, z + .012), (x + .02, y, z + .014), (x + .055, y, z + .022), (x + .062, y, z + .045)], [.006, .014, .012, .009], paint((.34, .28, .18), .25), 10, 14); [rod([(x + .062, y + s * .006, z + .05), (x + .072, y + s * .012, z + .072)], .002, paint((.34, .28, .18), .25), 5) for s in (-1, 1)]; slab([(x - .16, .0), (x - .06, .0), (x - .06, .07), (x - .16, .07)], y + .02, .006, wood((.4, .28, .15), 'x'), .001); pane(x - .11, y + .015, .015, .09, .045, paper(T.label('gerald', 'Gerald', (206, 190, 150), (40, 30, 20), w=260, h=120), .8))
def gnome(x, y):
    """He has been fishing in the drain since 1911."""
    turn(x, y, 0, [(0, 0), (.09, 0), (.10, .05), (.095, .18), (.06, .26), (0, .27)], paint((.05, .12, .15), .5), 24); ball(x, y - .01, .32, .062, paint((.55, .33, .24), .6), n=18); ball(x, y - .045, .285, .055, paint((.52, .51, .47), .8), (1, .7, 1.25), 16); ball(x, y - .072, .325, .014, paint((.6, .24, .18), .5), n=10); turn(x, y, .35, [(.070, 0), (.066, .02), (.03, .11), (.0, .19)], paint((.34, .045, .035), .5), 24, tilt=(-6, 5)); rod([(x + .09, y - .06, .16), (x + .22, y - .16, .42)], .005, wood((.3, .2, .1), 'z'), 6); rod([(x + .22, y - .16, .42), (x + .225, y - .165, .03)], .001, paint((.6, .6, .55)), 4)
# ---------- boathouse ----------
def runabout(x, y, z, L=3.5, W=1.12):
    """A varnished mahogany speedboat, all chrome and swagger, going nowhere."""
    m = wood((.26, .075, .022), 'x', .10, spec=.8); dk = wood((.34, .12, .035), 'x', .12, spec=.8); c = steel(); n = 40; t = np.linspace(0, 1, n); half = lambda q: W / 2 * (1 - max(0, (q - .55) / .45) ** 2.3 * .97) * (1 - .10 * (1 - q) ** 3); top = lambda q: .50 + .17 * q ** 2.4 + .02 * (1 - q); X = lambda q: x - L / 2 + L * q
    for s in (-1, 1):
        rows = []
        for k, (w, h) in enumerate(((1.0, 1.0), (1.015, .72), (.97, .42), (.80, .14), (.45, -.02), (.0, -.10))): rows.append([(X(q) + (.22 * (1 - k / 5) if q > .9 else 0) * (q - .9) * 10 * (.35), y + s * half(q) * w, z + top(q) * h) for q in t])
        co = [p for r_ in rows for p in r_]; mesh(co, [[i * n + j, i * n + j + 1, (i + 1) * n + j + 1, (i + 1) * n + j] if s < 0 else [i * n + j + 1, i * n + j, (i + 1) * n + j, (i + 1) * n + j + 1] for i in range(5) for j in range(n - 1)], m, sub=1); rod([(X(q), y + s * half(q) * 1.012, z + top(q) - .002) for q in t], .014, c, 8); rod([(X(q), y + s * half(q) * 1.03, z + top(q) * .70) for q in t[:-1]], .008, c, 6)
    mesh([(X(0), y - half(0), z + top(0)), (X(0), y + half(0), z + top(0)), (X(0), y + half(0) * .8, z + .02), (X(0), y - half(0) * .8, z + .02)], [[0, 1, 2, 3]], m); D_ = lambda q0, q1, m_: mesh([(X(q), y + s * half(q), z + top(q) + (.045 * (1 - s * s * .0) * 0)) for q in np.linspace(q0, q1, 14) for s in (-1, -.5, 0, .5, 1)], [[i * 5 + j, i * 5 + j + 1, (i + 1) * 5 + j + 1, (i + 1) * 5 + j] for i in range(13) for j in range(4)], m_)
    [D_(a, b, dk) for a, b in ((0, .08), (.255, .30), (.53, .60), (.735, 1.0))]; [rod([(X(q), y + s * half(q) * k, z + top(q) + .003) for q in np.linspace(.74, .985, 12)], .0035, paint((.60, .48, .28), .3), 5) for s in (-1, 1) for k in (.2, .4, .6, .8)]; [box((X(a) + X(b)) / 2, y, z + .16, X(b) - X(a), W * .86, .02, paint((.03, .015, .01), .7), 0) for a, b in ((.08, .255), (.60, .735))]
    red = cloth((.26, .03, .035), 'leather'); [(box(X(q), y, z + .28, .16, W * .78, .17, red, .04), box(X(q) - .10, y, z + .34, .07, W * .80, .30, red, .03)) for q in (.155, .64)]
    slab([(X(.755), z + top(.75) + .0), (X(.735), z + top(.75) + .23), (X(.727), z + top(.75) + .23), (X(.747), z + top(.75))], y, W * .74, clean(material('screen', (.30, .42, .42), .04, spec=1)), .002, 'xz'); rod([(X(.755), y - W * .37, z + top(.75)), (X(.733), y - W * .37, z + top(.75) + .235), (X(.733), y + W * .37, z + top(.75) + .235), (X(.755), y + W * .37, z + top(.75))], .009, c, 8); rod([(X(.705) + .01 * math.cos(a), y - .16 + .13 * math.cos(a), z + .58 + .11 * math.sin(a)) for a in np.linspace(0, 6.284, 26)], .010, paint((.7, .66, .54), .2), 8)
    ball(X(.965), y, z + top(.96) + .035, .028, c, (1.8, 1, 1), 14); rod([(X(.985), y, z + top(.98)), (X(.985), y, z + top(.98) + .20)], .006, c, 6); slab([(X(.985), z + top(.98) + .10), (X(.985) - .15, z + top(.98) + .13), (X(.985), z + top(.98) + .19)], y, .003, cloth((.32, .04, .04), 'satin'), 0); pane(X(.40), y - half(.4) * 1.03, z + .19, .52, .13, paper(T.writing('patience', ['Patience II'], (74, 22, 8), (206, 168, 90), 620, 160, 'fell-italic', 104, 0, False), .25))
    return X, half, top
def enginebox(x, y, z, w=.78, d=.70, h=.30):
    s = worn('enginesteel', (.34, .37, .36), .34, .8, (.10, .075, .05)); b = brass(.3); box(x, y, z, w, d, h * .66, s, .012); box(x, y, z + h * .66, w + .05, d + .05, h * .16, s, .010); box(x, y, z + h * .80, w - .08, d - .06, h * .10, s, .010); [box(x + (i - 3.5) * .068, y - d / 2 - .006, z + .05, .030, .012, h * .40, paint((.01, .012, .012), .8), .002) for i in range(8)]; [ball(x + q * (w / 2 - .02), y - d / 2 - .028, z + h * .74, .011, b, n=8) for q in (-1, -.33, .33, 1)]; box(x, y - d / 2 - .04, z + h * .50, .11, .03, .13, b, .006); rod([(x - .035, y - d / 2 - .06, z + h * .58), (x, y - d / 2 - .075, z + h * .50), (x + .035, y - d / 2 - .06, z + h * .58)], .008, steel(), 8, 10); [rod([(x + q * .30 - .05, y, z + h * .90), (x + q * .30 - .05, y, z + h + .03), (x + q * .30 + .05, y, z + h + .03), (x + q * .30 + .05, y, z + h * .90)], .009, b, 8, 12) for q in (-1, 1)]; pane(x + .28, y - d / 2 - .0075, z + .06, .14, .07, paper(T.label('gale', 'Gale 40', (150, 110, 50), (30, 18, 8), w=280, h=140), .4, metal=.4))
def horseshoe(x, y, z, k=1.0, rot=0):
    r = worn('magred', (.34, .025, .02), .32, .35, (.12, .05, .03)); s = steel()
    with group((x, y, z), 0, 0, k) as e: e.rotation_euler = (0, math.radians(rot), 0); P = [(-.085, 0, -.17), (-.085, 0, 0)] + [(.085 * math.cos(a), 0, .085 * math.sin(a)) for a in np.linspace(math.pi, 0, 14)] + [(.085, 0, 0), (.085, 0, -.17)]; rod(P, .030, r, 14); [rod([(q, 0, -.17), (q, 0, -.225)], .0305, s, 14) for q in (-.085, .085)]; turn(0, 0, .10, [(.0, 0), (.022, 0), (.022, .05), (0, .05)], s, 12)
def padlock(x, y, z, shut=True):
    b = brass(.24); box(x, y, z, .075, .034, .070, b, .008); a0 = 0 if shut else 38; q = [(x - .024, y, z + .065), (x - .024, y, z + .105), (x, y, z + .130), (x + .024, y, z + .105), (x + .024, y, z + (.065 if shut else .082))]; q = q if shut else [(x - .024, y, z + .065), (x - .024, y, z + .125), (x - .045, y - .02, z + .152), (x - .068, y - .035, z + .128), (x - .070, y - .036, z + .10)]; rod(q, .0075, steel(), 8, 18); turn(x, y - .018, z + .034, [(0, 0), (.009, 0), (.009, .003), (0, .003)][::-1], paint((.01, .01, .01)), 10, axis='y')
def tacklerack(x, gone):
    """Rods, gaffs, a boathook and (usually) a salvage magnet on a pole, chained up because it costs money."""
    w = wood((.14, .09, .055), 'x', .6); ir = iron(); [box(x, -.05, z, 1.32, .07, .11, w, .008) for z in (.92, 2.12)]
    for i, (u, c, r) in enumerate(((-.56, (.30, .16, .06), .010), (-.44, (.05, .05, .055), .008), (-.31, (.34, .20, .08), .011))): rod([(x + u, -.13, .10), (x + u + .015, -.11, 2.85 + .1 * i)], [r * 1.5, r * .45], wood(c, 'z', .3), 8); rod([(x + u, -.135, .20), (x + u, -.132, .48)], .017, wood((.5, .34, .18), 'z', .8), 10); turn(x + u, -.17, .60, [(0, -.025), (.036, -.025), (.036, .025), (0, .025)], brass(.3), 18, axis='x'); [turn(x + u + .002 + .004 * k, -.145, .9 + .45 * k, [(.010, 0), (.013, .002), (.010, .004)], brass(.3), 10, axis='y') for k in range(5)]
    rod([(x - .16, -.12, .08), (x - .14, -.10, 2.46)], .017, wood((.22, .13, .07), 'z', .6), 10); rod([(x - .14, -.10, 2.44), (x - .14, -.11, 2.60)], .010, ir, 8); rod([(x - .14, -.11, 2.52), (x - .07, -.13, 2.55), (x - .06, -.13, 2.47)], .009, ir, 8, 10)
    rod([(x - .02, -.12, .06), (x + .01, -.10, 2.30)], .014, wood((.30, .19, .10), 'z', .6), 10); rod([(x + .01, -.10, 2.28), (x + .012, -.12, 2.42), (x + .08, -.12, 2.44), (x + .09, -.12, 2.34)], .008, steel(), 8, 14)
    m = material('net', (.30, .27, .17), .9); nx, nz = x + .16, 1.62; rod([(nx, -.13, .30), (nx, -.12, 1.42)], .012, wood((.2, .3, .28), 'z', .5), 8); rod([(nx + .15 * math.cos(a), -.13, nz + .20 * math.sin(a)) for a in np.linspace(0, 6.284, 30)], .008, ir, 8); [rod([(nx + .15 * math.cos(a), -.13, nz + .20 * math.sin(a)), (nx + .10 * math.cos(a + .5), -.20, nz - .08 + .12 * math.sin(a + .5)), (nx, -.22, nz - .30)], .0024, m, 5, 10) for a in np.linspace(0, 6.284, 17)[:-1]]; [rod([(nx + .15 * q * math.cos(a), -.13 - .08 * (1 - q) * 2, nz - .30 * (1 - q) + .20 * q * math.sin(a)) for a in np.linspace(0, 6.284, 20)], .0022, m, 5) for q in (.85, .65, .45, .25)]
    with spot('tackle'):
        u = x + .47; [box(u + q, -.09, z, .035, .05, .05, ir, .004) for z in (.98, 2.18) for q in (-.055, .055)]
        if not gone: rod([(u, -.12, .40), (u, -.11, 2.72)], .016, wood((.26, .17, .09), 'z', .5), 10); horseshoe(u, -.14, .36, 1.12, 0); chain((u - .10, -.13, 1.20), (u + .10, -.14, 1.18), .07); padlock(u + .02, -.175, 1.045, True)
        else: chain((u - .10, -.10, 1.24), (u - .06, -.13, .94), .02); padlock(u - .055, -.150, .84, False); [ball(u + .004, -.022, z, .012, paint((.02, .02, .022)), n=8) for z in (.5, 2.4)]
def chain(a, b, sag=.05, r=.013):
    a, b = np.array(a), np.array(b); n = max(4, int((np.linalg.norm(b - a) + sag) / .034)); P = [a + (b - a) * t - np.array([0, 0, sag * 4 * t * (1 - t)]) for t in np.linspace(0, 1, n)]; m = iron((.12, .125, .13), .35)
    for i, p in enumerate(P): d = (P[min(i + 1, n - 1)] - P[max(i - 1, 0)]); d /= np.linalg.norm(d); s = np.array([0, 1, 0]) if i % 2 else np.cross(d, [0, 1, 0]); rod([p + d * .020 * math.cos(q) + s * r * math.sin(q) for q in np.linspace(0, 6.284, 12)], .0038, m, 6)
def coil(x, y, r=.27, n=6, c=(.36, .26, .13), z=0):
    m = cloth(c, 'tweed'); 
    for k in range(n): rr = r * (1 - .035 * (k % 3)); rod([(x + (rr + .008 * math.sin(3 * a + k)) * math.cos(a), y + rr * math.sin(a), z + .025 + .040 * k + .008 * math.sin(2 * a + k)) for a in np.linspace(0, 6.284, 44)], .023, m, 10)
    rod([(x + r, y, z + .06), (x + r * 1.5, y - .10, z + .024), (x + r * 1.9, y - .32, z + .022), (x + r * 1.5, y - .52, z + .022)], .022, m, 10, 26)
def lobsterpots(x, y, n):
    """Tar-black hoops, pale slats and one bright float each, so that they can be counted from across the room."""
    P = [(-.50, 0, 0), (0, 0, 0), (.50, 0, 0), (-.25, 0, .315), (.25, 0, .315), (0, 0, .63)]; C = ((.55, .06, .03), (.60, .42, .05), (.05, .30, .34), (.58, .55, .46), (.05, .16, .05), (.55, .20, .03)); R = np.random.RandomState(6)
    for i in range(n):
        dx, dy, z = P[i]; w, d, h = .465, .36, .30; wl = wood((.27, .19, .115), 'x', .75); hp = wood((.10, .055, .03), 'x', .7)
        with group((x + dx, y + dy, z), R.uniform(-5, 5)):
            box(0, 0, 0, w, d, .028, wl, .004); A = lambda q: [(q, d / 2 * math.cos(a), .026 + (h - .03) * math.sin(a) ** .8) for a in np.linspace(0, math.pi, 20)]; [rod(A(q), .015, hp, 8) for q in (-w / 2 + .03, 0, w / 2 - .03)]; box(0, 0, .028, w - .06, d - .08, .01, paint((.008, .010, .010), .9), 0)
            for a in np.linspace(.28, math.pi - .28, 8): box(0, d / 2 * 1.03 * math.cos(a), .020 + (h - .02) * math.sin(a) ** .8, w, .030, .010, wl, .002, 0, 0 if abs(a - 1.57) < .5 else (60 if a > 1.57 else -60))
            net = material('potnet', (.05, .10, .085), .9); [rod([(-w / 2 + .02, d / 2 * q, .03), (-w / 2 + .02, d / 2 * q * .7, .03 + (h - .05) * (1 - q * q) ** .5)], .0025, net, 5) for q in np.linspace(-.9, .9, 7)]; box(0, .02, .03, w - .07, d * .55, h * .62, clean(material('inside', (.010, .013, .013), .95, spec=0)), .03)
            fx = -.10 + .07 * (i % 3); ball(fx, -d / 2 - .05, .098, .052, paint(C[i], .35), (1, 1, 1.25), 18); rod([(fx, -d / 2 - .05, .175), (fx + .03, -d / 2 - .02, .22), (.05, -d / 2 + .06, .27)], .006, cloth((.34, .27, .15), 'tweed'), 6, 10)
def workbench(x, y, w=1.62, d=.60, h=.88):
    m = wood((.20, .13, .075), 'x', .65, dark=.4); z = wood((.17, .11, .06), 'z', .7, dark=.4); box(x, y, h - .07, w, d, .07, m, .008); [box(x + s * (w / 2 - .07), y + q, 0, .10, .10, h - .07, z, .008) for s in (-1, 1) for q in (-.22, .22)]; box(x, y, .20, w - .1, d - .08, .035, m, .006); box(x, y - d / 2 + .03, h - .20, w - .22, .03, .13, m, .005); v_ = iron((.05, .08, .085), .4); box(x - w / 2 + .20, y - d / 2 - .03, h - .02, .16, .12, .13, v_, .012); box(x - w / 2 + .20, y - d / 2 - .13, h - .02, .16, .05, .13, v_, .012); rod([(x - w / 2 + .20, y - d / 2 - .24, h - .05), (x - w / 2 + .20, y - d / 2 - .0, h - .05)], .014, steel(), 10); rod([(x - w / 2 + .12, y - d / 2 - .23, h - .07), (x - w / 2 + .28, y - d / 2 - .23, h - .03)], .007, steel(), 8)
def duck(x, y, z, k=1.0): m = wood((.42, .27, .13), 'x', .7); ball(x, y, z + .055 * k, .062 * k, m, (1.6, .85, .85), 20); ball(x + .085 * k, y, z + .135 * k, .038 * k, m, (1.1, .9, 1), 16); rod([(x + .06 * k, y, z + .06 * k), (x + .08 * k, y, z + .13 * k)], .028 * k, m, 12); box(x + .13 * k, y, z + .120 * k, .05 * k, .028 * k, .014 * k, m, .003); [rod([(x - .16 * k + .05 * i, y - .10 * k, z + .004), (x - .14 * k + .05 * i, y - .085 * k, z + .016), (x - .12 * k + .05 * i, y - .10 * k, z + .006)], .004, wood((.55, .38, .2), 'x'), 5, 8) for i in range(4)]
def fusepanel(x, z, opened=False):
    g = worn('panel', (.13, .19, .185), .4, .45, (.11, .06, .03)); b = brass(.28); k = paint((.012, .012, .012), .3); s8 = [(x - .30, z), (x + .30, z), (x + .30, z + .70), (x + .22, z + .78), (x + .14, z + .78), (x + .10, z + .84), (x - .10, z + .84), (x - .14, z + .78), (x - .22, z + .78), (x - .30, z + .70)]; slab(s8, -.07, .13, g, .010); hollow([(x + (a - x) * .95, z + .42 + (c - z - .42) * .95) for a, c in s8], [(x + (a - x) * .90, z + .42 + (c - z - .42) * .92) for a, c in s8], -.14, .012, b, .002)
    for i, (n, a) in enumerate((('VOLTS', 2.2), ('AMPS', .9))): u = x - .12 + .24 * i; turn(u, -.14, z + .60, [(0, 0), (.080, 0), (.085, -.012), (.072, -.016), (0, -.010)], b, 30, axis='y'); turn(u, -.152, z + .60, [(0, 0), (.070, 0)], paint((.60, .55, .40), .4), 30, axis='y'); [rod([(u + .055 * math.cos(t), -.154, z + .60 + .055 * math.sin(t)), (u + .066 * math.cos(t), -.154, z + .60 + .066 * math.sin(t))], .0022, k, 4) for t in np.linspace(.4, 2.74, 9)]; rod([(u, -.155, z + .59), (u + .056 * math.cos(a), -.155, z + .59 + .056 * math.sin(a))], .0028, paint((.4, .02, .02)), 5)
    [(box(x - .16 + .16 * i, -.145, z + .27, .07, .03, .16, k, .006), rod([(x - .16 + .16 * i, -.16, z + .35), (x - .16 + .16 * i, -.23, z + (.41 if i != 1 else .30))], .010, b, 8), ball(x - .16 + .16 * i, -.24, z + (.42 if i != 1 else .29), .018, paint((.30, .02, .02), .2), n=10)) for i in range(3)]; pane(x, -.142, z + .12, .34, .09, paper(T.label('danger', 'Mind your fingers', (170, 130, 46), (30, 14, 8), w=560, h=150), .5)); [rod([(x + q, -.06, z + .84), (x + q, -.05, z + 2.4)], .011, k, 8) for q in (-.05, .0, .05)]; rod([(x - .2, -.06, z), (x - .22, -.05, z - .4), (x - .5, -.05, z - .55), (x - 1.2, -.04, z - .55)], .010, k, 8, 24)
    with lit('buzz'): ball(x, -.155, z + .74, .022, glow((1, .12, .05), 10), n=12)
def barebulb(x, y, z, power=40, circuit='buzz', drop=1.6):
    k = paint((.015, .015, .015), .5); rod([(x, y, z + .10), (x + .01, y, z + drop)], .006, k, 6); turn(x, y, z + .045, [(0, 0), (.020, 0), (.022, .05), (.012, .07), (0, .07)], brass(.4), 14); turn(x, y, z + .075, [(.03, .05), (.15, -.0), (.155, -.004), (.15, -.006), (.02, .045)], worn('tinshade', (.05, .10, .09), .35, .4), 28)
    with lit(circuit): ball(x, y, z + .010, .040, glow((1, .72, .38), 30), (1, 1, 1.2), 16); lamp((x, y - .06, z - .03), power, (1, .64, .32), .05, .55, .85)
def anchor(x, y, z, k=1.0, rot=12):
    i = worn('anchor', (.10, .11, .115), .55, .6, (.14, .06, .025))
    with group((x, y, z), 0, 0, k) as e: e.rotation_euler = (math.radians(-6), math.radians(rot), 0); rod([(0, 0, .05), (0, 0, .88)], [.036, .026], i, 12); rod([(-.26, 0, .74), (.26, 0, .74)], .020, i, 10); [ball(s * .27, 0, .74, .034, i, n=12) for s in (-1, 1)]; rod([(.055 * math.cos(a), 0, .94 + .055 * math.sin(a)) for a in np.linspace(0, 6.284, 22)], .014, i, 8); rod([(-.36, 0, .28), (-.24, 0, .09), (0, 0, .02), (.24, 0, .09), (.36, 0, .28)], [.016, .034, .040, .034, .016], i, 12, 26); [slab([(s * .36, .36), (s * .44, .22), (s * .27, .20)], 0, .04, i, .006) for s in (-1, 1)]
def boathouse(v):
    """Boathouse. Weathered blue boards and black water. Showpiece: the mahogany speedboat, with the lighthouse sweeping the room behind it."""
    world((.05, .08, .11), .55); b = brass(.3); st = v['state']; ow, o0, o1 = 2.05, .02, 2.86; pl = T.planks('boatwall', (58, 78, 88), 8, 4.6, .21, 15, damp=((-2.6, .8, 2.2), (2.5, 1.0, 1.6), (3.8, .7, 3.0)), paintc=(52, 88, 98)); wl = oldwall(pl, rough=.7, spec=.3, bump=.6); tb = wood((.13, .11, .095), 'x', .7, dark=.4); tz = wood((.13, .11, .095), 'z', .7, dark=.4)
    # the wall, with the sea door cut out of it
    O = [(-ow, -.8), (-ow, 2.36), (-1.55, 2.36), (-1.55, 2.72), (-1.0, 2.72), (-1.0, 3.0), (1.0, 3.0), (1.0, 2.72), (1.55, 2.72), (1.55, 2.36), (ow, 2.36), (ow, -.8)]; X = lambda p: (p[0], 0, p[1]); co, fv, uv = [], [], []
    for a, c, e, f in ((-4, -ow, -.8, 4.6), (ow, 4, -.8, 4.6), (-ow, -1.55, 2.36, 4.6), (1.55, ow, 2.36, 4.6), (-1.55, -1.0, 2.72, 4.6), (1.0, 1.55, 2.72, 4.6), (-1.0, 1.0, 3.0, 4.6)): j = len(co); co += [(a, 0, e), (c, 0, e), (c, 0, f), (a, 0, f)]; uv += [((x_ + 4), max(0, z_)) for x_, z_ in ((a, e), (c, e), (c, f), (a, f))]; fv.append([j, j + 1, j + 2, j + 3])
    mesh(co, fv, wl, uv=uv); [mesh([[s * 4, -9.4, -.8], [s * 4, 0, -.8], [s * 4, 0, 4.6], [s * 4, -9.4, 4.6]], [[0, 1, 2, 3]], paper(pl, .75, rep=(1 / 8, 1 / 4.6), tint=(.6, .62, .64), spec=.2), uv=[(0, 0), (9.4, 0), (9.4, 4.6), (0, 4.6)]) for s in (-1, 1)]
    for p, q in zip(O[:-1], O[1:]): h = abs(p[1] - q[1]) > .01; box((p[0] + q[0]) / 2, -.03, min(p[1], q[1]) - (0 if h else .06), .13 if h else abs(p[0] - q[0]) + .13, .24, abs(p[1] - q[1]) + .06 if h else .13, tz if h else tb, .010)
    sunburst(0, 3.05, .46, b, -.10, 13, 8, 172, .24); [box(s * 2.55, -.05, 2.60 - .0, .012, .012, 1.4, b, 0) for s in (-1, 1)]
    sv = T.seaview(); m = clean(paper(sv, .5, emit=.88)); W, H = 5.6, 4.375; zc = 1.10; mesh([[-W / 2, 1.2, zc - H * .52 + .0], [W / 2, 1.2, zc - H * .52], [W / 2, 1.2, zc + H * .48], [-W / 2, 1.2, zc + H * .48]], [[0, 1, 2, 3]], m, uv=[(0, 0), (1, 0), (1, 1), (0, 1)]); SKIES.append([(-ow, 0, -.1), (ow, 0, -.1), (ow, 0, 2.36), (1, 0, 3.0), (-1, 0, 3.0), (-ow, 0, 2.36)])
    water = clean(material('sea', (.006, .022, .028), .045, spec=1.0)); n, l, p = kit._nodes(water); tc = n.new('ShaderNodeTexCoord'); mp = n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1.0, 3.2, 1); a = n.new('ShaderNodeTexNoise'); a.inputs['Scale'].default_value = 1.9; a.inputs['Detail'].default_value = 4; l.new(tc.outputs['Object'], mp.inputs[0]); l.new(mp.outputs[0], a.inputs['Vector']); u = n.new('ShaderNodeBump'); u.inputs['Strength'].default_value = .55; u.inputs['Distance'].default_value = .10; l.new(a.outputs['Fac'], u.inputs['Height']); l.new(u.outputs[0], p.inputs['Normal']); mesh([[-2.6, -2.2, -.20], [2.6, -2.2, -.20], [2.6, 1.2, -.20], [-2.6, 1.2, -.20]], [[0, 1, 2, 3]], water)
    fl = rot90(floorboards((.105, .098, .092), .24, .16, 13, 'boatfloor', .95)); E = -1.96; [mesh([[a, c, 0], [e, c, 0], [e, d, 0], [a, d, 0]], [[0, 1, 2, 3]], fl, uv=[(a + 4, c + 9.4), (e + 4, c + 9.4), (e + 4, d + 9.4), (a + 4, d + 9.4)]) for a, e, c, d in ((-4, 4, -9.4, E), (-4, -2.22, E, 0), (2.22, 4, E, 0))]
    box(0, E, -.16, 4.44, .10, .165, tb, .010); [box(s * 2.22, E / 2, -.16, .10, -E, .165, wood((.13, .11, .095), 'y', .7, dark=.4), .010) for s in (-1, 1)]; [mesh([[s * 2.24, E, -.8], [s * 2.24, 0, -.8], [s * 2.24, 0, 0], [s * 2.24, E, 0]], [[0, 1, 2, 3]], paint((.02, .03, .03), .6)) for s in (-1, 1)]; [turn(q, E - .10, 0, [(0, 0), (.075, 0), (.06, .04), (.05, .15), (.085, .19), (.085, .22), (0, .24)], iron((.06, .065, .07), .4), 18) for q in (-1.55, 1.02)]
    X_, hf, tp = runabout(.12, -1.02, -.30); 
    with spot('engine'): enginebox(X_(.415), -1.02, -.30 + .47, .72, .74, .34)
    rod([(-1.55, E - .10, .16), (-1.5, -1.75, .06), (-1.42, -1.45, .20)], .014, cloth((.36, .26, .13), 'tweed'), 8, 14); rod([(1.02, E - .10, .16), (1.1, -1.75, .02), (1.42, -1.35, .28)], .014, cloth((.36, .26, .13), 'tweed'), 8, 14); [(ball(q, -1.62, -.02, .085, cloth((.40, .36, .26), 'linen'), (1, 1, 1.5), 16), rod([(q, -1.62, .1), (q, -1.58, .22)], .008, cloth((.36, .26, .13), 'tweed'), 6)) for q in (-.9, .62)]
    # left: tackle
    tacklerack(-3.18, v['gone'])
    with spot('floats'): [(ball(-2.42 + .10 * i, -.12, 2.40 - .16 * i, .085, clean(material('float', c, .06, spec=.9)), n=20), rod([(-2.42 + .10 * i, -.12, 2.48 - .16 * i), (-2.38, -.05, 2.95)], .004, cloth((.34, .27, .15), 'tweed'), 5)) for i, c in enumerate(((.03, .16, .11), (.16, .07, .02), (.03, .10, .14)))]
    with spot('anchor'): anchor(-3.60, -.95, 0, 1.0, 14)
    with spot('rope'): coil(-2.35, -2.75, .25, 6)
    coil(-3.42, -1.75, .20, 4, (.22, .24, .22)); crate(-3.30, -2.45, 0, .62, .46, .36, (.15, .11, .075), -8); bucket(-3.36, -2.45, .375, .11, .19, water=False)
    # the crate, its lantern, the tide post
    cx, cy = 1.38, -2.32; crate(cx, cy, 0, .50, .42, .46, (.16, .10, .055), 4)
    with spot('crate'):
        if st != 'empty': stormlantern(cx - .10, cy - .02, .475, .95, False, meter=True)
        if st == 'pair': stormlantern(cx + .13, cy + .07, .475, .95, False, meter=True)
        gx, gy = 1.78, -1.93; box(gx, gy, 0, .15, .12, 1.52, tz, .010); pane(gx, gy - .063, .06, .12, 1.38, paper(T.gauge(), .6)); box(gx, gy, 1.52, .19, .16, .04, tb, .008)
        if st == 'empty': [rod([(gx + .078 * s + .01 * i, gy - .064, .26 - .01 * i), (gx + .078 * s + .015, gy - .07, .16 - .02 * i), (gx + .078 * s + .005 * i, gy - .066, .05)], .007, leaf((.03, .075, .03)), 6, 10) for s in (-1, 1) for i in range(3)]; rod([(gx - .08, gy - .066, .285), (gx + .08, gy - .066, .285)], .006, paint((.5, .52, .44), .8), 6)
    box(cx - .12, cy - .12, .001, .001, .001, .001, tb, 0); bottle(cx + .19, cy - .13, .475, .19, .028, (.03, .09, .05))
    if st == 'empty': puddle(.4, -2.75, 1.5, .42, 9); puddle(-1.2, -2.5, .9, .3, 8); [rod([(q, w_, .008), (q + .12, w_ - .05, .012), (q + .22, w_ + .03, .008)], .010, leaf((.03, .075, .03)), 6, 12) for q, w_ in ((-.5, -2.6), (.8, -2.85), (1.3, -2.55), (-1.4, -2.9))]
    if st == 'passed': prints([(.2, -4.2), (.75, -3.4), (1.15, -2.85)], c=(.02, .03, .035), a=.6, z=.006)
    # right: the bench, the fuse panel, the pots
    with spot('bench'): workbench(3.10, -.40)
    wx, wz_ = 3.10, .885; duck(3.18, -.52, wz_, 1.1); [turn(3.46 + .13 * i, -.36, wz_, [(0, 0), (.05, 0), (.05, .12), (.054, .125), (.054, .14), (0, .14)], worn('vtin' + str(i), c, .4, .5), 22) for i, c in enumerate(((.32, .17, .05), (.06, .16, .17), (.26, .05, .04)))]; box(3.44, -.60, wz_, .15, .08, .04, paint((.36, .20, .10), .95), .003, 12); rod([(3.55, -.36, wz_ + .14), (3.60, -.34, wz_ + .30)], .007, wood((.3, .06, .04), 'z'), 8); box(2.96, -.62, wz_, .26, .05, .012, steel(), .002, 20); [crate(2.86, -.44, .235, .40, .34, .26, (.14, .09, .055)), turn(3.36, -.46, .235, [(0, 0), (.10, 0), (.10, .22), (.105, .23), (0, .24)], worn('oil', (.18, .035, .025), .4, .5), 24)]
    with spot('fuse'): fusepanel(3.16, 1.50, v['open'] == 'fuse')
    with spot('bulb'): barebulb(2.62, -.95, 2.36, 52)
    with spot('ring'): lifering(-2.62, 1.42) if False else lifering(3.72, 2.02) if False else None
    with spot('count'): lobsterpots(2.11, -3.42, v['n'])
    with spot('lantern'): decolantern(-2.62, -1.70, 2.34, 46, 1.0)
    [box(0, y, 3.55, 8, .16, .20, tb, .012) for y in (-.6, -2.2)]; [rod([(s * 1.2, -1.4, 3.6), (s * 1.2, -1.4, 3.42)], .01, iron(), 6) for s in (-1, 1)]; [slab([(-1.7 + .0, 3.44 + .10 * i), (1.75, 3.42 + .10 * i), (1.75, 3.45 + .10 * i), (-1.7, 3.47 + .10 * i)], -1.3 - .2 * i, .07, wood((.24, .15, .08), 'x', .6), .01) for i in range(2)]
    with spot('gull'): stuffedgull(1.78, -1.93, 1.56)
    moonlight((-ow, ow, .1, 2.6), 90, (.36, .68, .86), (-.4, -4.2, 0), y=-.05, shaft=.42, land=[(-2.4, -3.0, 0), (1.0, -4.2, 0)], bolt_=12)
    with lit('beam'): o = light('SPOT', (1.75, 3.0, 2.05), (-.9, -4.6, .6), 5200, (1, .90, .66), .12, 58, blend=.6); shaft([(1.55, 0, 1.92), (1.62, 0, 1.72), (-1.2, -4.6, .1), (-3.4, -4.4, 1.3)], (1, .90, .64), .46); GLOW.append(((1.62, 0, 1.80), (1, .93, .72), 1.3, .85, 'beam'))
    puddle(-.7, -3.6, .8, .26, 3); puddle(1.4, -3.9, .5, .2, 5); puddle(-2.6, -3.4, .4, .16, 6); fills(60, 85); cobweb(-3.98, -.02, 3.7, .9, seed=1); cobweb(3.98, -.02, 3.7, .8, True, seed=2); cobweb(-2.14, -.10, 2.34, .4, True, seed=3); cobweb(2.72, -.18, .80, .22, seed=4); strand((-2.6, -1.7, 2.9), (-3.4, -.2, 3.2), .1); weather(.35, .45, .55, (.16, .18, .17))
def stuffedgull(x, y, z):
    """A live one, in fact. It has been watching all evening."""
    w = paint((.62, .62, .58), .6); g = paint((.26, .29, .31), .6); ball(x, y, z + .135, .072, w, (1.55, .85, .95), 22); ball(x - .02, y, z + .160, .068, g, (1.65, .92, .72), 20); rod([(x + .06, y, z + .16), (x + .095, y, z + .23)], [.048, .036], w, 14); ball(x + .105, y, z + .245, .040, w, (1.1, .95, 1), 16); rod([(x + .135, y, z + .242), (x + .195, y, z + .230)], [.013, .005], paint((.62, .36, .05), .4), 8); ball(x + .118, y - .036, z + .252, .007, paint((.01, .01, .01), .05), n=8); rod([(x - .10, y, z + .15), (x - .21, y, z + .125)], [.030, .008], paint((.03, .032, .035), .6), 8); [rod([(x + .01 + s * .02, y - .01, z + .08), (x + .01 + s * .02, y - .01, z)], .005, paint((.55, .28, .06), .5), 6) for s in (-1, 1)]
def lifering(x, z, r=.24): t = np.linspace(0, 6.284, 40); rod([(x + r * math.cos(a), -.08, z + r * math.sin(a)) for a in t], .055, paint((.60, .57, .48), .5), 14); [rod([(x + r * math.cos(a), -.08, z + r * math.sin(a)) for a in np.linspace(q - .24, q + .24, 8)], .058, paint((.36, .04, .035), .5), 14) for q in (.785, 2.356, 3.927, 5.498)]
# ---------- the title ----------
def title(v):
    """Gullwick House on its cliff. Showpiece: the tower's great stair window, three floors of amber glass under a stepped crown."""
    kit.horizon(610., 1.0); world((.05, .10, .14), .42); R = np.random.RandomState(4); b = brass(.3); st = paper(T.masonry(), .8, rep=(1 / 16, 1 / 16), spec=.3, bump=.4); trim = plaster((.30, .33, .30), .7, .5, .6, .3); slate = worn('slate', (.050, .068, .078), .35, .15, (.03, .05, .035)); lead = worn('verd', (.13, .30, .25), .5, .4, (.05, .09, .07)); dk = paint((.018, .026, .028), .4); fr = paint((.035, .06, .06), .4)
    s = 12.86; y = 110; Z = lambda py: 1.0 - (py - 610) / s; X = lambda px: (px - 800) / s; mesh([[X(-30), y, Z(910)], [X(1630), y, Z(910)], [X(1630), y, Z(-24)], [X(-30), y, Z(-24)]], [[0, 1, 2, 3]], clean(paper(T.storm(), .5, emit=1.0)), uv=[(0, 0), (1, 0), (1, 1), (0, 1)]); SKIES.append([(X(0), y, Z(620)), (X(1600), y, Z(620)), (X(1600), y, Z(0)), (X(0), y, Z(0))])
    # ground: a near cliff we stand on, and a headland beyond the cove
    hm = paper(T.heath(), .9, rep=(1 / 9, 1 / 9), spec=.15, bump=.5); rock = plaster((.085, .098, .098), .7, .6, .8, .6); ys = np.array([-6, -4.6, -3.7, -2.5, -1, 1, 3.5, 7, 12, 18, 25, 32, 40.]); xs = np.array([-1.5, -1.25, -.95, -1.10, -1.05, -1.25, -1.15, -1.75, -1.9, -2.7, -2.75, -3.6, -3.2]); ny = 90; yy = np.concatenate([np.linspace(-6, 5, 50), np.linspace(5.4, 40, ny - 50)]); xe = np.interp(yy, ys, xs) + np.array([R.uniform(-1, 1) for _ in yy]) * .012 * (yy + 9); nx = 60; bump_ = T.noise(ny, nx, 14, 5, 5)
    G = [[[xe[i] + (34 - xe[i]) * (j / (nx - 1)) ** 1.9, yy[i], (bump_[i, j] - .5) * .10 * (1 if j else 0) - (.05 if j == 0 else 0)] for j in range(nx)] for i in range(ny)]; mesh([p for g_ in G for p in g_], [[i * nx + j, i * nx + j + 1, (i + 1) * nx + j + 1, (i + 1) * nx + j] for i in range(ny - 1) for j in range(nx - 1)], hm, uv=[(p[0], p[1]) for g_ in G for p in g_], sharp=180)
    nz = 26; N = T.noise(nz, ny, 7, 6, 4); C_ = [[[xe[i] - .10 * j ** .7 - (N[j, i] - .4) * (.10 + .05 * j) * (1 if j else 0) * (yy[i] + 10) * .14, yy[i], -.05 - .34 * j * (1 + .03 * j)] for i in range(ny)] for j in range(nz)]; mesh([p for g_ in C_ for p in g_], [[j * ny + i, (j + 1) * ny + i, (j + 1) * ny + i + 1, j * ny + i + 1] for j in range(nz - 1) for i in range(ny - 1)], rock, sharp=25)
    hx = np.linspace(-13.8, 4, 80); ed = 46 + 2.2 * np.sin(hx * .9) + np.array([R.uniform(-.6, .6) for _ in hx]) + np.clip(-11.8 - hx, 0, 9) * 5; top = lambda x: .30 + .35 * math.sin(x * .55 + 1) - max(0, -11.6 - x) * 1.2; N = T.noise(30, 80, 7, 9, 4); F_ = [[[x, e - .05 * j - (N[j, i] - .4) * .30 * j ** .8 * (j > 0), top(x) - .36 * j] for i, (x, e) in enumerate(zip(hx, ed))] for j in range(30)]; mesh([p for g_ in F_ for p in g_], [[j * 80 + i, (j + 1) * 80 + i, (j + 1) * 80 + i + 1, j * 80 + i + 1] for j in range(29) for i in range(79)], rock, sharp=25); mesh([p for x, e in zip(hx, ed) for p in ((x, e, top(x)), (x, 80, top(x)))], [[2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1] for i in range(79)], hm, uv=[p for x, e in zip(hx, ed) for p in ((x, e), (x, 80))]); surf = clean(material('surf', (.55, .66, .66), .7)); [ball(-13 + .34 * i + R.uniform(-.2, .2), 44.6 + R.uniform(-.8, .6), -8.9 + R.uniform(-.2, .5), R.uniform(.25, .75), surf, (1.6, 1, .5), 10) for i in range(30)]
    [ball(px_, py_, z_, r_, rock, (1.3, 1, .9), 8) for px_, py_, z_, r_ in ((-12.6, 41, -8.6, 1.0), (-11.2, 40, -8.8, .8), (-13.8, 43, -8.6, 1.3), (-9.9, 41, -8.9, .9))]
    # the lighthouse
    lx, ly = -9.5, 56.; m0 = plaster((.52, .53, .48), .6, .4, .5); red = plaster((.30, .040, .038), .6, .4, .5); H = 11.2; rr = lambda q: 1.42 - .52 * q ** .8
    for i in range(6): q0, q1 = i / 6, (i + 1) / 6; turn(lx, ly, .2, [(rr(q0), H * .82 * q0), (rr(q1), H * .82 * q1)], (m0, red)[i % 2], 32)
    turn(lx, ly, .2 + H * .82, [(0, 0), (1.35, 0), (1.35, .14), (1.0, .2), (0, .2)], dk, 32); [rod([(lx + 1.28 * math.cos(a), ly + 1.28 * math.sin(a), H * .82 + .4), (lx + 1.28 * math.cos(a), ly + 1.28 * math.sin(a), H * .82 + 1.05)], .025, dk, 5) for a in np.linspace(0, 6.284, 17)]; turn(lx, ly, .2 + H * .82 + .84, [(1.26, 0), (1.30, .04), (1.26, .06)], dk, 32); turn(lx, ly, .2 + H * .82 + 1.55, [(0, .75), (.12, .72), (.30, .42), (.95, .05), (1.0, 0), (0, 0)], red, 24); lz = .2 + H * .82 + .9; [rod([(lx + .82 * math.cos(a), ly + .82 * math.sin(a), lz - .75), (lx + .82 * math.cos(a), ly + .82 * math.sin(a), lz + .66)], .035, dk, 5) for a in np.linspace(0, 6.284, 9)]; [box(lx, ly - rr(q) - .02, .2 + H * .82 * q, .30, .06, .46, dk, .03) for q in (.24, .58)]
    with lit('beam'): turn(lx, ly, lz - .5, [(.0, 0), (.42, .1), (.55, .5), (.42, .95), (0, 1.05)], glow((1, .88, .60), 20), 18); GLOW.append(((lx, ly - 1, lz), (1, .90, .62), 1.6, 6.5, 'beam')); shaft([(lx, ly, lz + .25), (lx, ly, lz - .25), (lx + 46, ly - 8, lz + 1.4), (lx + 46, ly - 8, lz + 8.4)], (1, .90, .64), .42); shaft([(lx, ly, lz + .2), (lx, ly, lz - .2), (lx - 30, ly, lz - 3.2), (lx - 30, ly, lz + .6)], (1, .90, .64), .34)
    # the house
    y0 = 31.; warm = lambda e, c=(1, .60, .22): glow(c, e)
    def win(x, z, w, h, c='lamp', y=y0, arched=False, bars=(2, 4), e=3.4, col=None, drape=0):
        O = arch(x, z, w + .26, h + .13, 14) if arched else [(x - w / 2 - .13, z), (x + w / 2 + .13, z), (x + w / 2 + .13, z + h), (x + w / 4, z + h), (x + w / 4, z + h + .22), (x - w / 4, z + h + .22), (x - w / 4, z + h), (x - w / 2 - .13, z + h)]; I = arch(x, z, w, h, 14) if arched else rect(x, z, w, h); slab(O, y - .06, .16, trim, .02); box(x, y - .16, z - .12, w + .4, .30, .13, trim, .02); f = y - .15
        with lit(c) if c else contextlib.nullcontext(): mesh([(a, f, q) for a, q in I], [list(range(len(I)))], warm(e, col or [(1, .60, .22), (1, .66, .30), (1, .52, .17)][R.randint(3)]) if c else clean(material('blackglass', (.012, .03, .038), .06, spec=1)))
        if drape and c: red_ = cloth((.20, .02, .02), 'velvet'); [slab([(x + q * w / 2, z), (x + q * w * .34, z), (x + q * w * .20, z + h * .55), (x + q * w * .10, z + h), (x + q * w / 2, z + h)], f - .012, .01, red_, 0) for q in (-1, 1)]
        [box(x - w / 2 + w * i / bars[0], f - .03, z, .05, .05, h * (.86 if arched and i in (0, bars[0]) else 1), fr, 0) for i in range(bars[0] + 1)]; [box(x, f - .03, z + h * i / bars[1], w, .05, .045, fr, 0) for i in range(bars[1] + 1 - arched)]
    def body(x0, x1, z1, y, d=6, corn=True): box((x0 + x1) / 2, y + d / 2, -.3, x1 - x0, d, z1 + .3, st, 0); M = bpy.context.scene.objects; mesh([(x0, y - .004, -.3), (x1, y - .004, -.3), (x1, y - .004, z1), (x0, y - .004, z1)], [[0, 1, 2, 3]], st, uv=[(x0, 0), (x1, 0), (x1, z1 + .3), (x0, z1 + .3)]); corn and [box((x0 + x1) / 2, y + d / 2 - .1, z1 - q, x1 - x0 + e, d + e, h, trim, .02) for q, e, h in ((.0, .5, .20), (.34, .25, .12), (z1 - .1, .3, .5))]
    def hip(x0, x1, z, h, y, d=6, t=.32): a = (x1 - x0) * t; mesh([(x0 - .3, y - .3, z), (x1 + .3, y - .3, z), (x1 + .3, y + d, z), (x0 - .3, y + d, z), (x0 + a, y + d * .42, z + h), (x1 - a, y + d * .42, z + h)], [[0, 1, 5, 4], [1, 2, 5], [2, 3, 4, 5], [3, 0, 4]], slate); rod([(x0 + a, y + d * .42, z + h), (x1 - a, y + d * .42, z + h)], .09, lead, 8); [rod([(p, y - .3, z), (q, y + d * .42, z + h)], .06, lead, 6) for p, q in ((x0 - .3, x0 + a), (x1 + .3, x1 - a))]
    def stack(x, z, h, y, n=3): box(x, y, z, 1.0, .8, h, st, .02); [box(x, y, z + h + .14 * i, 1.0 + .28 - .16 * i, .8 + .28 - .16 * i, .14, trim, .02) for i in range(2)]; [turn(x + (i - (n - 1) / 2) * .30, y, z + h + .28, [(.10, 0), (.13, .1), (.09, .42), (.12, .46), (.10, .5)], plaster((.26, .11, .06), .8, .4, 3), 12) for i in range(n)]
    body(2.0, 5.2, 5.4, y0 + .6); hip(2.0, 5.2, 5.6, 2.1, y0 + .6); body(5.0, 8.4, 8.5, y0); hip(5.0, 8.4, 8.7, 2.5, y0); body(12.4, 17.2, 7.4, y0); hip(12.4, 17.2, 7.6, 2.5, y0); stack(3.2, 6.4, 1.8, y0 + 2.4, 2); stack(6.2, 9.6, 2.6, y0 + 2.0); stack(15.2, 8.6, 2.6, y0 + 2.0)
    # the tower: steps up to a green copper crown
    tx, ty, tw = 10.4, y0 - 1.6, 4.2; body(tx - tw / 2, tx + tw / 2, 12.2, ty, 7, True)
    for i, (w, h, z) in enumerate(((3.5, .75, 12.4), (2.8, .7, 13.15), (2.1, .6, 13.85))): box(tx, ty + 3, z, w, w * 1.3, h, st, .03); box(tx, ty + 3, z + h - .10, w + .18, w * 1.3 + .18, .13, trim, .02); [box(tx + q * w * .16, ty + 3 - w * .65 - .04, z, .10, .10, h - .1, trim, .01) for q in (-2.4, -1.2, 0, 1.2, 2.4)]
    turn(tx, ty + 3, 14.45, [(.95, 0), (.92, .3), (.70, .72), (.36, 1.02), (.16, 1.12), (.12, 1.5), (.03, 2.0), (0, 2.6)], lead, 24)
    with group((tx, ty + 3, 16.5), 0, 0, 3.0): stuffedgull(-.02, 0, 0)
    [(box(tx + s_ * (tw / 2 - .34 + .0), ty - .12, .2, .52, .28, 11.6, trim, .03), [box(tx + s_ * (tw / 2 - .34) + q, ty - .28, .6, .07, .07, 10.8, trim, .02) for q in (-.15, 0, .15)], box(tx + s_ * (tw / 2 - .34), ty - .16, 11.8, .66, .40, .9, trim, .03)) for s_ in (-1, 1)]
    zz, wh, ww = 3.85, 6.7, 1.75; O = arch(tx, zz, ww + .5, wh + .25, 26); I = arch(tx, zz, ww, wh, 26); hollow(O, I, ty - .14, .30, trim, .02)
    with lit('lamp'): mesh([(a, ty - .06, q) for a, q in I], [list(range(len(I)))], clean(paper(stairglass(), .5, emit=4.2)), uv=[((a - tx + ww / 2) / ww, (q - zz) / wh) for a, q in I])
    hollow(arch(tx, zz, ww + .04, wh + .02, 26), arch(tx, zz, ww - .12, wh - .06, 26), ty - .16, .08, b, .004); [box(tx + q, ty - .13, zz, .05, .08, wh - (.35 if q else 0) - .05, fr, 0) for q in (-.44, 0, .44)]; [box(tx, ty - .13, zz + 1.12 * i, ww, .08, .055, fr, 0) for i in range(1, 6)]; sunburst(tx, 11.05, .85, b, ty - .16, 13, 10, 170, .24)
    # the door, its canopy and its lamp
    with group((tx, ty - .12, 0)): [box(0, -.35 - .4 * i, -.2, 2.9 + .5 * i, .5, .62 - .17 * i, trim, .02) for i in range(4)]; slab(rect(0, .42, 1.7, 2.75), .02, .1, trim, .02); [slab(rect(q * .37, .46, .68, 2.2), -.06, .06, paint((.22, .022, .024), .25), .02) for q in (-1, 1)]; [ball(q * .10, -.13, 1.45, .055, b, n=10) for q in (-1, 1)]; [slab(arch(0, 2.82 + .10 * i, 2.7 - .5 * i, .42 - .07 * i, 18), -.62 + .05 * i, 1.2 - .1 * i, lead, .02) for i in range(3)]; [rod([(q * 1.15, -1.0, .1), (q * 1.15, -1.0, 2.85)], .075, trim, 12) for q in (-1, 1)]
    with lit('buzz'): ball(tx, ty - .85, 2.62, .16, warm(22), n=14); lamp((tx, ty - 1.5, 2.3), 700, (1, .62, .28), .2, .8, 2.6)
    with lit('lamp'): slab(arch(tx, 2.70, 1.35, .36, 14), ty - .13, .03, warm(4), 0)
    win(3.6, 1.3, .95, 1.7, y=y0 + .6, drape=1); win(2.65, 3.7, .6, 1.05, None, y=y0 + .6, bars=(2, 3)); win(4.45, 3.7, .6, 1.05, 'lamp', y=y0 + .6, bars=(2, 3)); [win(6.0 + 1.45 * i, 1.3, .85, 1.95, ('lamp', 'lamp')[i], arched=True, drape=1 - i) for i in range(2)]; [win(6.0 + 1.45 * i, 4.55, .78, 1.5, (None, 'lamp')[i], drape=i) for i in range(2)]; [win(6.0 + 1.45 * i, 7.0 - .1, .6, .95, ('buzz', None)[i], bars=(2, 2)) for i in range(2)]
    [win(13.5 + 1.35 * i, 1.3, .85, 1.95, ('lamp', None, 'lamp')[i], arched=True, drape=i == 2) for i in range(3)]; [win(13.5 + 1.35 * i, 4.6, .78, 1.5, (None, 'lamp', 'lamp')[i], drape=i == 1) for i in range(3)]
    # an eye in the roof
    turn(6.7, y0 + .55, 9.75, [(0, 0), (.62, 0), (.62, .5), (.48, .5), (.48, .1), (0, .1)][::-1], trim, 28, axis='y') if False else None
    # glasshouse
    gx, gw = 19.6, 4.4; gb = y0 + .4
    with lit('pool'): mesh([(gx - gw / 2, gb + 2, .8), (gx + gw / 2, gb + 2, .8), (gx + gw / 2, gb + 2, 2.6)] + [(gx + gw / 2 * math.cos(a), gb + 2, 2.6 + 1.5 * math.sin(a)) for a in np.linspace(0, math.pi, 20)] + [(gx - gw / 2, gb + 2, 2.6)], [list(range(24))], clean(material('gh', (.02, .10, .07), .6, emit=0)) if False else warm(.55, (.10, .85, .50))); light('POINT', (gx, gb - 1.4, 1.4), None, 160, (.3, 1, .6), .4)
    [broad(gx + q, gb + 1.4, .5, h_, 9, k, (.012, .04, .02), .5, 1.5) for k, (q, h_) in enumerate(((-1.4, 2.3), (.2, 2.9), (1.5, 2.1)))]; box(gx, gb, -.1, gw, .3, .95, st, .02); [rod([(gx - gw / 2 + gw * i / 8, gb, .8), (gx - gw / 2 + gw * i / 8, gb, 2.6 + 1.5 * math.sin(math.acos(max(-1, min(1, -1 + i / 4)))))], .05, lead, 6) for i in range(9)]; [rod([(gx - gw / 2, gb, z), (gx + gw / 2, gb, z)], .05, lead, 6) for z in (1.7, 2.6)]; [rod([(gx + q * gw / 2 * math.cos(a), gb, 2.6 + q * 1.5 * math.sin(a)) for a in np.linspace(0, math.pi, 30)], .07, lead, 8) for q in (1, .55)]
    # path, lamps, gate, rail, trees, grass
    P = smoothline([(10.4, 28.3, 0), (9.8, 22, 0), (6.4, 14, 0), (3.4, 6, 0), (1.55, 0, 0), (.95, -4, 0), (.95, -7, 0)], 60); wd = np.interp(P[:, 1], [-7, 0, 28], [.62, .85, 1.5]); pm = clean(paper(T.flat('gravel', (118, 116, 104), 3, 1024, .9), .22, rep=(1 / 2.2, 1 / 2.2), spec=.7, bump=.4)); d = np.gradient(P, axis=0); d /= np.linalg.norm(d, axis=1)[:, None]; sd = np.stack([d[:, 1], -d[:, 0], 0 * d[:, 0]], 1); g = [[p + q_ * w + np.array([0, 0, .075 - .03 * q * q]) for q, q_ in ((q, s_ * q) for q in (-1, -.5, 0, .5, 1))] for p, s_, w in zip(P, sd, wd)]; mesh([p for r_ in g for p in r_], [[i * 5 + j, i * 5 + j + 1, (i + 1) * 5 + j + 1, (i + 1) * 5 + j][::-1] for i in range(len(P) - 1) for j in range(4)], pm, uv=[(p[0], p[1]) for r_ in g for p in r_], sharp=180); [puddle(x, y_, rx, ry, k, .078, (.03, .05, .055), .7) for k, (x, y_, rx, ry) in enumerate(((1.1, -3.1, .30, .16), (1.7, -.6, .4, .3), (2.9, 4.2, .45, .4), (1.0, -4.4, .25, .1)))]
    def post(x, y, c, k=1.0, power=60): turn(x, y, 0, [(.20 * k, 0), (.20 * k, .10 * k), (.12 * k, .2 * k), (.055 * k, .4 * k), (.05 * k, 2.3 * k), (.10 * k, 2.36 * k), (.10 * k, 2.42 * k), (0, 2.42 * k)], iron(), 8, sharp=20); z = 2.42 * k; turn(x, y, z + .44 * k, [(.25 * k, 0), (.20 * k, .05 * k), (.12 * k, .08 * k), (.09 * k, .15 * k), (0, .24 * k)], iron(), 6, sharp=20); [rod([(x + .11 * k * math.cos(a), y + .11 * k * math.sin(a), z), (x + .19 * k * math.cos(a), y + .19 * k * math.sin(a), z + .45 * k)], .012 * k, iron(), 5) for a in np.linspace(0, 6.284, 7)]; g_ = lit(c); g_.__enter__(); turn(x, y, z + .02, [(.09 * k, 0), (.17 * k, .42 * k)], glow((1, .60, .24), 5), 6, sharp=20); lamp((x, y - .35 * k, z + .2 * k), power, (1, .62, .28), .15, .6, .9 * k); g_.__exit__(None, None, None)
    post(1.86, 5.6, 'lamp', 1.05, 160); post(5.0, 14.6, 'buzz', 1.05, 260); post(10.2 - 1.6 + .0, 21.5, 'lamp', 1.05, 300) if False else None
    ir = iron((.03, .036, .04), .4); E = [(np.interp(y_, ys, xs) + .28 + .012 * (y_ + 9), y_) for y_ in np.linspace(3.4, 31, 34)]; [rod([(x, y_, -.1), (x + R.uniform(-.05, .05), y_, 1.05)], .028, ir, 6) for x, y_ in E]; [rod([(x, y_, z) for x, y_ in E], .018, ir, 6) for z in (.55, 1.0)]
    # gate pier in the corner, with somebody bronze on it
    px_, py_ = 3.95, -1.0; box(px_, py_, -.1, .74, .74, 1.62, st, .02); [box(px_, py_, z, .74 + e, .74 + e, h, trim, .02) for z, e, h in ((-.1, .16, .28), (1.50, .10, .08), (1.58, .22, .07), (1.65, .08, .06))]; pane(px_, py_ - .385, .72, .58, .40, paper(T.label('gate', 'Gullwick', (128, 88, 40), (26, 16, 8), 'House', 520, 360, 'fell', 118), .35, metal=.6)); [ball(px_ + a * .26, py_ - .392, .72 + .2 + q * .17, .012, b, n=8) for a in (-1, 1) for q in (-1, 1)]
    with group((px_, py_, 1.70), 158, 0, 1.75): m_ = bronze(); ball(0, 0, .135, .075, m_, (1.6, .85, .95), 22); rod([(.06, 0, .16), (.095, 0, .23)], [.048, .036], m_, 14); ball(.105, 0, .245, .040, m_, (1.1, .95, 1), 16); rod([(.135, 0, .242), (.20, 0, .228)], [.013, .004], m_, 8); rod([(-.10, 0, .15), (-.22, 0, .12)], [.032, .008], m_, 8); [rod([(.01, s_ * .02, .08), (.01, s_ * .02, 0)], .006, m_, 6) for s_ in (-1, 1)]; [rod([(.05, s_ * .055, .17), (-.05, s_ * .085, .17), (-.17, s_ * .05, .15)], [.02, .034, .008], m_, 10, 10) for s_ in (-1, 1)]
    tree((-.35, 8.6, 0), 3.0, 1); tree((21.2, 24, 0), 5.8, 3); tree((3.0, 26, 0), 0, 5) if False else None; tree((5.6, 1.4, 0), 3.6, 8); tuft(6200, xe, yy, P, wd)
    light('SUN', (0, 0, 40), (6, 34, 0) if False else (4.5, 14, 0), 1.15, (.42, .74, .95), .03); light('AREA', (-14, 4, 13), (8, 26, 3), 5200, (.34, .66, .82), 9).visible_camera = False; light('AREA', (1.5, -8.6, 5), (1.5, -2, 0), 260, (.46, .66, .80), 3).visible_camera = False
    with lit('lamp'): [light('POINT', (x, y0 - 1.3, z), None, 130, (1, .60, .26), .4) for x, z in ((3.6, 1.8), (6.7, 2.2), (14.8, 2.4), (15.4, 5.2))]; light('POINT', (tx, ty - 2.4, 6.5), None, 260, (1, .58, .24), .6)
    with lit('bolt'): light('SUN', (-30, -20, 40), (8, 30, 0), 7, (.66, .82, 1), .01)
    weather(.0, .35, .25, (.1, .14, .14))
def stairglass(name='stairglass', w=420, h=1600):
    """The great window: amber, honey and teal, with the sun coming up out of a stylised sea at the bottom."""
    from PIL import Image, ImageDraw
    im = Image.new('RGB', (w, h), (214, 128, 44)); d = ImageDraw.Draw(im); c = (w / 2, h * .80)
    for i in range(26): a0, a1 = [math.radians(-4 + 188 * q / 26) for q in (i, i + 1)]; d.polygon([c] + [(c[0] + 2000 * math.cos(a), c[1] - 2000 * math.sin(a)) for a in (a0, a1)], ((236, 160, 62), (196, 104, 34))[i % 2])
    for r, q in ((150, (250, 214, 130)), (112, (196, 92, 34)), (84, (255, 232, 160))): d.ellipse([c[0] - r, c[1] - r, c[0] + r, c[1] + r], q)
    for k in range(5):
        for j in range(-1, 6): x, y = j * 100 + 50 * (k % 2), h * .80 + 62 * k; [d.ellipse([x - r, y - r + 10, x + r, y + r + 10], q) for r, q in ((60, (26, 92, 92)), (44, (70, 150, 132)), (28, (30, 100, 98)))]
    a = np.array(im).astype(float) * (.62 + .6 * T.noise(h, w, 80, 6, 5))[..., None]; return T.keep(name, Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)))
def tree(at_, H, seed):
    """Every tree on this cliff has given up arguing with the wind."""
    if not H: return
    R = np.random.RandomState(seed); m = plaster((.030, .036, .034), .85, .5, 5, .4); co, fv = [], []
    def br(p, L, a, k, d):
        q = p + np.array([math.cos(a) * L, R.uniform(-.25, .25) * L, math.sin(a) * L]); mid = (p + q) / 2 + np.array([R.uniform(-1, 1), 0, R.uniform(-1, 1)]) * L * .07; c, f = kit._tube(smoothline([p, mid, q], 6), np.linspace(k, k * .68, 6), 6); n = sum(len(x) for x in co); co.append(c); fv.extend([[i + n for i in g] for g in f])
        if d < 7: [br(q, L * R.uniform(.62, .84), a + s * R.uniform(.18, .62) - .16 * (math.cos(a) < .9), k * .66, d + 1) for s in (-1, 1)]
    br(np.array(at_, float) - [0, 0, .1], H * .27, math.pi / 2 - .18, H * .034, 0); mesh(np.vstack(co), fv, m, sharp=180)
def tuft(n, xe, yy, P, wd):
    """Rough grass, all of it leaning the same way."""
    R = np.random.RandomState(7); co, fv = [], []
    for i in range(n):
        d = 3.6 * (34 / 3.6) ** (R.uniform() ** 1.5); y = d - 9; x = np.interp(y, yy, xe) + .02 + R.uniform() * (24 * min(1, d / 26 + .16) if R.uniform() < .8 else .5); j = np.argmin(np.abs(P[:, 1] - y))
        if abs(x - P[j, 0]) < wd[j] * 1.02: continue
        for q in range(5): h = R.uniform(.05, .19) * (1 + d * .012); a = x + R.uniform(-.07, .07) * (1 + d * .05); b_ = y + R.uniform(-.06, .06); w = .006 * (1 + d * .10); l = h * R.uniform(.35, .95); k = len(co); co += [(a - w, b_, -.02), (a + w, b_, -.02), (a + l * .4 + w * .7, b_, h * .66), (a + l * .4 - w * .5, b_, h * .66), (a + l, b_, h)]; fv += [[k, k + 1, k + 2, k + 3], [k + 3, k + 2, k + 4]]
    mesh(co, fv, clean(material('grassblade', (.10, .15, .085), .7, spec=.3)), sharp=180)
