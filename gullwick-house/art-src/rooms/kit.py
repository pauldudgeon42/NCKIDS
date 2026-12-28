"""A box of parts for building rooms: walls, windows, furniture, lamps. Metres, x to the right, y away from us, z up."""
import math, os, numpy as np, bpy, contextlib
from mathutils import Vector
from mats import material, stuff, tube as _tube, smoothline
import tex as T, stage
from stage import *
F, HY, CX, CY, CZ = 1530., 330., 800., -9., 1.826
def at(px, py, y): s = F / (y - CY); return ((px - CX) / s, y, CZ - (py - HY) / s)
def ground(px, py): s = (py - HY) / CZ; return ((px - CX) / s, F / s + CY, 0.)
def view(p): d = p[1] - CY; return (CX + F * p[0] / d, HY - F * (p[2] - CZ) / d)
SPOTS = {}; _cur = []; SHAFTS = []; GLOW = []; SHEEN = []; SKIES = []; GROUPS = ['base']; _lg = ['base']
def reset():
    global HY, CZ; HY, CZ = 330., 1.826; [q.clear() for q in (SPOTS, SHAFTS, GLOW, SHEEN, SKIES, _cur)]; GROUPS[:] = ['base']; _lg[:] = ['base']
@contextlib.contextmanager
def lit(name):
    """Lamps made inside belong to one circuit, which the game can dim on its own."""
    _lg.append(name); GROUPS.append(name) if name not in GROUPS else None; yield; _lg.pop()
def light(*a, **k): o = stage.light(*a, **k); o.lightgroup = _lg[-1]; return o
def world(c, k): stage.world(c, k); bpy.context.scene.world.lightgroup = 'base'
@contextlib.contextmanager
def spot(name): _cur.append(name); yield; _cur.pop()
_group = []
@contextlib.contextmanager
def group(at=(0, 0, 0), rot=0, tilt=0, scale=1):
    """Everything made inside is moved together: build at the origin, then place."""
    e = bpy.data.objects.new('g', None); bpy.context.scene.collection.objects.link(e); _group.append(e); e.location = at; e.rotation_euler = (math.radians(tilt), 0, math.radians(rot)); e.scale = (scale,) * 3
    if len(_group) > 1: e.parent = _group[-2]
    yield e; _group.pop()
def add(o):
    if o.name not in bpy.context.scene.collection.objects: bpy.context.scene.collection.objects.link(o)
    if _group: o.parent = _group[-1]
    for c in _cur: SPOTS.setdefault(c, []).append(o)
    o.lightgroup = _lg[-1]; return o
def mesh(co, fv, mat, sub=0, bevel=0, solid=0, sharp=40, uv=None, name='o', seg=2):
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(map(float, c)) for c in co], [], [tuple(map(int, f)) for f in fv])
    if uv is not None: u = me.uv_layers.new(name='UV'); u.data.foreach_set('uv', np.array([uv[i] for f in fv for i in f], np.float32).ravel())
    me.update(); me.validate(); me.shade_smooth()
    if not sub: me.set_sharp_from_angle(angle=math.radians(sharp))
    if mat: me.materials.append(mat)
    o = bpy.data.objects.new(name, me)
    if solid: m = o.modifiers.new('s', 'SOLIDIFY'); m.thickness = solid; m.offset = 0
    if bevel: m = o.modifiers.new('b', 'BEVEL'); m.width = bevel; m.segments = seg; m.limit_method = 'ANGLE'; m.angle_limit = math.radians(35)
    if sub: m = o.modifiers.new('u', 'SUBSURF'); m.levels = m.render_levels = sub
    return add(o)
def box(x, y, z, w, d, h, mat, r=.008, rot=0, tilt=0):
    """x, y: the middle of its foot. z: the foot. rot turns it on the floor, tilt leans it back."""
    v = np.array([[a * w / 2, b * d / 2, c * h] for a in (-1, 1) for b in (-1, 1) for c in (0, 1)]); f = [[0, 1, 3, 2], [4, 6, 7, 5], [0, 4, 5, 1], [2, 3, 7, 6], [0, 2, 6, 4], [1, 5, 7, 3]]
    if tilt: t = math.radians(tilt); v = np.stack([v[:, 0], v[:, 1] * math.cos(t) + v[:, 2] * math.sin(t), v[:, 2] * math.cos(t) - v[:, 1] * math.sin(t)], 1)
    if rot: t = math.radians(rot); v = np.stack([v[:, 0] * math.cos(t) - v[:, 1] * math.sin(t), v[:, 0] * math.sin(t) + v[:, 1] * math.cos(t), v[:, 2]], 1)
    return mesh(v + [x, y, z], f, mat, bevel=min(r, .45 * min(w, d, h)) if r else 0)
