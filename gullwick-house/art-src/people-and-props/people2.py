from people import *
def coat(p, y, mat, hem, on='coat', loose=.26, flare=.9, collar=None, double=True, buttons=None, open_=0, sleeve=None):
    p.garment(on, lambda q: q[1] > y.hip + .1 and q[1] < y.neck - .12 and abs(q[0]) < y.wrx - .08, lambda c: loose + .035 * wob(c, 2.4, 7) + .05 * (np.abs(c[:, 0]) > y.shx * 1.1), mat, 1, .05, ease=14)
    p.skirt(on + 's', y.hip + .55, hem, mat, loose + .02, flare, 9, .16, 5, curve=1.2)
def lapels(p, y, mat, on, low=2.6, w=.95, off=.07, notch=True):
    n = y.neck
    for k in (1, -1):
        p.patch('lapel', [[k * a, b] for a, b in ([.02, n - low], [.3, n - low * .55], [.5, n - .25], [.78, n - .02], [1.12, n - .45], [.92, n - .72], [w + .3, n - .82], [.72, n - low * .62])], on, off, mat, bulge=.03, solid=.02)
def ruffle(p, pts, w, mat, waves=16, amp=.08, bone=None, out=(0, 0, 1)):
    q = smoothline(pts, 90); t = np.linspace(0, 1, 90); o = np.array(out) * (amp * np.sin(t * waves * 6.28))[:, None]; co = np.concatenate([q, q + np.array(w) * .5 + o * .5, q + np.array(w) + o]); f = np.array([[r * 90 + i, r * 90 + i + 1, r * 90 + i + 91, r * 90 + i + 90] for r in (0, 1) for i in range(89)]); return p.thing('ruffle', co, f, mat, bone, 1, .02) if bone else p.cloth('ruffle', co, f, mat, 1, .02)
def pearls(p, y, on, drop, mat, r=.06, n=46, w=.62):
    for i in range(n):
        t = -1 + 2 * i / (n - 1); x = w * math.sin(t * 1.57); yy = y.neck - .15 - drop * (1 - abs(t) ** 2.2); z = max(front(p, x, yy, on, .06)[2], surf(p, x, yy, .06)[2]); co, f = lathe([(0, r), (r * .7, r * .7), (r, 0), (r * .7, -r * .7), (0, -r)], 10); p.cloth('pearl', co + [x, yy, z], f, mat, 1, 0)
def bun(p, c, r, mat, n=2600, seed=1, squash=.8, swirl=1.0, thick=.02):
    """Pinned-up hair: strands wound round a soft shape."""
    n *= FINE; thick *= FINE ** -.62; g = np.random.RandomState(seed); P = []; seg = 9; u = g.uniform(0, 6.28, n); v = np.arccos(g.uniform(-1, 1, n)); core = lathe([(0, r * squash * .95), (r * .55, r * squash * .78), (r * .93, 0), (r * .55, -r * squash * .78), (0, -r * squash * .95)], 18); p.thing('core', core[0] + c, core[1], mat, 'head', 2)
    for k in range(seg): t = k / (seg - 1); a = u + swirl * t * 1.4; b = v + .5 * t * np.sin(u * 2); P.append(np.stack([np.sin(b) * np.sin(a), np.cos(b) * squash, np.sin(b) * np.cos(a)], 1) * r * (1 + .05 * np.sin(u * 9 + t * 3))[:, None] + c)
    P = np.stack(P, 1).reshape(-1, 3); Q = B(p.at(P, 'head')); h = bpy.data.hair_curves.new('bun'); h.add_curves([seg] * n); h.attributes['position'].data.foreach_set('vector', Q.astype(np.float32).ravel()); a = h.attributes.get('radius') or h.attributes.new('radius', 'FLOAT', 'POINT'); a.data.foreach_set('value', np.full(n * seg, thick * .1, np.float32)); h.materials.append(mat); o = bpy.data.objects.new('bun', h); bpy.context.scene.collection.objects.link(o); return p.add(o)
def face_mask(p, y, kind):
    m = mouth(p); e = y.eye; ch = p.J('jaw____tail') if 'jaw____tail' in JOINTS else m - [0, .6, 0]
    def beard_(q):
        if q[2] < y.hz - .15 or q[1] > e[1] - .5 or q[1] < y.neck + .1: return 0
        x = abs(q[0])
        if x < .34 and m[1] - .16 < q[1] < m[1] + .13: return 0                     # lips
        if q[1] > m[1] + .32 and x < .52: return 0                                   # nose and cheeks
        if q[1] > m[1] + .1 + (x - .3) * 1.1: return 0
        return 1
    return beard_

