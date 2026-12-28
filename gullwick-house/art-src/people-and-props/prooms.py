"""The eight rooms. Each takes v: n (how many of the counted thing), gone (is the tool missing), mark (how the case was opened)."""
from pfurn import *
def V(**k): return {**dict(n=5, gone=False, mark='picked'), **k}
def gallery(v):
    world((.05, .09, .12), .8); wp = paper(T.fans('plum', (58, 22, 48), (150, 104, 60), r=128, seed=2), .7, rep=(.62, .62)); wd = wood((.055, .022, .012), 'z', .3); wx = wood((.06, .024, .012), 'x', .3); b = brass(.25)
    fl = floorboards((.11, .05, .024), .16, .16, 1, wet=.8); [q for q in fl.node_tree.nodes if q.type == 'MAPPING'][0].inputs['Rotation'].default_value = (0, 0, math.pi / 2)
    shell(wp, fl); mesh([[-4, -.03, 0], [4, -.03, 0], [4, -.03, 1.15], [-4, -.03, 1.15]], [[0, 1, 2, 3]], wd); [mesh([[s * 3.97, -9, 0], [s * 3.97, 0, 0], [s * 3.97, 0, 1.15], [s * 3.97, -9, 1.15]], [[0, 1, 2, 3]], wd) for s in (-1, 1)]
    rail(0, SKIRT, wx); rail(1.12, DADO, b); rail(4.3, CORNICE, b)
    panels(.32, .68, np.arange(-3.6, 3.9, .72), .6, wx, m=.05); panels(1.35, 2.75, (1.65, 3.0), 1.22, b, d=.02, m=.025)
    # window and curtains
    red = cloth((.23, .012, .022), 'velvet'); wb = window(-1.62, .42, 1.36, 3.1, paint((.05, .10, .10), .35), T.sky('sky', seed=3), 4, 6, bright=1.5, sill=wx)
    with spot('curtain'): curtain(-2.72, -2.02, .02, 3.85, red, -.2, 6, .06, (.62, .36), -1, tie=b, seed=1); curtain(-1.22, -.52, .02, 3.85, red, -.2, 6, .06, (.62, .36), 1, tie=b, seed=2)
    with spot('curtain'): curtain(-2.78, -.46, 3.42, 3.95, red, -.27, 15, .035, None, 1, 8, seed=3); box(-1.62, -.24, 3.92, 2.5, .3, .1, b, .02)
    moonlight(wb, 95, (.34, .70, .88), (-.6, -4.2, 0), shaft=.55, land=[(-1.9, -3.2, 0), (.5, -4.4, 0)])
    column(-3.72, -.28); column(3.74, -.28); column(1.02, -.12, r=.13)
    with spot('horn'): gramophone(-3.02, -.62)
    with spot('case'): case(.12, -.56, v['mark'])
    light('SPOT', (.12, -1.5, 4.3), (.12, -.55, 1.0), 900, (1, .74, .42), .12, 30, blend=.7); SHAFTS.append(([(-.06, -.9, 4.4), (.30, -.9, 4.4), (.92, -.6, .9), (-.68, -.6, .9)], (1, .72, .38), .16))
    sunburst(.12, 2.55, .62, b, n=19); sconce(.12, 2.46, power=34, k=.9); sconce(-3.12, 2.35, power=30, k=.8); fill(150)
    with spot('painting'): framed(1.65, 2.42, .84, 1.12, paper(T.portrait('first', 'lady-face', crop=(20, 20, 412, 460)), .5, tint=(.9, .85, .75)), worn('gilt', (.6, .37, .12), .32, .9), .11)
    light('SPOT', (1.65, -.7, 3.5), (1.65, 0, 2.35), 24, (1, .76, .46), .1, 60); rod([(1.65, -.02, 3.2), (1.65, -.16, 3.26), (1.65, -.26, 3.2)], .01, b, 8, 12); turn(1.52, -.27, 3.18, [(0, 0), (.022, 0), (.022, .26), (0, .26)], b, 14, axis='x')
    framed(3.0, 2.55, .82, .62, paper(T.oil('pic1', T.Image.open(T.sky('sea1', 900, 700, 8, .42)).convert('RGB')), .5), worn('gilt', (.6, .37, .12), .32, .9), .08)
    with spot('piano'): piano(2.15, -1.75, -52)
    stool(1.42, -2.35, .5)
    stanchion(-.62, -2.0); stanchion(.88, -2.0); swag((-.62, -2.0, .88), (.88, -2.0, .88), .26, cloth((.3, .015, .03), 'velvet'), .024)
    palm(-3.72, -1.55, 0, 1.55, 12, 3, pot=b)
    light('AREA', (3.2, -4.5, 3.4), (1.8, -1, .8), 45, (1, .62, .32), 1.2)
