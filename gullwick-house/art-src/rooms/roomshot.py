"""Photograph a room. python roomshot.py ROOM [size=.5] [samples=32] [key=value ...]   e.g. hall 1 64 n=3 gone=1
   Leaves room-ROOM.exr, .json and .png (everything lit), plus a strip with each lamp circuit on its own."""
import sys, time, os, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rooms import *; import kit, stage, mats, develop as DV
def photograph(path, w, h, samples, bounces=5):
    s = bpy.context.scene; v = s.view_layers[0]; [v.lightgroups.add(name=g) for g in GROUPS if g not in v.lightgroups]; v.use_pass_emit = True; stage.render(path, w, h, samples, False, bounces, denoise=False)
def shoot(name, v=None, k=.5, samples=32, out=None, crop=None, prep=True):
    """k: size of the picture as a share of 1920 x 1080. crop: (x, y, w, h) in the game's 1600 x 900 units."""
    t = time.time(); s = fresh(); kit.reset(); kit.clear(); mats._img.clear(); ROOMS[name](V(**(v or {}))); eye(); out = out or f'{T.HERE}/out/room-{name}'; s.render.use_border = s.render.use_crop_to_border = bool(crop)
    if crop: x, y, w, h = crop; s.render.border_min_x, s.render.border_max_x, s.render.border_min_y, s.render.border_max_y = x / 1600, (x + w) / 1600, 1 - (y + h) / 900, 1 - y / 900
    b = time.time() - t; photograph(out + '.exr', int(1920 * k), int(1080 * k), samples); f = lambda P: [view(p) for p in P]
    info = dict(boxes={n: bbox(n) for n in SPOTS} if not crop else {}, groups=GROUPS, shafts=[(f(q), c, a, g) for q, c, a, g in SHAFTS], sheen=[(f(q), c, a, 'base') for q, c, a in SHEEN], glow=[(view(p), F / (p[1] - CY), c, g, r, q) for p, c, g, r, q in GLOW], skies=[f(q) for q in SKIES], crop=crop); json.dump(info, open(out + '.json', 'w'))
    print('ROOM', name, v or '', 'build', round(b, 1), 'all', round(time.time() - t, 1), flush=True); return info
if __name__ == '__main__':
    a = [q for q in sys.argv[1:] if '=' not in q]; v = {q.split('=')[0]: (int(q.split('=')[1]) if q.split('=')[1].isdigit() else q.split('=')[1]) for q in sys.argv[1:] if '=' in q}; k = float(a[1]) if len(a) > 1 else .5; o = f'{T.HERE}/out/room-{a[0]}'; shoot(a[0], v, k, int(a[2]) if len(a) > 2 else 32); t = time.time(); S = DV.Shot(o, k); full, L = S.stack(); DV.save(o + '.png', full)
    from PIL import Image; ims = [Image.fromarray((im * 255).astype('uint8')).resize((640, 360)) for _, im in L]; st = Image.new('RGB', (640 * 3, 360 * ((len(ims) + 2) // 3))); [st.paste(im, (640 * (i % 3), 360 * (i // 3))) for i, im in enumerate(ims)]; st.save(o + '-lights.png'); print('circuits', [n for n, _ in L], 'develop', round(time.time() - t, 1))
