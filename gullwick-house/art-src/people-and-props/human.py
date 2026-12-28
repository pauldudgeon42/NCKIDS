"""Realistic people for the game's pictures, built from the CC0 MakeHuman models and rendered in Blender."""
import os, json, re, math
import numpy as np, bpy
from scipy.spatial import cKDTree
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = HERE + '/deb/x/usr/share/makehuman/data/'
_z = np.load(DATA + '3dobjs/base.npz'); BASE = _z['coord'].astype(float); FV = _z['fvert'].astype(int); FUV = _z['fuvs'].astype(int); UV = _z['texco'].astype(float); GRP = _z['group'].astype(int)
_s = _z['fgstr'].tobytes().decode(); _i = list(_z['fgidx']) + [len(_s)]; GN = [_s[_i[k]:_i[k + 1]] for k in range(len(_i) - 1)]
_t = np.load(DATA + 'targets.npz')
SK = json.load(open(DATA + 'rigs/default.mhskel')); BONES = SK['bones']; JOINTS = SK['joints']
W = {b: np.array(w) for b, w in json.load(open(DATA + 'rigs/default_weights.mhw'))['weights'].items() if len(w)}
BN = list(BONES); BI = {b: i for i, b in enumerate(BN)}
WM = np.zeros((len(BASE), len(BN)))
for b, w in W.items(): WM[w[:, 0].astype(int), BI[b]] = w[:, 1]
_ns = WM.sum(1); _have = _ns > 0
WM[_have] /= _ns[_have][:, None]
WM[~_have] = WM[_have][cKDTree(BASE[_have]).query(BASE[~_have])[1]]

def target(co, name, w):
    if abs(w) < 1e-4: return
    k = 'targets/' + name
    if k + '.index' not in _t.files: raise KeyError(name)
    co[_t[k + '.index']] += _t[k + '.vector'].astype(float) * 1e-3 * w

def body(gender='male', age=30, muscle=.5, weight=.5, height=.5, prop=.7, race={'caucasian': 1}, face={}, tall=1.7):
    """MakeHuman's own recipe: blend age, build, height and proportions, then the single features."""
    co = BASE.copy()
    ages = {'child': 1} if age <= 12 else {'child': (25 - age) / 13, 'young': (age - 12) / 13} if age < 25 else {'young': max(0, (75 - age) / 50), 'old': min(1, (age - 25) / 50)}
    def tri(v, lo, mid, hi): return {lo: max(0, 1 - 2 * v), mid: 1 - abs(2 * v - 1), hi: max(0, 2 * v - 1)}
    ms, ws = tri(muscle, 'minmuscle', 'averagemuscle', 'maxmuscle'), tri(weight, 'minweight', 'averageweight', 'maxweight')
    for a, aw in ages.items():
        for r, rw in race.items(): target(co, f'macrodetails/{r}-{gender}-{a}', aw * rw)
        for m, mw in ms.items():
            for g, gw in ws.items():
                w = aw * mw * gw
                if w < 1e-4: continue
                target(co, f'macrodetails/universal-{gender}-{a}-{m}-{g}', w)
                if height != .5: target(co, f'macrodetails/height/{gender}-{a}-{m}-{g}-{"max" if height > .5 else "min"}height', w * abs(2 * height - 1))
                if prop != .5: target(co, f'macrodetails/proportions/{gender}-{a}-{m}-{g}-{"ideal" if prop > .5 else "uncommon"}proportions', w * abs(2 * prop - 1))
    base = {'measure/measure-shoulder-dist-decr': .75 if gender == 'male' else .9, 'armslegs/lr-upperarm-shoulder-muscle-decr': .8, 'armslegs/lr-upperarm-fat-decr': .4}
    for k, w in {**base, **face}.items():
        if k.startswith('unit:'):
            for r, rw in race.items(): target(co, f'expression/units/{r}/{k[5:]}', w * rw)
        elif k.split('/')[-1].startswith('lr-'):
            for s in 'lr': target(co, k.replace('lr-', s + '-'), w)
        else: target(co, k, w)
    co[:, 1] -= co[FV[GRP == 0]].reshape(-1, 3)[:, 1].min()       # feet on the floor
    co *= tall * 10 / co[:13380][:, 1].max()
    return co

def rot(rx, ry, rz):
    x, y, z = map(math.radians, (rx, ry, rz))
    X = np.array([[1, 0, 0], [0, math.cos(x), -math.sin(x)], [0, math.sin(x), math.cos(x)]]); Y = np.array([[math.cos(y), 0, math.sin(y)], [0, 1, 0], [-math.sin(y), 0, math.cos(y)]]); Z = np.array([[math.cos(z), -math.sin(z), 0], [math.sin(z), math.cos(z), 0], [0, 0, 1]])
    return Z @ Y @ X

SCALE = {'head': 1.14, 'wrist.L': 1.03, 'wrist.R': 1.03}
def skeleton(co, pose):
    """Pose angles turn each bone about its joint, in the body's own axes (x to their left, y up, z forward)."""
    J = lambda n: co[JOINTS[n]].mean(0); M = {}
    def mat(b):
        if b in M: return M[b]
        p = BONES[b]['parent']; P = mat(p) if p else np.eye(4); L = np.eye(4)
        if b in pose or b in SCALE:
            h = J(BONES[b]['head']); R = np.eye(3) if b not in pose else pose[b][0] if isinstance(pose[b][0], np.ndarray) else rot(*pose[b]); R = R * SCALE.get(b, 1); L[:3, :3] = R; L[:3, 3] = h - R @ h
        M[b] = P @ L; return M[b]
    return np.stack([mat(b) for b in BN])

def skin(co, wm, MM):
    T = np.einsum('vb,bij->vij', wm, MM); return np.einsum('vij,vj->vi', T[:, :3, :3], co) + T[:, :3, 3]

