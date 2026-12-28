"""The cast of Gullwick House."""
from human import *
rad = math.radians
class Y:            # heights of the body's landmarks, in the model's own units
    def __init__(s, p):
        j = lambda n: p.J(n + '____head'); s.neck, s.sh, s.shx = j('neck01.'[:-1])[1], j('upperarm01.L')[1], j('upperarm01.L')[0]; s.waist = j('spine04')[1] + .55; s.hip = j('upperleg01.L')[1]; s.knee = j('lowerleg01.L')[1]; s.ank = j('foot.L')[1]; s.elx = j('lowerarm01.L')[0]; s.wrx = j('wrist.L')[0]; s.head = j('head')[1]; s.top = p.rest[:13380][:, 1].max(); s.hz = j('head')[2]; s.chin = p.rest[FV[GRP == 0]].reshape(-1, 3); s.eye = j('eye.L')
def skinmat(age, tone, g, n='', hsv=None, tint=None, sss=.12, rough=.48): return material('skin', tex=SKINTEX(age, tone, g, n), rough=rough, sss=sss, hsv=hsv, tint=tint, spec=.35)
def suit(p, mat, shoes='shoes03', shoec=(.02, .018, .016)):
    f = 'clothes/male_elegantsuit01/male_elegantsuit01.mhclo'; p.keep('suit', f); p.wear(f, mat); p.wear(f'clothes/{shoes}/{shoes}.mhclo', material('shoes', shoec, .22))
SUITTEX = DATA + 'clothes/male_elegantsuit01/male_elegantsuit01_diffuse.png'
def suitmat(hsv, tint=None, contrast=None, grain=None):
    """The ready-made suit, dyed. Only the dark cloth is dyed, so the shirt stays white."""
    m = material('suit', tex=SUITTEX, rough=.85, spec=.25); n, l = m.node_tree.nodes, m.node_tree.links; p = n['Principled BSDF']; t = p.inputs['Base Color'].links[0].from_socket; bw = n.new('ShaderNodeRGBToBW'); l.new(t, bw.inputs[0]); r = n.new('ShaderNodeMapRange'); r.inputs['From Min'].default_value, r.inputs['From Max'].default_value = .05, .16; l.new(bw.outputs[0], r.inputs['Value'])
    tc = n.new('ShaderNodeTexCoord'); w = n.new('ShaderNodeTexNoise'); w.inputs['Scale'].default_value = 420; l.new(tc.outputs['Object'], w.inputs['Vector']); g = n.new('ShaderNodeValToRGB'); g.color_ramp.elements[0].position, g.color_ramp.elements[1].position = .38, .62; g.color_ramp.elements[0].color = (*(grain or np.array(hsv) * .7), 1); g.color_ramp.elements[1].color = (*hsv, 1); l.new(w.outputs['Fac'], g.inputs['Fac'])
    k = n.new('ShaderNodeMapRange'); k.inputs['From Min'].default_value, k.inputs['From Max'].default_value, k.inputs['To Min'].default_value, k.inputs['To Max'].default_value = .0, .05, .35, 1.5; l.new(bw.outputs[0], k.inputs['Value']); v = n.new('ShaderNodeMix'); v.data_type = 'RGBA'; v.blend_type = 'MULTIPLY'; v.inputs[0].default_value = 1; l.new(g.outputs['Color'], v.inputs[6]); l.new(k.outputs[0], v.inputs[7])
    x = n.new('ShaderNodeMix'); x.data_type = 'RGBA'; l.new(r.outputs[0], x.inputs[0]); l.new(v.outputs[2], x.inputs[6]); l.new(t, x.inputs[7]); l.new(x.outputs[2], p.inputs['Base Color']); return m
