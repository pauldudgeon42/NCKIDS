"""Papers, timers, watches, secrets, and pictures for the reasons people do things."""
from props import *; from props2 import many, pillow, cloth_lump, keyhole
from props1 import steam
CREAM = (226, 208, 168)
def paperprop(name, w, h, draw, elev=64, az=-12, extra=None, **k):
    @prop(name, elev, az)
    def _(): p = sheetpic(name, 1000, int(1000 * h / w), draw, **k); leaf_(p, w, h, curl=.05, seed=sum(map(ord, name)) % 97); return extra() if extra else None
# ---------- the Magpie's orders ----------
ORDERS = {'size_small': ['Borrow the tool', 'during supper.', 'It fits in a pocket.'], 'size_big': ['Borrow the tool', 'during supper.', 'Too long for a pocket.'], 'metal_true': ['Tuck it inside.', 'Metal will clang.'], 'metal_false': ['Tuck it inside.', 'Not a metal thing.'], 'tone_threat': ['Do as I say,', 'or you will', 'be sorry.'], 'tone_promise': ['Do this one thing,', 'and I will', 'help you.'], 'letter': None, 'last_true': ['Tonight I must', 'do it myself.', 'Metal will clang.'], 'last_false': ['Tonight I must', 'do it myself.', 'Not a metal thing.']}
for n_, L_ in ORDERS.items():
    def draw(im, d, L=L_, n=n_):
        W, H = im.size
        if L: k = 128; y0 = 250 if len(L) == 3 else 300; [text(d, (W / 2, y0 + i * k * 1.32), t, 'fell-italic', 132, w=860) for i, t in enumerate(L)]; y = y0 + len(L) * k * 1.32 + 10
        else: scrawl(d, 120, 230, 760, 6, 100, (58, 48, 52), 7, 4); y = 830
        featherink(im, W / 2 + (170 if L else 180), (y + H) / 2 + 20, int(min(620, (H - y) * 1.30)), -52)
        if n == 'tone_threat': d.line([(120, y - 70), (640, y - 88)], RED, 9)
    paperprop(n_, 1.0, 1.22, draw, folds=(('h', .5), ('v', .5)), seed=sum(map(ord, n_)) % 50)
@prop('mag', 40, -30, 42)
def _(): feather(0, 0, .02, 1.0, 52, 0, w=.36)
@prop('envelope', 50, -14)
def _():
    m = paper(sheetpic('env', 1200, 800, lambda im, d: None, (206, 178, 126), rag=0, square=True, seed=3), .85, spec=.15); w, h = 1.2, .8; box(0, 0, 0, w, h, .02, m, .004); pane(0, -h / 2, .0215, w, h, m, tilt=90)
    fl = lambda pts, z, dz: mesh([(x, y, z + q * dz) for x, y, q in pts], [list(range(len(pts)))], m, solid=.008, uv=[(x / w + .5, y / h + .5) for x, y, q in pts]); fl([(-w / 2, -h / 2, 0), (w / 2, -h / 2, 0), (.05, .06, 1), (-.05, .06, 1)], .026, .010); fl([(-w / 2 + .004, h / 2 - .004, 0), (-.06, -.09, 1), (.06, -.09, 1), (w / 2 - .004, h / 2 - .004, 0)], .036, .020)
    wx = paint((.42, .015, .022), .22, .8); r = np.random.RandomState(3); mesh([(q * math.cos(t) * (1 + .10 * math.sin(3 * t + 1) + .05 * math.sin(7 * t)), -.07 + q * math.sin(t) * (1 + .10 * math.sin(3 * t + 1) + .05 * math.sin(7 * t)), z) for q, z in ((.150, .05), (.150, .080), (.125, .090), (.105, .078)) for t in np.linspace(0, 2 * math.pi, 48, endpoint=False)], [[i * 48 + j, i * 48 + (j + 1) % 48, (i + 1) * 48 + (j + 1) % 48, (i + 1) * 48 + j] for i in range(3) for j in range(48)] + [[144 + j for j in range(48)]], wx, sharp=50)
    hi = paint((.60, .03, .04), .2, .8); P = spline([(-.055, -.07, .086), (0, -.02, .09), (.055, -.07, .086), (0, -.12, .09), (-.055, -.07, .086)], 30); rod(P, .008, hi, 8); ball(0, -.07, .084, .020, hi, (1, 1, .5), 12)
