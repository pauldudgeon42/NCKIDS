"""Secrets the guests would rather keep, and pictures for the reasons people do things."""
from props import *; from props2 import many, cloth_lump, pillow; from props3 import *; from props1 import steam
# ---------- secrets: nothing to do with the theft ----------
def tag(x, y, txt, rot=0, w=.52, h=.20, name='t', f='fell', z=.012):
    p = sheetpic('tag-' + name, 720, int(720 * h / w), lambda im, d: (d.ellipse([26, im.size[1] / 2 - 18, 62, im.size[1] / 2 + 18], (30, 20, 16)), text(d, (388, im.size[1] / 2), txt, f, 120, w=600)), (232, 214, 168), rag=0, square=True, seed=len(txt))
    with group((x, y, z), rot): box(0, 0, 0, w, h, .010, flat((.72, .62, .44)), .003); pane(0, -h / 2, .0115, w - .004, h - .004, paper(p, .85), tilt=90)
@prop('secret_brine', 38, -16)
def _():
    m = stuff('wool', (.10, .28, .52), 'knit', scale=.10); s = silver(); u = np.linspace(0, 1, 26)
    loft(spline([(-.30, 0, .10), (-.12, 0, .11), (.08, 0, .11), (.20, 0, .13)], 26), np.interp(u, [0, .12, .5, 1], [.03, .115, .13, .12]), np.interp(u, [0, .12, .5, 1], [.03, .085, .10, .11]), m); loft(spline([(.16, 0, .06), (.18, 0, .18), (.18, 0, .30)], 26), np.interp(u, [0, .2, 1], [.06, .115, .11]), np.interp(u, [0, .2, 1], [.06, .10, .11]), m, up=(1, 0, 0))
    for i in range(12): t = 2 * math.pi * i / 12; c, q = math.cos(t), math.sin(t); rod(spline([(.18 + .115 * c, .112 * q, .29), (.18 + .135 * c, .130 * q, .325), (.18 + .115 * c, .112 * q, .345)], 8), .016, m, 8)
    w = wood((.62, .42, .20), 'x', .4)
    for a, b in (((-.32, -.22, .20), (.62, .16, .36)), ((-.24, .26, .24), (.60, -.20, .35))): a, b = np.array(a), np.array(b); rod([a, a + (b - a) * .05, b], [.002, .013, .013], w, 10); ball(*b, .030, paint((.45, .05, .04), .3), n=14)
    ball(-.52, .34, .15, .16, m, n=28); [rod([(-.52 + .163 * (math.cos(t) * math.cos(a) - math.sin(t) * math.sin(a) * math.cos(b)), .34 + .163 * (math.cos(t) * math.sin(a) + math.sin(t) * math.cos(a) * math.cos(b)), .15 + .163 * math.sin(t) * math.sin(b)) for t in np.linspace(0, 6.3, 40)], .010, m, 6) for a, b in ((0, .6), (.5, 1.2), (1.1, 2.0), (1.7, .9), (2.3, 1.6), (2.8, .4), (.8, 2.6))]; rod(spline([(.17, .08, .33), (.02, .30, .14), (-.16, .20, .02), (-.30, .44, .02), (-.44, .30, .02)], 40), .010, m, 6); tag(.30, -.40, 'A. Brine', 8, name='brine'); rod(spline([(.05, -.42, .02), (-.02, -.26, .03), (.05, -.13, .08)], 12), .006, flat((.62, .54, .40)), 6)