def shirtfront(p, n, mat, off=.045): p.patch('shirt', [[-.26, n - .62], [.26, n - .62], [.6, n - 1.5], [0, n - 3.0], [-.6, n - 1.5]], 'suit', off, mat)
def throat(p, y, on):
    """Where a tie knot sits: the highest point where the collar closes."""
    for h in np.arange(y.neck + .3, y.neck - 1.6, -.05):
        q = front(p, 0, h, on, 0)
        if q[2] > surf(p, 0, h)[2] + .01: return h - .12
    return y.neck - .5
def bowtie(p, on, y, mat, w=.62, h=.3):
    c = front(p, 0, y, on, .1)
    for k in (1, -1):
        g = [[0, .1], [.35 * w, .7 * h], [w, h], [w * 1.04, 0], [w, -h], [.35 * w, -.7 * h], [0, -.1]]; co = np.array([[k * a, b, .05 + .06 * math.sin(a * 5)] for a, b in g] + [[k * w * .55, 0, .2]]) + c; f = np.array([[i, (i + 1) % 7, 7, 7] for i in range(7)]); p.cloth('bow', co, f, mat, 2, .02)
    co, f = lathe([(0, .11), (.1, .1), (.13, 0), (.1, -.1), (0, -.11)], 12); p.cloth('knot', co * [1, 1.1, .8] + c + [0, 0, .12], f, mat, 1, 0)
def pose_at(p, bone, pt): return p.at([pt], bone)[0]
def beard(p, y, mat, length=.5, n=5200, low=True, cheek=True):
    j = y.head; e = y.eye; mouth = np.array([0, p.rest[JOINTS['joint-mouth']].mean(0)[1] if 'joint-mouth' in JOINTS else j - .1])
    m = p.J('jaw____tail') if 'jaw____tail' in JOINTS else None
    return m
def lens(p, y, mat, r=.3, gap=.33, glass=True, dy=0, dz=.32):
    e = y.eye; z = e[2] + dz
    for k in (1, -1):
        pts = [[k * gap + r * math.cos(t), e[1] + dy + r * .94 * math.sin(t), z - .06 * abs(math.cos(t) * k > 0) * (k * math.cos(t)) ** 2] for t in np.linspace(0, 2 * np.pi, 33)]; co, f = tube(pts, .028); p.thing('rim', co, f, mat, 'head')
        a = [k * (gap + r), e[1] + dy + .04, z - .05]; co, f = tube(smoothline([a, [k * (e[0] + .62), e[1] + .08, e[2] - .35], [k * (e[0] + .6), e[1] + .1, e[2] - 1.0]], 14), .022); p.thing('arm', co, f, mat, 'head')
    co, f = tube(smoothline([[-gap + r * .9, e[1] + dy + .06, z], [0, e[1] + dy + .13, z + .03], [gap - r * .9, e[1] + dy + .06, z]], 9), .025); p.thing('bridge', co, f, mat, 'head')
    if glass:
        g = material('lens', (.85, .95, 1), .03, spec=1); g.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value = .05
        for k in (1, -1): co, f = lathe([(0, 0), (r * .97, 0)], 28); p.thing('lens', co[:, [0, 2, 1]] * [1, .94, 1] + [k * gap, e[1] + dy, z - .01], f, g, 'head')
def hatbrim(p, y): return y.top