def brine():
    p = Person(dict(gender='male', age=66, muscle=.6, weight=.62, height=.5, tall=1.84, prop=.5, face={'nose/nose-scale-horiz-incr': .4, 'nose/nose-volume-incr': .4, 'head/head-square': .4, 'forehead/forehead-trans-forward': .3, 'eyes/lr-eye-bag-incr': .4, 'unit:eyebrows-left-down': .2, 'unit:eyebrows-right-down': .2}),
        lambda q: q.lean(1.5, 'L').arm('L', 40, 0, 26, 20, curl=[40, 44, 46, 48]).arm('R', 39, -4, 14, curl=[36, 40, 44, 46]).look(-6, 2))
    y = Y(p); n = y.neck; navy = stuff('navy', (.018, .03, .06), 'wool', (.01, .016, .035)); tr = stuff('tr', (.05, .05, .055), 'wool'); p.trousers(tr, .03); boots(p, y, stuff('boot', (.02, .02, .022), 'leather', rough=.3), 0)
    p.garment('jumper', lambda q: q[1] > n - 2.2 and abs(q[0]) < 1.6, .1, stuff('j', (.42, .38, .3), 'knit', (.25, .22, .17), scale=.5)); co, f = tube(headish(p, n - .1, .04), .2, 12); p.cloth('roll', co, f, stuff('j', (.42, .38, .3), 'knit', (.25, .22, .17), scale=.5), 2, 0)
    coat(p, y, navy, y.hip - 1.1, loose=.3, flare=.35); lapels(p, y, navy, 'coat', 2.9, 1.05)
    for i in range(4):
        for k in (1, -1): p.button(k * .52, n - 2.75 - i * .72, 'coat' if n - 2.75 - i * .72 > y.hip + .5 else 'coats', BRASS(), .12)
    for k in (1, -1):
        for i in range(3): co, f = tube(cuff(p, y, k, .3 + .16 * i, .37), .035, 8); p.cloth('stripe', co, f, BRASS(), 1, 0)
    white = material('beard', (.62, .6, .57), .55); pts, nn, _ = p.scatter(face_mask(p, y, 'full'), 7000, 3); d = nn * .45 + np.array([0, -1, .12]); p.strands('beard', pts, d, .75, white, thick=.022, droop=.35, curl=.09); moustache(p, y, (.66, .64, .6), .55, 1200, .16, .022, -.1)
    p.hair('bob', strandmat((.5, .48, .45), .5), 7000, lift=.07, cut=lambda a, s: y.eye[1] - .7, thick=.015, hug=.9, step=.1, roots=lambda q: q[1] < y.eye[1] + .6 and (q[2] < y.eye[2] - .75)); p.eyes('lightblue', 'eyebrow009', (.5, .48, .45)); p.flesh(skinmat('old', 'light', 'male', tint=(1.05, .88, .78)))
    cap(p, y, stuff('cap', (.02, .032, .065), 'wool')); A, B = grip(p, 'R', .28, .26), grip(p, 'L', .28, .26); d = B - A; L = np.linalg.norm(d); br = BRASS(); held_rod(p, 'spy1', A, d, [(-.75, .06), (-.74, .13), (-.62, .13), (-.60, .10), (L * .30, .10)], br); held_rod(p, 'spy2', A, d, [(L * .28, .06), (L * .29, .135), (L * .33, .135), (L * .34, .125), (L * .92, .125)], stuff('grip', (.10, .035, .02), 'leather', rough=.3)); held_rod(p, 'spy3', A, d, [(L * .90, .10), (L * .91, .165), (L + .22, .165), (L + .26, .19), (L + .38, .19), (L + .39, .15)], br); return p
def headish(p, h, out):
    v = p.rest[:13380]; q = v[(abs(v[:, 1] - h) < .2) & (abs(v[:, 0]) < 1.1)]; c = np.array([0, (q[:, 2].max() + q[:, 2].min()) / 2]); th = np.linspace(0, 2 * np.pi, 49); d = np.stack([np.sin(th), np.cos(th)], 1); R = ((q[:, [0, 2]] - c) @ d.T).max(0) + out; return np.stack([c[0] + R * d[:, 0], np.full(49, h), c[1] + R * d[:, 1]], 1)
def cuff(p, y, k, up, r):
    s = 'L' if k > 0 else 'R'; a, b = p.J(f'wrist.{s}____head'), p.J(f'lowerarm01.{s}____head'); d = (b - a) / np.linalg.norm(b - a); u = np.cross(d, (0, 0, 1)); u /= np.linalg.norm(u); v = np.cross(d, u); w = np.linspace(0, 2 * np.pi, 33); return a + d * (up + .35) + (r + .1 * up) * (np.cos(w)[:, None] * u + np.sin(w)[:, None] * v * .85)
def cap(p, y, mat):
    h = y.eye[1] + .52; hatring(p, y, h, [(.08, -.05, 0), (.1, .22, 0)], material('band', (.012, .014, .02), .5)); hatring(p, y, h, [(.09, .2, 0), (.3, .42, .05), (.36, .56, .05), (.2, .72, 0), (-.4, .78, -.04), (-.9, .78, -.04)], mat)
    b = headband(p, y, h, .1); fr = b[(b[:, 2] > b[:, 2].max() - .75)]; fr = fr[np.argsort(fr[:, 0])]; n = len(fr); out = fr * [1.0, 1, 1] + [0, -.22, 0] + np.stack([np.zeros(n), -np.zeros(n), .62 * np.sqrt(np.clip(1 - (fr[:, 0] / (abs(fr[:, 0]).max() + .01)) ** 2, 0, 1))], 1); co = np.concatenate([fr, (fr + out) / 2 + [0, .03, .02], out]); p.thing('peak', co, [[r * n + i, r * n + i + 1, r * n + i + n + 1, r * n + i + n] for r in (0, 1) for i in range(n - 1)], material('peak', (.01, .01, .012), .12, spec=.8), 'head', 2, .025)
    co, f = tube(headband(p, y, h + .02, .14)[[*range(48, 61), *range(1, 13)]] if False else fr + [0, .05, .05], .035, 8); p.thing('cord', co, f, BRASS(), 'head'); c = np.array([0, h + .42, b[:, 2].max() + .2]); co, f = lathe([(0, .06), (.1, .05), (.15, 0), (.1, -.03), (0, -.03)], 16); p.thing('badge', co[:, [0, 2, 1]] * [1, 1.25, 1] + c, f, BRASS(), 'head')

