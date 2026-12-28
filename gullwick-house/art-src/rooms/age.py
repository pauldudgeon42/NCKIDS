"""Age and weather: dust, grime, cobwebs, puddles, peeling paper, fallen plaster. Also dead lamps and other signs of neglect."""
from kit import *
import kit
def oldwall(tex, w=8.0, h=4.6, rough=.72, spec=.35, bump=.35, tint=None): return paper(tex, rough, rep=(1 / w, 1 / h), spec=spec, bump=bump, tint=tint)
def clean(m): m['clean'] = 1; return m
def weather(dust=.55, grime=.45, damp=.5, color=(.20, .185, .15)):
    """Settle dust on everything that faces up, and grime on everything near the floor. Call it last."""
    for m in bpy.data.materials:
        if not m.use_nodes or m.get('clean') or m.get('aged'): continue
        n, l = m.node_tree.nodes, m.node_tree.links; p = n.get('Principled BSDF')
        if p is None or p.inputs['Emission Strength'].default_value > .05: continue
        m['aged'] = 1; B = p.inputs['Base Color']; g = n.new('ShaderNodeNewGeometry'); a = n.new('ShaderNodeTexNoise'); a.inputs['Scale'].default_value = 4.5; a.inputs['Detail'].default_value = 4; l.new(g.outputs['Position'], a.inputs['Vector']); z = n.new('ShaderNodeSeparateXYZ'); l.new(g.outputs['Position'], z.inputs[0]); nz = n.new('ShaderNodeSeparateXYZ'); l.new(g.outputs['Normal'], nz.inputs[0])
        def mr(src, a0, a1, b0, b1): q = n.new('ShaderNodeMapRange'); [setattr(q.inputs[k], 'default_value', v) for k, v in (('From Min', a0), ('From Max', a1), ('To Min', b0), ('To Max', b1))]; l.new(src, q.inputs[0]); return q.outputs[0]
        def mul(u, v, op='MULTIPLY'): q = n.new('ShaderNodeMath'); q.operation = op; l.new(u, q.inputs[0]); (l.new(v, q.inputs[1]) if not np.isscalar(v) else setattr(q.inputs[1], 'default_value', v)); return q.outputs[0]
        dark = mul(mr(a.outputs['Fac'], .42, .66, 0, grime), mr(z.outputs[2], 0, .5, damp, 0), 'ADD'); x = n.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = 'MULTIPLY'; l.new(dark, x.inputs[0]); x.inputs[7].default_value = (.30, .30, .24, 1); src = B.links[0].from_socket if B.links else None
        if src: l.new(src, x.inputs[6])
        else: x.inputs[6].default_value = B.default_value
        d = mul(mr(nz.outputs[2], .55, .96, 0, dust), mr(a.outputs['Fac'], .28, .62, .35, 1)); y = n.new('ShaderNodeMix'); y.data_type = 'RGBA'; l.new(d, y.inputs[0]); l.new(x.outputs[2], y.inputs[6]); y.inputs[7].default_value = (*color, 1); l.new(y.outputs[2], B)
        for k, to in (('Roughness', .9), ('Metallic', 0.)):
            I = p.inputs[k]; q = n.new('ShaderNodeMix'); l.new(d, q.inputs[0]); q.inputs[3].default_value = to
            if I.links: l.new(I.links[0].from_socket, q.inputs[2])
            else: q.inputs[2].default_value = I.default_value
            l.new(q.outputs[0], I)
def cobweb(x, y, z, s=.6, flipx=False, flipz=False, seed=0, a=.8, rot=0):
    """Its corner sits at x, y, z and it spreads right and down (or the other way)."""
    p = T.path(f'web{seed}'); p = p if os.path.exists(p) else T.web(f'web{seed}', seed=seed); m = clean(paper(p, .9, alpha=True, spec=0)); sx, sz = (-1 if flipx else 1), (1 if flipz else -1); t = math.radians(rot); co = [(x + sx * u * s * math.cos(t), y - u * s * abs(math.sin(t)) - .004, z + sz * v * s) for u, v in ((0, 0), (1, 0), (1, 1), (0, 1))]; o = mesh(co, [[0, 1, 2, 3]], m, uv=[(0, 1), (1, 1), (1, 0), (0, 0)], name='web'); o.visible_shadow = False; return o