class Proxy:
    """A piece of clothing, hair or an eye, fitted to whatever shape the body has."""
    def __init__(s, path):
        s.dir = os.path.dirname(DATA + path); s.name = os.path.basename(path)[:-6]; s.scale = {}; s.ref = []; s.delete = set(); mode = None
        for l in open(DATA + path):
            l = l.split('#')[0].strip()
            if not l: continue
            p = l.split()
            if p[0] in ('x_scale', 'y_scale', 'z_scale'): s.scale[p[0][0]] = (int(p[1]), int(p[2]), float(p[3]))
            elif p[0] == 'obj_file': s.obj = p[1]
            elif p[0] == 'verts': mode = 'v'
            elif p[0] == 'delete_verts': mode = 'd'
            elif p[0][0].isalpha(): pass
            elif mode == 'v': s.ref.append([int(p[0])] * 3 + [1, 0, 0, 0, 0, 0] if len(p) == 1 else [int(x) for x in p[:3]] + [float(x) for x in p[3:9]])
            elif mode == 'd':
                it = iter(range(len(p))); k = 0
                while k < len(p):
                    if k + 2 < len(p) and p[k + 1] == '-': s.delete |= set(range(int(p[k]), int(p[k + 2]) + 1)); k += 3
                    else: s.delete.add(int(p[k])); k += 1
        z = np.load(s.dir + '/' + s.obj.replace('.obj', '.npz')); s.fv, s.fuv, s.uv = z['fvert'].astype(int), z['fuvs'].astype(int), z['texco'].astype(float)
        r = np.array(s.ref); s.i = r[:, :3].astype(int); s.w = r[:, 3:6]; s.d = r[:, 6:9]
        s.wm = np.einsum('vk,vkb->vb', s.w, WM[s.i]); s.wm = np.clip(s.wm, 0, None); s.wm /= s.wm.sum(1)[:, None]
    def fit(s, co):
        k = np.array([abs(co[s.scale[x][0]][i] - co[s.scale[x][1]][i]) / s.scale[x][2] if x in s.scale else 1. for i, x in enumerate('xyz')])
        return np.einsum('vk,vkj->vj', s.w, co[s.i]) + s.d * k

B = lambda v: np.stack([v[:, 0], -v[:, 2], v[:, 1]], 1) * .1       # to Blender: metres, z up

def mesh(name, co, fv, uv=None, fuv=None, mat=None, sub=1, smooth=True, solid=0):
    used = np.unique(fv); m = np.full(len(co), -1); m[used] = np.arange(len(used)); f = m[fv]; v = B(co[used])
    faces = [tuple(dict.fromkeys(q)) for q in f.tolist()]; keep = [len(q) > 2 for q in faces]
    me = bpy.data.meshes.new(name); me.from_pydata(v.tolist(), [], [q for q, k in zip(faces, keep) if k])
    if uv is not None:
        ul = me.uv_layers.new(name='UV'); lp = []
        for q, u, k in zip(f.tolist(), fuv.tolist(), keep):
            if not k: continue
            seen = {}
            for a, b in zip(q, u): seen.setdefault(a, b)
            lp += list(seen.values())
        ul.data.foreach_set('uv', uv[np.array(lp)].astype(np.float32).ravel())
    me.update(); me.validate()
    if smooth: me.shade_smooth()
    o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o)
    if mat: me.materials.append(mat)
    if solid: x = o.modifiers.new('solid', 'SOLIDIFY'); x.thickness = solid * .1; x.offset = 0
    if sub: x = o.modifiers.new('sub', 'SUBSURF'); x.levels = x.render_levels = sub
    return o

def normals(co, fv):
    a = np.cross(co[fv[:, 2]] - co[fv[:, 0]], co[fv[:, 3]] - co[fv[:, 1]]); n = np.zeros_like(co)
    for k in range(4): np.add.at(n, fv[:, k], a)
    return n / (np.linalg.norm(n, axis=1)[:, None] + 1e-9)

_img = {}
def image(path):
    if path not in _img: _img[path] = bpy.data.images.load(path)
    return _img[path]

def material(name, color=(.5, .5, .5), rough=.6, tex=None, tint=None, alpha=False, normal=None, sss=0, metal=0, sheen=0, mixc=None, hsv=None, emit=0, spec=.5, contrast=None, aniso=0):
    m = bpy.data.materials.new(name); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; p = n['Principled BSDF']
    p.inputs['Roughness'].default_value = rough; p.inputs['Metallic'].default_value = metal; p.inputs['Specular IOR Level'].default_value = spec
    p.inputs['Base Color'].default_value = (*color, 1)
    if sheen: p.inputs['Sheen Weight'].default_value = sheen
    if aniso: p.inputs['Anisotropic'].default_value = aniso
    if tex:
        t = n.new('ShaderNodeTexImage'); t.image = image(tex); out = t.outputs['Color']
        if hsv: h = n.new('ShaderNodeHueSaturation'); h.inputs['Hue'].default_value, h.inputs['Saturation'].default_value, h.inputs['Value'].default_value = hsv; l.new(out, h.inputs['Color']); out = h.outputs['Color']
        if contrast: c = n.new('ShaderNodeBrightContrast'); c.inputs['Bright'].default_value, c.inputs['Contrast'].default_value = contrast; l.new(out, c.inputs['Color']); out = c.outputs['Color']
        if tint: x = n.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = 'MULTIPLY'; x.inputs[0].default_value = 1; l.new(out, x.inputs[6]); x.inputs[7].default_value = (*tint, 1); out = x.outputs[2]
        l.new(out, p.inputs['Base Color'])
        if alpha: l.new(t.outputs['Alpha'], p.inputs['Alpha'])
    if normal and os.path.exists(normal):
        t = n.new('ShaderNodeTexImage'); t.image = image(normal); t.image.colorspace_settings.name = 'Non-Color'; k = n.new('ShaderNodeNormalMap'); l.new(t.outputs['Color'], k.inputs['Color']); l.new(k.outputs['Normal'], p.inputs['Normal']); k.inputs['Strength'].default_value = 1
    if sss: p.inputs['Subsurface Weight'].default_value = sss; p.inputs['Subsurface Radius'].default_value = (.012, .005, .003); p.inputs['Subsurface Scale'].default_value = 1
    if emit: p.inputs['Emission Color'].default_value = (*color, 1); p.inputs['Emission Strength'].default_value = emit
    return m

ARMS_DOWN = {'upperarm01.L': (0, 0, -34), 'upperarm01.R': (0, 0, 34), 'clavicle.L': (0, 0, -4), 'clavicle.R': (0, 0, 4)}