def thrupp():
    p = Person(dict(gender='male', age=70, muscle=.35, weight=.38, height=.55, tall=1.86, prop=.6, face={'nose/nose-hump-incr': .6, 'nose/nose-scale-vert-incr': .5, 'head/head-scale-vert-incr': .5, 'head/head-rectangular': .5, 'cheek/lr-cheek-volume-decr': .6, 'chin/chin-height-incr': .3, 'unit:eyebrows-left-up': .35, 'unit:eyebrows-right-up': .15, 'unit:mouth-compression': .3}),
        lambda q: q.lean(1.0, 'R').arm('L', 14, -12, 92, 84).down('R').look(-10, 4))
    y = Y(p); black = suitmat((.012, .012, .016)); suit(p, black)
    w = stuff('waistcoat', (.62, .6, .55), 'linen', crease=.1); s = stuff('shirt', (.8, .79, .75), 'linen', crease=.1); n, wa = y.neck, y.waist
    shirtfront(p, n, s); p.patch('vest', [[-.74, n - 1.5], [0, n - 2.75], [.74, n - 1.5], [.42, n - 3.2], [0, n - 4.4], [-.42, n - 3.2]], 'suit', .06, w)
    for i in range(3): p.button(0, n - 3.05 - i * .4, 'vest', material('b', (.75, .73, .68), .3), .055)
    for i in range(3): p.button(0, n - 1.1 - i * .5, 'shirt', material('b', (.05, .05, .06), .2), .05)
    bowtie(p, 'suit', throat(p, y, 'suit'), stuff('bow', (.75, .74, .7), 'satin'), .52, .24)
    # tails
    p.skirt('tails', y.hip + 1.1, y.knee + .2, stuff('tail', (.014, .014, .018), 'wool'), .16, .25, 7, .12, 3, gap=(-118, 118), back=.2)
    g = stuff('glove', (.78, .77, .74), 'linen'); p.garment('gloves', lambda q: abs(q[0]) > y.wrx - .15, .035, g) if False else None
    p.wear('hair/short04/short04.mhclo', hairmat('short04', (.5, .05, 7.5)), 0, False); p.eyes('ice', 'eyebrow009', (.2, .19, .18)); p.flesh(skinmat('old', 'light', 'male')); glove(p, y, g); return p
def glove(p, y, mat):
    fv, fu = p.g('body'); c = p.rest[fv].mean(1); w = [p.J(f'wrist.{s}____head') for s in 'LR']; e = [p.J(f'lowerarm01.{s}____head') for s in 'LR']; k = np.zeros(len(fv), bool)
    for a, b in zip(w, e): d = (a - b) / np.linalg.norm(a - b); k |= ((c - a) @ d > -.35) & (np.sign(c[:, 0]) == np.sign(a[0])) & (np.linalg.norm(c - a, axis=1) < 3) & (c[:, 1] > y.knee)
    co = p.rest + p.nrm * .045; p.add(mesh('glove', skin(co, WM, p.M), fv[k], UV, fu[k], mat, 2))

def quill():
    p = Person(dict(gender='male', age=48, muscle=.3, weight=.32, height=.55, tall=1.83, prop=.55, race={'african': .75, 'caucasian': .25}, face={'head/head-oval': .5, 'chin/chin-width-decr': .3, 'nose/nose-width2-decr': .3, 'unit:eyebrows-left-inner-up': .5, 'unit:eyebrows-right-inner-up': .5}),
        lambda q: q.lean(2, 'L').aim('L', (.20, -1, .10), (-.62, .50, .62), (-.35, .1, -1), (-.55, .75, .1), curl=(14, 22, 12)).hold('R', (-.50, -.10, .8)).look(8, 5, 3))
    y = Y(p); suit(p, suitmat((.2, .125, .055), grain=(.09, .05, .02)), 'shoes01', (.12, .05, .02)); n, wa = y.neck, y.waist
    v = stuff('vest', (.13, .16, .09), 'tweed', (.07, .08, .04)); s = stuff('shirt', (.74, .7, .6), 'linen')
    shirtfront(p, n, s, .085); p.patch('vest', [[-.8, n - 1.25], [0, n - 2.5], [.8, n - 1.25], [.45, n - 3.2], [0, n - 4.4], [-.45, n - 3.2]], 'suit', .10, v)
    for i in range(4): p.button(0, n - 2.75 - i * .38, 'vest', material('b', (.1, .05, .03), .3), .06)
    bowtie(p, 'suit', throat(p, y, 'suit'), stuff('bow', (.35, .03, .05), 'silk'), .6, .27); p.patch('hank', [[.95, n - 2.25], [1.35, n - 2.18], [1.32, n - 1.9], [1.17, n - 2.02], [1.02, n - 1.84]], 'suit', .05, stuff('hank', (.35, .03, .05), 'silk'))
    p.eyes('brown', 'eyebrow006', (.02, .015, .012)); p.flesh(skinmat('middleage', 'dark', 'male', tint=(1.7, 1.5, 1.35)))
    lens(p, y, BRASS(), .31, .34, glass=False); pts, nn, _ = p.scatter(lambda q: float(q[1] > y.eye[1] + (.62 if q[2] > y.eye[2] - .55 else .30 if q[2] > y.eye[2] - 1.0 else -.35) and q[2] < y.eye[2] + .2), 30000, 9); p.strands('curls', pts, nn, .24, strandmat((.020, .013, .010), .55), thick=.020, droop=0, curl=.13); mothbook(p, y); G, d = hilt(p, 'R'); w = stuff('handle', (.16, .05, .025), 'leather', rough=.25); held_rod(p, 'mag', G, d, [(-.42, .05), (-.40, .085), (.0, .075), (.40, .085), (.42, .06)], w); D = np.array(d) / np.linalg.norm(d); held_rod(p, 'neck', G, d, [(.40, .05), (.62, .045)], BRASS()); u = np.array([.94, .0, .30]); u -= D * (u @ D); u /= np.linalg.norm(u); C = G + D * 1.06; ringof(p, 'rim', C, .46, D, u, .055, BRASS()); g = material('magglass', (.16, .25, .24), .06, spec=1); q = np.array([C + .45 * (D * math.cos(t) + u * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 40, endpoint=False)]); p.add(mesh('magglass', q, np.array([list(range(40))]), mat=g, sub=0, smooth=True)); return p