# ---------- why ----------
def d_bill(im, d):
    W, H = im.size; text(d, (W / 2, 120), 'GRIMBLE & SONS', size=92, c=(60, 40, 36)); d.line([(90, 190), (W - 90, 190)], INK, 5); d.rectangle([110, 250, 640, 340], (40, 30, 28), None)
    for i in range(5): y = 430 + i * 92; scrawl(d, 110, y, 430, 1, 0, (74, 62, 60), 6, i); text(d, (W - 110, y), f'£{[14, 9, 31, 6, 60][i]}', size=70, anchor='rm', c=(74, 62, 60)); d.line([(110, y + 40), (W - 110, y + 40)], (150, 130, 100), 2)
    t = Image.new('RGBA', (900, 300), (0, 0, 0, 0)); q = ImageDraw.Draw(t); q.rectangle([12, 12, 888, 288], None, (178, 22, 28, 235), 16); text(q, (450, 150), 'FINAL DEMAND', size=120, c=(178, 22, 28, 235), w=820); t = t.rotate(14, expand=True, resample=Image.BICUBIC); t = t.resize((int(t.width * .92), int(t.height * .92))); im.paste(t, (int(W / 2 - t.width / 2), 760), t)
def d_photo(im, d):
    W, H = im.size; d.rectangle([60, 60, W - 60, H - 230], (118, 92, 62)); sky_ = [(196, 172, 128), (168, 142, 100)]; d.rectangle([60, 60, W - 60, 560], sky_[0]); d.polygon([(60, 560), (60, 420), (330, 330), (700, 400), (W - 60, 320), (W - 60, 560)], sky_[1]); d.rectangle([60, 560, W - 60, H - 230], (106, 82, 54))
    for x, k, c, hat in ((300, 1.0, (58, 42, 30), 0), (530, 1.12, (72, 52, 36), 1), (760, .95, (50, 38, 30), 2)):
        y = 540; d.polygon([(x - 120 * k, H - 230), (x - 104 * k, y + 60), (x - 50 * k, y - 10), (x + 50 * k, y - 10), (x + 104 * k, y + 60), (x + 120 * k, H - 230)], c); d.polygon([(x - 26 * k, y - 8), (x + 26 * k, y - 8), (x, y + 110 * k)], (214, 194, 154))
        if hat != 1: d.ellipse([x - 62 * k, y - 170 * k, x + 62 * k, y - 6], (206, 176, 132)); d.pieslice([x - 68 * k, y - 186 * k, x + 68 * k, y - 40 * k], 180, 360, (44, 32, 24)); [d.ellipse([x + s * 24 - 7, y - 92 * k - 7, x + s * 24 + 7, y - 92 * k + 7], (50, 36, 26)) for s in (-1, 1)]; d.arc([x - 24, y - 72 * k, x + 24, y - 40 * k], 20, 160, (90, 60, 44), 5)
        else: d.polygon([(x - 78, y - 178), (x - 20, y - 200), (x + 66, y - 186), (x + 88, y - 90), (x + 74, y + 4), (x - 10, y + 22), (x - 84, y - 6), (x - 92, y - 96)], (14, 12, 12)); d.line([(x - 78, y - 178), (x - 20, y - 200), (x + 66, y - 186), (x + 88, y - 90), (x + 74, y + 4), (x - 10, y + 22), (x - 84, y - 6), (x - 92, y - 96), (x - 78, y - 178)], (236, 222, 190), 8)
    d.rectangle([60, 60, W - 60, H - 230], None, (92, 70, 46), 5)
DAY = 18
def d_cal(im, d):
    W, H = im.size; d.rectangle([0, 0, W, 210], (150, 30, 32)); text(d, (W / 2, 108), 'NOVEMBER', size=130, c=(240, 224, 184)); [text(d, (92 + i * 136, 280), 'MTWTFSS'[i], size=74, c=(120, 84, 70)) for i in range(7)]; n = 1
    for r in range(5):
        for c in range(7):
            if r == 0 and c < 2 or n > 30: continue
            text(d, (92 + c * 136, 390 + r * 128), str(n), size=88, c=(60, 46, 46))
            if n == DAY: cx, cy = 92 + c * 136, 390 + r * 128
            n += 1
    P = spline([(cx + 84 * math.cos(t) * (1 + .06 * math.sin(3 * t)), cy + 66 * math.sin(t), 0) for t in np.linspace(-2.2, 4.6, 22)], 120); d.line([(p[0], p[1]) for p in P], (190, 24, 30), 15, 'curve'); text(d, (W / 2, H - 120), 'YOUR BIG CHANCE', 'fell-italic', 118, (190, 24, 30), w=860); d.line([(cx, cy + 78), (cx - 20, H - 210)], (190, 24, 30), 9)
@prop('topic_money', 58, -14)
def _():
    leaf_(sheetpic('bill', 1000, 1300, d_bill, folds=(('h', .34), ('h', .67)), seed=8), 1.0, 1.3, seed=4); mesh([(x, y, .0165) for x, y in ((-.40, .27), (.15, .275), (.155, .385), (-.395, .39))], [[0, 1, 2, 3]], flat((.02, .014, .014))); feather(-.10, .30, .05, .42, -66, 6, w=.16); pin(.04, .345)