class Person:
    def __init__(s, shape, pose=None):
        s.rest = body(**shape); s.gender = shape.get('gender', 'male'); s.pose = {**ARMS_DOWN}
        for k, v in (pose or {}).items(): s.pose[k] = tuple(np.add(s.pose.get(k, (0, 0, 0)), v))
        s.M = skeleton(s.rest, s.pose); s.hidden = set(); s.objs = []
        s.tree = cKDTree(s.rest[:13380]); s.nrm = normals(s.rest, FV[GRP == 0])
    def g(s, name): return FV[GRP == GN.index(name)], FUV[GRP == GN.index(name)]
    def J(s, n): return s.rest[JOINTS[n]].mean(0)
    def add(s, o): s.objs.append(o); return o
    def wear(s, path, mat, sub=1, hide=True, push=0):
        p = Proxy(path); co = p.fit(s.rest)
        if push: co = co + normals(co, p.fv) * push
        if hide: s.hidden |= p.delete
        o = s.add(mesh(p.name, skin(co, p.wm, s.M), p.fv, p.uv, p.fuv, mat, sub)); return o
    def flesh(s, mat, sub=2):
        fv, fu = s.g('body'); h = np.zeros(len(BASE), bool); h[list(s.hidden)] = True; k = ~h[fv].all(1); c = s.rest[fv].mean(1)
        if getattr(s, 'under', None): k &= ~((c[:, 1] < s.under[0]) & (c[:, 1] > s.under[1]) & (np.abs(c[:, 0]) < s.J('lowerarm01.L____head')[0] * .8))
        if getattr(s, 'noears', False): skull(s); k &= ~s.earface
        o = s.add(mesh('skin', skin(s.rest, WM, s.M), fv[k], UV, fu[k], mat, sub)); s.paint(o, fv[k], mat); return o
    def cloth(s, name, co, fv, mat, sub=2, solid=.03, bones=None, uv=None, fuv=None):
        """Any made-to-measure garment, drawn on the unposed body and then moved with it."""
        d, i = cKDTree(s.rest).query(co, k=4); w = 1 / (d + .05); w /= w.sum(1)[:, None]; wm = np.einsum('vk,vkb->vb', w, WM[i])
        if bones is not None: wm = np.zeros((len(co), len(BN))); wm[:, BI[bones]] = 1
        return s.add(mesh(name, skin(co, wm, s.M), fv, uv, fuv, mat, sub, solid=solid))
    def from_body(s, name, mask, offset, mat, group='helper-tights', sub=2, solid=.004, warp=None):
        """A close-fitting garment: the part of the body suit that passes the mask, pushed out a little."""
        fv, fu = s.g(group); c = s.rest[fv].mean(1); k = np.array([mask(q) for q in c]); fv, fu = fv[k], fu[k]
        co = s.rest + normals(s.rest, s.g(group)[0]) * (offset if not callable(offset) else np.array([offset(q) for q in s.rest])[:, None])
        if warp: used = np.unique(fv); co[used] = np.array([warp(q) for q in co[used]])
        return s.add(mesh(name, skin(co, WM, s.M), fv, UV, fu, mat, sub, solid=solid))
    def at(s, pts, bone):
        """Points given on the unposed body, carried along by one bone."""
        M = s.M[BI[bone]]; return (np.asarray(pts, float) @ M[:3, :3].T) + M[:3, 3]
    def eyes(s, color='brown', brow='eyebrow003', browc=(.1, .06, .04), lash='eyelashes01'):
        s.wear('eyes/high-poly/high-poly.mhclo', material('eye', tex=f'{DATA}eyes/materials/{color}_eye.png', rough=.08, alpha=True), 1, False)
        s.wear(f'eyebrows/{brow}/{brow}.mhclo', material('brow', browc, .8, alpha=False), 1, False); m = s.objs[-1].data.materials[0]
        t = m.node_tree.nodes.new('ShaderNodeTexImage'); t.image = image(f'{DATA}eyebrows/{brow}/{brow}.png'); m.node_tree.links.new(t.outputs['Alpha'], m.node_tree.nodes['Principled BSDF'].inputs['Alpha'])
        s.wear(f'eyelashes/{lash}/{lash}.mhclo', material('lash', (.02, .015, .01), .6), 0, False); m = s.objs[-1].data.materials[0]
        t = m.node_tree.nodes.new('ShaderNodeTexImage'); t.image = image(f'{DATA}eyelashes/{lash}/{lash}.png'); m.node_tree.links.new(t.outputs['Alpha'], m.node_tree.nodes['Principled BSDF'].inputs['Alpha'])
        s.wear('teeth/teeth_base/teeth_base.mhclo', material('teeth', (.8, .75, .65), .3), 1, False)

# ---------- posing ----------
def about(axis, deg):
    a = np.asarray(axis, float); a = a / np.linalg.norm(a); t = math.radians(deg); K = np.array([[0, -a[2], a[1]], [a[2], 0, -a[0]], [-a[1], a[0], 0]]); return np.eye(3) + math.sin(t) * K + (1 - math.cos(t)) * K @ K