def box(c, a, b, h): return np.array([c + i * a + j * b + l * h for i in (-1, 1) for j in (-1, 1) for l in (-1, 1)]), np.array([[0, 1, 3, 2], [4, 6, 7, 5], [0, 4, 5, 1], [2, 3, 7, 6], [0, 2, 6, 4], [1, 5, 7, 3]])
def held(p, side='L'):
    """The palm, and the hand's own directions: along the fingers, across the hand, out of the palm."""
    w, k, i, l = (p.J(f'{b}.{side}____head') for b in ('wrist', 'finger3-1', 'finger2-1', 'finger5-1')); a = k - w; a /= np.linalg.norm(a); b = i - l; b -= a * (a @ b); b /= np.linalg.norm(b); n = np.cross(a, b); n *= 1 if n[1] < 0 else -1; return k, a, b, n
def grip(p, side, along=.30, off=.30):
    """The middle of a closed hand, where it is once the body has been posed."""
    c, a, b, n = held(p, side); return p.at(np.array([c + a * along + n * off]), 'wrist.' + side)[0]
def hilt(p, side, along=.24, off=.30):
    """Where a closed fist holds a handle: its middle, and which way the handle points (out past the thumb)."""
    c, a, b, n = held(p, side); return p.at(np.array([c + a * along + n * off]), 'wrist.' + side)[0], (b @ p.M[BI['wrist.' + side]][:3, :3].T)
def held_rod(p, name, A, d, parts, mat):
    """Something straight held in a hand. parts: (distance, radius) along direction d from A."""
    d = np.array(d, float); d /= np.linalg.norm(d); co, f = tube([A + d * t for t, _ in parts], [r for _, r in parts], 20); k = len(co); co = np.vstack([co, A + d * parts[0][0], A + d * parts[-1][0]]); f = [tuple(q) for q in f] + [(k, (j + 1) % 20, j, j) for j in range(20)] + [(k + 1, k - 20 + j, k - 20 + (j + 1) % 20, k - 20 + (j + 1) % 20) for j in range(20)]; return p.add(mesh(name, co, np.array(f), mat=mat, sub=0, smooth=True))