def pin(x, y, z=.06): rod([(x + .02, y - .02, .0), (x, y, z + .03)], .007, silver(), 8); ball(x, y, z + .045, .028, jewel((.50, .02, .03)), n=14)
@prop('topic_past', 58, -14)
def _():
    leaf_(sheetpic('photo', 1060, 1000, d_photo, (222, 204, 164), rag=2, seed=11, folds=(('v', .84),), stain=.35), 1.2, 1.13, seed=6, curl=.07); feather(.30, .22, .04, .58, -34, 5, w=.20); pin(.43, .42)
@prop('topic_future', 58, -14)
def _(): leaf_(sheetpic('cal', 1000, 1240, d_cal, seed=13, stain=.35), 1.0, 1.24, seed=9); feather(-.34, -.36, .05, .60, -58, 5, w=.20); pin(.02, -.06)
@prop('item_code', 60, -12)
def _():
    def dr(im, d): text(d, (500, 150), 'Drawer,', 'gochi', 150, BLUE); text(d, (500, 290), 'in case I forget', 'gochi', 112, BLUE); [(text(d, (150, 460 + i * 170), t, 'gochi', 100, INK, 'lm'), d.rounded_rectangle([600, 395 + i * 170, 760, 525 + i * 170], 14, None, INK, 9), text(d, (680, 462 + i * 170), '?', 'gochi', 120, RED)) for i, t in enumerate(('First', 'then', 'then'))]; featherless(d)
    leaf_(sheetpic('code', 1000, 1000, dr, (236, 220, 160), seed=17, rag=3), 1.0, 1.0, seed=2, curl=.09)
def featherless(d): d.line([(130, 350), (870, 340)], BLUE, 6)
@prop('item_sheet', 60, -12)
def _():
    def dr(im, d):
        text(d, (600, 110), 'For the piano', 'fell-italic', 110)
        for s in (0, 1):
            y = 250 + s * 330; [d.line([(70, y + i * 38), (1130, y + i * 38)], INK, 4) for i in range(5)]; d.line([(1130, y), (1130, y + 152)], INK, 8); d.ellipse([84, y + 62, 136, y + 114], None, INK, 9); d.line([(118, y - 36), (112, y + 190)], INK, 8); d.arc([92, y - 48, 140, y + 60], 200, 420, INK, 9); d.arc([70, y + 34, 156, y + 138], 90, 330, INK, 9)
            for i, k in enumerate(([3, 1, 2], [0, 2, 4])[s]): x = 330 + i * 270; yy = y + k * 38 + 19; d.ellipse([x - 32, yy - 23, x + 32, yy + 23], INK); d.line([(x + 28, yy), (x + 28, yy - 130)], INK, 9)
    p = sheetpic('music', 1200, 940, dr, seed=21, rag=14, folds=(('v', .5),)); leaf_(p, 1.25, .98, seed=5, curl=.08)
@prop('item_key', 34, -20)
def _():
    m = brass(.2); th = np.linspace(0, 2 * math.pi, 40); rod([(-.42 + .13 * math.cos(t), .13 * math.sin(t), .04) for t in th], .030, m, 12); rod([(-.28, 0, .04), (.36, 0, .04)], .032, m, 14); [turn(x, 0, .04, [(0, 0), (.05, 0), (.05, .024), (0, .024)], m, 20, axis='x') for x in (-.26, -.20, .16)]; box(.28, -.10, .022, .11, .16, .036, m, .004); box(.24, -.15, .020, .024, .07, .042, flat((.02, .01, .01)), 0)
    lb = sheetpic('tag', 700, 380, lambda im, d: (scrawl(d, 170, 150, 430, 1, 0, INK, 13, 3), scrawl(d, 210, 262, 300, 1, 0, INK, 9, 5), d.rectangle([24, 24, 676, 356], None, RED, 8)), (232, 214, 168), rag=0, square=True); box(.10, -.52, .0, .62, .34, .012, flat((.72, .62, .44)), .004); pane(.10, -.69, .0135, .60, .325, paper(lb, .85), tilt=90); rod(spline([(-.17, -.52, .02), (-.36, -.44, .06), (-.52, -.20, .03), (-.50, .0, .06), (-.40, .10, .09)], 30), .010, flat((.55, .06, .05)), 8); ball(-.165, -.52, .014, .026, gold(), (1, 1, .4), 14)