def rory():
    p = Person(dict(gender='male', age=20, muscle=.55, weight=.4, height=.5, tall=1.67, prop=.7, face={'nose/nose-point-up': .4, 'ears/lr-ear-wing-incr': .5, 'head/head-oval': .3, 'unit:eyebrows-left-inner-up': .5, 'unit:eyebrows-right-inner-up': .5, 'unit:mouth-corner-puller': .15}),
        lambda q: q.lean(2.5, 'R').arm('L', 42, 0, 14, curl=30).arm('R', 36, 6, 60, 50, curl=[36, 40, 44, 46]).look(6, 5, 3))
    y = Y(p); n, wa = y.neck, y.waist; sh = stuff('shirt', (.5, .46, .36), 'linen', (.36, .32, .24)); tr = stuff('cord', (.13, .085, .045), 'tweed', (.07, .045, .022)); vest = stuff('vest', (.09, .12, .07), 'tweed', (.045, .06, .035))
    p.trousers(tr, .04); el = y.elx + (y.wrx - y.elx) * .15
    p.garment('shirt', lambda q: q[1] > y.hip + .9 and q[1] < n + .05 and abs(q[0]) < el, lambda c: .14 + .05 * wob(c, 2.6, 5) + .06 * (np.abs(c[:, 0]) > y.shx), sh)
    for k in (1, -1): co, f = tube(rollcuff(p, y, k, el, .56), .13, 10); p.cloth('roll', co, f, sh, 2, 0)
    p.garment('vest', lambda q: y.hip + .7 < q[1] < n - .25 and abs(q[0]) < y.shx * .92 and not (q[2] > .1 and q[1] > n - 2.6 and abs(q[0]) < (q[1] - (n - 2.6)) * .42), .2, vest, 1, .05, ease=8)
    for i in range(4): p.button(.0, n - 2.95 - i * .52, 'vest', material('b', (.08, .05, .03), .3), .07)
    for k in (1, -1): p.patch('pk', [[k * .5, wa + .3], [k * 1.12, wa + .38], [k * 1.12, wa + .24], [k * .5, wa + .16]], 'vest', .04, vest); p.patch('col', [[k * .04, n - .45], [k * .6, n + .02], [k * .78, n - .45], [k * .48, n - .95]], 'shirt', .1, sh, solid=.02)
    nk = stuff('nk', (.42, .06, .04), 'linen', (.3, .04, .03)); co, f = tube(headish(p, n + .12, .08), .13, 10); p.cloth('kerchief', co, f, nk, 2, 0); p.patch('ktail', [[-.12, n - .15], [.12, n - .15], [.3, n - .85], [0, n - .7], [-.26, n - .95]], 'shirt', .22, nk, solid=.02)
    boots(p, y, stuff('boot', (.08, .045, .022), 'leather'), 0)
    p.hair('bob', strandmat((.42, .115, .03), .45), 7500, lift=.09, wave=.03, cut=lambda a, s: y.eye[1] + (.12 if abs(a) < 1.9 else -.35), thick=.015, hug=1, step=.07, roots=lambda q: q[1] < y.eye[1] + .8 and (q[2] < y.eye[2] - .8 or q[1] > y.eye[1] + .62)); p.eyes('green', 'eyebrow002', (.3, .1, .03)); p.flesh(skinmat('young', 'light', 'male', '2', tint=(1.05, .92, .86))); flatcap(p, y, stuff('cap', (.16, .13, .09), 'tweed', (.08, .065, .045))); G = grip(p, 'L', .26, .26); d = np.array([.10, -1, .22]); d /= np.linalg.norm(d); held_rod(p, 'th', G, d, [(-.40, .05), (-.38, .095), (-.1, .085), (.30, .095), (.34, .07)], stuff('th', (.34, .15, .05), 'leather', rough=.4)); st = material('steel', (.5, .52, .54), .3, metal=1); held_rod(p, 'tn', G, d, [(.32, .055), (.44, .05), (.62, .04)], st); u = np.cross(d, (0, 0, 1)); u /= np.linalg.norm(u); n = np.cross(u, d); W = [.10, .24, .27, .26, .20, .02]; T = [.60, .72, .95, 1.2, 1.45, 1.70]; co = [G + d * t + u * w * x + n * (.10 * x * x) for t, w in zip(T, W) for x in np.linspace(-1, 1, 7)]; p.add(mesh('blade', np.array(co), np.array([(r * 7 + c, r * 7 + c + 1, r * 7 + c + 8, r * 7 + c + 7) for r in range(5) for c in range(6)]), mat=st, sub=1, solid=.03, smooth=True)); return p
def rollcuff(p, y, k, x, r):
    s = 'L' if k > 0 else 'R'; a, b = p.J(f'wrist.{s}____head'), p.J(f'lowerarm01.{s}____head'); d = (a - b) / np.linalg.norm(b - a); u = np.cross(d, (0, 0, 1)); u /= np.linalg.norm(u); v = np.cross(d, u); w = np.linspace(0, 2 * np.pi, 33); t = (x - abs(b[0])) / abs(a[0] - b[0]); return b + (a - b) * t + r * (np.cos(w)[:, None] * u + np.sin(w)[:, None] * v)