ROOMS = dict(gallery=gallery)
def rot90(m): [q for q in m.node_tree.nodes if q.type == 'MAPPING'][0].inputs['Rotation'].default_value = (0, 0, math.pi / 2); return m
def wainscot(mat, h=1.15, w=8.0):
    k = w / 2; mesh([[-k, -.03, 0], [k, -.03, 0], [k, -.03, h], [-k, -.03, h]], [[0, 1, 2, 3]], mat); [mesh([[s * (k - .03), -9, 0], [s * (k - .03), 0, 0], [s * (k - .03), 0, h], [s * (k - .03), -9, h]], [[0, 1, 2, 3]], mat) for s in (-1, 1)]
def flat_rug(x, y, w, d, tex, z=.012): mesh([[x - w / 2, y - d / 2, z], [x + w / 2, y - d / 2, z], [x + w / 2, y + d / 2, z], [x - w / 2, y + d / 2, z]], [[0, 1, 2, 3]], paper(tex, .95, bump=.4), uv=[(0, 0), (1, 0), (1, 1), (0, 1)]); box(x, y, 0, w + .01, d + .01, .010, cloth((.10, .02, .02), 'velvet'), 0)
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
        candle(x + r * c, y + r * s, z + .04, .17, .019, k in CH[:n], 13, cup=b, glow_=.3)
