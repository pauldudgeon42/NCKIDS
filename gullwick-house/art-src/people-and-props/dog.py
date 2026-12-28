"""Biscuit the terrier."""
from props import *
def fur(obs, mat, n, length=.05, thick=.0030, droop=.5, down=(0, 0, -1), seed=0, keep=None, curl=.012, seg=5):
    """Real hairs all over a few shapes."""
    r = np.random.RandomState(seed); dg = bpy.context.evaluated_depsgraph_get(); dg.update(); P, N, A = [], [], []
    for o in obs:
        e = o.evaluated_get(dg); m = e.to_mesh(); m.calc_loop_triangles(); M = np.array(e.matrix_world); v = np.array([q.co[:] for q in m.vertices]) @ M[:3, :3].T + M[:3, 3]; t = np.array([q.vertices[:] for q in m.loop_triangles]); a, b, c = v[t[:, 0]], v[t[:, 1]], v[t[:, 2]]; x = np.cross(b - a, c - a); k = np.linalg.norm(x, axis=1); x = x * np.sign(((x * ((a + b + c) / 3 - v.mean(0))).sum(1) * 1.0).mean()); P.append((a, b, c)); N.append(x / (k[:, None] + 1e-9)); A.append(k); e.to_mesh_clear()
    a, b, c = (np.concatenate([p[i] for p in P]) for i in range(3)); nn, k = np.concatenate(N), np.concatenate(A); i = r.choice(len(k), n, p=k / k.sum()); u, v = r.uniform(size=n), r.uniform(size=n); f = u + v > 1; u[f], v[f] = 1 - u[f], 1 - v[f]; root = a[i] + (b[i] - a[i]) * u[:, None] + (c[i] - a[i]) * v[:, None]; d = nn[i]
    if keep is not None: q = keep(root); root, d = root[q], d[q]; n = len(root)
    L = length * r.uniform(.6, 1.15, n); dn = np.array(down, float); d = d * .62 + dn * .45 + r.normal(0, .16, (n, 3)); d /= np.linalg.norm(d, axis=1)[:, None]; ph = r.uniform(0, 6.28, (n, 3)); X = np.zeros((n, seg, 3))
    for s in range(seg): t = s / (seg - 1); X[:, s] = root - d * .004 + d * (L * t)[:, None] + dn * (droop * L * t * t)[:, None] + curl * np.sin(ph + t * 4) * t
    h = bpy.data.hair_curves.new('fur'); h.add_curves([seg] * n); h.attributes['position'].data.foreach_set('vector', X.astype(np.float32).ravel()); R = np.tile(thick * np.array([1 - .75 * (s / (seg - 1)) ** 2 for s in range(seg)]), n).astype(np.float32); at_ = h.attributes.get('radius') or h.attributes.new('radius', 'FLOAT', 'POINT'); at_.data.foreach_set('value', R); h.materials.append(mat); o = bpy.data.objects.new('fur', h); bpy.context.scene.collection.objects.link(o); o.pass_index = 1; return o