def turn(x, y, z, prof, mat, n=40, squash=1, axis='z', sub=0, a0=0, a1=360, sharp=40, tilt=(0, 0)):
    """A turned shape from (radius, height) pairs."""
    P = np.array(prof, float); full = abs(a1 - a0) >= 360; th = np.radians(np.linspace(a0, a1, n, endpoint=not full)); co = np.array([[r * math.cos(t), r * math.sin(t) * squash, h] for r, h in P for t in th])
    f = [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(len(P) - 1) for j in range(n if full else n - 1)]
    if axis == 'x': co = co[:, [2, 1, 0]] * [1, 1, 1]; f = [q[::-1] for q in f]
    if axis == 'y': co = co[:, [0, 2, 1]]; f = [q[::-1] for q in f]
    if any(tilt): a, b = map(math.radians, tilt); R = np.array([[1, 0, 0], [0, math.cos(a), -math.sin(a)], [0, math.sin(a), math.cos(a)]]) @ np.array([[math.cos(b), 0, math.sin(b)], [0, 1, 0], [-math.sin(b), 0, math.cos(b)]]); co = co @ R.T
    return mesh(co + [x, y, z], f, mat, sub=sub, sharp=sharp)
def rod(pts, r, mat, n=12, smooth=0, sub=0):
    P = smoothline(pts, smooth) if smooth else np.array(pts, float); R = np.interp(np.linspace(0, 1, len(P)), np.linspace(0, 1, len(r)), r) if not np.isscalar(r) else r; co, f = _tube(P, R, n); k = len(co); co = np.vstack([co, P[0], P[-1]]); f = [tuple(q) for q in f] + [(k, (j + 1) % n, j) for j in range(n)] + [(k + 1, k - n + j, k - n + (j + 1) % n) for j in range(n)]; return mesh(co, f, mat, sub=sub, sharp=60)
