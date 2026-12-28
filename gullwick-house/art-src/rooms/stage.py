import bpy, math
from mathutils import Vector
def fresh():
    bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; s.render.engine = 'CYCLES'; s.cycles.device = 'CPU'
    w = bpy.data.worlds.new('w'); s.world = w; w.use_nodes = True; return s
def world(c, k): b = bpy.context.scene.world.node_tree.nodes['Background']; b.inputs[0].default_value = (*c, 1); b.inputs[1].default_value = k
def aim(o, to): o.rotation_euler = (Vector(to) - o.location).to_track_quat('-Z', 'Y').to_euler()
def light(kind, at, to, power, color=(1, 1, 1), size=1, spread=None, sizey=None, blend=.4):
    l = bpy.data.lights.new('l', kind); l.energy = power; l.color = color
    if kind == 'AREA':
        l.size = size
        if sizey: l.shape = 'RECTANGLE'; l.size_y = sizey
        if spread: l.spread = math.radians(spread)
    elif kind == 'SPOT': l.shadow_soft_size = size; l.spot_size = math.radians(spread or 45); l.spot_blend = blend
    elif kind == 'POINT': l.shadow_soft_size = size
    elif kind == 'SUN': l.angle = size
    o = bpy.data.objects.new('l', l); bpy.context.scene.collection.objects.link(o); o.location = at
    if to is not None: aim(o, to)
    return o
def camera(at, to, lens=50, shift=(0, 0), ortho=None):
    c = bpy.data.cameras.new('c'); c.lens = lens; c.shift_x, c.shift_y = shift
    if ortho: c.type = 'ORTHO'; c.ortho_scale = ortho
    o = bpy.data.objects.new('c', c); bpy.context.scene.collection.objects.link(o); o.location = at; aim(o, to); bpy.context.scene.camera = o; return o
def render(path, w, h, samples=64, clear=True, bounces=4, denoise=True):
    s = bpy.context.scene; s.render.resolution_x, s.render.resolution_y = w, h; s.render.film_transparent = clear; c = s.cycles; c.samples = samples; c.use_denoising = denoise; c.max_bounces = bounces; c.use_adaptive_sampling = True; c.adaptive_threshold = .03; c.caustics_reflective = c.caustics_refractive = False; c.transparent_max_bounces = 12
    v = s.view_layers[0]; v.use_pass_z = v.use_pass_normal = v.use_pass_diffuse_color = v.use_pass_object_index = True; v.cycles.denoising_store_passes = not denoise
    i = s.render.image_settings
    try: i.media_type = 'MULTI_LAYER_IMAGE'
    except Exception: pass
    i.file_format = 'OPEN_EXR_MULTILAYER'; i.color_depth = '16'; s.render.filepath = path; bpy.ops.render.render(write_still=True)