# ---------- the clockwork timer ----------
def timer(face=True):
    b = brass(.24); w = wood((.10, .035, .016), 'x', .28); box(0, 0, 0, .84, .46, .10, w, .012); box(0, .04, .10, .74, .30, .52, brass(.32, (.62, .38, .13)), .02); turn(0, -.115, .38, [(0, 0), (.225, 0), (.235, .03), (.21, .045), (0, .045)][::-1], b, 48, axis='y'); pane(0, -.163, .18, .40, .40, paper(T.clock('tdial', hour=9.0), .5, emit=.12), poly=[(.20 * math.cos(t), .20 + .20 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 48, endpoint=False)])
    for s in (-1, 1): turn(s * .22, .04, .62, [(0, 0), (.095, 0), (.10, .03), (.07, .08), (0, .10)], b, 28)
    rod([(0, .04, .62), (0, .04, .74)], .016, b, 8); ball(0, .04, .76, .034, b); r_, bk = paint((.50, .03, .03), .4), paint((.02, .02, .02), .4); rod(spline([(.36, .02, .20), (.52, .0, .24), (.60, -.08, .10), (.78, -.10, .02), (.92, -.20, .01)], 30), .017, r_, 8); rod(spline([(.36, .06, .14), (.50, .10, .16), (.62, .02, .04), (.80, .02, .02), (.96, -.06, .01)], 30), .017, bk, 8)
    def cog(x, z, k, n, y=-.12): P = [(x + (k if (i % 4) < 2 else k * .82) * math.cos(2 * math.pi * (i + .5) / (4 * n)), z + (k if (i % 4) < 2 else k * .82) * math.sin(2 * math.pi * (i + .5) / (4 * n))) for i in range(4 * n)]; slab(P, y, .02, gold(), .002); ball(x, y - .012, z, k * .2, dull(), n=10)
    feather(-.02, -.13, .60, .62, 60, 42, w=.22)   # stuck to the lid: the Magpie signs everything
    cog(.285, .235, .085, 12); cog(.300, .385, .062, 10); cog(-.285, .20, .070, 11)
def windkey(s=1): b = gold(); rod([(.30 * s, -.12, .52), (.30 * s, -.30, .52)], .018, b, 8); [rod([(.30 * s + k * .080 + .072 * math.cos(t), -.31, .52 + .060 * math.sin(t)) for t in np.linspace(0, 6.3, 24)], .013, b, 8) for k in (-1, 1)]
@many('timer_hair', ['dark', 'red', 'silver'], 10, -16)
def _(v):
    timer(); c = {'dark': (.008, .005, .005), 'red': (.95, .20, .03), 'silver': (.95, .95, .92)}[v]
    with noink(): rod(spline([(.22, -.145, .20), (.30, -.150, .30), (.24, -.150, .40), (.34, -.155, .43), (.42, -.17, .30), (.52, -.19, .40), (.60, -.2, .22), (.72, -.22, .30), (.80, -.24, .12)], 90), .0070, material('hair', c, .3, spec=.8, emit=0 if v == 'dark' else .4), 6)
@many('timer_height', ['tall', 'short'], 8, -20)
def _(v):
    w = wood((.12, .055, .025), 'x', .6)
    if v == 'tall':
        box(.05, .08, 1.30, 1.9, .52, .20, w, .02); box(-.62, .08, .30, .20, .24, 1.0, wood((.10, .045, .02), 'z', .6), .02); rod([(-.55, .06, .78), (-.12, .06, 1.30)], .06, w, 6)
        with group((.15, .02, 1.50), 0): timer()
        r_, bk = paint((.50, .03, .03), .4), paint((.02, .02, .02), .4); rod(spline([(.80, -.10, 1.53), (1.02, -.20, 1.50), (.92, -.22, 1.1), (.80, -.2, .7), (.86, -.2, .30), (.74, -.2, .06)], 40), .017, r_, 8); rod(spline([(.90, -.06, 1.53), (1.10, -.20, 1.46), (1.06, -.22, 1.0), (.92, -.2, .6), (1.0, -.2, .22), (.92, -.2, .0)], 40), .017, bk, 8)
    else:
        z = .62; m = worn('zinc', (.44, .48, .50), .35, 1, (.16, .13, .10)); turn(0, 0, 0, [(0, 0), (.42, 0), (.42, .03), (.40, .035), (.31, z - .02), (.31, z), (0, z)], m, 48); turn(0, 0, .30, [(.360, 0), (.372, .01), (.360, .02)], m, 48); rod(spline([(-.39, -.10, .10), (-.30, -.40, .02), (.0, -.50, .015), (.30, -.40, .02), (.39, -.10, .10)], 30), .012, iron(), 8)
        p = T.path('p-scuff'); W = 800; im = np.zeros((W, W, 3)) + np.array([122, 130, 132]); im *= (.72 + .5 * T.noise(W, W, 120, 5, 5))[..., None]; t = Image.new('L', (W, W), 0); d = ImageDraw.Draw(t); [(d.ellipse([x - 70, 190, x + 70, 470], 255), d.rounded_rectangle([x - 52, 500, x + 52, 620], 40, 255)) for x in (290, 510)]; k = (np.array(t.filter(ImageFilter.GaussianBlur(3))) / 255 * (.55 + .7 * T.noise(W, W, 18, 6, 4)))[..., None]; im = im * (1 - k) + np.array([46, 32, 22]) * k; Image.fromarray(np.clip(im, 0, 255).astype(np.uint8)).save(p); pane(0, -.31, z + .003, .62, .62, paper(p, .5, metal=.5), tilt=90, poly=[(.305 * math.cos(t), .31 + .305 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 48, endpoint=False)])
        with group((.82, .25, 0), 0, 0, .62): timer()