CH = [6, 1, 3, 4, 0, 5, 2, 7]
def hall(v):
    world((.05, .08, .10), .8); wp = paper(T.damask('oxblood', (66, 14, 18), (92, 26, 24), seed=4), .75, rep=(.72, .72)); wd = wood((.06, .023, .012), 'z', .3); wx = wood((.065, .025, .012), 'x', .3); b = brass(.25); shell(wp, chequer((.46, .43, .36), (.016, .020, .022), .62, .12, .85)); wainscot(wd); rail(0, SKIRT, wx); rail(1.12, DADO, b); rail(4.3, CORNICE, b); panels(.32, .68, (-3.55, -2.75, -1.95, 1.15, 1.8), .62, wx, m=.05)
    # the front door, with the storm beyond its fanlight
    dx = -.32; sk = T.sky('sky2', seed=11, moon=(.5, .2)); stone = marble((.34, .33, .29), (.12, .14, .13), .4)
    hollow(arch(dx, 0, 2.62, 3.86, 32), arch(dx, .001, 2.2, 3.62, 32), -.10, .2, stone, .02)
    wb = window(dx, .5, 2.06, 3.02, wx, sk, 4, 2, bright=1.4, bar=.05); box(dx, -.1, 0, 2.2, .14, .5, wd, .01); box(dx, -.15, 2.36, 2.2, .2, .12, wx, .014); box(dx, -.155, 0, 1.28, .12, 2.38, wx, .012)
    dr = paint((.018, .085, .080), .32); box(dx, -.215, .02, 1.10, .05, 2.3, dr, .008)
    for q, (z, h) in enumerate(((.18, .72), (1.08, 1.05))):
        for s in (-1, 1): hollow(rect(dx + s * .26, z, .42, h), rect(dx + s * .26, z + .05, .32, h - .1), -.245, .02, dr, .006)
    turn(dx + .46, -.29, 1.06, [(0, 0), (.036, .012), (.04, .035), (.02, .05), (.02, .07), (0, .07)], b, 24, axis='y'); rod([(dx + .075 * math.sin(a), -.275, 1.50 - .075 * math.cos(a) - .07) for a in np.linspace(.4, 5.9, 26)], .011, b, 10); ball(dx, -.265, 1.50, .035, b); box(dx, -.25, .98, .26, .02, .05, b, .004); box(dx, -.245, .03, 1.02, .015, .13, b, .003)
    sunburst(dx, 2.62, .44, b, -.19, 11, 15, 165, .3); moonlight(wb, 60, (.34, .70, .88), (-.4, -4.5, 0), -.45, .30, [(-1.6, -3.6, 0), (.9, -4.8, 0)])
    with spot('phone'): sidetable(-3.15, -.62, .78, .44, .78); telephone(-3.32, -.62, .78); box(-2.98, -.66, .78, .22, .16, .012, paper(T.label('pad', '', (214, 202, 168), (200, 188, 150)), .8), .002, 12); rod([(-3.06, -.72, .80), (-2.9, -.6, .80)], .005, paint((.35, .03, .03)), 6)
    framed(-3.2, 2.32, .72, .52, paper(T.oil('pic2', T.Image.open(T.sky('sea2', 900, 640, 21, .5, (.3, .25))).convert('RGB')), .5), worn('gilt', (.6, .37, .12), .32, .9), .07)
    with spot('clock'): longclock(-2.16, -.5)
    with spot('umbrella'): umbrellas(1.20, -.50)
    with spot('coats'): coatstand(1.72, -.62, v['gone'])
    # stairs
    x0, st, ri, d0, d1 = 2.12, .27, .172, -.10, -1.32; red = cloth((.22, .015, .022), 'velvet'); s2 = wood((.05, .02, .01), 'y', .35)
    for i in range(9):
        x = x0 + st * i; z = ri * i; box(x + st / 2 + .8, (d0 + d1) / 2, z, st + 1.6, d0 - d1, ri - .03, wd, 0); box(x + st / 2 - .012, (d0 + d1) / 2, z + ri - .03, st + .03, d0 - d1 + .03, .03, s2, .008); box(x + st / 2 - .018, (d0 + d1) / 2, z + ri, st + .02, .74, .012, red, .004); box(x - .022, (d0 + d1) / 2, z + .0, .012, .74, ri, red, .003); rod([(x - .034, (d0 + d1) / 2 - .4, z + .012), (x - .034, (d0 + d1) / 2 + .4, z + .012)], .008, b, 8)
        if i: 
            for k in (0, 1): u = x + st * (.25 + .5 * k); turn(u, d1 + .06, z + ri, [(0, 0), (.02, 0), (.010, .03), (.010, .28), (.020, .32), (.010, .36), (.010, .72 + ri * (.25 + .5 * k)), (0, .72 + ri * (.25 + .5 * k))], b, 10)
    rod([(x0 + .1, d1 + .06, .96), (x0 + .45, d1 + .06, 1.10), (x0 + 3.0, d1 + .06, 1.10 + 2.55 * ri / st)], .034, wood((.10, .038, .015), 'x', .22), 14)
    turn(x0 + .02, d1 + .06, 0, [(0, 0), (.13, 0), (.13, .16), (.10, .2), (.085, .9), (.12, .94), (.12, 1.02), (.09, 1.05), (0, 1.05)], wood((.08, .03, .013), 'z', .25), 28); statue(x0 + .02, d1 + .06, 1.07, .62, 44)
    framed(2.72, 2.95, .92, 1.16, paper(T.portrait('admiral', 'admiral-face', crop=(20, 10, 412, 480)) if os.path.exists(T.HERE + '/out/admiral-face.png') else T.portrait('admiral', 'brine-face', crop=(20, 10, 412, 480)), .5, tint=(.9, .85, .75)), worn('gilt', (.6, .37, .12), .32, .9), .11); light('SPOT', (2.72, -.8, 4.2), (2.72, 0, 2.85), 40, (1, .74, .44), .1, 50)
    with spot('rug'): pass
    flat_rug(-.35, -3.15, 3.0, 1.45, T.rug('hallrug', (74, 14, 20), (28, 34, 40), (176, 132, 62)))
    tr = material('mud', (.06, .035, .02), .5)
    with spot('rug'):
        for i in range(5): fx = -1.62 + .27 * i; fy = -3.35 + (.10 if i % 2 else -.10) + .04 * i; [slab([(fx + a * math.cos(t) * k + o, fy + b_ * math.sin(t) * k * 1.0) for t in np.linspace(0, 2 * math.pi, 20, endpoint=False)], .016, .003, tr, 0, 'xy') for a, b_, o, k in ((.085, .045, .06, 1), (.04, .036, -.09, 1))]
    with spot('count'): chandelier(-.20, -2.6, 2.62, v['n'])
    fluted(-3.74, -.28, 4.6, .2, marble((.30, .06, .05), (.5, .3, .22), .25), b); sconce(.95 + .22, 2.42, power=16, k=.8); sconce(-1.62, 2.42 + .9, power=0.1, k=.01) if False else None; fill(150)
ROOMS['hall'] = hall