@prop('secret_odette', 26, -18)
def _():
    g = glass((.75, .92, .95), .30); p = paint((.62, .80, .84), .06, .9); turn(0, 0, 0, [(0, 0), (.16, 0), (.17, .02), (.05, .05), (.04, .16), (.06, .19)], p, 40); turn(0, 0, .16, [(.04, .02), (.22, .08), (.32, .20), (.36, .36), (.375, .40), (.36, .40), (.34, .35), (.30, .21), (.20, .11), (0, .07)], p, 40)
    r = np.random.RandomState(4); cu, sp, jm = paint((.86, .66, .22), .25), paint((.72, .50, .24), .5), paint((.52, .02, .04), .1)
    for i, (m, z, k) in enumerate(((jm, .285, .24), (sp, .33, .30), (cu, .40, .33))): 
        for j in range(9): a = r.uniform(0, 6.28); q = r.uniform(.55, .95) * k; ball(q * math.cos(a), q * math.sin(a), z + .02, r.uniform(.035, .07), m, (1.3, 1, .5), 12)
    ball(.12, .05, .44, .035, jm, n=12); [rod(spline([(x, -.352, .50), (x + .01, -.375, .44), (x, -.362, .44 - L)], 10), [.018, .014, .022], cu, 8) for x, L in ((-.10, .10), (.04, .16), (.15, .06))]
    gm = stuff('satin', (.03, .24, .14), 'plain', rough=.32, scale=.05); u = np.linspace(0, 1, 40)
    loft(spline([(.95, -.30, .06), (.70, -.42, .07), (.40, -.50, .06), (.05, -.52, .07), (-.12, -.50, .07)], 40), np.interp(u, [0, .1, .6, .86, 1], [.13, .12, .085, .11, .07]), np.interp(u, [0, .1, .8, 1], [.035, .04, .05, .03]), gm)
    for y, L, a in ((-.42, .24, .28), (-.475, .30, .10), (-.53, .31, -.04), (-.585, .26, -.20)): loft(spline([(-.06, y, .07), (-.06 - L * .5, y + a * .10, .10), (-.06 - L, y + a * .22, .05)], 14), np.interp(np.linspace(0, 1, 14), [0, .85, 1], [.032, .028, .004]), np.interp(np.linspace(0, 1, 14), [0, .85, 1], [.034, .028, .004]), gm, 14)
    loft(spline([(.06, -.46, .08), (-.02, -.36, .10), (-.10, -.32, .06)], 12), np.interp(np.linspace(0, 1, 12), [0, .85, 1], [.04, .028, .004]), np.interp(np.linspace(0, 1, 12), [0, .85, 1], [.04, .028, .004]), gm, 14); [ball(x, y, z, k, cu, (1.2, 1, .5), 10) for x, y, z, k in ((-.18, -.47, .115, .04), (.02, -.53, .12, .05), (-.26, -.53, .09, .025), (.2, -.52, .11, .03))]
@prop('secret_quill', 44, -16)
def _():
    def dr(im, d):
        W, H = im.size; d.rectangle([0, 0, W, H], (52, 96, 104)); d.rectangle([40, 40, W - 40, H - 40], None, (226, 184, 96), 10); d.ellipse([190, 330, 710, 850], (222, 178, 92)); hs = [(560, 850), (548, 760), (590, 640), (600, 560), (560, 540), (500, 560), (440, 610), (392, 610), (380, 570), (440, 490), (480, 420), (540, 370), (548, 320), (580, 362), (640, 400), (690, 500), (700, 640), (690, 760), (700, 850)]; hs = [(W - x, y) for x, y in hs]; c = spline([(x, y, 0) for x, y in hs], 160); d.polygon([(p[0], p[1]) for p in c], (74, 34, 22)); [d.polygon([(W - 560 - i * 30, 340 + i * 46), (W - 650 - i * 26, 350 + i * 62), (W - 610 - i * 26, 420 + i * 60)], (30, 16, 14)) for i in range(7)]; d.ellipse([W - 520, 432, W - 496, 456], (250, 236, 200)); d.polygon([(W - 470, 500), (W - 430, 470), (W - 420, 480), (W - 462, 516)], (240, 220, 180)); text(d, (W / 2, 165), 'BRAVE BESS', size=104, c=(240, 214, 140)); text(d, (W / 2, 248), 'the horse who never gave up', 'fell-italic', 64, (240, 224, 184)); text(d, (W / 2, 990), 'A tale of the hunt', 'fell-italic', 72, (240, 224, 184))
    p = sheetpic('bess', 900, 1160, dr, rag=0, square=True, seed=4, stain=.8); w, h = .78, 1.0; g = []
    pg = paint((.66, .60, .46), .6); n = 26
    for k in range(7): sheet([[(-w / 2 + w * u, -h / 2 + h * v, .02 + k * .020 + .022 * math.sin(v * 13 + k * .5) * u ** 1.5 + .012 * math.sin(v * 23 + k)) for u in np.linspace(0, 1, 12)] for v in np.linspace(0, 1, n)], pg, .010, 1)
    sheet([[(-w / 2 - .01 + (w + .02) * u, -h / 2 + h * v, .185 + .030 * math.sin(v * 12) * u ** 1.4 + .07 * max(0, u - .7) * (v < .4)) for u in np.linspace(0, 1, 14)] for v in np.linspace(0, 1, n)], paper(p, .28, spec=.7), .010, 1); box(0, 0, 0, w + .02, h, .016, paint((.10, .22, .25), .4), .004); rod([(-w / 2, -h / 2, .10), (-w / 2, h / 2, .10)], .095, paint((.10, .22, .25), .3), 20); dr_ = material('drop', (.60, .84, .90), .04, spec=1, emit=.12); r = np.random.RandomState(2); [ball(x, y, z, k, dr_, (1, 1, .55), 12) for x, y, z, k in ((-.2, -.3, .20, .028), (.1, .22, .20, .022), (.25, -.05, .21, .030), (-.05, -.12, .20, .018), (.30, .36, .21, .02))]
    mesh([(.05 + .62 * math.cos(t) * (1 + .1 * math.sin(3 * t)), -.12 + .60 * math.sin(t) * (1 + .1 * math.sin(4 * t)), .003) for t in np.linspace(0, 6.28, 50, endpoint=False)], [list(range(50))], material('pool', (.03, .09, .11), .04, spec=1))