PROPS['timer_height_short'] = (PROPS['timer_height_short'][0], 32, -20, 0, 1.0)
@many('timer_hand', ['left', 'right'], 8, -10)
def _(v):
    timer(); s = 1 if v == 'right' else -1; windkey(s); m = flat((1, .92, .68), .2, .9); r = np.random.RandomState(5); turn(.30 * s, -.118, .52, [(0, 0), (.05, 0), (.05, .01), (0, .01)][::-1], dull(), 24, axis='y')
    a0 = 0 if s > 0 else math.pi      # bright scratches fan out on the side the winding hand comes from
    for i in range(12): a = a0 + r.uniform(-1.15, 1.15); q, L = r.uniform(.070, .10), r.uniform(.05, .10); rod([(.30 * s + q * math.cos(a), -.122, .52 + q * math.sin(a)), (.30 * s + (q + L) * math.cos(a + .3 * s), -.122, .52 + (q + L) * math.sin(a + .3 * s))], [.007, .0015], m, 5)
@many('timer_scent', ['pipe smoke', 'lavender', 'peppermint'], 12, -16)
def _(v):
    from props2 import smell
    with group((0, 0, .16), 0): timer()
    rg = stuff('rag', (.46, .36, .27), 'linen', (.28, .21, .16), scale=.05); g = []
    for i in range(16): t = i / 15; g.append([(x, y - .05 * math.sin(k * 9 + t * 5) * .5, .02 + .44 * (1 - t) ** 1.3 * (1 - .55 * math.exp(-((x) / .20) ** 2)) + .02 * math.sin(k * 14)) for k, (x, y) in enumerate([(q, -.20 - .20 * t - .06 * math.cos(q * 5)) for q in np.linspace(-.60, .60, 40)])]) if False else None
    o = cloth_lump(rg, 1.75, 8); o.location = (.02, -.04, -.02); o.scale = (1, .86, .72); sheet([[(x + .02 * math.sin(y * 20), y, .64 + .10 * math.exp(-((x) / .22) ** 2) * 0 + .012 * math.sin(x * 22 + y * 9) - max(0, abs(x) - .36) * 2.2) for x in np.linspace(-.56, .56, 40)] for y in np.linspace(-.02, .32, 10)], rg, .014, 1) if False else None
    mesh([(0, .05, 0), (0, .05, 1.30), (.001, .05, 1.30)], [[0, 1, 2]], flat((.38, .30, .24))); n = {'pipe smoke': 'z_pipe', 'lavender': 'z_lavender', 'peppermint': 'z_peppermint'}[v]; c = {'pipe smoke': (.62, .64, .68), 'lavender': (.62, .52, .82), 'peppermint': (.70, .90, .84)}[v]; return lambda i, a: smell(i, a, n, c)
@many('timer_place', ['staff', 'guest'], 10, -16)
def _(v):
    if v == 'staff':
        timer(); g = stuff('green', (.04, .34, .12), 'knit', scale=.6); z = .30
        for dz in (0, .05): rod(spline([(-.40, -.20, z + dz), (-.2, -.235, z + dz - .01), (.0, -.24, z + dz + .01), (.2, -.235, z + dz - .01), (.40, -.20, z + dz), (.44, .05, z + dz), (.40, .22, z + dz), (-.40, .22, z + dz), (-.44, .05, z + dz), (-.40, -.20, z + dz)], 90), .021, g, 10)
        for s in (-1, 1): rod(spline([(0, -.26, z + .02), (s * .10, -.30, z + .11), (s * .19, -.30, z + .04), (s * .08, -.29, z - .02), (0, -.27, z + .02)], 30), .020, g, 10); rod(spline([(0, -.27, z + .01), (s * .08, -.30, z - .10), (s * .13, -.32, z - .24), (s * .10, -.34, z - .30)], 24), .020, g, 10)
        ball(0, -.275, z + .02, .040, g, n=14); b = gold(); x, y, zz = .10, -.345, -.02; rod([(x + .040 * math.cos(t), y, z - .33 + .040 * math.sin(t)) for t in np.linspace(0, 6.3, 24)], .010, b, 8)
    else:
        with group((0, 0, .055), 0): timer()
        def dr(im, d): d.rectangle([20, 20, 1180, 540], None, (120, 34, 30), 10); text(d, (640, 110), 'ADMIT ONE', size=90); text(d, (700, 300), 'ISLAND FERRY', size=136, c=(120, 34, 30), w=860); text(d, (700, 440), 'No. 0417', size=84); d.line([(230, 40), (230, 520)], (120, 34, 30), 5); d.ellipse([90, 230, 170, 310], (20, 14, 12))
        p = sheetpic('ferry', 1200, 560, dr, (226, 160, 138), rag=0, seed=5, square=True, stain=.3); m = paper(p, .85); box(.0, -.20, .028, .86, .40, .010, m, .001); 
        with group((-.02, -.47, .004), 0): pane(0, -.24, 0, 1.0, .47, m, tilt=88)