def ball(x, y, z, r, mat, sq=(1, 1, 1), n=24): a = np.linspace(-math.pi / 2, math.pi / 2, n // 2 + 1); o = turn(0, 0, 0, [(max(1e-4, r * math.cos(t)), r * math.sin(t)) for t in a], mat, n, sharp=180); o.data.transform(__import__('mathutils').Matrix.Diagonal((*sq, 1))); o.data.transform(__import__('mathutils').Matrix.Translation((x, y, z))); return o
def slab(poly, y, d, mat, r=.006, plane='xz', smooth=None):
    """An outline cut from a board. plane xz stands up facing us, xy lies flat, yz faces sideways."""
    P = np.array(poly, float); n = len(P); area = sum(P[i][0] * P[(i + 1) % n][1] - P[(i + 1) % n][0] * P[i][1] for i in range(n)); P = P if area > 0 else P[::-1]
    A = [np.stack([P[:, 0], P[:, 1], np.full(n, q)], 1) for q in (-d / 2, d / 2)]; co = np.concatenate(A); f = [list(range(n))[::-1], [i + n for i in range(n)]] + [[i, (i + 1) % n, (i + 1) % n + n, i + n] for i in range(n)]
    if plane == 'xz': co = np.stack([co[:, 0], y - co[:, 2], co[:, 1]], 1)
    elif plane == 'xy': co = co + [0, 0, y]
    else: co = np.stack([y + co[:, 2], co[:, 0], co[:, 1]], 1)
    return mesh(co, f, mat, bevel=r)
def hollow(outer, inner, y, d, mat, r=.006):
    """A frame: one outline with another cut out of it. Both must have the same number of points."""
    n = len(outer); A = [np.array([[p[0], y + q, p[1]] for p in ring]) for q in (-d / 2, d / 2) for ring in (outer, inner)]; co = np.concatenate(A); f = []
    for i in range(n): j = (i + 1) % n; f += [[i, j, n + j, n + i], [2 * n + i, 3 * n + i, 3 * n + j, 2 * n + j], [i, 2 * n + i, 2 * n + j, j], [n + i, n + j, 3 * n + j, 3 * n + i]]
    o = mesh(co, f, mat, bevel=r); m = o.data; import bmesh; b = bmesh.new(); b.from_mesh(m); bmesh.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(m); b.free(); return o
def arch(x, z, w, h, n=24, flat=0):
    """An outline with a round top (flat > 0 squashes the curve). x: middle, z: foot, h: whole height."""
    r = w / 2; k = 1 - flat; return [(x - r, z), (x + r, z)] + [(x + r * math.cos(t), z + h - r * k + r * k * math.sin(t)) for t in np.linspace(0, math.pi, n)]
def rect(x, z, w, h): return [(x - w / 2, z), (x + w / 2, z), (x + w / 2, z + h), (x - w / 2, z + h)]
_px = {}
def paper(texpath, rough=.8, emit=0, tint=None, metal=0, spec=.3, rep=None, alpha=False, bump=0):
    m = material('paper', rough=rough, tex=texpath, tint=tint, metal=metal, spec=spec, alpha=alpha); n, l = m.node_tree.nodes, m.node_tree.links; p = n['Principled BSDF']; t = [q for q in n if q.type == 'TEX_IMAGE'][0]
    if emit: l.new(p.inputs['Base Color'].links[0].from_socket, p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value = emit
    if rep: u = n.new('ShaderNodeUVMap'); k = n.new('ShaderNodeMapping'); k.inputs['Scale'].default_value = (*rep, 1); l.new(u.outputs[0], k.inputs[0]); l.new(k.outputs[0], t.inputs[0])
    if bump: b = n.new('ShaderNodeBump'); b.inputs['Strength'].default_value = bump; b.inputs['Distance'].default_value = .004; l.new(t.outputs['Color'], b.inputs['Height']); l.new(b.outputs[0], p.inputs['Normal'])
    return m
def pane(x, y, z, w, h, mat, rot=0, tilt=0, poly=None):
    """A flat picture, standing up and facing us (z: its foot). tilt 90 lays it flat."""
    P = poly or [(-w / 2, 0), (w / 2, 0), (w / 2, h), (-w / 2, h)]; uv = [((a + w / 2) / w, b / h) for a, b in P]; t, q = math.radians(tilt), math.radians(rot); co = []
    for a, b in P: u, v, c = a, b * math.sin(t), b * math.cos(t); co.append([x + u * math.cos(q) - v * math.sin(q), y + u * math.sin(q) + v * math.cos(q), z + c])
    return mesh(co, [list(range(len(P)))], mat, uv=uv)
def sheet(grid, mat, solid=.006, sub=1):
    g = np.array(grid, float); r, c = g.shape[:2]; uv = [(j / (c - 1), i / (r - 1)) for i in range(r) for j in range(c)]; return mesh(g.reshape(-1, 3), [[i * c + j, i * c + j + 1, (i + 1) * c + j + 1, (i + 1) * c + j] for i in range(r - 1) for j in range(c - 1)], mat, sub=sub, solid=solid, uv=uv)
# ---------- what things are made of ----------
_mat = {}
def once(f):
    def g(*a, **k):
        key = (f.__name__, repr(a), repr(sorted(k.items())))
        if key not in _mat or _mat[key][0] is not bpy.context.scene.as_pointer(): _mat[key] = (bpy.context.scene.as_pointer(), f(*a, **k))
        return _mat[key][1]
    return g
def clear(): _mat.clear()
def _nodes(m): return m.node_tree.nodes, m.node_tree.links, m.node_tree.nodes['Principled BSDF']
@once
def wood(c=(.12, .055, .025), axis='x', rough=.38, scale=1, dark=.45, spec=.5, bump=.25):
    m = material('wood', c, rough, spec=spec); n, l, p = _nodes(m); tc = n.new('ShaderNodeTexCoord'); k = n.new('ShaderNodeMapping'); k.inputs['Scale'].default_value = {'x': (1.2, 16, 16), 'y': (16, 1.2, 16), 'z': (16, 16, 1.2)}[axis]; l.new(tc.outputs['Object'], k.inputs[0]); a = n.new('ShaderNodeTexNoise'); a.inputs['Scale'].default_value = 2.2 * scale; a.inputs['Detail'].default_value = 5; a.inputs['Distortion'].default_value = 1.2; l.new(k.outputs[0], a.inputs['Vector']); r = n.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position, r.color_ramp.elements[1].position = .36, .62; q = np.array(c); r.color_ramp.elements[0].color = (*(q * dark), 1); r.color_ramp.elements[1].color = (*(q * 1.15), 1); l.new(a.outputs['Fac'], r.inputs[0]); l.new(r.outputs[0], p.inputs['Base Color'])
    if bump: b = n.new('ShaderNodeBump'); b.inputs['Strength'].default_value = bump; b.inputs['Distance'].default_value = .003; l.new(a.outputs['Fac'], b.inputs['Height']); l.new(b.outputs[0], p.inputs['Normal'])
    return m
@once
def brass(rough=.28, c=(.72, .45, .16)): return worn('brass', c, rough, 1)
@once
def bronze(): return worn('bronze', (.32, .19, .09), .4, 1, (.10, .22, .18))
@once
def copper(): return worn('copper', (.80, .34, .16), .22, 1)
@once
def iron(c=(.045, .047, .05), rough=.5): return worn('iron', c, rough, .7)
@once
def steel(): return worn('steel', (.6, .62, .64), .25, 1)
def worn(name, c, rough, metal, stain=None):
    """Metal with a little age on it."""
    m = material(name, c, rough, metal=metal); n, l, p = _nodes(m); tc = n.new('ShaderNodeTexCoord'); a = n.new('ShaderNodeTexNoise'); a.inputs['Scale'].default_value = 7; a.inputs['Detail'].default_value = 5; l.new(tc.outputs['Object'], a.inputs[0]); r = n.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position, r.color_ramp.elements[1].position = .34, .6; q = np.array(c); r.color_ramp.elements[0].color = (*(stain or q * .45), 1); r.color_ramp.elements[1].color = (*q, 1); l.new(a.outputs['Fac'], r.inputs[0]); l.new(r.outputs[0], p.inputs['Base Color']); g = n.new('ShaderNodeMapRange'); g.inputs['To Min'].default_value, g.inputs['To Max'].default_value = min(1, rough + .25), rough; l.new(a.outputs['Fac'], g.inputs[0]); l.new(g.outputs[0], p.inputs['Roughness']); return m
@once
def marble(c=(.62, .6, .55), vein=(.2, .2, .2), rough=.18, scale=1, width=.07): 
    m = material('marble', c, rough); n, l, p = _nodes(m); tc = n.new('ShaderNodeTexCoord'); a = n.new('ShaderNodeTexNoise'); a.inputs['Scale'].default_value = 2.4 * scale; a.inputs['Detail'].default_value = 7; a.inputs['Distortion'].default_value = 2.2; l.new(tc.outputs['Object'], a.inputs[0]); r = n.new('ShaderNodeValToRGB'); e = r.color_ramp.elements; e[0].position, e[1].position = .495 - width, .495 + width; e[0].color = (*c, 1); e[1].color = (*c, 1); q = e.new(.495); q.color = (*vein, 1); l.new(a.outputs['Fac'], r.inputs[0]); l.new(r.outputs[0], p.inputs['Base Color']); return m
@once
def plaster(c, rough=.85, blot=.35, scale=1.4, bump=.15):
    m = material('plaster', c, rough, spec=.25); n, l, p = _nodes(m); tc = n.new('ShaderNodeTexCoord'); a = n.new('ShaderNodeTexNoise'); a.inputs['Scale'].default_value = scale; a.inputs['Detail'].default_value = 6; l.new(tc.outputs['Object'], a.inputs[0]); r = n.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position, r.color_ramp.elements[1].position = .35, .62; q = np.array(c); r.color_ramp.elements[0].color = (*(q * (1 - blot)), 1); r.color_ramp.elements[1].color = (*q, 1); l.new(a.outputs['Fac'], r.inputs[0]); l.new(r.outputs[0], p.inputs['Base Color'])
    if bump: b = n.new('ShaderNodeBump'); b.inputs['Strength'].default_value = bump; b.inputs['Distance'].default_value = .02; l.new(a.outputs['Fac'], b.inputs['Height']); l.new(b.outputs[0], p.inputs['Normal'])
    return m
@once
def paint(c, rough=.45, spec=.5): return material('paint', c, rough, spec=spec)
@once
def cloth(c, kind='velvet', c2=None, scale=.4): return stuff('cloth', c, kind, c2, scale=scale, crease=.12)
@once
def glow(c=(1, .72, .36), k=12): return material('glow', c, .5, emit=k)
@once
def glass(c=(.75, .92, .95), a=.10, rough=.03): m = material('glass', c, rough, spec=1); m.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value = a; return m
# ---------- parts of a room ----------
def shell(wall, floor, w=8.0, h=4.6, side=None, ceil=None, front=-9.4):
    """Back wall, side walls, floor and ceiling."""
    k = w / 2; f = -front; mesh([[-k, 0, 0], [k, 0, 0], [k, 0, h], [-k, 0, h]], [[0, 1, 2, 3]], wall, uv=[(0, 0), (w, 0), (w, h), (0, h)]); s = side or wall
    for q in (-1, 1): mesh([[q * k, front, 0], [q * k, 0, 0], [q * k, 0, h], [q * k, front, h]], [[0, 1, 2, 3]], s, uv=[(0, 0), (f, 0), (f, h), (0, h)])
    mesh([[-k, front, 0], [k, front, 0], [k, 0, 0], [-k, 0, 0]], [[0, 1, 2, 3]], floor, uv=[(0, 0), (w, 0), (w, f), (0, f)]); mesh([[-k, front, h], [k, front, h], [k, 0, h], [-k, 0, h]], [[3, 2, 1, 0]], ceil or s, uv=[(0, 0), (w, 0), (w, f), (0, f)])
def rail(z, prof, mat, w=8.0, sides=True, front=-9.0, gaps=()):
    """A moulding run along the walls. prof: (out, up) points."""
    n = len(prof); k = w / 2; runs = []; x = -k
    for a, b in sorted(gaps): runs.append((x, a)); x = b
    runs.append((x, k))
    for a, b in runs:
        co = [[q, -o, z + u] for q in (a, b) for o, u in prof]; mesh(co, [[i, i + 1, n + i + 1, n + i] for i in range(n - 1)], mat, sharp=30)
    if sides:
        for s in (-1, 1): co = [[s * (k - o), q, z + u] for q in (front, 0) for o, u in prof]; mesh(co, [[i, i + 1, n + i + 1, n + i] for i in range(n - 1)], mat, sharp=30)
SKIRT = [(0, 0), (.05, 0), (.05, .16), (.035, .18), (.02, .21), (0, .22)]; DADO = [(0, 0), (.03, 0), (.055, .03), (.055, .05), (.02, .07), (0, .08)]; CORNICE = [(0, 0), (.03, 0), (.05, .05), (.12, .08), (.14, .14), (.22, .17), (.24, .24), (0, .24)]
def panels(z, h, xs, w, mat, inner=None, d=.03, m=.07):
    """Raised frames on the wall."""
    for x in xs: hollow(rect(x, z, w, h), rect(x, z + m, w - 2 * m, h - 2 * m), -d / 2, d, mat, .01)
def floorboards(c=(.13, .06, .028), w=.17, rough=.2, seed=0, name='boards', wet=.5):
    p = T.path(name + str(seed)); S = 2048; r = np.random.RandomState(seed); im = np.zeros((S, S, 3)); n = 12; L = S // n
    from PIL import Image
    for i in range(n):
        x = -r.randint(0, S)
        while x < S:
            e = x + r.randint(S // 3, S); g = T.noise(L, max(8, min(S, e) - max(0, x)), 14, r.randint(9999), 4, 14); t = r.uniform(.65, 1.25); a, b = max(0, x), min(S, e); 
            if b > a: im[i * L:(i + 1) * L, a:b] = (np.array(c) * t * (.55 + .9 * g[:, :b - a, None])); im[i * L:(i + 1) * L, a:min(S, a + 5)] *= .25
            x = e
        im[i * L:i * L + 5] *= .22
    v = np.where(im <= .0031308, im * 12.92, 1.055 * np.power(np.clip(im, 1e-6, 1), 1 / 2.4) - .055); Image.fromarray((np.clip(v, 0, 1) * 255).astype(np.uint8)).save(p); return wetfloor(paper(p, rough, rep=(1 / (n * w), 1 / (n * w)), spec=.5), rough, wet)
def wetfloor(m, rough, wet):
    """Puddles of polish: some patches mirror the room, others stay dull."""
    m['clean'] = 1
    n, l, p = _nodes(m); tc = n.new('ShaderNodeTexCoord'); a = n.new('ShaderNodeTexNoise'); a.inputs['Scale'].default_value = .9; a.inputs['Detail'].default_value = 4; l.new(tc.outputs['Object'], a.inputs[0]); g = n.new('ShaderNodeMapRange'); g.inputs['From Min'].default_value, g.inputs['From Max'].default_value = .4, .6; g.inputs['To Min'].default_value, g.inputs['To Max'].default_value = rough + .3 * (1 - wet), rough * (1 - .6 * wet); l.new(a.outputs['Fac'], g.inputs[0]); l.new(g.outputs[0], p.inputs['Roughness']); return m
def chequer(a=(.55, .52, .45), b=(.02, .022, .025), w=.6, rough=.16, wet=.8, name='chequer', seed=0, turned=False):
    from PIL import Image
    S = 2048; k = 8; L = S // k; r = np.random.RandomState(seed); im = np.zeros((S, S, 3))
    for i in range(k):
        for j in range(k): g = T.noise(L, L, 90, r.randint(9999), 5); q = np.abs(T.noise(L, L, 70, r.randint(9999), 4) - .5) < .012; c = np.array(a if (i + j) % 2 == 0 else b) * r.uniform(.8, 1.1); t = c * (.75 + .45 * g[..., None]); t[q] = t[q] * (.72 if (i + j) % 2 == 0 else 3.0); im[i * L:(i + 1) * L, j * L:(j + 1) * L] = t
    for i in range(k): im[i * L:i * L + 5] = .008; im[:, i * L:i * L + 5] = .008
    v = np.where(im <= .0031308, im * 12.92, 1.055 * np.power(np.clip(im, 1e-6, 1), 1 / 2.4) - .055); p = T.path(name); Image.fromarray((np.clip(v, 0, 1) * 255).astype(np.uint8)).save(p); m = wetfloor(paper(p, rough, rep=(1 / (k * w), 1 / (k * w)), spec=.6), rough, wet)
    if turned: [q for q in m.node_tree.nodes if q.type == 'MAPPING'][0].inputs['Rotation'].default_value = (0, 0, math.radians(45))
    return m
def fit(shape, tex, cx=.5, cy=.5):
    """The middle part of a picture that has the shape we need, so nothing is stretched."""
    from PIL import Image
    w, h = Image.open(tex).size; r = w / h; u, v = (shape / r, 1) if shape < r else (1, r / shape); x = min(max(cx - u / 2, 0), 1 - u); y = min(max(cy - v / 2, 0), 1 - v); return (x, y, x + u, y + v)
def window(x, z, w, h, frame, skytex, cols=4, rows=6, round_=True, y=0, flat=0, bright=1.6, bar=.035, sill=None, uvbox=None):
    """A tall gridded window with the storm behind it."""
    o = arch(x, z, w, h, 28, flat) if round_ else rect(x, z, w, h); f = .09; big = arch(x, z - f, w + 2 * f, h + 2 * f, 28, flat) if round_ else rect(x, z - f, w + 2 * f, h + 2 * f); hollow(big, o, y - .07, .16, frame, .012)
    xs = [p[0] for p in o]; zs = [p[1] for p in o]; a, b, c, d = min(xs), max(xs), min(zs), max(zs); m = paper(skytex, .5, emit=bright); ub = uvbox or fit((b - a) / (d - c), skytex); mesh([[p[0], y - .012, p[1]] for p in o], [list(range(len(o)))], m, uv=[(ub[0] + (p[0] - a) / (b - a) * (ub[2] - ub[0]), ub[1] + (p[1] - c) / (d - c) * (ub[3] - ub[1])) for p in o])
    r = w / 2; k = 1 - flat; spring = z + h - r * k if round_ else z + h
    top = lambda q: spring + k * math.sqrt(max(0, r * r - (q - x) ** 2)) if round_ else z + h
    for i in range(1, cols): q = x - r + w * i / cols; t = top(q) if not round_ else spring; box(q, y - .06, z, bar, .05, t - z, frame, .008)
    for i in range(1, rows + (1 if round_ else 0)): q = z + (spring - z) * i / rows; box(x, y - .06, q - bar / 2, w, .05, bar, frame, .008)
    if round_:
        for i in range(1, cols * 2): t = math.pi * i / (cols * 2); rod([(x, y - .06, spring), (x + r * math.cos(t), y - .06, spring + r * k * math.sin(t))], bar * .42, frame, 8) if i % 2 == 0 or True else None
        rod([(x + r * .5 * math.cos(t), y - .06, spring + r * k * .5 * math.sin(t)) for t in np.linspace(0, math.pi, 24)], bar * .5, frame, 8)
        rod([(x + r * .16 * math.cos(t), y - .06, spring + r * k * .16 * math.sin(t)) for t in np.linspace(0, math.pi, 12)], bar * .6, frame, 8)
    if sill: box(x, y - .15, z - f - .06, w + .36, .3, .07, sill, .012)
    return (a, b, c, d)
def moonlight(box_, power=60, color=(.36, .68, .86), to=(0, -3, 0), y=-.35, shaft=.5, land=None, spread=150, bolt_=9):
    """Cold light through a window, with the shaft you can see in dusty air."""
    a, b, c, d = box_; x, z = (a + b) / 2, (c + d) / 2; bolt_ and bolt(box_, power * bolt_, to, y, land); o = light('AREA', (x, y, z), to, power, color, b - a, spread, d - c); o.visible_camera = False; o.visible_glossy = False
    if shaft: L = land or [(to[0] - (b - a) * .7, to[1] + 1, 0), (to[0] + (b - a) * .7, to[1] - .6, 0)]; SHAFTS.append(([(a, 0, d), (b, 0, d), (b, 0, c), (L[1]), (L[0]), (a, 0, c)], color, shaft, _lg[-1]))
    return o
def bolt(box_, power=500, to=(0, -3, 0), y=-.35, land=None):
    """The same window, lit for a moment by lightning. Its own circuit, off unless the game asks."""
    with lit('bolt'):
        a, b, c, d = box_; o = light('AREA', ((a + b) / 2, y, (c + d) / 2), (to[0] * .6, to[1], to[2]), power, (.62, .80, 1), b - a, 170, d - c); o.visible_camera = o.visible_glossy = False
        L = land or [(to[0] - (b - a) * .7, to[1] + 1, 0), (to[0] + (b - a) * .7, to[1] - .6, 0)]; SHAFTS.append(([(a, 0, d), (b, 0, d), (b, 0, c), (L[1]), (L[0]), (a, 0, c)], (.6, .8, 1), .55, 'bolt')); SKIES.append([(a - .1, 0, c - .1), (b + .1, 0, c - .1), (b + .1, 0, d + .1), (a - .1, 0, d + .1)])
def lamp(at_, power, color=(1, .60, .26), size=.06, glow_=.5, radius=.7):
    o = light('POINT', at_, None, power, color, size); GLOW.append((at_, color, glow_, radius, _lg[-1])); return o
def curtain(x0, x1, z0, z1, mat, y=-.2, folds=7, deep=.07, gather=None, side=1, rows=26, n=120, tie=None, seed=0):
    """A hanging curtain. gather: (height 0..1, how narrow, towards which side)."""
    u = np.linspace(0, 1, n); g = []; r = np.random.RandomState(seed); ph = np.cumsum(r.uniform(.7, 1.3, folds + 2)); ph = (ph - ph[0]) / (ph[-1] - ph[0]); base = np.interp(u, ph, np.arange(folds + 2) * math.pi * 2)
    for i in range(rows):
        t = i / (rows - 1); z = z1 + (z0 - z1) * t; k = 1.0; w = x1 - x0
        if gather: q = abs(t - gather[0]); k = gather[1] + (1 - gather[1]) * min(1, (q / (gather[0] if t < gather[0] else 1 - gather[0])) ** (.62 if t < gather[0] else 1.0) * (1 if t < gather[0] else .55))
        xs = (x0 + u * w * k) if side < 0 else (x1 - (1 - u) * w * k); a = deep * (1.15 - .3 * t) * (1 if k > .5 else 1.25); g.append([[xs[j], y - a * math.sin(base[j] + .25 * math.sin(t * 5)) - .02 * math.sin(u[j] * 9 + t * 3), z] for j in range(n)])
    o = sheet(g, mat, .012, 1)
    if gather and tie: t = gather[0]; z = z1 + (z0 - z1) * t; w = (x1 - x0) * gather[1]; c = (x0 + w / 2) if side < 0 else (x1 - w / 2); rod([(c + (w / 2 + .03) * math.cos(a), y - (deep * 1.5 + .03) * math.sin(a), z + .03 * math.cos(a) * -side) for a in np.linspace(0, 2 * math.pi, 28)], .028, tie, 10)
    return o
def fluted(x, y, h, r, mat, cap=None, base=.22, n=16, half=True):
    """A deco column with flutes and a stepped capital."""
    th = np.linspace(0, 2 * math.pi, n * 6, endpoint=False); prof = [(r * (1 - .10 * abs(math.sin(n / 2 * t)) ** .7)) for t in th]; zs = (base, h - .42); co = [[x + q * math.cos(t), y + q * math.sin(t), z] for z in zs for q, t in zip(prof, th)]; k = len(th); mesh(co, [[i, (i + 1) % k, k + (i + 1) % k, k + i] for i in range(k)], mat, sharp=50); c = cap or mat
    turn(x, y, 0, [(0, 0), (r * 1.5, 0), (r * 1.5, .1), (r * 1.32, .12), (r * 1.32, .17), (r * 1.12, .2), (r * 1.12, base + .02), (0, base + .02)], c, 40); turn(x, y, h - .46, [(0, 0), (r * 1.1, 0), (r * 1.14, .05), (r * 1.1, .08), (r * 1.3, .22), (r * 1.55, .32), (r * 1.62, .36), (r * 1.62, .46), (0, .46)], c, 40)
def framed(x, z, w, h, pic, mat, m=.08, y=0, d=.07, glassy=False, tilt=0):
    """A picture in a stepped frame. z: the middle."""
    z = z - h / 2; hollow(rect(x, z - m, w + 2 * m, h + 2 * m), rect(x, z, w, h), y - d / 2 - .005, d, mat, .014); hollow(rect(x, z - m * .45, w + m * .9, h + m * .9), rect(x, z, w, h), y - d - .012, .02, mat, .006); pane(x, y - .02, z, w, h, pic); 
def candle(x, y, z, h=.16, r=.018, lit=True, power=9, color=(1, .58, .24), wax=None, cup=None, glow_=.35):
    turn(x, y, z, [(0, 0), (r, 0), (r, h - .004), (r * .8, h), (0, h - .003)], wax or paint((.78, .72, .58), .5), 14); rod([(x, y, z + h - .004), (x + .002, y, z + h + .014)], .0018, paint((.02, .02, .02)), 6)
    if cup: turn(x, y, z - .03, [(0, 0), (r * .7, 0), (r * 1.5, .012), (r * 2.4, .02), (r * 2.5, .03), (0, .03)], cup, 20)
    if lit: turn(x, y, z + h + .008, [(.0005, 0), (.0075, .012), (.009, .022), (.006, .04), (.0025, .056), (.0004, .068)], glow((1, .62, .22), 26), 10, sharp=180); lamp((x, y - .03, z + h + .05), power, color, .02, glow_, .4)
def book(x, y, z, w, d, h, c, rot=0, tilt=0, band=None):
    box(x, y, z, w, d, h, paint(c, .55), .004, rot, tilt)
    if band:
        for q in band: box(x, y - .001, z + h * q, w + .002, d + .002, h * .02, brass(.35), 0, rot, tilt)
def shelfbooks(x0, x1, y, z, h, seed=0, d=.2, colors=None, lean=True, gaps=.06):
    """A row of old books, all in one mesh so that a whole library still builds quickly."""
    r = np.random.RandomState(seed); C = colors or [(.18, .03, .03), (.03, .10, .08), (.05, .06, .13), (.22, .13, .04), (.10, .05, .025), (.28, .22, .13), (.12, .03, .09), (.04, .04, .05)]; x = x0 + .01; co = []; fv = []; mi = []; mats_ = [paint(tuple(np.round(np.array(c) * q, 3)), .55) for c in C for q in (.75, 1.2)] + [brass(.35)]; F_ = [[0, 1, 3, 2], [4, 6, 7, 5], [0, 4, 5, 1], [2, 3, 7, 6], [0, 2, 6, 4], [1, 5, 7, 3]]
    def bx(cx, cy, cz, w, dd, hh, m, t=0):
        j = len(co); P = np.array([[a * w / 2, b * dd / 2, c * hh] for a in (-1, 1) for b in (-1, 1) for c in (0, 1)]); q = math.radians(t); P = np.stack([P[:, 0] * math.cos(q) + P[:, 2] * math.sin(q), P[:, 1], P[:, 2] * math.cos(q) - P[:, 0] * math.sin(q)], 1); co.extend((P + [cx, cy, cz]).tolist()); fv.extend([[j + i for i in f] for f in F_]); mi.extend([m] * 6)
    while x < x1 - .03:
        w = r.uniform(.022, .055); k_ = r.uniform(.68, .95) * h
        if x + w > x1: break
        if r.uniform() < gaps:
            g = r.uniform(.04, .1)
            if lean and g > .06 and x + g + .05 < x1: bx(x + .03, y, z, .028, d * .9, k_ * .92, r.randint(len(C) * 2), -math.degrees(math.asin(min(.5, .05 / k_))) * -1)
            x += g; continue
        m = r.randint(len(C) * 2); dd = d * r.uniform(.8, 1); bx(x + w / 2, y, z, w - .003, dd, k_, m)
        for q in ([.12, .84] if r.uniform() < .45 else ([.5] if r.uniform() < .3 else [])): bx(x + w / 2, y - .001, z + k_ * q, w, dd + .002, k_ * .022, len(C) * 2)
        x += w
    if not co: return
    o = mesh(co, fv, None, bevel=.003, seg=1); [o.data.materials.append(m) for m in mats_]; o.data.polygons.foreach_set('material_index', np.array(mi, np.int32)); o.data.update(); return o
def bbox(name, pad=5):
    dg = bpy.context.evaluated_depsgraph_get(); dg.update(); P = []
    for o in SPOTS.get(name, []):
        e = o.evaluated_get(dg); m = e.to_mesh(); v = np.zeros(len(m.vertices) * 3); m.vertices.foreach_get('co', v); M = np.array(e.matrix_world); P.append(v.reshape(-1, 3) @ M[:3, :3].T + M[:3, 3]); e.to_mesh_clear()
    if not P: return None
    q = np.concatenate(P); q = np.array([view(p) for p in q[q[:, 1] > CY + .3]]); a, b = q.min(0) - pad, q.max(0) + pad; a = np.maximum(a, 0); b = np.minimum(b, (1600, 900)); return [int(a[0]), int(a[1]), int(b[0] - a[0]), int(b[1] - a[1])]
def sheen(x, y, z, w, h, a=.10, bands=((.12, .16), (.34, .05))):
    """Slanting gleams on a sheet of glass, laid over afterwards."""
    for p, q in bands: s = .30 * h; SHEEN.append(([(x - w / 2 + w * p + s * .6, y, z + h), (x - w / 2 + w * (p + q) + s * .6, y, z + h), (x - w / 2 + w * (p + q), y, z), (x - w / 2 + w * p, y, z)], (.75, .95, 1), a))
def fill(power=60, color=(1, .74, .5), at=(1.5, -7.5, 4.2), to=(0, -.6, 1.0), size=2.5): o = light('AREA', at, to, power, color, size); o.visible_camera = False
def shaft(poly, color=(1, .72, .38), a=.16): SHAFTS.append((poly, color, a, _lg[-1]))
def fills(warm=110, cool=45, name='lamp', at=(1.5, -7.5, 4.2)):
    """What bounces round the room: warm while the lamps are on, sea-green when they are not."""
    fill(cool, (.42, .72, .78), (-1.5, -7.5, 4.2))
    with lit(name): fill(warm, (1, .74, .5), at)
def horizon(hy, cz):
    """Put the camera somewhere else for once: horizon line on the page, eye height in metres."""
    global HY, CZ; HY, CZ = hy, cz
def eye(): return camera((0, CY, CZ), (0, 0, CZ), F / 1600 * 36, (0, -(450 - HY) / 1600))