@prop('secret_pottle', 60, -12)
def _():
    def dr(im, d):
        W, H = im.size; text(d, (W / 2, 110), 'TAP', size=170, c=(140, 26, 30)); text(d, (W / 2, 240), 'in Ten Lessons', 'fell-italic', 104)
        def foot(x, y, a, c, n): t = Image.new('RGBA', (160, 300), (0, 0, 0, 0)); q = ImageDraw.Draw(t); q.polygon([(p[0], p[1]) for p in spline([(80, 6, 0), (134, 40, 0), (140, 120, 0), (110, 190, 0), (56, 190, 0), (24, 116, 0), (32, 36, 0), (80, 6, 0)], 50)], c); q.rounded_rectangle([52, 210, 114, 290], 26, c); q.text((82, 100), str(n), (240, 224, 184), font=T.font('fell', 70), anchor='mm'); t = t.rotate(a, expand=True, resample=Image.BICUBIC); im.paste(t, (int(x - t.width / 2), int(y - t.height / 2)), t)
        for i, (x, y, a) in enumerate(((210, 470, 10), (370, 470, -8), (590, 430, 30), (800, 520, -20), (240, 850, 24), (430, 800, -30), (620, 860, 0), (800, 850, 14))): foot(x, y, a, (40, 58, 66) if i % 2 else (140, 26, 30), i + 1)
        [d.arc([290 + i * 200, 620, 420 + i * 200, 740], 200, 340, INK, 7) for i in range(3)]; text(d, (W - 110, H - 110), 'M. Pottle', 'gochi', 110, (34, 58, 120), 'rm')
        fl = T.noise(H, W, 60, 9, 5); a = np.array(im).astype(float); k = np.clip((fl - .52) * 5, 0, 1)[..., None] * (.6 + .5 * T.noise(H, W, 5, 3, 2)[..., None]); im.paste(Image.fromarray((a * (1 - k) + np.array([250, 246, 236]) * k).astype(np.uint8)))
    leaf_(sheetpic('tap', 1000, 1180, dr, folds=(('h', .5),), seed=14), 1.0, 1.18, seed=3); r = np.random.RandomState(3); f = flat((.86, .84, .78), .95); [ball(r.uniform(-.55, .55), r.uniform(-.64, .1), .012, r.uniform(.008, .022), f, (1.4, 1, .5), 8) for _ in range(44)]
@prop('secret_crane', 24, -22)
def _():
    b = stuff('bag', (.42, .27, .12), 'plain', rough=.85, scale=.04); n = 40; rows = []
    for t in np.linspace(0, 1, 16):
        r = []
        for j in range(n): a = 2 * math.pi * j / n; q = max(abs(math.cos(a)), abs(math.sin(a))); k = 1 / q ** .75; f = 1 + (.035 * math.sin(a * 9 + t * 9) + .02 * math.sin(a * 17 - t * 6)) * (.4 + t); r.append((-.30 + .235 * k * math.cos(a) * f * (1 - .10 * t), .15 * k * math.sin(a) * f * (1 - .15 * t), t * .72 + (.03 * (j % 2) if t == 1 else 0)))
        rows.append(r + r[:1])
    sheet(rows, b, .008, 0); t_ = paint((.10, .22, .24), .3); g = gold(); turn(.30, -.02, 0, [(0, 0), (.24, 0), (.24, .40), (0, .40)], t_, 48); p = T.label('ginger', 'GINGER', (214, 160, 72), (74, 26, 16), 'BISCUITS', w=900, h=430, size=170); th = np.radians(np.linspace(-176, -48, 26)); mesh([[.30 + .2425 * math.cos(t), -.02 + .2425 * math.sin(t), z] for z in (.09, .33) for t in th], [[i, i + 1, 27 + i, 26 + i] for i in range(25)], paper(p, .45), uv=[(i / 25, v) for v in (0, 1) for i in range(26)], sharp=180); [turn(.30, -.02, z, [(.24, 0), (.246, .006), (.24, .012)], g, 48) for z in (.05, .36)]
    with group((.30, .04, .40), 0) as e: e.rotation_euler = (math.radians(-8), 0, 0); turn(0, 0, .11, [(0, 0), (.25, 0), (.25, .05), (0, .055)], t_, 48)
    bi = plaster((.50, .24, .07), .8, .4, 9, .4); [turn(.30 + x, -.02 + y, .40 + z, [(0, 0), (.09, 0), (.095, .012), (.09, .026), (0, .030)], bi, 28, tilt=(a, c)) for x, y, z, a, c in ((-.10, -.08, .02, 18, 20), (.06, -.10, .03, 24, -8), (.0, .02, .05, 10, 4))]; [turn(x, y, 0, [(0, 0), (.09, 0), (.095, .012), (.09, .026), (0, .030)], bi, 28) for x, y in ((-.02, -.36), (.02, -.30))]
    p = sheetpic('emerg', 760, 380, lambda im, d: (text(d, (380, 130), 'D. Crane', 'gochi', 130, BLUE), text(d, (380, 260), 'for emergencies', 'gochi', 100, BLUE)), (236, 222, 180), rag=0, square=True, seed=2); box(-.34, -.44, 0, .56, .28, .008, flat((.8, .72, .54)), .002, 10); pane(-.34 + .024, -.44 - .138, .0095, .555, .275, paper(p, .85), 10, 90)