PROPS['timer_place_guest'] = (PROPS['timer_place_guest'][0], 28, -12, 0, 1.0)
# ---------- the Magpie's reasons ----------
@many('wedge', ['sold', 'kept'], 60, -12)
def _(v):
    def dr(im, d):
        W, H = im.size; text(d, (W / 2, 110), 'The Gullwick', size=100); y = 230
        if v == 'kept': 
            text(d, (W / 2, y), 'SALE', size=190, c=(120, 34, 30)); r = np.random.RandomState(2)
            for i in range(26): d.line([(270 + r.uniform(-30, 30), y + r.uniform(-70, 70)), (730 + r.uniform(-30, 30), y + r.uniform(-70, 70))], (16, 14, 20), 11)
            d.polygon([(420, y - 20), (470, y - 44), (560, y - 20), (610, y + 10), (560, y + 40), (450, y + 34)], (4, 3, 4))
        else: text(d, (W / 2, y), 'SALE', size=190, c=(120, 34, 30))
        text(d, (W / 2, 360), 'on Saturday', 'fell-italic', 84); d.line([(110, 420), (890, 420)], INK, 4)
        for i, t in enumerate(('A moonstone gull', 'An astrolabe', 'A silver bird', 'A ship’s lamp', 'A tiara', 'An egg')):
            y = 500 + i * 118; text(d, (110, y), t, size=74, anchor='lm')
            if v == 'sold': text(d, (905, y), ['9,000 S', '4,500 S', '12,000 S', '6,000 S', '15,000 S', '20,000 S'][i], 'gochi', 82, (34, 58, 120), 'rm')
            else: scrawl(d, 640, y, 250, 1, 0, (120, 104, 90), 5, i)
    leaf_(sheetpic('wedge-' + v, 1000, 1270, dr, seed=31, folds=(('h', .5),), stain=.45), 1.0, 1.27, seed=8)