_rot0 = rot
def rot(*a): return a[0] if len(a) == 1 else _rot0(*a)
class Pose(dict):
    """Turns are matrices in the unposed body's axes, so a bend at the elbow stays a bend at the elbow however the arm hangs."""
    def __init__(s, rest): s.rest = rest; dict.__init__(s)
    def J(s, n): return s.rest[JOINTS[n]].mean(0)
    def turn(s, bone, R): s[bone] = (R @ s[bone][0],) if bone in s else (R,); return s
    def spin(s, bone, rx=0, ry=0, rz=0): return s.turn(bone, _rot0(rx, ry, rz))
    def arm(s, side, down=36, fwd=0, elbow=12, inward=0, twist=0, wrist=0, curl=22, thumb=8, shrug=0):
        k = 1 if side == 'L' else -1; a = s.J(f'wrist.{side}____head') - s.J(f'lowerarm01.{side}____head')
        s.turn(f'upperarm01.{side}', about((1, 0, 0), -fwd) @ about((0, 0, 1), -k * down)); s.spin(f'clavicle.{side}', 0, 0, k * shrug - k * down * .1)
        u = s.J(f'lowerarm01.{side}____head') - s.J(f'upperarm01.{side}____head'); u /= np.linalg.norm(u); fl = np.cross(u, (0, 0, 1)); s.turn(f'lowerarm01.{side}', about(-u, -k * inward) @ about(fl, elbow))
        if twist: s.turn(f'lowerarm02.{side}', about(a, k * twist))
        if wrist: s.turn(f'wrist.{side}', about((0, 0, 1), -k * wrist))
        c = curl[1] if isinstance(curl, (list, tuple)) else curl; return s.fingers(side, (c * .5, c * .9, c * .6))
    def palm(s, side):
        """The hand's own directions on the unposed body: along the fingers, across towards the first finger, and out of the palm."""
        J = lambda n: s.J(f'{n}.{side}____head'); d = s.J(f'finger3-3.{side}____tail') - J('finger3-1'); d /= np.linalg.norm(d); b = J('finger2-1') - J('finger5-1'); b -= d * (d @ b); b /= np.linalg.norm(b); n = np.cross(d, b); n *= 1 if n @ (J('finger1-3') - J('finger3-1')) > 0 else -1; return d, b, n
    def fingers(s, side, curl=(12, 20, 12), fist=False, fan=.6):
        """Fingers together and bent the way fingers bend. curl: degrees at the knuckle, the middle joint and the tip."""
        d, b, n = s.palm(side); J = lambda q: s.J(f'{q}.{side}____head'); sg = np.sign(np.cross(d, b) @ n)
        for f in range(2, 6):
            v = s.J(f'finger{f}-3.{side}____tail') - J(f'finger{f}-1'); off = math.degrees(math.atan2(v @ b, v @ d)); R = about(n, -sg * (off - (3.4 - f) * fan)); ax = np.cross(v / np.linalg.norm(v), n)
            for i in (1, 2, 3): r = about(ax, curl[i - 1] * (1 + .07 * (f - 2))); s.turn(f'finger{f}-{i}.{side}', R @ r if i == 1 else r)
        v = s.J(f'finger1-3.{side}____tail') - J('finger1-1'); v /= np.linalg.norm(v); t = d * .50 + n * .85 + b * .10 if fist else d * .95 + b * .12 + n * .26; t /= np.linalg.norm(t); ax = np.cross(v, t); s.turn(f'finger1-1.{side}', about(ax, math.degrees(math.asin(min(1, np.linalg.norm(ax))))))
        if fist: R1 = s[f'finger1-1.{side}'][0]; ax = R1.T @ np.cross(n, d - b * .35); s.turn(f'finger1-2.{side}', about(ax, 38)); s.turn(f'finger1-3.{side}', about(ax, 48))
        return s
    def aim(s, side, up, fore, palm, hand=None, curl=(12, 20, 12), fist=False, shrug=0):
        """Points an arm: which way the upper arm, the forearm, the palm and the fingers go. x is away from the body, y up, z forward."""
        k = 1 if side == 'L' else -1; unit = lambda v: np.asarray(v, float) / np.linalg.norm(v); w = lambda v: unit(np.asarray(v, float) * (k, 1, 1)); J = lambda n: s.J(f'{n}.{side}____head')
        def frame(a, h): a = unit(a); h = np.asarray(h, float); h = unit(h - a * (a @ h)); return np.stack([a, h, np.cross(a, h)], 1)
        u0, a0 = unit(J('lowerarm01') - J('upperarm01')), unit(J('wrist') - J('lowerarm01')); u, a, p = w(up), w(fore), w(palm); h = w(hand) if hand is not None else a; h0, h1 = np.cross(u0, a0), np.cross(u, a); d, b, n = s.palm(side)
        U = frame(u, h1) @ frame(u0, h0).T; A = frame(a, h1) @ frame(a0, h0).T; H = frame(h, p) @ frame(d, n).T
        tw = lambda R: R @ (n - a0 * (a0 @ n)); x, y = unit(tw(A)), unit(p - a * (a @ p)); phi = math.degrees(math.atan2(np.cross(x, y) @ a, x @ y)); G = [U, about(a, phi * .35) @ A, about(a, phi * .8) @ A, H]
        s.spin(f'clavicle.{side}', 0, 0, k * shrug - k * 3); C = s[f'clavicle.{side}'][0]; prev = C
        for bone, g in zip(('upperarm01', 'lowerarm01', 'lowerarm02', 'wrist'), G): s.turn(f'{bone}.{side}', prev.T @ g); prev = g
        s.twist = getattr(s, 'twist', {}); s.twist[side] = round(phi); return s.fingers(side, curl, fist)
    def down(s, side, out=.17, fwd=.18, **k): return s.aim(side, (out, -1, -.03), (.02, -1, fwd), (-.55, 0, -1), curl=k.pop('curl', (9, 17, 10)), **k)
    def hold(s, side, fore=(-.55, .30, .8), out=.2, palm=(-1, .1, -.35)): return s.aim(side, (out, -1, .08), fore, palm, curl=(62, 78, 40), fist=True)
    def lean(s, hip=3, weight='L'):
        """Standing with the weight on one leg."""
        k = 1 if weight == 'L' else -1
        for q, m in (('L', 1), ('R', -1)): s.spin(f'upperleg01.{q}', 0, 0, -m * 3.4); s.spin(f'foot.{q}', 0, 0, m * 3.4)
        s.spin('root', 0, 0, k * hip * .6); s.spin('spine04', 0, 0, -k * hip); s.spin('spine02', 0, 0, -k * hip * .5); s.spin('neck01', 0, 0, k * hip * .6)
        o = 'R' if weight == 'L' else 'L'; s.spin(f'upperleg01.{weight}', 0, 0, -k * hip * .9); s.spin(f'upperleg01.{o}', -7, 0, -k * hip * .2); s.spin(f'lowerleg01.{o}', 12, 0, 0); s.spin(f'foot.{o}', -4, 0, 0); s.spin(f'foot.{weight}', 0, 0, k * hip * .3); return s
    def look(s, turn=0, nod=0, tilt=0): s.spin('neck02', nod * .4, turn * .4, tilt * .4); s.spin('head', nod * .6, turn * .6, tilt * .6); return s

def person_init(s, shape, pose=None):
    s.rest = body(**shape); s.gender = shape.get('gender', 'male'); P = Pose(s.rest); (pose or (lambda q: q.arm('L').arm('R')))(P); s.pose = P
    s.M = skeleton(s.rest, P); s.hidden = set(); s.objs = []; s.layers = {}; s.nrm = normals(s.rest, FV[GRP == 0]); _img.clear()
    low = skin(s.rest, WM, s.M)[FV[GRP == 0]].reshape(-1, 3)[:, 1].min(); s.M[:, 1, 3] -= low
Person.__init__ = person_init

def wob(p, f=1.0, seed=0):
    """Smooth, cheap unevenness for cloth."""
    p = np.asarray(p, float); r = np.random.RandomState(seed); v = np.zeros(p.shape[:-1])
    for i in range(6): d = r.normal(size=3); d *= f * (1 + i * .5) / np.linalg.norm(d); v = v + np.sin(p @ d + r.uniform(0, 6.28)) / (1 + i * .5)
    return v / 2.4

def ring(s, y, band=.35, arms=False):
    """The body's outline at one height, as distance from the middle by angle."""
    v = s.rest[np.unique(s.g('helper-tights')[0])]; q = v[abs(v[:, 1] - y) < band]
    if not arms: q = q[abs(q[:, 0]) < s.wide]
    if len(q) < 3: return ring(s, y, band * 1.6, arms)
    c = np.array([0, (q[:, 2].max() + q[:, 2].min()) / 2]); return q[:, [0, 2]], c