def flatcap(p, y, mat):
    h = y.eye[1] + .56; hatring(p, y, h, [(.09, -.12, 0), (.13, .08, 0), (.22, .28, .1), (.2, .46, .18), (-.05, .7, .1), (-.5, .82, -.02), (-.9, .84, -.05)], mat); b = headband(p, y, h, .14); fr = b[b[:, 2] > b[:, 2].max() - .5]; fr = fr[np.argsort(fr[:, 0])]; n = len(fr); out = fr + [0, -.16, 0] + np.stack([np.zeros(n), np.zeros(n), .55 * np.sqrt(np.clip(1 - (fr[:, 0] / (abs(fr[:, 0]).max() + .01)) ** 2, 0, 1))], 1); co = np.concatenate([fr, (fr + out) / 2 + [0, .06, .02], out]); p.thing('peak', co, [[r * n + i, r * n + i + 1, r * n + i + n + 1, r * n + i + n] for r in (0, 1) for i in range(n - 1)], mat, 'head', 2, .04)

def gown(p, y, mat, neckline, hem=.02, slack=.05, flare=1.3, sleeves=0, folds=12, deep=.2, name='gown', curve=1.8, seed=2, waist=None, back=.6):
    """A dress cut to the figure, then falling to the floor. neckline(q) says where the cloth stops."""
    wa = waist or y.waist; p.garment(name, lambda q: q[1] > wa - .55 and neckline(q) and abs(q[0]) < (sleeves or y.shx * .98), lambda c: slack + .012 * wob(c, 3, seed), mat, 2, .012); p.under = (wa - 1.0, 0.9); return p.skirt(name + 's', wa - .2, hem, mat, slack + .01, flare, folds, deep, seed, curve=curve, back=back)
def fit_skirt(p, lo, hi, r): return None

def odette():
    p = Person(dict(gender='female', age=44, muscle=.45, weight=.68, height=.5, tall=1.62, prop=.8, face={'cheek/lr-cheek-bones-incr': .4, 'mouth/mouth-upperlip-volume-incr': .4, 'mouth/mouth-lowerlip-volume-incr': .4, 'unit:eyebrows-left-up': .4, 'unit:eyebrows-right-up': .4, 'unit:eyebrows-left-inner-up': .45, 'unit:eyebrows-right-inner-up': .45, 'unit:mouth-corner-puller': .55}),
        lambda q: q.lean(4, 'R').arm('L', 30, 4, 84, 58, curl=[10, 16, 24, 30]).arm('R', 40, -6, 16, 0, curl=[14, 20, 26, 30]).look(-10, -4, -4))
    y = Y(p); p.noears = True; n = y.neck; g = stuff('satin', (.012, .16, .115), 'satin', (.006, .09, .07), .24); gold = stuff('gold', (.55, .34, .08), 'satin', (.35, .2, .05), .3)
    neck = lambda q: q[1] < n - 1.25 - .55 * math.exp(-(q[0] / .7) ** 2) * (q[2] > 0) + .75 * (.55 < abs(q[0]) < 1.25)
    gown(p, y, g, neck, .02, .05, 1.7, 0, 13, .3, curve=2.4); wrap(p, y, g, 'gown'); belt(p, y, y.waist - .2, 'gowns', stuff('sash', (.55, .34, .08), 'satin', (.35, .2, .05), .3), BRASS(), .1, .2)
    glove_long(p, y, stuff('gl', (.62, .5, .3), 'silk', (.5, .38, .2))); fur(p, y, (.5, .36, .2)); pr = material('pearl', (.85, .8, .72), .15, spec=.8); pearls(p, y, 'gown', 1.15, pr, .075)
    p.hair('waves', strandmat((.36, .07, .018), .3), 15000, lift=.13, wave=.085, part=.3, cut=lambda a, s: y.eye[1] - (.62 if abs(a) < 1.0 else 1.0), curl_in=.5, thick=.015, layers=4); band(p, y, gold, (.8, .75, .66)); p.makeup = dict(lips=(.36, .015, .025, .85), cheek=(1, .62, .56, .8), lids=(.55, .42, .3, .7)); p.eyes('green', 'eyebrow011', (.22, .07, .03), 'eyelashes03'); p.flesh(skinmat('middleage', 'light', 'female', tint=(1.04, .95, .9))); earrings(p, y, pr); return p
def wrap(p, y, mat, on): pass
def band(p, y, mat, feather=None):
    h = y.eye[1] + .72; co, f = ribbon(headband(p, y, h, .22, -.05), .13); p.thing('band', co, f, mat, 'head', 1, .02)
    if feather:
        c = np.array([.95, h + .1, y.hz + .75]); m = stuff('f', feather, 'velvet'); q = smoothline([c, c + [.25, .9, -.1], c + [.1, 1.7, -.35], c + [-.45, 2.15, -.7]], 26); w = .3 * np.sin(np.linspace(.25, 3.05, 26)) ** .8; r = np.random.RandomState(1)
        for k in (1, -1): ro = np.repeat(q, 26, 0); t = np.repeat(np.linspace(0, 1, 26), 26); d = np.stack([np.full(len(ro), k * .9), .7 + 0 * t, r.normal(0, .25, len(ro))], 1); p.strands('fe', ro + r.normal(0, .02, ro.shape), d, np.repeat(w, 26) * 1.6 + .05, material('fe', feather, .7), thick=.02, droop=-.1, curl=.04)
        co, f = tube(q, .025, 6); p.thing('quill', co, f, m, 'head'); co, f = lathe([(0, .1), (.13, .06), (.16, 0), (0, 0)], 16); p.thing('jewel', co[:, [0, 2, 1]] + c + [0, -.05, .1], f, material('gem', (.0, .3, .2), .05, spec=1), 'head')