@many('fate', ['sold', 'kept'], 26, -18)
def _(v):
    br = [plaster(c, .9, .4, 6) for c in ((.30, .10, .06), (.36, .13, .08), (.24, .08, .05))]; mo = plaster((.30, .27, .23), .95, .4, 5); r = np.random.RandomState(3); box(0, .30, -.02, 1.62, .06, 1.02, flat((.02, .016, .014)), 0); 
    for row in range(6):
        for c in range(-3, 4):
            x = c * .42 + (.21 if row % 2 else 0); z = row * .165
            if abs(x) > .85 or (1 <= row <= 4 and abs(x) < (.40 if row in (1, 4) else .52)): continue
            x0, x1 = max(-.82, x - .205), min(.82, x + .205); box((x0 + x1) / 2, .10 + r.uniform(-.01, .01), z, x1 - x0 - .018, .34, .148, br[r.randint(3)], .012)
    hollow([(-.81, 0), (.81, 0), (.81, .98), (-.81, .98)], [(-.36, .17), (.36, .17), (.36, .80), (-.36, .80)], .13, .28, mo, .01); box(.62, -.36, -.0, .40, .22, .15, br[1], .014, 24)
    rr = np.random.RandomState(6); 
    for i in range(16): x = rr.uniform(-.42, .42); feather(x, -.10 + rr.uniform(-.16, .10), .19 + rr.uniform(0, .05), rr.uniform(.22, .34), rr.uniform(-170, 170), rr.uniform(-12, 30), w=.10)
    if v == 'sold':
        def dr(im, d): d.ellipse([34, 140, 84, 190], (20, 14, 12)); text(d, (370, 90), 'VIENNA', size=120); d.line([(130, 160), (620, 160)], INK, 5); text(d, (370, 240), ['9,000', '4,500', '12,000', '6,000', '15,000'][dr.i], 'gochi', 120, (164, 28, 30))
        for i in range(5): dr.i = i; m = paper(sheetpic(f'lab{i}', 700, 330, dr, (232, 212, 166), rag=0, square=True, seed=40 + i, stain=.3), .85); a = -34 + i * 17; pane(-.31 + i * .155, -.12 - .035 * i, .22 + .055 * (2 - abs(i - 2)), .50, .235, m, a * .3, 14); 
    else:
        def dr(im, d): egg_(d, 300, 360, 1.0); text(d, (300, 700), 'NOT FOR SALE', size=80, w=520); d.line([(600, 0), (600, 800)], (120, 100, 80), 6); gull_(d, 900, 350); text(d, (900, 700), 'NOT FOR SALE', size=80, w=520)
        def egg_(d, x, y, k): d.ellipse([x - 120, y - 170, x + 120, y + 150], None, INK, 7); [d.arc([x - 120, y - 170 + q, x + 120, y + 40 + q], 20, 160, INK, 5) for q in (40, 90)]; d.polygon([(x - 60, y + 150), (x + 60, y + 150), (x + 90, y + 205), (x - 90, y + 205)], None, INK); [d.line([(x - 100 + 40 * i, y - 60), (x - 60 + 40 * i, y + 60)], INK, 4) for i in range(5)]
        def gull_(d, x, y): P = spline([(x - 200, y - 10, 0), (x - 130, y - 40, 0), (x - 40, y + 10, 0), (x + 80, y + 20, 0), (x + 200, y + 10, 0), (x + 60, y + 90, 0), (x - 70, y + 80, 0), (x - 140, y + 10, 0), (x - 200, y - 10, 0)], 80); d.line([(p[0], p[1]) for p in P], INK, 7); [d.line([(p[0], p[1]) for p in spline([(x - 30, y + 20, 0), (x + 30 + s, y - 130, 0), (x + 130 + s, y - 210, 0), (x + 80, y + 20, 0)], 40)], INK, 7) for s in (0, 40)]
        p = sheetpic('sketch', 1200, 800, dr, (232, 218, 184), rag=0, square=True, seed=51, stain=.4)
        with group((0, -.20, .26), 0) as g: g.rotation_euler = (math.radians(30), 0, math.radians(-4)); box(0, 0, -.03, .86, .57, .022, stuff('cover', (.05, .09, .12), 'leather', scale=.05), .004); pane(0, -.27, .0, .82, .54, paper(p, .85), tilt=90)
@many('grudge', ['angry', 'fond'], 62, -12)
def _(v):
    L = ['Dear Lady Gullwick,', 'you never asked what', 'your good luck cost', 'other people. Soon', 'you will know.'] if v == 'angry' else ['Dear Lady Gullwick,', 'please forgive me.', 'You were always kind,', 'and none of this', 'is your fault.']
    def dr(im, d): [text(d, (110, 170 + i * 150), t, 'fell-italic', 112, INK if v == 'fond' else (110, 16, 22), 'lm', 800) for i, t in enumerate(L)]; 
    def dr2(im, d): dr(im, d); (d.line([(110, 830), (560, 815)], (110, 16, 22), 9) if v == 'angry' else [d.ellipse([x - k, y - k, x + k, y + k], (196, 178, 140)) for x, y, k in ((690, 930, 44), (600, 990, 26), (760, 860, 20))]); featherink(im, 700, 960, 330, -52) if v == 'angry' else featherink(im, 330, 960, 330, -52)
    leaf_(sheetpic('grudge-' + v, 1000, 1150, dr2, folds=(('h', .36), ('h', .70)), seed=61 + len(v)), 1.0, 1.15, seed=12, curl=.09)
# ---------- where people were at nine ----------
def watch(x=0, y=0, k=1.0):
    b = gold(); p = T.clock('watch', hour=9.0); th = np.linspace(0, 2 * math.pi, 65)
    with group((x, y, 0), 0, 0, k): turn(0, 0, 0, [(0, 0), (.34, .01), (.42, .05), (.44, .09), (.42, .12), (.38, .13), (0, .13)], b, 64); mesh([(.375 * math.cos(t), .375 * math.sin(t), .133) for t in th[:-1]], [list(range(64))], paper(p, .5, emit=.1), uv=[(.5 + .5 * math.cos(t), .5 + .5 * math.sin(t)) for t in th[:-1]]); rod([(.40 * math.cos(t), .40 * math.sin(t), .125) for t in th], .022, b, 10); rod([(0, .44, .07), (0, .52, .07)], .032, b, 12); turn(0, .57, .07, [(0, -.05), (.05, -.05), (.055, 0), (.05, .05), (0, .05)], b, 20, axis='y'); rod([(.085 * math.cos(t), .60 + .085 * math.sin(t), .07) for t in th], .015, b, 8)