def skirt(s, name, top, hem, mat, slack=.12, flare=1.2, folds=11, deep=.28, seed=0, gap=None, back=0, rows=34, n=180, sub=1, solid=.04, curve=1.6, weight=1.0):
    """Anything that hangs: gowns, coat tails, aprons. It follows the body at the top and falls in folds."""
    s.wide = abs(s.J('upperarm01.L____head')[0]) * 1.02; th = np.linspace(0, 2 * np.pi, n, endpoint=False); ys = np.linspace(top, hem, rows); r = np.random.RandomState(seed)
    ph = np.sort(r.uniform(0, 2 * np.pi, folds)); co = np.zeros((rows, n, 3)); prev = None
    for i, y in enumerate(ys):
        q, c = ring(s, y); d = np.stack([np.sin(th), np.cos(th)], 1); R = ((q - c) @ d.T).max(0)                       # support distance: a taut outline
        R = np.array([np.mean(np.take(R, range(k - 5, k + 6), mode='wrap')) for k in range(n)]); t = i / (rows - 1)
        R = R + slack + flare * t ** curve; R = R if prev is None else np.maximum(R, prev - .02); prev = R.copy()
        w = sum(np.exp(-((np.angle(np.exp(1j * (th - p - .06 * np.sin(t * 3 + k))))) / (.10 + .05 * (k % 3))) ** 2) * (1 if k % 2 else .7) for k, p in enumerate(ph)); R = R + deep * 1.7 * min(1, .12 + t * 1.8) * (w - .45) * weight
        co[i] = np.stack([c[0] + R * d[:, 0], np.full(n, y), c[1] + R * d[:, 1] - back * t * t * (np.cos(th) < 0) * abs(np.cos(th))], 1)
    f = [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(rows - 1) for j in range(n) if not gap or not (gap[0] < math.degrees(th[j]) + (0 if math.degrees(th[j]) < 180 else -360) < gap[1])]
    from scipy.ndimage import gaussian_filter1d as gf
    co = np.stack([gf(gf(co[..., i], 2.0, axis=0, mode='nearest'), .8, axis=1, mode='wrap') if i != 1 else co[..., 1] for i in range(3)], -1); co = co.reshape(-1, 3); s.layers[name] = (co, np.array(f)); return s.cloth(name, co, np.array(f), mat, sub, solid)
def fine(s, group='helper-tights', level=1):
    """The body suit with smaller faces, so that necklines and hems can be cut cleanly."""
    key = (group, level)
    if key not in s.__dict__.setdefault('_fine', {}):
        fv, _ = s.g(group); used = np.unique(fv); m = np.full(len(s.rest), -1); m[used] = np.arange(len(used)); me = bpy.data.meshes.new('f'); me.from_pydata(s.rest[used].tolist(), [], m[fv].tolist()); o = bpy.data.objects.new('f', me); bpy.context.scene.collection.objects.link(o); x = o.modifiers.new('s', 'SUBSURF'); x.levels = x.render_levels = level + 1; dg = bpy.context.evaluated_depsgraph_get(); e = o.evaluated_get(dg).to_mesh(); co = np.zeros(len(e.vertices) * 3); e.vertices.foreach_get('co', co); q = np.zeros(len(e.loops), int); e.loops.foreach_get('vertex_index', q); s._fine[key] = (co.reshape(-1, 3), q.reshape(-1, 4)); bpy.data.objects.remove(o)
    return s._fine[key]
def layer(s, name, mask, offset, warp=None, group='helper-tights', ease=0):
    co, fv = fine(s, group); c = co[fv].mean(1); k = np.array([bool(mask(q)) for q in c]); n = normals(co, fv); fv = fv[k]; off = offset(co) if callable(offset) else np.full(len(co), offset); used = np.unique(fv); m = np.full(len(co), -1); m[used] = np.arange(len(used)); fv = m[fv]; base = co[used]; nn = n[used]; co = base + nn * off[used][:, None]
    e = np.concatenate([fv[:, [i, (i + 1) % 4]] for i in range(4)]); es = np.sort(e, 1); u, inv, cnt = np.unique(es, axis=0, return_inverse=True, return_counts=True); edge = u[cnt == 1]; rim = np.unique(edge)
    def relax(P, E, only=None, times=6, w=.5):
        for _ in range(times): a = np.zeros_like(P); d = np.zeros(len(P)); np.add.at(a, E[:, 0], P[E[:, 1]]); np.add.at(a, E[:, 1], P[E[:, 0]]); np.add.at(d, E[:, 0], 1); np.add.at(d, E[:, 1], 1); q = P + (a / np.maximum(d, 1)[:, None] - P) * w; P = np.where((np.isin(np.arange(len(P)), only) if only is not None else d > 0)[:, None], q, P)
        return P
    if ease:                                                    # stiff cloth bridges the hollows instead of clinging
        co = relax(co, u, None, ease, .5); short = ((base + nn * (off[used] * .55)[:, None] - co) * nn).sum(1); co = co + nn * np.maximum(short, 0)[:, None]
    co = relax(co, edge, rim, 14, .5)
    if warp: co = warp(co)
    s.layers[name] = (co, fv); return co, fv, None
def garment(s, name, mask, offset, mat, sub=1, solid=.03, warp=None, ease=0):
    co, fv, _ = layer(s, name, mask, offset, warp, ease=ease); return s.cloth(name, co, fv, mat, sub, solid)
def keep(s, name, path, push=0):
    """Remember a ready-made garment's shape, so that pockets and lapels can be laid on it."""
    p = Proxy(path); co = p.fit(s.rest); s.layers[name] = (co + (normals(co, p.fv) * push if push else 0), p.fv)
def trousers(s, mat, wide=0):
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import connected_components
    p = Proxy('clothes/male_elegantsuit01/male_elegantsuit01.mhclo'); co = p.fit(s.rest); e = np.concatenate([p.fv[:, [i, (i + 1) % 4]] for i in range(4)]); lab = connected_components(coo_matrix((np.ones(len(e)), (e[:, 0], e[:, 1])), shape=(len(co),) * 2), directed=False)[1]; low = [c for c in np.unique(lab[p.fv]) if co[lab == c][:, 1].min() < s.J('lowerleg01.L____head')[1] * .6]; k = np.isin(lab[p.fv[:, 0]], low); co = co + normals(co, p.fv) * wide; return s.add(mesh('trousers', skin(co, p.wm, s.M), p.fv[k], p.uv, p.fuv[k], mat, 2))
def patch(s, name, poly, on, off, mat, step=.16, solid=.03, sub=1, side=1, bulge=0, smooth=True):
    """A flat piece (x, y outline) laid on a garment: lapels, pockets, aprons, shirt fronts."""
    from mathutils.bvhtree import BVHTree
    from scipy.spatial import Delaunay
    co, fv = s.layers[on]; bv = BVHTree.FromPolygons([tuple(c) for c in co], [tuple(dict.fromkeys(q)) for q in np.asarray(fv).tolist() if len(set(q)) > 2]); P = np.array(poly, float)
    def inside(x, y):
        r = False; j = len(P) - 1
        for i in range(len(P)):
            if (P[i, 1] > y) != (P[j, 1] > y) and x < (P[j, 0] - P[i, 0]) * (y - P[i, 1]) / (P[j, 1] - P[i, 1]) + P[i, 0]: r = not r
            j = i
        return r
    b = [a + (c - a) * t for a, c in zip(P, np.roll(P, -1, 0)) for t in np.linspace(0, 1, max(2, int(np.linalg.norm(c - a) / step) + 1))[:-1]]; ed = len(b)
    lo, hi = P.min(0), P.max(0); g = [np.array([x, y]) for x in np.arange(lo[0] + step / 2, hi[0], step) for y in np.arange(lo[1] + step / 2, hi[1], step) if inside(x, y) and min(np.linalg.norm(np.array(b) - (x, y), axis=1)) > step * .45]
    q = np.array(b + g); tri = [t for t in Delaunay(q).simplices if inside(*q[t].mean(0))]; out = []; last = None
    for k, (x, y) in enumerate(q):
        h = bv.ray_cast((x, y, 9 * side), (0, 0, -side)); z = h[0]
        if z is None: z = bv.find_nearest((x, y, 3 * side))[0]
        out.append([x, y, z[2] + side * (off + (bulge if k >= ed else 0))])
    out = np.array(out); tri = np.array([[a, c, b_, b_] if False else [a, b_, c, c] for a, b_, c in tri]); nz = np.cross(out[tri[:, 1]] - out[tri[:, 0]], out[tri[:, 2]] - out[tri[:, 0]])[:, 2]; tri[nz * side < 0] = tri[nz * side < 0][:, [0, 2, 1, 1]]
    s.layers[name] = (out, tri); return s.cloth(name, out, tri, mat, sub, solid)