def strand(a, b, sag=.08, r=.0016): o = rod([(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t - sag * 4 * t * (1 - t)) for t in np.linspace(0, 1, 14)], r, clean(material('thread', (.5, .5, .47), .9)), 5); return o
def puddle(x, y, rx, ry, seed=0, z=.0035, c=(.022, .034, .036), a=.46):
    r = np.random.RandomState(seed); ph = r.uniform(0, 6.28, 5); t = np.linspace(0, 2 * math.pi, 72, endpoint=False); q = 1 + sum(.16 / (k + 1) * np.sin((k + 2) * t + ph[k]) for k in range(5)); m = clean(material('puddle', c, .02, spec=.8)); m.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value = a; o = mesh([(x, y, z)] + [(x + rx * k * math.cos(u), y + ry * k * math.sin(u), z) for u, k in zip(t, q)], [[0, i + 1, (i + 1) % 72 + 1] for i in range(72)], m, name='puddle'); return o
def peelstrip(x, z, w=.22, L=.5, y=-.004, seed=0, c=(.17, .13, .10), out=.12):
    """A strip of wallpaper that has let go at the top and curls down off the wall."""
    r = np.random.RandomState(seed); g = []
    j = r.uniform(-1, 1, (18, 6)) * .012
    for i in range(18):
        t = i / 17; q = max(0, (t - .55) / .45); ang = q * 4.2; k = w * (1 - .55 * t ** 1.6); zz = z - L * min(t, .55) - L * .16 * math.sin(ang); yy = y - out * .35 * (t / .55 if t < .55 else 1) ** 2 - L * .16 * (1 - math.cos(ang)); g.append([[x + k * (u - .5) + w * .35 * t * math.sin(seed + 1) + j[i, int(u * 5)] * (u in (0, 1)), yy - .02 * u * t, zz + .05 * L * u * t] for u in np.linspace(0, 1, 6)])
    return sheet(g, material('peel', c, .85, spec=.2), .002, 1)
def rubble(x, y, r=.25, n=26, seed=0, c=(.36, .34, .28), size=.02):
    R = np.random.RandomState(seed); m = plaster(c, .9, .4, 3)
    for i in range(n): a, q = R.uniform(0, 6.28), r * R.uniform() ** .6; s = size * R.uniform(.3, 1.5); box(x + q * math.cos(a), y + q * .7 * math.sin(a), 0, s * R.uniform(.6, 2), s * R.uniform(.6, 1.6), s * R.uniform(.3, .8), m, s * .15, R.uniform(0, 360))
def leaves(x, y, r=.5, n=14, seed=0, c=((.16, .07, .02), (.10, .09, .02), (.20, .11, .03))):
    R = np.random.RandomState(seed)
    for i in range(n): a, q = R.uniform(0, 6.28), r * R.uniform() ** .6; L = R.uniform(.03, .07); t = R.uniform(0, 6.28); X, Y = x + q * math.cos(a), y + q * .8 * math.sin(a); u = np.array([math.cos(t), math.sin(t)]); v = np.array([-u[1], u[0]]); P = [(-1, 0), (-.4, .42), (.3, .36), (1, 0), (.3, -.36), (-.4, -.42)]; mesh([(X + (u * p[0] + v * p[1])[0] * L, Y + (u * p[0] + v * p[1])[1] * L, .006 + .012 * abs(p[1]) * R.uniform(0, 2)) for p in P], [[0, 1, 2, 3, 4, 5]], material('dead', c[i % 3], .8))
