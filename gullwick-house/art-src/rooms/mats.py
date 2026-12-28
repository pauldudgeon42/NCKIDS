"""What things are made of, and bent tubes. Shared by all the room files."""
import os, math, numpy as np, bpy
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
def stuff(name, color, kind='wool', color2=None, rough=None, scale=1.0, bump=None, crease=None):
    """Cloth that looks woven: tweed, wool, satin, velvet, leather, linen, stripes."""
    K = dict(wool=(.9, .25, 900, .3, 0), tweed=(.95, .6, 500, .5, 0), satin=(.5, .06, 60, .08, 0), velvet=(.8, .15, 300, .1, .9), leather=(.5, .3, 140, .35, 0), linen=(.85, .12, 700, .25, 0), knit=(.95, .3, 260, .9, 0), silk=(.55, .08, 80, .1, .1), plain=(.6, .08, 100, .1, 0))[kind]
    m = material(name, color, rough if rough is not None else K[0], sheen=K[4], spec=.3 if kind in ('wool', 'tweed', 'linen', 'knit') else .5); n, l = m.node_tree.nodes, m.node_tree.links; p = n['Principled BSDF']; tc = n.new('ShaderNodeTexCoord')
    a = n.new('ShaderNodeTexNoise'); a.inputs['Scale'].default_value = K[2] * scale; a.inputs['Detail'].default_value = 3; l.new(tc.outputs['Object'], a.inputs['Vector']); b = n.new('ShaderNodeTexNoise'); b.inputs['Scale'].default_value = 9 * scale; b.inputs['Detail'].default_value = 4; l.new(tc.outputs['Object'], b.inputs['Vector'])
    c1 = np.array(color); c2 = c1 * .9 if kind in ('satin', 'silk', 'velvet') else np.array(color2 if color2 is not None else c1 * (1 - K[1])); r = n.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position, r.color_ramp.elements[1].position = .35, .65; r.color_ramp.elements[0].color = (*c2, 1); r.color_ramp.elements[1].color = (*np.clip(c1 * 1.08, 0, 1), 1); l.new(a.outputs['Fac'], r.inputs['Fac'])
    x = n.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = 'MULTIPLY'; x.inputs[0].default_value = .12 if kind in ('satin', 'silk') else .5; l.new(r.outputs['Color'], x.inputs[6]); r2 = n.new('ShaderNodeValToRGB'); r2.color_ramp.elements[0].color = (.6, .6, .6, 1); l.new(b.outputs['Fac'], r2.inputs['Fac']); l.new(r2.outputs['Color'], x.inputs[7]); l.new(x.outputs[2], p.inputs['Base Color'])
    mp = n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (13, 13, .9) if kind in ('satin', 'silk', 'velvet') else (11, 11, 2.6); l.new(tc.outputs['Object'], mp.inputs['Vector']); cr = n.new('ShaderNodeTexNoise'); cr.inputs['Scale'].default_value = 1; cr.inputs['Detail'].default_value = 2; cr.inputs['Distortion'].default_value = .6; l.new(mp.outputs['Vector'], cr.inputs['Vector']); u0 = n.new('ShaderNodeBump'); u0.inputs['Strength'].default_value = crease if crease is not None else {'leather': .5, 'satin': .3, 'silk': .3, 'velvet': .35, 'knit': .2}.get(kind, .45); u0.inputs['Distance'].default_value = .03; l.new(cr.outputs['Fac'], u0.inputs['Height']); u = n.new('ShaderNodeBump'); u.inputs['Strength'].default_value = (bump if bump is not None else K[3]) * (0 if kind in ('satin', 'silk') else 1); u.inputs['Distance'].default_value = .002; l.new(a.outputs['Fac'], u.inputs['Height']); l.new(u0.outputs['Normal'], u.inputs['Normal']); l.new(u.outputs['Normal'], p.inputs['Normal']); return m
def tube(pts, r, n=10):
    P = np.array(pts, float); R = np.full(len(P), r) if np.isscalar(r) else np.array(r); co = []; T = np.gradient(P, axis=0); up = np.array([.13, .2, 1.])
    for p, t, q in zip(P, T, R): t = t / (np.linalg.norm(t) + 1e-9); a = np.cross(t, up); a /= np.linalg.norm(a) + 1e-9; b = np.cross(t, a); co += [p + q * (a * math.cos(w) + b * math.sin(w)) for w in np.linspace(0, 2 * np.pi, n, endpoint=False)]
    return np.array(co), np.array([(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(len(P) - 1) for j in range(n)])
def smoothline(pts, n=24):
    P = np.array(pts, float); t = np.linspace(0, len(P) - 1, n); from scipy.interpolate import CubicSpline; return CubicSpline(np.arange(len(P)), P)(t)