@prop('secret_sable', 10, -16)
def _():
    m = stuff('fur', (.44, .24, .09), 'knit', scale=.13, bump=.6) if False else stuff('fur', (.44, .24, .09), 'knit', scale=.13); pd = stuff('pad', (.62, .46, .26), 'wool', scale=.1); bk = paint((.012, .008, .008), .08); v = stuff('cape', (.16, .02, .24), 'plain', rough=.55, scale=.05)
    ball(0, 0, .36, .25, m, (1, .85, 1.12), 32); ball(0, -.02, .78, .20, m, (1.05, .95, .95), 32); ball(0, -.19, .73, .085, pd, (1.1, .8, .85), 20); ball(0, -.255, .76, .026, bk, (1.3, .8, .9), 12)
    for s in (-1, 1): ball(s * .155, .0, .93, .075, m, (1, .6, 1), 18); ball(s * .155, -.03, .93, .045, pd, (1, .5, 1), 14); ball(s * .075, -.185, .81, .022, bk, n=12); loft(spline([(s * .20, -.05, .55), (s * .32, -.14, .42), (s * .28, -.24, .30)], 14), np.linspace(.08, .075, 14), np.linspace(.08, .07, 14), m); ball(s * .28, -.25, .29, .075, m, n=16); loft(spline([(s * .13, -.10, .16), (s * .20, -.30, .11), (s * .24, -.44, .12)], 14), np.linspace(.11, .09, 14), np.linspace(.11, .09, 14), m); ball(s * .24, -.45, .13, .095, m, (1, .7, 1.15), 18); ball(s * .24, -.515, .13, .055, pd, (1, .4, 1.1), 14)
    rod(spline([(-.05, -.262, .715), (0, -.268, .695), (.05, -.262, .715)], 10), .006, bk, 6); pt = stuff('patch', (.50, .10, .08), 'linen', scale=.05); box(.10, -.222, .36, .10, .02, .11, pt, .004, 12)
    g = [[( (.16 + .30 * t) * math.sin(a) * (1 + .05 * math.sin(a * 9)), (.12 + .24 * t) * -math.cos(a) * (1 + .05 * math.sin(a * 9)) + .02, .64 - .58 * t + .02 * math.sin(a * 5)) for a in np.linspace(math.radians(62), math.radians(298), 60)] for t in np.linspace(0, 1, 14)]; sheet(g, v, .012, 1); rod([(.18 * math.sin(a), -.15 * math.cos(a), .645) for a in np.linspace(0, 6.3, 40)], .030, stuff('collar', (.62, .44, .12), 'knit', scale=.1), 10); gem(0, -.20, .635, .034, (.02, .30, .20))
    p = sheetpic('sable', 800, 330, lambda im, d: (text(d, (400, 110), 'Property of', 'fell-italic', 84), text(d, (400, 220), 'M. SABLE', size=116), d.rectangle([14, 14, 786, 316], None, (90, 40, 90), 8)), (232, 214, 172), rag=0, square=True, seed=6)
    with group((0, -.60, 0), 0) as e: e.rotation_euler = (math.radians(-22), 0, math.radians(3)); box(0, .008, 0, .52, .010, .215, flat((.72, .62, .44)), .002); pane(0, 0, 0, .515, .212, paper(p, .85))
@prop('secret_rory', 60, -12)
def _():
    def dr(im, d):
        W, H = im.size; text(d, (W / 2, 120), 'Ode to a Marrow', 'fell-italic', 118, (30, 74, 40), w=860); d.line([(200, 200), (800, 196)], (30, 74, 40), 6); r = np.random.RandomState(1)
        for v in range(4): [scrawl(d, 130, 290 + v * 190 + i * 40, 400 + 90 * (i % 2), 1, 0, (56, 52, 72), 6, v * 4 + i) for i in range(4)]
        P = spline([(640, 640, 0), (700, 520, 0), (840, 440, 0), (930, 500, 0), (900, 640, 0), (760, 760, 0), (650, 740, 0), (640, 640, 0)], 70); d.polygon([(p[0], p[1]) for p in P], (54, 104, 48), (24, 50, 26)); [d.line([(p[0], p[1]) for p in spline([(660 + i * 26, 720 - i * 6, 0), (750 + i * 22, 580 + i * 20, 0), (890 + i * 4, 490 + i * 40, 0)], 20)], (132, 164, 84), 9) for i in range(4)]; d.line([(900, 470), (950, 420)], (90, 110, 50), 16); text(d, (W - 90, H - 90), 'R. Fennick', 'gochi', 110, BLUE, 'rm')
    leaf_(sheetpic('ode', 1000, 1240, dr, seed=24, folds=(('h', .5),)), 1.0, 1.24, seed=7); 