def pages(x, y, r=.4, n=5, seed=0, z=.004):
    R = np.random.RandomState(seed); m = paper(T.path('scrap') if os.path.exists(T.path('scrap')) else T.scrap(), .85)
    for i in range(n): a, q = R.uniform(0, 6.28), r * R.uniform() ** .6; pane(x + q * math.cos(a), y + q * .7 * math.sin(a), z + .002 * i, .19, .26, m, R.uniform(0, 360), 90)
def bottle(x, y, z, h=.24, r=.035, c=(.02, .09, .05), cork=True, label_=None):
    turn(x, y, z, [(0, 0), (r, 0), (r, h * .55), (r * .85, h * .66), (r * .36, h * .76), (r * .36, h * .97), (r * .44, h * .975), (r * .44, h), (0, h)], paint(c, .08, .7), 18)
    if cork: turn(x, y, z + h, [(0, 0), (r * .3, 0), (r * .3, .014), (0, .014)], paint((.24, .14, .06), .8), 10)
    if label_: turn(x, y, z + h * .16, [(r + .0012, 0), (r + .0012, h * .28)], paint(label_, .8), 18)
def jar(x, y, z, h=.2, r=.055, c=(.10, .12, .05), lid=(.45, .28, .10), full=.8, lab=True):
    """A stout glass jar, drawn solid so it reads at a glance."""
    turn(x, y, z, [(0, 0), (r * .95, 0), (r, .01), (r, h * .74), (r * .82, h * .84), (r * .82, h * .9), (0, h * .9)], paint(c, .06, .8), 24); turn(x, y, z + h * .88, [(0, 0), (r * .92, 0), (r * .92, h * .12), (0, h * .12)], worn('lid', lid, .35, .9), 20)
    if lab: turn(x, y, z + h * .2, [(r + .0015, 0), (r + .0015, h * .34)], paint((.62, .56, .42), .85), 24)
def crate(x, y, z, w=.5, d=.4, h=.35, c=(.16, .09, .045), rot=0, slats=4):
    m = wood(c, 'x', .75, dark=.5); q = wood(tuple(v * .75 for v in c), 'z', .75)
    with group((x, y, z), rot):
        box(0, 0, .01, w - .03, d - .03, h - .02, paint((.018, .012, .008), .9), 0)
        for i in range(slats): zz = h / slats * i; box(0, -d / 2, zz + .004, w, .016, h / slats - .012, m, .003); box(-w / 2, 0, zz + .004, .016, d, h / slats - .012, m, .003); box(w / 2, 0, zz + .004, .016, d, h / slats - .012, m, .003)
        for s in (-1, 1): box(s * (w / 2 - .03), -d / 2 - .012, 0, .05, .014, h, q, .003)
        for i in range(3): box(0, -d / 2 + d / 3 * (i + .5), h - .004, w, d / 3 - .01, .014, m, .003)
def suitcase(x, y, z, w=.6, d=.2, h=.42, c=(.16, .075, .03), rot=0):
    b = brass(.35)
    with group((x, y, z), rot):
        box(0, 0, 0, w, d, h, cloth(c, 'leather'), .03); [box(s * w * .3, 0, -.002, .035, d + .012, h + .006, cloth((.05, .022, .012), 'leather'), .006) for s in (-1, 1)]; [box(s * w * .3, -d / 2 - .012, h * .62, .05, .012, .05, b, .004) for s in (-1, 1)]; rod([(-.07, -.0, h), (-.06, 0, h + .04), (.06, 0, h + .04), (.07, 0, h)], .011, cloth((.05, .022, .012), 'leather'), 10, 14)
        for s in (-1, 1):
            for t in (0, 1): ball(s * (w / 2 - .02), -d / 2 + .02, .02 + t * (h - .04), .026, b, n=10)