def glove_long(p, y, mat):
    fv, fu = p.g('body'); c = p.rest[fv].mean(1); x = y.shx + (y.elx - y.shx) * .55; k = abs(c[:, 0]) > x; co = p.rest + p.nrm * .035; p.add(mesh('glove', skin(co, WM, p.M), fv[k], UV, fu[k], mat, 2)); p.hidden |= set(np.unique(fv[abs(c[:, 0]) > x + .3]).tolist())
def fur(p, y, c, seed=4):
    q = smoothline([[1.5, y.sh - 2.6, 1.1], [1.75, y.sh - 1.0, 1.0], [1.95, y.sh + .1, .35], [1.5, y.sh + .45, -.5], [0, y.sh + .5, -1.15], [-1.5, y.sh + .45, -.5], [-1.95, y.sh + .1, .35], [-1.8, y.sh - 1.0, 1.05], [-1.55, y.sh - 2.9, 1.2]], 60); r = np.random.RandomState(seed); n = 15000; i = r.randint(0, 60, n); a = r.uniform(0, 6.28, n); T = np.gradient(q, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]; u = np.cross(T, [0, .3, 1]); u /= np.linalg.norm(u, axis=1)[:, None]; v = np.cross(T, u); d = u[i] * np.cos(a)[:, None] + v[i] * np.sin(a)[:, None]
    co, f = tube(q, .36, 12); p.cloth('stole', co, f, stuff('st', c, 'velvet'), 1, 0); pts = q[i] + d * .34 + T[i] * r.uniform(-.06, .06, n)[:, None]; w = WM[cKDTree(p.rest).query(pts)[1]]; m = skin(pts, w, p.M); m2 = skin(pts + d * .1 - [0, .06, 0], w, p.M); p.strands('fur', m, m2 - m, .34, material('fur', c, .8), bone=None, thick=.03, droop=.4, curl=.05)
def lips(p, c):
    """Lipstick: a thin coat over the lips."""
    m = mouth(p); fv, fu = p.g('body'); cc = p.rest[fv].mean(1); k = (abs(cc[:, 0]) < .44) & (abs(cc[:, 1] - m[1]) < .155 - .16 * np.abs(cc[:, 0]) ** 1.3) & (cc[:, 2] > m[2] - .25)
    return None
def earrings(p, y, mat, drop=.32):
    for k in (1, -1):
        v = p.rest[:13380]; q = v[(v[:, 0] * k > .7) & (abs(v[:, 1] - (y.eye[1] - .45)) < .2)]; c = q[np.argmax(q[:, 0] * k)]
        for i, r in ((0, .05), (1, .05), (2, .09)): co, f = lathe([(0, r), (r * .8, r * .5), (r, 0), (r * .8, -r * .5), (0, -r)], 10); p.thing('ear', co + c + [k * .03, -.12 - i * drop / 2, .02], f, mat, 'head')

def sable():
    p = Person(dict(gender='female', age=42, muscle=.4, weight=.32, height=.55, tall=1.8, prop=.9, face={'cheek/lr-cheek-bones-incr': .7, 'cheek/lr-cheek-volume-decr': .4, 'nose/nose-scale-vert-incr': .3, 'chin/chin-width-decr': .4, 'unit:eyebrows-left-up': .6, 'unit:mouth-compression': .2, 'eyes/lr-eye-corner1-up': .3}),
        lambda q: q.lean(4, 'L').arm('L', 38, 6, 80, 46, curl=[40, 44, 48, 50]).arm('R', 22, -22, 54, 60, curl=24).look(10, -4, 3))
    y = Y(p); p.noears = True; n = y.neck; v = stuff('velvet', (.085, .012, .10), 'velvet', (.05, .006, .06)); neck = lambda q: q[1] < n - .5 - 1.5 * max(0, 1 - abs(q[0]) / .55) * (q[2] > 0)
    gown(p, y, v, neck, .02, .06, .75, y.wrx - .2, 10, .18, curve=3.2, back=1.1); sash = stuff('sash', (.3, .19, .05), 'satin', (.18, .1, .02)); belt(p, y, y.waist - .3, 'gowns', sash, BRASS(), .1, .3)
    p.hair('bob', strandmat((.012, .010, .013), .34, .3, .5), 15000, lift=.14, cut=lambda a, s: y.eye[1] - (.78 if abs(a) < 1.35 else 1.0), fringe=(.82, y.eye[1] + .36), curl_in=.35, thick=.015, layers=4); p.makeup = dict(lips=(.22, .008, .02, .9), cheek=(1, .72, .68, .5), lids=(.4, .3, .4, .85)); jade = material('jade', (.02, .3, .2), .12, spec=.8); pearls(p, y, 'gown', 2.6, material('bead', (.02, .02, .025), .1), .045, 60, .5); co, f = lathe([(0, .3), (.12, .2), (.2, 0), (.12, -.25), (0, -.34)], 14); p.cloth('pendant', co * [1, 1, .5] + front(p, 0, n - 3.05, 'gown', .1), f, jade, 1, 0)
    p.eyes('grey', 'eyebrow012', (.02, .012, .012), 'eyelashes04'); p.flesh(skinmat('middleage', 'light', 'female', '2', tint=(1.0, .95, .93))); earrings(p, y, jade, .6); fan(p, y); return p