@prop('secret_thrupp', 24, -24)
def _():
    w = wood((.36, .15, .05), 'x', .16); d = wood((.22, .08, .03), 'z', .2); box(0, 0, 0, 1.10, .16, .05, w, .010); rod([(-.60, 0, .56), (.60, 0, .56)], .045, w, 20); [ball(s * .60, 0, .56, .050, w, n=20) for s in (-1, 1)]; prof = [(0, 0), (.030, 0), (.034, .04), (.020, .07), (.036, .14), (.044, .24), (.022, .34), (.034, .39), (.024, .44), (.03, .48), (0, .49)]; [turn(x, 0, .05, prof, d, 20) for x in (-.27, 0, .27)]; [turn(s * .50, 0, .05, [(0, 0), (.055, 0), (.055, .10), (.040, .12), (.040, .36), (.055, .38), (.055, .52), (0, .52)], w, 4, a0=45, a1=405, sharp=20) for s in (-1, 1)]
    t = brass(.3); turn(.30, -.40, 0, [(0, 0), (.19, 0), (.19, .10), (.17, .11), (.17, .085), (0, .085)], t, 48); turn(.30, -.40, 0, [(0, .088), (.168, .088)], paint((.62, .40, .10), .25), 40); p = T.label('wax', 'WAX', (150, 34, 30), (240, 214, 150), 'T', w=600, h=600, size=190); 
    with group((.02, -.50, .03), 0) as e: e.rotation_euler = (math.radians(66), 0, math.radians(12)); turn(0, 0, 0, [(0, -.03), (.195, -.03), (.195, .0), (0, .0)], t, 48); mesh([(.18 * math.cos(q), .18 * math.sin(q), .002) for q in np.linspace(0, 6.28, 48, endpoint=False)], [list(range(48))], paper(p, .35), uv=[(.5 + .48 * math.cos(q), .5 + .48 * math.sin(q)) for q in np.linspace(0, 6.28, 48, endpoint=False)])
    cl = cloth_lump(stuff('cloth', (.70, .62, .46), 'linen', scale=.05), .46, 5); cl.location = (-.42, -.38, 0); cl.scale = (1, 1, .6)
# ---------- reasons ----------
def coin(x, y, z, r=.12, m=None, tilt=(0, 0)): turn(x, y, z, [(0, 0), (r, 0), (r, .020), (r * .88, .024), (r * .84, .018), (0, .018)], m or gold(), 36, tilt=tilt)
def note_(x, y, z, rot, i=0, c=(168, 188, 150)):
    def dr(im, d): W, H = im.size; d.rectangle([18, 18, W - 18, H - 18], None, (36, 74, 56), 8); d.ellipse([W / 2 - 110, 60, W / 2 + 110, H - 60], (120, 150, 120), (36, 74, 56), 6); text(d, (W / 2, H / 2), '£5', size=130, c=(24, 54, 40)); [text(d, (q, 80), '5', size=80, c=(36, 74, 56)) for q in (80, W - 80)]
    m = paper(sheetpic('fiver', 800, 400, dr, c, rag=0, square=True, seed=3, stain=.3), .85)
    with group((x, y, z), rot): box(0, 0, 0, .62, .31, .010, flat((.56, .62, .48)), .002); pane(0, -.155, .0115, .615, .305, m, tilt=90)
@prop('why_debt', 34, -18)
def _():        # an empty purse, turned out, on a pile of bills
    leaf_(sheetpic('bill2', 1000, 1300, d_bill, seed=9), .80, 1.04, .05, .10, .004, -14, seed=5, curl=.03); leaf_(sheetpic('bill3', 1000, 1300, d_bill, (214, 190, 150), seed=19), .80, 1.04, -.22, .06, .03, 16, seed=8, curl=.03); m = stuff('purse', (.24, .06, .04), 'leather', scale=.05); u = np.linspace(0, 1, 26); 
    loft(spline([(-.34, -.36, .11), (-.1, -.38, .13), (.12, -.36, .13), (.30, -.32, .11)], 26), np.interp(u, [0, .15, .85, 1], [.06, .20, .20, .05]), np.interp(u, [0, .15, .85, 1], [.04, .10, .10, .04]), m); rod(spline([(-.32, -.28, .18), (-.1, -.24, .25), (.12, -.22, .25), (.30, -.24, .17)], 20), .018, gold(), 10); rod(spline([(-.32, -.38, .20), (-.1, -.42, .27), (.12, -.40, .27), (.30, -.34, .18)], 20), .018, gold(), 10); [ball(x, -.36, .28, .026, gold(), n=12) for x in (-.03, .03)]; turn(.46, -.52, .0, [(0, 0), (.085, 0), (.085, .016), (0, .016)], copper(), 28)