def deadsconce(x, z, k=.8):
    """A wall light that gave up some time ago: dark glass, one pane gone."""
    g = material('deadglass', (.10, .085, .06), .25, spec=.6)
    for i, (w, h) in enumerate(((.34, .16), (.14, .36))): slab([(x - w * k / 2, z), (x + w * k / 2, z), (x + w * k * .62, z + h * k), (x - w * k * .62, z + h * k)], -.05 - .022 * i, .02, g, .006)
    b = brass(.4); box(x, -.07, z - .05 * k, .36 * k, .14, .05 * k, b, .008); box(x, -.06, z - .1 * k, .22 * k, .1, .05 * k, b, .008); slab([(x - .06 * k, z - .1 * k), (x + .06 * k, z - .1 * k), (x, z - .3 * k)], -.04, .05, b, .006)
def pendant(x, y, z, power=40, drop=1.4, r=.17, shade=(.03, .10, .09), color=(1, .66, .32), tilt=0):
    """An enamel lamp on a flex."""
    with group((x, y, z + drop), 0, tilt):
        rod([(0, 0, 0), (0, 0, -drop + .16)], .006, paint((.02, .02, .02)), 6); turn(0, 0, -drop, [(r, 0), (r * 1.02, .006), (r * .95, .03), (r * .35, .10), (r * .28, .13), (r * .28, .17), (0, .18)], paint(shade, .22), 36); turn(0, 0, -drop - .002, [(r * .96, .005), (r * .9, .026), (r * .3, .092), (0, .094)], paint((.6, .55, .42), .4), 36); ball(0, 0, -drop + .02, .038, glow((1, .74, .42), 26), n=16)
    lamp((x, y, z - .04), power, color, .05, .5, .8)
def drips(p, mat=None): return None
def prints(P, seed=0, c=(.05, .03, .018), a=.72, z=.0165, L=.25, toes=False, size=1.0):
    """Muddy footprints along a path, left and right in turn."""
    P = np.array(P, float); d = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; m = clean(material('mud', c, .55)); m.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value = a; n = int(d[-1] / (L * 1.25)) + 1; out = []
    for i in range(n):
        q = min(d[-1], i * L * 1.25); p = np.array([np.interp(q, d, P[:, k]) for k in (0, 1)]); e = np.array([np.interp(min(d[-1], q + .1), d, P[:, k]) for k in (0, 1)]) - np.array([np.interp(max(0, q - .1), d, P[:, k]) for k in (0, 1)]); u = e / (np.linalg.norm(e) + 1e-9); v = np.array([-u[1], u[0]]); s = 1 if i % 2 else -1; o = p + v * s * .075
        for a_, b_, off in (((.062, .042, .055),) if toes else ((.078, .043, .05), (.036, .034, -.085))): t = np.linspace(0, 2 * math.pi, 18, endpoint=False); out.append(mesh([(*(o + u * (off + a_ * size * math.cos(w)) + v * b_ * size * math.sin(w) * (1 + .15 * math.cos(w))), z) for w in t], [list(range(18))], m, name='print'))
    return out
def drops(x, y, r=.4, n=30, seed=0, z=.017, size=.012):
    R = np.random.RandomState(seed); m = clean(material('drop', (.03, .06, .07), .03, spec=.9))
    for i in range(n): a, q = R.uniform(0, 6.28), r * R.uniform() ** .6; s = size * R.uniform(.5, 1.6); t = np.linspace(0, 6.28, 9)[:-1]; mesh([(x + q * math.cos(a) + s * math.cos(w), y + q * .8 * math.sin(a) + s * math.sin(w), z) for w in t], [list(range(8))], m, name='drop')
def suds(x, y, rx, ry, seed=0, z=.004, tex='suds'):
    """Dried soap rings on a mopped floor."""
    p = T.path(tex); 
    if not os.path.exists(p): T.suds(tex, seed)
    m = clean(paper(p, .8, alpha=True, spec=.1)); mesh([(x - rx, y - ry, z), (x + rx, y - ry, z), (x + rx, y + ry, z), (x - rx, y + ry, z)], [[0, 1, 2, 3]], m, uv=[(0, 0), (1, 0), (1, 1), (0, 1)], name='suds').visible_shadow = False