def fan(p, y):
    w = p.J('wrist.L____head'); f3 = p.J('finger3-1.L____head'); d = (f3 - w) / np.linalg.norm(f3 - w); c = f3 + d * .35; u = np.array([0, 0, 1.]); red = stuff('fan', (.42, .02, .03), 'silk', (.3, .01, .02)); r = np.linspace(-68, 68, 27); co = []
    for i, a in enumerate(r): e = math.cos(rad(a)) * d + math.sin(rad(a)) * u; o = np.cross(d, u) * (.05 if i % 2 else -.05); co += [c + e * .9 + o, c + e * 2.3 + o * 1.6]
    p.thing('fan', np.array(co), [[2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2] for i in range(26)], red, 'finger3-1.L', 0, .008, False)
    for i, a in enumerate(r[::2]): e = math.cos(rad(a)) * d + math.sin(rad(a)) * u; q, f = tube([c, c + e * 1.2, c + e * 2.33], [.03, .03, .02], 6); p.thing('rib', q + np.cross(d, u) * .06, f, material('rib', (.02, .015, .015), .3), 'finger3-1.L', 0)

def pottle():
    p = Person(dict(gender='female', age=62, muscle=.4, weight=.82, height=.45, tall=1.58, prop=.35, face={'head/head-round': .6, 'cheek/lr-cheek-volume-incr': .6, 'nose/nose-volume-incr': .3, 'unit:mouth-corner-puller': .75, 'unit:eyebrows-left-inner-up': .5, 'unit:eyebrows-right-inner-up': .5}),
        lambda q: q.lean(1.5, 'L').arm('L', 34, 6, 60, 58, curl=16).arm('R', 34, 14, 52, 60, curl=16).look(4, 5, 4))
    y = Y(p); n, wa = y.neck, y.waist; d = stuff('dress', (.12, .17, .24), 'linen', (.075, .11, .16)); w = stuff('apron', (.74, .71, .64), 'linen', (.62, .59, .52)); el = y.elx + .1
    p.garment('dress', lambda q: q[1] > wa - .55 and q[1] < n - .15 and abs(q[0]) < el, lambda c: .09 + .03 * wob(c, 3, 2) + .16 * np.exp(-((np.abs(c[:, 0]) - y.shx * 1.25) / .7) ** 2), d, 2, .012); p.under = (wa - 1.0, y.knee); p.skirt('skirt', wa - .2, y.ank + .7, d, .1, 1.3, 15, .3, 3, curve=1.1)
    for k in (1, -1): co, f = tube(rollcuff(p, y, k, el, .62), .13, 10); p.cloth('roll', co, f, w, 2, 0); p.patch('col', [[k * .03, n - .5], [k * .55, n - .05], [k * .95, n - .35], [k * .7, n - .9], [k * .3, n - .95]], 'dress', .08, w, solid=.015)
    p.patch('bib', [[-1.45, n - .55], [-1.0, n - .55], [-.92, n - 1.5], [.92, n - 1.5], [1.0, n - .55], [1.45, n - .55], [1.4, n - 1.9], [1.25, wa - .1], [-1.25, wa - .1], [-1.4, n - 1.9]], 'dress', .09, w); p.skirt('apron', wa + .02, y.ank + 1.6, w, .16, 1.32, 15, .3, 3, gap=(-300, -1000) if False else (62, 298 - 360 + 360) if False else None, curve=1.1) if False else apron(p, y, w)
    belt(p, y, wa - .1, 'dress', w, None, .2, .16)
    m = strandmat((.46, .44, .42), .5); t = np.array([0, y.top + .06, y.hz - .55]); p.hair('up', m, 11000, lift=.09, target=t, puff=.8, thick=.015, layers=4, roots=lambda q: q[1] > y.eye[1] - .45 and (q[1] > y.eye[1] + .52 or q[2] < y.eye[2] - .95)); bun(p, t + [0, .12, 0], .5, m); boots(p, y, stuff('shoe', (.03, .02, .016), 'leather'), 0, 'shoes03'); p.garment('st', lambda q: q[1] < y.knee, .03, stuff('st', (.05, .045, .045), 'silk')); p.makeup = dict(cheek=(1, .6, .55, 1.0)); p.eyes('blue', 'eyebrow004', (.4, .38, .36)); p.flesh(skinmat('old', 'light', 'female', tint=(1.06, .9, .84))); return p
def apron(p, y, mat):
    p.skirt('apronall', y.waist + .02, y.ank + 1.9, mat, .17, 1.35, 15, .3, 3, curve=1.1, gap=(75, 180)); o = p.objs[-1]; p.objs.pop(); bpy.data.objects.remove(o); co, f = p.layers['apronall']; c = co[f].mean(1); k = (np.degrees(np.arctan2(c[:, 0], c[:, 2])).__abs__() < 68); p.layers['apron'] = (co, f[k]); return p.cloth('apron', co, f[k], mat, 1, .008)