def front(s, x, y, on, off=.03, side=1):
    from mathutils.bvhtree import BVHTree
    co, fv = s.layers[on]; bv = BVHTree.FromPolygons([tuple(c) for c in co], [tuple(dict.fromkeys(q)) for q in np.asarray(fv).tolist() if len(set(q)) > 2]); h = bv.ray_cast((x, y, 9 * side), (0, 0, -side)); return np.array([x, y, (h[0][2] if h[0] else 0) + off * side])
def lathe(profile, n=24, axis='y'):
    """A turned shape from (radius, height) pairs."""
    P = np.array(profile, float); th = np.linspace(0, 2 * np.pi, n, endpoint=False); co = np.array([[r * math.sin(t), y, r * math.cos(t)] for r, y in P for t in th]); f = [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(len(P) - 1) for j in range(n)]; return co, np.array(f)
def thing(s, name, co, fv, mat, bone, sub=1, solid=0, smooth=True): return s.add(mesh(name, s.at(co, bone), np.array(fv), mat=mat, sub=sub, solid=solid, smooth=smooth))
def button(s, x, y, on, mat, r=.09, side=1):
    c = front(s, x, y, on, .02, side); co, f = lathe([(0, .05), (r * .6, .06), (r, .03), (r, -.03), (0, -.03)], 14); co = co[:, [0, 2, 1]] * [1, 1, side] + c; return s.cloth('button', co, f, mat, 1, 0)