def biscuit(tilt=9):
    wh, tn, bk = (material('w', (.80, .74, .64), .55, spec=.4), material('t', (.46, .22, .07), .5, spec=.4), paint((.012, .010, .010), .12, .8)); u = lambda n: np.linspace(0, 1, n); F_ = []
    F_.append(loft(spline([(0, .33, .13), (0, .22, .24), (0, .08, .40), (0, -.04, .56), (0, -.09, .68), (0, -.10, .78)], 30), np.interp(u(30), [0, .1, .3, .6, .8, 1], [.05, .15, .185, .155, .115, .095]), np.interp(u(30), [0, .1, .3, .6, .8, 1], [.05, .13, .175, .150, .115, .095]), wh))
    for s in (-1, 1):
        F_.append(ball(s * .145, .16, .165, .155, wh, (.72, 1.05, 1.05), 24)); F_.append(loft(spline([(s * .17, .12, .045), (s * .18, -.02, .045), (s * .185, -.13, .04)], 12), np.linspace(.055, .062, 12), np.linspace(.045, .040, 12), wh)); F_.append(loft(spline([(s * .095, -.08, .48), (s * .098, -.125, .30), (s * .095, -.13, .14), (s * .095, -.15, .05)], 20), np.interp(u(20), [0, .3, .8, 1], [.085, .058, .047, .056]), np.interp(u(20), [0, .3, .8, 1], [.085, .058, .047, .050]), wh, up=(0, -1, 0))); F_.append(ball(s * .095, -.185, .035, .056, wh, (1, 1.15, .72), 18))
        [ball(s * .095 + q, -.246, .030, .010, bk, n=8) for q in (-.026, 0, .026)]
    F_.append(loft(spline([(0, .34, .16), (0, .43, .26), (0, .44, .40), (0, .38, .50)], 16), np.linspace(.040, .016, 16), np.linspace(.040, .016, 16), wh, up=(1, 0, 0)))
    H = bpy.data.objects.new('head', None); bpy.context.scene.collection.objects.link(H); H.location = (0, -.13, .86); H.rotation_euler = (math.radians(4), math.radians(tilt), math.radians(-6)); pk._group.append(H); hd = []
    hd.append(ball(0, 0, .02, .138, wh, (1, 1.02, .94), 28)); hd.append(loft(spline([(0, -.07, -.01), (0, -.18, -.030), (0, -.275, -.040)], 16), np.interp(u(16), [0, .6, 1], [.105, .072, .050]), np.interp(u(16), [0, .6, 1], [.090, .062, .044]), wh)); ball(0, -.290, -.012, .032, bk, (1.15, .8, .85), 16); ball(-.010, -.312, -.002, .007, flat((1, 1, 1), .3, .5), n=8)
    for s in (-1, 1):
        ball(s * .060, -.112, .050, .027, bk, n=18); ball(s * .060 - .008, -.136, .060, .0065, flat((1, 1, 1), .3, 1), n=8); ball(s * .060, -.107, .051, .032, material('lid', (.10, .05, .03), .5), (1, .8, 1), 14)
        e = [[(s * (.075 + .052 * (q - .5) * (1 - v) * 2 + .055 * math.sin(v * 2.2)), -.02 - .085 * v - .03 * q * (1 - v), .135 + .062 * math.sin(v * 2.6) - .105 * v * v + .010 * math.cos(q * 6)) for q in np.linspace(0, 1, 7)] for v in np.linspace(0, 1, 9)]; er = sheet(e, tn, .012, 1); hd.append(er)
    rod(spline([(-.040, -.262, -.072), (-.018, -.292, -.082), (0, -.296, -.072), (.018, -.292, -.082), (.040, -.262, -.072)], 14), .005, bk, 6); ears = hd[-2:]; dg = None
    pk._group.pop(); body = lambda p: np.ones(len(p), bool); patch = lambda p: ((p[:, 0] > .015) & (p[:, 2] > .86) & (p[:, 1] > -.30)) ; saddle = lambda p: (np.hypot((p[:, 1] - .16) / .20, (p[:, 2] - .42) / .17) < 1) & (p[:, 0] < .10)
    fur(F_, wh, 24000, .052, .0024, .5, seed=1, keep=lambda p: ~saddle(p)); fur(F_, tn, 24000, .050, .0024, .5, seed=2, keep=saddle); eyes = lambda p: ~((np.abs(np.abs(p[:, 0]) - .06) < .050) & (np.abs(p[:, 2] - .912) < .042) & (p[:, 1] < -.17))
    face = hd[:2]; fur(face[:1], wh, 6000, .034, .0022, .4, (0, .45, -.6), 3, lambda p: ~patch(p) & eyes(p)); fur(face[1:], wh, 5000, .016, .0018, .4, (0, .6, -.5), 8, lambda p: eyes(p) & (p[:, 1] > -.405)); fur(face[:1], tn, 6000, .032, .0022, .4, (0, .45, -.6), 4, lambda p: patch(p) & eyes(p)); fur(ears, tn, 2600, .024, .0024, .3, (0, -.2, -1), 5)
    fur([face[1]], wh, 900, .070, .0026, .9, (0, .05, -1), 6, lambda p: (p[:, 1] > -.40) & (p[:, 1] < -.24) & (p[:, 2] < .815)); fur([face[0]], wh, 260, .040, .0026, .3, (0, -.5, .5), 7, lambda p: (p[:, 2] > .930) & (p[:, 2] < .965) & (p[:, 1] < -.19) & (np.abs(p[:, 0]) > .025))
    c = stuff('collar', (.45, .03, .03), 'leather', scale=.05); rod([(.128 * math.cos(t), -.098 + .128 * math.sin(t), .700 - .020 * math.sin(t)) for t in np.linspace(0, 6.3, 48)], .021, c, 12); turn(0, -.262, .655, [(0, 0), (.044, 0), (.044, .010), (0, .010)], gold(), 28, axis='y'); rod([(0, -.24, .705), (0, -.255, .685)], .006, gold(), 6)
@prop('biscuit', 6, -24)
def _(): biscuit()