@prop('why_blackmail', 56, -14)
def _():
    leaf_(sheetpic('photo2', 1060, 1000, d_photo, (222, 204, 164), rag=2, seed=12, stain=.35), .92, .87, -.10, .14, .02, 9, seed=6, curl=.04)
    def dr(im, d): r = np.random.RandomState(5); L = ['I KNOW', 'WHAT YOU', 'DID']; pal = [((236, 226, 196), INK), ((150, 30, 32), (240, 226, 190)), ((40, 62, 70), (240, 226, 190)), ((214, 176, 96), INK)]
    def dr(im, d):
        r = np.random.RandomState(5); pal = [((240, 232, 206), INK), ((150, 30, 32), (240, 226, 190)), ((40, 62, 70), (240, 226, 190)), ((214, 176, 96), INK)]
        for j, t in enumerate(('I KNOW', 'WHAT YOU', 'DID')):
            x = 90 + (0 if j < 2 else 210)
            for ch in t:
                if ch == ' ': x += 60; continue
                w = r.randint(94, 118); bg, fg = pal[r.randint(4)]; q = Image.new('RGBA', (w, 140), (*bg, 255)); ImageDraw.Draw(q).text((w / 2, 70), ch, fg, font=T.font('fell' if r.uniform() < .6 else 'alegreya', r.randint(96, 126)), anchor='mm'); q = q.rotate(r.uniform(-9, 9), expand=True, resample=Image.BICUBIC); im.paste(q, (int(x), int(90 + j * 180 + r.uniform(-12, 12))), q); x += w + 4
    leaf_(sheetpic('know', 1000, 680, dr, seed=33), .94, .64, .16, -.36, .06, -8, seed=9, curl=.05)
@prop('why_sabotage', 58, -12)
def _():        # the big day, torn in half
    p = T.path('p-cal'); 
    if not os.path.exists(p): sheetpic('cal', 1000, 1240, d_cal, seed=13, stain=.35)
    im = np.array(Image.open(p)); H, W = im.shape[:2]; n = T.noise(H, 1, 40, 8, 5)[:, 0]; cut = (W * (.62 - .22 * np.linspace(0, 1, H)) + (n - .5) * 130).astype(int); X = np.arange(W)[None]; A, B_ = im.copy(), im.copy(); A[..., 3] = A[..., 3] * (X < cut[:, None]); B_[..., 3] = B_[..., 3] * (X > cut[:, None] + 4); ed = np.abs(X - cut[:, None]) < 14; A[ed, :3] = (244, 236, 214); B_[ed, :3] = (244, 236, 214); Image.fromarray(A).save(T.path('p-calA')); Image.fromarray(B_).save(T.path('p-calB')); leaf_(T.path('p-calA'), 1.0, 1.24, -.10, .02, .004, 5, seed=4); leaf_(T.path('p-calB'), 1.0, 1.24, .12, -.06, .02, -11, seed=6)
@prop('why_bribe', 28, -20)
def _():
    [note_(-.10 + .01 * (i % 3), .02, .012 * i, 8 + (i * 37 % 7) - 3) for i in range(9)]; box(-.10, .02, .108, .12, .335, .004, paint((.52, .05, .05), .5), .001, 8); note_(.22, -.32, .0, -24)
    for x, y, n, s in ((.42, .14, 9, 1), (.60, -.06, 6, 2), (.36, -.10, 4, 3)): r = np.random.RandomState(s); [coin(x + r.uniform(-.008, .008), y + r.uniform(-.008, .008), i * .024, .11) for i in range(n)]
    coin(.02, -.42, .0, .11); coin(.62, -.34, .0, .11)
@prop('why_justice', 8, -14)
def _():
    b = gold(); turn(0, 0, 0, [(0, 0), (.26, 0), (.26, .03), (.20, .05), (.06, .09), (.03, .16), (.045, .22), (.022, .28), (.022, .80), (.04, .84), (.03, .90), (.0, .98)], b, 40); rod(spline([(-.48, 0, .86), (-.24, 0, .93), (0, 0, .90), (.24, 0, .93), (.48, 0, .86)], 40), [.012, .020, .024, .020, .012], b, 12)
    for s in (-1, 1):
        x = s * .48; [rod([(x, 0, .86), (x + .19 * math.cos(t), .19 * math.sin(t), .42)], .0055, b, 6) for t in (.5, 2.6, 4.7)]; turn(x, 0, .36, [(0, 0), (.10, .01), (.17, .035), (.20, .06), (.205, .065), (.19, .065), (.10, .028), (0, .02)], b, 40)
    p = sheetpic('scroll', 500, 300, lambda im, d: None, rag=0, square=True); loft([(-.60, -.02, .43), (-.36, -.02, .43)], [.05, .05], [.05, .05], paper(p, .8), 20); rod([(-.48 + .053 * 0, -.02 + .053 * math.cos(t), .43 + .053 * math.sin(t)) for t in np.linspace(0, 6.3, 24)], .010, paint((.52, .04, .05), .4), 8); m = iron((.10, .10, .11)); turn(.48, 0, .38, [(0, 0), (.10, 0), (.10, .03), (.045, .06), (.045, .10), (.0, .10)], m, 24); rod([(.48 + .035 * math.cos(t), 0, .505 + .035 * math.sin(t)) for t in np.linspace(0, 6.3, 20)], .011, m, 8)