def tube(pts, r, n=10):
    P = np.array(pts, float); R = np.full(len(P), r) if np.isscalar(r) else np.array(r); co = []; T = np.gradient(P, axis=0); up = np.array([.13, .2, 1.])
    for p, t, q in zip(P, T, R): t = t / (np.linalg.norm(t) + 1e-9); a = np.cross(t, up); a /= np.linalg.norm(a) + 1e-9; b = np.cross(t, a); co += [p + q * (a * math.cos(w) + b * math.sin(w)) for w in np.linspace(0, 2 * np.pi, n, endpoint=False)]
    return np.array(co), np.array([(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(len(P) - 1) for j in range(n)])
def smoothline(pts, n=24):
    P = np.array(pts, float); t = np.linspace(0, len(P) - 1, n); from scipy.interpolate import CubicSpline; return CubicSpline(np.arange(len(P)), P)(t)
FINE = int(os.environ.get('FINE', '1'))       # finer, thicker heads of hair for the finished pictures
def strands(s, name, roots, dirs, length, mat, bone='head', count=None, thick=.018, droop=.5, curl=.05, seed=0, seg=6):
    """Real hairs, for beards, moustaches and curls."""
    if FINE > 1: q = np.random.RandomState(seed + 9); length = length if np.isscalar(length) else np.repeat(length, FINE); roots = np.repeat(roots, FINE, 0) + q.normal(0, .016, (len(roots) * FINE, 3)); dirs = np.repeat(dirs, FINE, 0) + q.normal(0, .07, (len(dirs) * FINE, 3)); thick = thick * FINE ** -.62
    r = np.random.RandomState(seed); n = len(roots); P = np.zeros((n, seg, 3)); d = dirs / (np.linalg.norm(dirs, axis=1)[:, None] + 1e-9); L = (length if not np.isscalar(length) else np.full(n, length)) * r.uniform(.7, 1.1, n); ph = r.uniform(0, 6.28, (n, 3))
    for k in range(seg):
        t = k / (seg - 1); P[:, k] = roots + d * (L * t)[:, None] + np.array([0, -1, 0]) * (droop * L * t * t)[:, None] + curl * np.sin(ph + t * 5) * t
    Q = B(s.at(P.reshape(-1, 3), bone) if bone else P.reshape(-1, 3)); h = bpy.data.hair_curves.new(name); h.add_curves([seg] * n); h.attributes['position'].data.foreach_set('vector', Q.astype(np.float32).ravel())
    rad = h.attributes.get('radius') or h.attributes.new('radius', 'FLOAT', 'POINT'); rad.data.foreach_set('value', np.tile(np.linspace(1, .35, seg) * thick * .1, n).astype(np.float32)); h.materials.append(mat); o = bpy.data.objects.new(name, h); o.pass_index = 1; bpy.context.scene.collection.objects.link(o); return s.add(o)
def scatter(s, mask, n, seed=0, group='body'):
    """n random points on the part of the body that passes the mask, with the surface direction there."""
    fv = s.g(group)[0]; c = s.rest[fv].mean(1); w = np.array([float(mask(q)) for q in c]); a, b, d = s.rest[fv[:, 0]], s.rest[fv[:, 1]], s.rest[fv[:, 3]]; nn = np.cross(b - a, d - a); ar = np.linalg.norm(nn, axis=1); nn /= ar[:, None] + 1e-9; pr = ar * w; r = np.random.RandomState(seed); i = r.choice(len(fv), n, p=pr / pr.sum()); u, v = r.uniform(size=(2, n)); q = s.rest[fv[i]]; p = (q[:, 0] * ((1 - u) * (1 - v))[:, None] + q[:, 1] * (u * (1 - v))[:, None] + q[:, 2] * (u * v)[:, None] + q[:, 3] * ((1 - u) * v)[:, None]); return p, nn[i], w[i]

def paint(s, o, fv, mat):
    """Lips, cheeks and eyelids, as colour laid over the skin."""
    if not getattr(s, 'makeup', None): return
    used = np.unique(fv); P = s.rest[used]; n, l = mat.node_tree.nodes, mat.node_tree.links; p = n['Principled BSDF']; m = s.rest[JOINTS['oris05____head']].mean(0); e = s.J('eye.L____head'); sm = lambda a, b, x: np.clip((x - a) / (b - a), 0, 1) ** 2 * (3 - 2 * np.clip((x - a) / (b - a), 0, 1))
    front_ = P[:, 2] > e[2] - .35; ax = np.abs(P[:, 0]); lipm = np.zeros(len(s.rest))
    for t in ('upperlip', 'lowerlip'): i = _t[f'targets/mouth/mouth-{t}-volume-incr.index']; d = np.linalg.norm(_t[f'targets/mouth/mouth-{t}-volume-incr.vector'].astype(float), axis=1); lipm[i] = np.maximum(lipm[i], d / d.max())
    M = dict(lips=sm(.12, .4, lipm[used]) * front_, cheek=np.exp(-(((ax - .62) / .3) ** 2 + ((P[:, 1] - e[1] + .62) / .24) ** 2)) * front_ * .6, lids=np.exp(-(((ax - e[0]) / .24) ** 2 + ((P[:, 1] - e[1] - .11) / .12) ** 2)) * front_ * .75)
    for k, c in s.makeup.items():
        at = o.data.attributes.new(k, 'FLOAT', 'POINT'); at.data.foreach_set('value', M[k].astype(np.float32)); a = n.new('ShaderNodeAttribute'); a.attribute_name = k; x = n.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = 'MIX' if k == 'lips' else 'MULTIPLY'; src = p.inputs['Base Color'].links[0].from_socket; q = n.new('ShaderNodeMath'); q.operation = 'MULTIPLY'; q.inputs[1].default_value = c[3] if len(c) > 3 else .75; l.new(a.outputs['Fac'], q.inputs[0]); l.new(q.outputs[0], x.inputs[0]); l.new(src, x.inputs[6]); x.inputs[7].default_value = (*c[:3], 1); l.new(x.outputs[2], p.inputs['Base Color'])
_scalp = {}
def skull(s):
    """The head without its ears, for hair to lie on."""
    if not hasattr(s, '_skull'):
        from mathutils.bvhtree import BVHTree
        ear = np.zeros(len(s.rest), bool)
        for q in 'lr': ear[_t[f'targets/ears/{q}-ear-scale-incr.index']] = True
        fv = s.g('body')[0]; s.earface = ear[fv].sum(1) >= 2; s.ear = ear; s._skull = BVHTree.FromPolygons([tuple(x) for x in s.rest], [tuple(q) for q in fv[~s.earface].tolist()])
    return s._skull
def scalp(s):
    """Where hair grows: the part of the head that lies under a close-cropped cut."""
    if not hasattr(s, '_sc'):
        p = Proxy('hair/short04/short04.mhclo'); co = p.fit(s.rest); t = cKDTree(co[np.unique(p.fv)]); fv = s.g('body')[0]; c = s.rest[fv].mean(1); d = t.query(c)[0]; e = s.J('eye.L____head'); s._sc = (d < .16) & (c[:, 1] > e[1] - 1.1) & ~((np.abs(c[:, 0]) > e[0] + .42) & (c[:, 1] < e[1] + .25) & (c[:, 2] > e[2] - 1.35))
    return s._sc
def hair(s, style, mat, n=9000, seed=1, seg=16, thick=.021, lift=.06, cut=None, wave=0, part=.35, target=None, fringe=None, curl_in=.0, step=.17, under=None, layers=3, puff=0, hug=.6, face=(.8, .62), roots=None):
    """Hair grown strand by strand: it follows the skull, then hangs, and is cut to length.
    style: 'bob' (from the crown, straight down), 'waves' (side parting), 'up' (swept to a knot at target)."""
    from mathutils.bvhtree import BVHTree
    from mathutils import Vector
    k = scalp(s); fv, fu = s.g('body'); f = fv[k]; e = s.J('eye.L____head'); f = f[np.array([bool(roots(q)) for q in s.rest[f].mean(1)])] if roots else f; hz = s.J('head____head')[2]; top = s.rest[:13380][:, 1].max(); crown = np.array([0, top, hz - .25])
    cap = s.rest + s.nrm * .03; s.add(mesh('scalp', skin(cap, WM, s.M), f, mat=under or mat, sub=1))
    r = np.random.RandomState(seed); a, b, c, d = (s.rest[f[:, i]] for i in range(4)); ar = np.linalg.norm(np.cross(b - a, d - a), axis=1); i = r.choice(len(f), n, p=ar / ar.sum()); u, v = r.uniform(size=(2, n)); P = a[i] * ((1 - u) * (1 - v))[:, None] + b[i] * (u * (1 - v))[:, None] + c[i] * (u * v)[:, None] + d[i] * ((1 - u) * v)[:, None]
    bv = skull(s); ply = r.randint(0, layers, n) / max(1, layers - 1); off = lift * (.35 + .9 * ply) + r.uniform(0, .02, n); out = np.zeros((n, seg, 3)); ph = r.uniform(-.25, .25, n); L = np.full(n, step)
    if target is not None: L = np.linalg.norm(P - target, axis=1) * 1.12 / (seg - 1)
    for j in range(n):
        p = P[j].copy(); side = 1 if p[0] > part else -1; ang = math.atan2(p[0], p[2] - hz); stop = cut(ang, side) if cut else -99
        jag = r.uniform(-.03, .03)
        for q in range(seg):
            if fringe is not None: stop = fringe[1] + jag if abs(p[0]) < fringe[0] and p[2] > e[2] - .75 else (cut(ang, side) if cut else -99)
            h = bv.find_nearest(p); sp, sn = np.array(h[0]), np.array(h[1]); dist = (p - sp) @ sn; t = q / (seg - 1); need = off[j] * (1 + puff * math.sin(min(1, t * 1.4) * math.pi)) if q else 0
            if dist < need: p = p + sn * (need - dist)
            elif q and dist > need: p = p - sn * (dist - need) * hug * (1 if p[1] > e[1] - .3 else .35)
            w = p.copy()
            if wave: w = w + sn * wave * .55 * math.sin(w[1] * 5.2 + ph[j] * .8 + side) * min(1, t * 3) + np.array([0, 0, wave * math.sin(w[1] * 5.2 + 1.2 + ph[j] * .8)]) * min(1, t * 3)
            out[j, q] = w
            if style == 'up': g = target - p; g = g / (np.linalg.norm(g) + 1e-6); g = g - sn * (g @ sn) * (1 if np.linalg.norm(p - target) > .5 else 0)
            elif style == 'waves': g = np.array([side * (1.0 if p[1] > e[1] + .7 else .12), -1.0 if p[1] < e[1] + 1.0 else -.35, -.55 if p[1] > e[1] + .55 else -.08]); g = g - sn * min(0, g @ sn) * 1.0
            else: g = np.array([p[0] - crown[0], 0, p[2] - crown[2]]); g = g / (np.linalg.norm(g) + 1e-6) * max(.05, (p[1] - e[1] - .3)) ; g[1] = -1.0; g = g - sn * min(0, g @ sn)
            if fringe is None and style != 'up' and abs(p[0]) < face[0] and p[1] < e[1] + face[1] + .25 and p[2] > e[2] - 1.0: g = np.array([side * 1.0, -.25, -.25 if p[1] > e[1] + .3 else 0]); g = g - sn * min(0, g @ sn)
            if curl_in and p[1] < stop + .45: g = g - sn * curl_in * 1.0
            g = g / (np.linalg.norm(g) + 1e-6); nx = p + g * L[j]
            if nx[1] < stop: nx = p + (nx - p) * max(0, (p[1] - stop) / (p[1] - nx[1] + 1e-6)) if p[1] > stop else p
            p = nx
    if FINE > 1:                                      # each strand becomes a small lock
        q = np.random.RandomState(seed + 9); out = np.repeat(out, FINE, 0); m = len(out); o1 = q.normal(0, .017, (m, 1, 3)); o2 = q.normal(0, .020, (m, 1, 3)); tt = np.linspace(0, 1, seg)[None, :, None]; out = out + o1 * (1 - tt) + o2 * tt; n = m; thick = thick * FINE ** -.62
    Q = B(s.at(out.reshape(-1, 3), 'head')); h = bpy.data.hair_curves.new('hair'); h.add_curves([seg] * n); h.attributes['position'].data.foreach_set('vector', Q.astype(np.float32).ravel()); a = h.attributes.get('radius') or h.attributes.new('radius', 'FLOAT', 'POINT'); a.data.foreach_set('value', np.tile(np.interp(np.linspace(0, 1, seg), [0, .1, .8, 1], [.7, 1, .9, .45]) * thick * .1, n).astype(np.float32)); h.materials.append(mat); o = bpy.data.objects.new('hair', h); o.pass_index = 1; bpy.context.scene.collection.objects.link(o); return s.add(o)
def strandmat(color, rough=.38, var=.35, spec=.6):
    """Hair colour that varies from strand to strand."""
    m = material('strand', color, rough, spec=spec); n, l = m.node_tree.nodes, m.node_tree.links; i = n.new('ShaderNodeHairInfo'); r = n.new('ShaderNodeValToRGB'); c = np.array(color); r.color_ramp.elements[0].color = (*(c * (1 - var)), 1); r.color_ramp.elements[1].color = (*np.clip(c * (1 + var), 0, 1), 1); l.new(i.outputs['Random'], r.inputs['Fac']); l.new(r.outputs['Color'], n['Principled BSDF'].inputs['Base Color']); return m

# ---------- cloth, leather and hair ----------
def stuff(name, color, kind='wool', color2=None, rough=None, scale=1.0, bump=None, crease=None):
    """Cloth that looks woven: tweed, wool, satin, velvet, leather, linen, stripes."""
    K = dict(wool=(.9, .25, 900, .3, 0), tweed=(.95, .6, 500, .5, 0), satin=(.5, .06, 60, .08, 0), velvet=(.8, .15, 300, .1, .9), leather=(.5, .3, 140, .35, 0), linen=(.85, .12, 700, .25, 0), knit=(.95, .3, 260, .9, 0), silk=(.55, .08, 80, .1, .1), plain=(.6, .08, 100, .1, 0))[kind]
    m = material(name, color, rough if rough is not None else K[0], sheen=K[4], spec=.3 if kind in ('wool', 'tweed', 'linen', 'knit') else .5); n, l = m.node_tree.nodes, m.node_tree.links; p = n['Principled BSDF']; tc = n.new('ShaderNodeTexCoord')
    a = n.new('ShaderNodeTexNoise'); a.inputs['Scale'].default_value = K[2] * scale; a.inputs['Detail'].default_value = 3; l.new(tc.outputs['Object'], a.inputs['Vector']); b = n.new('ShaderNodeTexNoise'); b.inputs['Scale'].default_value = 9 * scale; b.inputs['Detail'].default_value = 4; l.new(tc.outputs['Object'], b.inputs['Vector'])
    c1 = np.array(color); c2 = c1 * .9 if kind in ('satin', 'silk', 'velvet') else np.array(color2 if color2 is not None else c1 * (1 - K[1])); r = n.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position, r.color_ramp.elements[1].position = .35, .65; r.color_ramp.elements[0].color = (*c2, 1); r.color_ramp.elements[1].color = (*np.clip(c1 * 1.08, 0, 1), 1); l.new(a.outputs['Fac'], r.inputs['Fac'])
    x = n.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = 'MULTIPLY'; x.inputs[0].default_value = .12 if kind in ('satin', 'silk') else .5; l.new(r.outputs['Color'], x.inputs[6]); r2 = n.new('ShaderNodeValToRGB'); r2.color_ramp.elements[0].color = (.6, .6, .6, 1); l.new(b.outputs['Fac'], r2.inputs['Fac']); l.new(r2.outputs['Color'], x.inputs[7]); l.new(x.outputs[2], p.inputs['Base Color'])
    mp = n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (13, 13, .9) if kind in ('satin', 'silk', 'velvet') else (11, 11, 2.6); l.new(tc.outputs['Object'], mp.inputs['Vector']); cr = n.new('ShaderNodeTexNoise'); cr.inputs['Scale'].default_value = 1; cr.inputs['Detail'].default_value = 2; cr.inputs['Distortion'].default_value = .6; l.new(mp.outputs['Vector'], cr.inputs['Vector']); u0 = n.new('ShaderNodeBump'); u0.inputs['Strength'].default_value = crease if crease is not None else {'leather': .5, 'satin': .3, 'silk': .3, 'velvet': .35, 'knit': .2}.get(kind, .45); u0.inputs['Distance'].default_value = .03; l.new(cr.outputs['Fac'], u0.inputs['Height']); u = n.new('ShaderNodeBump'); u.inputs['Strength'].default_value = (bump if bump is not None else K[3]) * (0 if kind in ('satin', 'silk') else 1); u.inputs['Distance'].default_value = .002; l.new(a.outputs['Fac'], u.inputs['Height']); l.new(u0.outputs['Normal'], u.inputs['Normal']); l.new(u.outputs['Normal'], p.inputs['Normal']); return m
BRASS = lambda: material('brass', (.78, .52, .2), .25, metal=1)
SILVER = lambda: material('silver', (.8, .82, .84), .2, metal=1)
SKINTEX = lambda age, tone, g, n='': f'{DATA}skins/textures/{age}_{tone}skinned_{g}_diffuse{n}.png'
def hairmat(style, hsv, tint=None, rough=.45): return material('hair', tex=f'{DATA}hair/{style}/{style}_diffuse.png', alpha=True, rough=rough, hsv=hsv, tint=tint)

for f in (trousers, skirt, layer, garment, paint, hair, scalp, fine, keep, patch, front, thing, button, strands, scatter, ring): setattr(Person, f.__name__, f)