def ringof(p, name, c, r, u, v, k, mat): co, f = tube([c + r * (np.array(u) * math.cos(t) + np.array(v) * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 41)], k, 10); return p.add(mesh(name, co, np.array(f), mat=mat, sub=0, smooth=True))
def mothbook(p, y):
    c, a, b, n = held(p); q = c + a * .25 + n * .34; g = stuff('cover', (.02, .13, .1), 'leather'); p.thing('book', *box(q, a * .62, b * .85, n * .17), g, 'wrist.L', 0, smooth=False); p.thing('pages', *box(q + a * .02, a * .63, b * .8, n * .13), material('page', (.75, .68, .52), .8), 'wrist.L', 0, smooth=False)

def crane():
    p = Person(dict(gender='male', age=33, muscle=.62, weight=.5, height=.45, tall=1.66, prop=.8, face={'chin/chin-prominent-incr': .4, 'chin/chin-cleft-incr': .7, 'head/head-square': .3, 'unit:mouth-corner-puller': .45, 'unit:eyebrows-left-up': .5, 'mouth/mouth-scale-horiz-incr': .2}),
        lambda q: q.lean(4, 'L').arm('L', 14, -12, 92, 84).down('R').look(6, -2, -3))
    y = Y(p); n, wa = y.neck, y.waist; f = 'clothes/male_casualsuit05/male_casualsuit05.mhclo'; p.keep('jk', f); L = stuff('leather', (.13, .055, .022), 'leather', (.05, .02, .01), .36)
    trous = stuff('trouser', (.2, .17, .11), 'wool'); p.trousers(trous); jacket(p, y, L, wool=stuff('fleece', (.62, .5, .33), 'knit', (.4, .3, .18), scale=.6, bump=1), hem=y.hip + .3)
    boots(p, y, stuff('boot', (.06, .028, .012), 'leather', rough=.25), 0); belt(p, y, y.hip + .35, 'jk', stuff('belt', (.09, .04, .02), 'leather'), BRASS())
    scarf(p, y, stuff('scarf', (.82, .8, .74), 'silk'), 'jk', 2.9)
    p.wear('hair/short04/short04.mhclo', hairmat('short04', (.5, .9, .8), rough=.25), 0, False); p.eyes('bluegreen', 'eyebrow009', (.03, .02, .015)); p.flesh(skinmat('young', 'light', 'male', tint=(1.02, .92, .84))); moustache(p, y, (.03, .018, .012), .13, 900, .0, .011, .2); goggles(p, y); return p
def jacket(p, y, mat, wool=None, hem=None, loose=.2, cuffs=True):
    arm = lambda q: abs(q[0]) < y.wrx - .1
    p.garment('jk', lambda q: q[1] > hem and q[1] < y.neck - .1 and arm(q), lambda c: loose + .05 * wob(c, 2.2, 4) + .06 * (np.abs(c[:, 0]) > y.shx), mat, 2, .03)
    if wool:
        co, f = tube(smoothline([[.18, y.neck - 1.9, 0], [.55, y.neck - .9, 0], [1.02, y.neck - .1, 0], [1.05, y.neck + .22, -.4], [.6, y.neck + .3, -.95], [0, y.neck + .32, -1.12]], 26), .2)
        for k in (1, -1):
            q = smoothline([[.22, y.neck - 2.1, 0], [.5, y.neck - 1.15, 0], [.86, y.neck - .35, 0], [.98, y.neck + .05, -.25], [.62, y.neck + .22, -.85], [0, y.neck + .24, -1.05]], 30); q[:, 0] *= k
            for a in q[:14]: a[2] = max(a[2], front(p, a[0], a[1], 'jk', .04)[2]) if a[1] < y.neck - .25 else a[2] + .55
            co, f = tube(q, np.interp(np.linspace(0, 1, 30), [0, .2, .5, 1], [.13, .28, .27, .24]), 12); p.cloth('collar', co, f, wool, 2, 0)
        co, f = ringband(p, hem, .12, .24, 'jk'); p.cloth('hem', co, f, wool, 1, 0)
    p.patch('zip', [[-.05, y.neck - 2.0], [.05, y.neck - 2.0], [.05, hem], [-.05, hem]], 'jk', .05, material('zip', (.5, .42, .25), .3, metal=1), step=.12)