def cup(x, y, k=1.0, c=(.70, .66, .56), full=True):
    with group((x, y, 0), -30, 0, k): m = paint(c, .15); turn(0, 0, 0, [(0, 0), (.13, 0), (.24, .03), (.25, .045), (.12, .02), (0, .02)], m, 40); turn(0, 0, .025, [(0, 0), (.06, 0), (.07, .02), (.12, .07), (.145, .17), (.135, .17), (.11, .09), (0, .06)], m, 40); rod([(.137 * math.cos(t), .137 * math.sin(t), .195) for t in np.linspace(0, 6.3, 40)], .008, gold(), 6); turn(0, 0, .16, [(0, 0), (.128, 0)], paint((.16, .06, .02), .08), 32); rod(spline([(.14, 0, .17), (.22, 0, .17), (.21, 0, .10), (.12, 0, .09)], 14), .014, m, 8)
@many('state', ['empty', 'occupied', 'pair', 'unclear', 'passed'], 40, -14)
def _(v):
    watch()
    if v in ('occupied', 'pair'):
        cup(.62, -.30, 1.25); 
        if v == 'pair': cup(-.66, -.42, 1.25, (.10, .24, .27))
        return lambda i, a: steam(i, a, .78 if v == 'occupied' else .72, .52, .06, .34) if v == 'occupied' else steam(*steam(i, a, .76, .50, .05, .28), .20, .56, .05, .28, seed=2)
    if v == 'empty':       # a cold candle and a cobweb: nobody has been near it
        with group((.62, -.18, 0), 0): b = dull(); turn(0, 0, 0, [(0, 0), (.20, 0), (.22, .03), (.20, .03), (.06, .03), (.05, .12), (0, .12)], b, 36); turn(0, 0, .10, [(0, 0), (.045, 0), (.045, .20), (.03, .21), (0, .20)], paint((.62, .57, .46), .7), 24); rod([(0, 0, .30), (.02, 0, .35)], .007, paint((.02, .02, .02)), 6)
        wb = material('web', (.80, .84, .84), .6, emit=.12); o = np.array([-.36, .34, .16]); R_ = [np.array([math.cos(math.radians(a)), math.sin(math.radians(a)), .10]) for a in (-104, -80, -56, -32, -8)]
        with noink(): [rod([o, o + q * .80], .0035, wb, 5) for q in R_]; [rod([o + R_[i] * t, o + (R_[i] + R_[i + 1]) / 2 * t * .90, o + R_[i + 1] * t], .003, wb, 5) for t in (.18, .32, .46, .60, .74) for i in range(4)]
    if v == 'passed':      # muddy footprints, in and out again
        mu = plaster((.13, .075, .04), .6, .5, 14, .4); 
        for x, y, a in ((.60, -.56, -30), (.86, -.16, -24), (-.60, -.50, 205), (-.80, -.08, 196)):
            t = math.radians(a); f = lambda P: [(x + p * math.cos(t) - q * math.sin(t), y + p * math.sin(t) + q * math.cos(t)) for p, q in P]; slab(f([(q[0], q[1]) for q in spline([(0, .24, 0), (.075, .20, 0), (.090, .10, 0), (.060, -.03, 0), (-.050, -.03, 0), (-.080, .10, 0), (-.060, .20, 0), (0, .24, 0)], 40)[:-1]]), .006, .012, mu, .003, 'xy'); slab(f([(.055 * math.cos(q), -.13 + .065 * math.sin(q)) for q in np.linspace(0, 6.28, 20, endpoint=False)]), .006, .012, mu, .003, 'xy')
    if v == 'unclear':     # the glass is cracked across
        w = flat((.96, .98, 1), .3, .6)
        with noink(): [rod([(a[0], a[1], .142), (b[0], b[1], .142)], [.0065, .003], w, 5) for a, b in (((-.05, .08), (-.36, .10)), ((-.05, .08), (-.22, .32)), ((-.05, .08), (.14, .35)), ((-.05, .08), (.36, .12)), ((-.05, .08), (.20, -.30)), ((-.05, .08), (-.16, -.34)), ((-.20, .09), (-.13, .20)), ((-.13, .20), (.03, .20)), ((.03, .20), (.13, .10)), ((.13, .10), (.06, -.10)), ((.06, -.10), (-.10, -.12)), ((-.10, -.12), (-.20, .09)))]
        slab([(.56, -.52), (.74, -.46), (.60, -.30)], .006, .008, material('shard', (.55, .75, .80), .05, spec=1), .001, 'xy'); slab([(.80, -.30), (.90, -.26), (.84, -.16)], .006, .008, material('shard', (.55, .75, .80), .05, spec=1), .001, 'xy')