@prop('why_dream', 4, -12)
def _():        # a star with bulbs round it, like the front of a theatre
    b = gold(); P = [(math.sin(math.pi * i / 5) * (.52 if i % 2 == 0 else .215), .56 + math.cos(math.pi * i / 5) * (.52 if i % 2 == 0 else .215)) for i in range(10)]; sc = lambda k: [(x * k, .56 + (z - .56) * k) for x, z in P]; slab(P, 0, .09, b, .012); slab(sc(.84), -.05, .03, paint((.36, .02, .04), .3), .006); gl = glow((1, .74, .34), 7)
    for i in range(10):
        a, c = np.array(sc(.92)[i]), np.array(sc(.92)[(i + 1) % 10]); [ball(*(a + (c - a) * t)[[0]], -.055, (a + (c - a) * t)[1], .026, gl, n=12) for t in (0, .33, .67)]
    slab(sc(.46), -.075, .03, b, .008)
@prop('why_profit', 26, -20)
def _():        # a crate for Vienna, packed with somebody else's treasures
    w = wood((.44, .26, .11), 'x', .7); st = flat((.72, .56, .26)); 
    for z in (0, .15, .30): box(0, -.32, z, 1.0, .04, .135, w, .006); box(0, .32, z, 1.0, .04, .135, w, .006); [box(s * .50, 0, z, .04, .60, .135, w, .006) for s in (-1, 1)]
    [box(s * .44, -.345, 0, .09, .03, .44, wood((.36, .20, .08), 'z', .7), .006) for s in (-1, 1)]; r = np.random.RandomState(4); box(0, 0, .30, .96, .60, .04, flat((.36, .24, .08)), 0)
    for i in range(170): x, y, a = r.uniform(-.46, .46), r.uniform(-.28, .28), r.uniform(0, 6.3); rod(spline([(x, y, .34), (x + .06 * math.cos(a), y + .06 * math.sin(a), .34 + r.uniform(.03, .10)), (x + .14 * math.cos(a), y + .14 * math.sin(a), .35)], 5), .006, st, 4)
    with group((-.22, .02, .30), -20, 0, .52): PROPS['egg'][0]()
    with group((.24, .06, .33), 14, 0, .52): PROPS['tiara'][0]()
    p = sheetpic('vienna', 900, 420, lambda im, d: (text(d, (450, 150), 'VIENNA', size=170), text(d, (450, 300), 'with care', 'fell-italic', 100), d.rectangle([20, 20, 880, 400], None, (150, 30, 30), 12)), (232, 212, 166), rag=0, square=True, seed=2); pane(0, -.343, .10, .56, .26, paper(p, .85))
@prop('why_ruin', 10, -18)
def _():        # the house itself, broken like a china ornament
    wl, rf, wn = paint((.62, .54, .42), .25), paint((.24, .06, .06), .22), flat((.95, .62, .22), .5, 1.2); bk = flat((.03, .02, .03)); box(0, 0, 0, 1.25, .62, .05, wood((.10, .04, .02), 'x', .25), .012)
    def half(s):
        J = [(0, .05), (.05 * s, .20), (-.03 * s, .34), (.06 * s, .48), (0, .62)]; out = [(s * .50, .05), (s * .50, .50)]; P = J + [(s * .03, .80)] * 0 + out[::-1]; slab(P if s > 0 else P[::-1], 0, .40, wl, .006); slab([(s * .56, .48), (s * .56, .52), (s * .16, .82), (s * .02, .80), (.06 * s, .62), (0, .50)], 0, .46, rf, .008)
        for x in (.18, .36):
            for z in (.13, .32): box(s * x, -.205, z, .085, .012, .12, wn, .003); box(s * x, -.212, z, .010, .012, .12, bk, 0); box(s * x, -.212, z + .055, .085, .012, .010, bk, 0)
        box(s * .36, .06, .66, .09, .09, .22, wl, .006)
    with group((-.05, 0, 0), 0) as e: e.rotation_euler = (0, math.radians(-7), 0); half(-1)
    with group((.08, 0, 0), 0) as e: e.rotation_euler = (0, math.radians(9), 0); half(1)
    r = np.random.RandomState(6); [slab([(x + k * math.cos(a + q), y + k * .8 * math.sin(a + q)) for q in (0, 1.9, 3.6)], .06, .03, rf if i % 2 else wl, .003, 'xy') for i, (x, y, k, a) in enumerate((r.uniform(-.42, .42), r.uniform(-.30, -.23), r.uniform(.03, .06), r.uniform(0, 6)) for _ in range(9))]