def ringband(p, h, r, out, on):
    """A band that runs round the body at one height."""
    p.wide = abs(p.J('upperarm01.L____head')[0]) * 1.02; q, c = p.ring(h, .3); th = np.linspace(0, 2 * np.pi, 73); d = np.stack([np.sin(th), np.cos(th)], 1); R = ((q - c) @ d.T).max(0) + out; return tube(np.stack([c[0] + R * d[:, 0], np.full(73, h), c[1] + R * d[:, 1]], 1), r, 10)
def belt(p, y, h, on, mat, buckle, out=.28, w=.17):
    p.wide = abs(p.J('upperarm01.L____head')[0]) * 1.02; q, c = p.ring(h, .3); th = np.linspace(0, 2 * np.pi, 97); d = np.stack([np.sin(th), np.cos(th)], 1); R = ((q - c) @ d.T).max(0) + out; co = np.concatenate([np.stack([c[0] + R * d[:, 0], np.full(97, h + s * w), c[1] + R * d[:, 1]], 1) for s in (-1, 1)]); p.cloth('belt', co, np.array([[i, i + 1, i + 98, i + 97] for i in range(96)]), mat, 1, .06)
    if buckle is None: return
    z = c[1] + R[0] + .06; pts = [[-.24, h - .2, z], [.24, h - .2, z], [.24, h + .2, z], [-.24, h + .2, z], [-.24, h - .2, z]]; co, f = tube(np.concatenate([np.linspace(a, b, 5)[:-1] for a, b in zip(pts, pts[1:])] + [[pts[-1]]]), .045, 8); p.cloth('buckle', co, f, buckle, 1, 0)
def boots(p, y, mat, top, shoe='shoes01', c=None):
    """Lace-up shoes with a leather shaft above, for boots."""
    p.wear(f'clothes/{shoe}/{shoe}.mhclo', mat)
    if top > y.ank + .5:
        fv, fu = p.g('body'); k = (lambda q: (q[:, 1] < top) & (q[:, 1] > y.ank + .15))(p.rest[fv].mean(1)); co = p.rest + p.nrm * (.1 + .03 * wob(p.rest, 3, 8))[:, None]; p.add(mesh('shaft', skin(co, WM, p.M), fv[k], UV, fu[k], mat, 2, solid=.05)); p.hidden |= set(np.unique(fv[p.rest[fv].mean(1)[:, 1] < y.ank + .3]).tolist())
def scarf(p, y, mat, on, drop=2.6):
    q = smoothline([[-.15, y.neck - .55, 1.02], [-.62, y.neck - .12, .72], [-.78, y.neck + .12, .0], [0, y.neck + .28, -.62], [.78, y.neck + .12, 0], [.62, y.neck - .12, .72], [.12, y.neck - .5, 1.05]], 40); co, f = tube(q, .24 + .05 * np.sin(np.linspace(0, 20, 40)), 12); p.cloth('scarf', co * [1, 1, 1], f, mat, 2, 0)
    for k, d in ((.16, drop), (-.12, drop * .78)):
        rows = 16; co = []
        for i in range(rows):
            t = i / (rows - 1); yy = y.neck - .6 - d * t; w = .26 + .12 * t; z = front(p, k + .1 * math.sin(t * 4), yy, on, .16)[2]
            co += [[k + .1 * math.sin(t * 4) + w * u, yy, z + .07 * math.sin(u * 7 + t * 3)] for u in np.linspace(-1, 1, 9)]
        p.cloth('tail', np.array(co), np.array([[i * 9 + j, i * 9 + j + 1, i * 9 + j + 10, i * 9 + j + 9] for i in range(rows - 1) for j in range(8)]), mat, 2, .02)
    co, f = lathe([(0, .3), (.24, .2), (.3, 0), (.22, -.22), (0, -.3)], 14); p.cloth('knot', co * [1, 1, .7] + [0, y.neck - .6, front(p, 0, y.neck - .6, on, .2)[2]], f, mat, 1, 0)