def tess():
    p = Person(dict(gender='female', age=21, muscle=.45, weight=.42, height=.5, tall=1.66, prop=.85, face={'nose/nose-point-up': .4, 'head/head-oval': .3, 'unit:mouth-corner-puller': .55, 'unit:eyebrows-left-up': .4, 'unit:eyebrows-right-up': .4, 'unit:eyebrows-left-inner-up': .5, 'unit:eyebrows-right-inner-up': .5, 'eyes/lr-eye-scale-incr': .35}),
        lambda q: q.lean(3, 'R').arm('L', 38, 8, 76, 48, curl=[34, 38, 42, 46]).arm('R', 40, 4, 40, 40, curl=[30, 34, 38, 42]).look(6, 0, 3))
    y = Y(p); p.noears = True; n, wa = y.neck, y.waist; c = stuff('trench', (.5, .29, .075), 'linen', (.36, .2, .05)); coat(p, y, c, y.knee + .3, loose=.16, flare=1.0); lapels(p, y, c, 'coat', 2.3, .95); belt(p, y, wa - .15, 'coat', stuff('belt', (.3, .15, .04), 'leather'), BRASS(), .3, .17)
    for i in range(5):
        for k in (1, -1): h = n - 2.3 - i * .8; p.button(k * .48, h, 'coat' if h > y.hip + .5 else 'coats', material('b', (.1, .05, .025), .25), .1) if abs(h - wa + .15) > .3 else None
    for k in (1, -1): p.patch('pk', [[k * .7, y.hip + .3], [k * 1.5, y.hip + .42], [k * 1.5, y.hip + .1], [k * .7, y.hip - .02]], 'coats', .06, c, solid=.02); co, f = tube(cuff(p, y, k, .05, .4), .05, 8); p.cloth('cuff', co, f, stuff('belt', (.3, .15, .04), 'leather'), 1, 0)
    teal = stuff('teal', (.02, .17, .18), 'knit', (.01, .1, .11), scale=.6); co, f = tube(headish(p, n + .1, .12), .22, 12); p.cloth('scarf', co, f, teal, 2, 0); p.patch('sc', [[-.35, n - .1], [.35, n - .1], [.28, n - 1.2], [0, n - 1.6], [-.28, n - 1.2]], 'coat', .1, teal, solid=.02)
    st = stuff('stocking', (.09, .05, .04), 'silk'); p.garment('st', lambda q: q[1] < y.knee + 1.2, .03, st); boots(p, y, stuff('boot', (.09, .04, .018), 'leather'), y.ank + .9)
    p.hair('waves', strandmat((.115, .048, .02), .4), 15000, lift=.13, wave=.05, part=-.3, cut=lambda a, s: y.eye[1] - (.8 if abs(a) < 1.2 else 1.05), curl_in=.5, thick=.015, layers=4); p.makeup = dict(lips=(.42, .07, .06, .6), cheek=(1, .66, .6, .8)); p.eyes('bluegreen', 'eyebrow002', (.12, .06, .03), 'eyelashes02'); p.flesh(skinmat('young', 'light', 'female', tint=(1.03, .95, .9))); beret(p, y, stuff('beret', (.015, .19, .2), 'wool', (.01, .12, .13))); notebook(p, y); return p
def beret(p, y, mat):
    h = y.eye[1] + .74; o = hatring(p, y, h, [(.1, -.1, 0), (.12, .05, 0), (.38, .2, -.05), (.5, .38, -.12), (.32, .62, -.16), (-.3, .8, -.16), (-.9, .84, -.14)], mat, slouch=(-.34, -.10, -.22)); co, f = tube([[-.2, h + .74, y.hz - .2], [-.21, h + .88, y.hz - .22], [-.16, h + .98, y.hz - .2]], .035, 8); p.thing('nub', co, f, mat, 'head')
def notebook(p, y):
    c, a, b, n = held(p); q = c + a * .2 + n * .3; p.thing('book', *box(q, a * .85, b * .6, n * .09), stuff('cover', (.3, .02, .03), 'leather'), 'wrist.L', 0, smooth=False); p.thing('pages', *box(q + a * .02, a * .86, b * .56, n * .06), material('page', (.8, .75, .62), .8), 'wrist.L', 0, smooth=False)
    c, a, b, n = held(p, 'R'); co, f = tube([c + a * .3 + n * .3 - b * 1.0, c + a * .3 + n * .3 + b * .9], .035, 8); p.thing('pencil', co, f, material('pencil', (.75, .4, .03), .4), 'wrist.R', 0)