@prop('why_rescue', 12, -16)
def _():        # a treasure kept safe under a glass dome
    w = wood((.10, .035, .016), 'x', .2); turn(0, 0, 0, [(0, 0), (.44, 0), (.44, .04), (.40, .07), (.40, .10), (0, .10)], w, 56); turn(0, 0, .10, [(.37, 0), (.385, .006), (.37, .02)], gold(), 56)
    with group((0, 0, .10), 0, 0, .86): PROPS['egg'][0]()
    th = np.linspace(0, math.pi, 50); rod([(.365, 0, .11)] + [(.365 * math.cos(t), 0, .72 + .365 * math.sin(t)) for t in th] + [(-.365, 0, .11)], .010, paint((.66, .86, .88), .05), 8); ball(0, 0, 1.12, .035, gold(), n=16); fl = flat((.92, 1, 1), .4, .7); slab([(-.33 + .02 * math.sin(q * 3), .30 + .5 * q) for q in np.linspace(0, 1, 10)] + [(-.29 + .02 * math.sin(q * 3), .30 + .5 * q) for q in np.linspace(1, 0, 10)], -.01, .002, fl, 0)
    return lambda i, a: holes(i, a, (.62, .86, .88), .26)
@prop('why_reclaim', 40, -14)
def _():        # the old house book, open at the page where somebody wrote "found"
    lea = stuff('leather', (.20, .07, .03), 'leather', scale=.05); box(0, 0, 0, 1.36, .92, .03, lea, .01); pg = paint((.72, .62, .42), .8); n = 24
    def page(s, name, dr):
        p = sheetpic(name, 900, 1200, dr, (224, 204, 156), rag=0, square=True, seed=len(name), stain=.7); g = [[(s * (.01 + .63 * u), -.42 + .84 * v, .035 + .09 * math.sin(min(1, u * 1.12) * math.pi) ** .8 * (1 - .45 * u) + .02) for u in np.linspace(0, 1, n)] for v in np.linspace(0, 1, 6)]; uv = [((u if s > 0 else 1 - u), v) for v in np.linspace(0, 1, 6) for u in np.linspace(0, 1, n)]; g2 = [q for r in g for q in r]; mesh(g2, [[i * n + j, i * n + j + 1, (i + 1) * n + j + 1, (i + 1) * n + j] for i in range(5) for j in range(n - 1)], paper(p, .85), uv=uv, sharp=180, solid=.004); [mesh([(x, y, z - .008 * k) for x, y, z in g2], [[i * n + j, i * n + j + 1, (i + 1) * n + j + 1, (i + 1) * n + j] for i in range(5) for j in range(n - 1)], pg, sharp=180) for k in (1, 2, 3)]
    def L_(im, d): text(d, (450, 120), 'Gullwick House', size=100); text(d, (450, 220), '1822', size=84); P = spline([(180, 640, 0), (260, 740, 0), (620, 750, 0), (740, 620, 0)], 40); d.polygon([(p[0], p[1]) for p in P], None, INK); d.line([(p[0], p[1]) for p in P] + [(180, 640)], INK, 8); [d.line([(x, 640), (x - 20, 340 + k)], INK, 8) for x, k in ((330, 40), (470, 0), (600, 60))]; [d.polygon([(x, y), (x + 100, y + 60), (x - 6, y + 110)], None, INK, 6) for x, y in ((320, 420), (458, 380), (590, 440))]; [d.arc([80 + i * 130, 740, 210 + i * 130, 820], 180, 350, INK, 6) for i in range(6)]; text(d, (450, 960), 'Lost with all her cargo', 'fell-italic', 76, w=800); scrawl(d, 120, 1040, 640, 2, 60, (80, 60, 50), 5, 3)
    def R_(im, d):
        for i, t in enumerate(('1 gull, moonstone', '1 astrolabe', '1 silver bird', '1 ship’s lamp', '1 tiara', '1 egg, jewelled')): y = 150 + i * 160; text(d, (60, y), t, 'fell-italic', 82, anchor='lm', w=470); text(d, (850, y), 'found', 'gochi', 118, (164, 28, 30), 'rm'); d.line([(60, y + 56), (850, y + 56)], (150, 124, 84), 3)
    page(-1, 'reclaimL', L_); page(1, 'reclaimR', R_); rod(spline([(0, .42, .07), (.02, .1, .10), (-.01, -.3, .08), (.03, -.54, .02)], 24), .012, paint((.52, .04, .05), .5), 8)