def moustache(p, y, c, length=.3, n=600, wide=.18, thick=.02, up=.1):
    m = mouth(p); mat = material('mo', c, .55); r = np.random.RandomState(2); k = np.where(r.uniform(size=n) < .5, 1, -1); x = np.abs(r.normal(0, .16 + wide, n)).clip(.02, .5); roots = np.array([surf(p, a * b, m[1] + .17 - .1 * b + r.uniform(-.045, .045)) for a, b in zip(k, x)]); d = np.stack([k * (.8 + x), -.35 + up * x * 3, np.full(n, .25)], 1); return p.strands('mo', roots, d, length * (1.1 - x), mat, thick=thick, droop=.2, curl=.02)
def mouth(p): return p.rest[JOINTS['oris05____head' if 'oris05____head' in JOINTS else 'jaw____head']].mean(0)
def surf(p, x, y0, off=0, group='body'):
    from mathutils.bvhtree import BVHTree
    if not hasattr(p, 'bv'): f = p.g('body')[0]; p.bv = BVHTree.FromPolygons([tuple(c) for c in p.rest], [tuple(q) for q in f.tolist()])
    h = p.bv.ray_cast((x, y0, 9), (0, 0, -1)); return np.array(h[0]) + [0, 0, off] if h[0] else np.array([x, y0, 0.])
def goggles(p, y):
    b, g = BRASS(), material('glass', (.1, .2, .22), .05, spec=1); L = stuff('strap', (.06, .03, .015), 'leather'); h = y.eye[1] + .72
    for k in (1, -1):
        c = surf(p, k * .4, h, .12); co, f = lathe([(.24, 0), (.36, 0), (.37, .16), (.3, .2), (.24, .16)], 24); R = about((1, 0, 0), 62) ; p.thing('gog', (co * 1.0) @ R.T + c, f, b, 'head'); co, f = lathe([(0, .15), (.27, .13)], 20); p.thing('gl', co @ R.T + c, f, g, 'head')
    band = headband(p, y, h - .02, .1); co, f = ribbon(band, .11); p.thing('strap', co, f, L, 'head', 1, .03)
def headband(p, y, h, out, tilt=0):
    v = p.rest[:13380]; q = v[(abs(v[:, 1] - h) < .25)]; c = np.array([0, (q[:, 2].max() + q[:, 2].min()) / 2]); th = np.linspace(0, 2 * np.pi, 61); d = np.stack([np.sin(th), np.cos(th)], 1); R = ((q[:, [0, 2]] - c) @ d.T).max(0) + out; return np.stack([c[0] + R * d[:, 0], h + tilt * np.cos(th), c[1] + R * d[:, 1]], 1)
def ribbon(pts, w): n = len(pts); return np.concatenate([pts - [0, w, 0], pts + [0, w, 0]]), np.array([[i, i + 1, n + i + 1, n + i] for i in range(n - 1)])
def hatring(p, y, h, prof, mat, bone='head', squash=1, sub=2, solid=.05, shift=(0, 0, 0), slouch=None):
    """A hat: stacked outlines of the head, pushed out and lifted. prof is (out, up, forward) per ring."""
    b = headband(p, y, h, 0)[:-1]; n = len(b); m = b.mean(0); co = []
    for out, up, fwd in prof: d = b - m; r = np.linalg.norm(d, axis=1)[:, None]; k = (r + out) / r; co.append(m + d * np.maximum(k, 0) + [0, up, fwd])
    co = np.concatenate(co) + shift
    if slouch: t = np.clip((co[:, 1] - h) / .8, 0, 1)[:, None]; co = co + np.array([slouch[0], 0, slouch[2]]) * t; co[:, 1] += (co[:, 0] - m[0]) * -slouch[1] * 2.2
    f = np.array([[i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j] for i in range(len(prof) - 1) for j in range(n)]); return p.thing('hat', co, f, mat, bone, sub, solid)