def lady():
    p = Person(dict(gender='female', age=78, muscle=.3, weight=.45, height=.5, tall=1.68, prop=.5, face={'cheek/lr-cheek-bones-incr': .5, 'nose/nose-hump-incr': .4, 'chin/chin-prominent-incr': .3, 'unit:eyebrows-left-up': .3, 'unit:eyebrows-right-up': .3, 'unit:mouth-corner-puller': .2}),
        lambda q: q.lean(1, 'L').arm('L', 38, 6, 50, 62, curl=20).arm('R', 38, 14, 42, 64, curl=20).look(-4, 2))
    y = Y(p); n = y.neck; d = stuff('gown', (.10, .03, .12), 'silk', (.06, .015, .075)); lace = stuff('lace', (.72, .68, .6), 'linen'); p.garment('gown', lambda q: q[1] > y.waist - .55 and q[1] < n + .35 and abs(q[0]) < y.wrx - .1, lambda c: .06 + .22 * np.exp(-((np.abs(c[:, 0]) - y.shx * 1.2) / .6) ** 2) * (c[:, 1] > y.sh - 1.4), d, 2, .012); p.under = (y.waist - 1, .9); p.skirt('gowns', y.waist - .2, .02, d, .08, 1.9, 15, .32, 6, curve=1.3, back=1)
    p.garment('collar', lambda q: n - .3 < q[1] < n + .62 and abs(q[0]) < 1.3, .05, lace); p.patch('jabot', [[-.28, n - .25], [.28, n - .25], [.5, n - 1.5], [.22, n - 2.3], [0, n - 2.05], [-.22, n - 2.35], [-.5, n - 1.5]], 'gown', .08, lace, bulge=.06); belt(p, y, y.waist - .2, 'gowns', stuff('sash', (.05, .012, .06), 'velvet'), BRASS(), .08, .22)
    for k in (1, -1): q = cuff(p, y, k, -.05, .3); ruffle(p, q[::4], (0, -.2, .05), lace, 8, .05)
    m = strandmat((.62, .6, .58), .45, .2); t = np.array([0, y.top + .22, y.hz - .3]); p.hair('up', m, 14000, lift=.13, target=t, puff=1.3, thick=.015, layers=4, roots=lambda q: q[1] > y.eye[1] - .45 and (q[1] > y.eye[1] + .52 or q[2] < y.eye[2] - .95)); bun(p, t + [0, .1, 0], .55, m, 3200, 3, .7); p.makeup = dict(lips=(.4, .12, .12, .5), cheek=(1, .7, .66, .7)); pearl = material('pearl', (.85, .8, .72), .15, spec=.8); pearls(p, y, 'gown', 2.2, pr := pearl, .07, 44, .7); co, f = lathe([(0, .06), (.16, .05), (.22, 0), (0, 0)], 20); p.cloth('cameo', co[:, [0, 2, 1]] * [1, 1.25, 1] + front(p, 0, n - .1, 'collar', .06), f, BRASS(), 1, 0)
    p.eyes('grey', 'eyebrow011', (.5, .48, .46)); p.flesh(skinmat('old', 'light', 'female', tint=(1.03, .93, .88))); earrings(p, y, pearl); return p
def admiral():
    """Only ever seen in a painting: the first of the Gullwicks."""
    p = Person(dict(gender='male', age=54, muscle=.6, weight=.6, height=.5, tall=1.80, prop=.5, face={'nose/nose-hump-incr': .7, 'nose/nose-scale-vert-incr': .4, 'chin/chin-prominent-incr': .5, 'head/head-square': .5, 'unit:eyebrows-left-down': .35, 'unit:eyebrows-right-down': .1, 'unit:mouth-corner-puller': .25}),
        lambda q: q.lean(1.5, 'L').arm('L', 42, 0, 14, curl=30).arm('R', 42, 0, 14, curl=30).look(12, 3))
    y = Y(p); n = y.neck; navy = stuff('navy2', (.016, .03, .075), 'wool', (.01, .016, .04)); w = stuff('stock', (.76, .74, .68), 'linen'); g = BRASS(); p.trousers(navy, .03)
    coat(p, y, navy, y.hip - 1.1, loose=.3, flare=.35); lapels(p, y, stuff('facing', (.62, .60, .54), 'wool'), 'coat', 2.6, 1.25)
    for z, r in ((n - .10, .20), (n + .16, .16)): co, f = tube(headish(p, z, .05), r, 12); p.cloth('stock', co, f, w, 2, 0)
    for i in range(3):
        for k in (1, -1): p.button(k * (.86 - i * .12), n - 1.25 - i * .55, 'coat', g, .11)
    for k in (1, -1):
        c = np.array([k * y.shx * 1.02, y.sh + .42, 0]); bone = 'clavicle.' + ('L' if k > 0 else 'R'); co, f = lathe([(0, .16), (.42, .14), (.52, .05), (.46, -.04), (0, -.05)], 28); p.thing('epaulette', co * [1.05, 1, .95] + c, f, g, bone, 1)
        for a in np.linspace(0, 2 * np.pi, 34, endpoint=False): q = c + [.50 * math.sin(a), -.02, .46 * math.cos(a)]; co, f = tube([q, q + [.05 * math.sin(a), -.22, .05 * math.cos(a)], q + [.06 * math.sin(a), -.46, .06 * math.cos(a)]], .040, 6); p.thing('fringe', co, f, g, bone, 0)
    st = [(math.sin(math.pi * i / 8) * (.34 if i % 2 == 0 else .13), math.cos(math.pi * i / 8) * (.34 if i % 2 == 0 else .13)) for i in range(16)]; p.patch('star', [[1.02 + a, n - 2.1 + b] for a, b in st], 'coat', .10, g, solid=.05)
    moustache(p, y, (.030, .016, .010), .5, 1700, .20, .024, .10); hm = strandmat((.035, .020, .012), .45); pts, nn, _ = p.scatter(lambda q: float(q[2] < y.eye[2] - .45 and q[2] > y.eye[2] - 1.15 and mouth(p)[1] - .15 < q[1] < y.eye[1] + .1 and abs(q[0]) > .5), 3600, 5); p.strands('whiskers', pts, nn * .5 + np.array([0, -1, .25]), .36, hm, thick=.018, droop=.3, curl=.08)
    p.wear('hair/short04/short04.mhclo', hairmat('short04', (.5, .4, .55)), 0, False); p.eyes('brown', 'eyebrow009', (.03, .02, .012)); p.flesh(skinmat('middleage', 'light', 'male', tint=(1.05, .86, .74))); return p
CAST = dict(admiral=admiral, brine=brine, odette=odette, quill=quill, pottle=pottle, crane=crane, sable=sable, rory=rory, thrupp=thrupp, tess=tess, lady=lady)
