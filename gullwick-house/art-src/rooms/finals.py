"""Final pictures. python finals.py render ROOM [samples] | variants ROOM [samples] | sheet ROOM | save ROOM
   Every variation is only photographed where it differs, laid into the full picture before finishing, and saved as a soft-edged cut-out."""
import sys, os, json, time, copy; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, develop as DV
OUT_ = os.path.join(os.environ.get('GULLWICK_ART', os.path.join(os.path.expanduser('~'), 'gullwick-art')), 'out', 'fin'); WEB = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'img', 'rooms'); os.makedirs(OUT_, exist_ok=True)
N = lambda box, a, b: {f'n{n}': (dict(n=n), [box]) for n in range(a, b + 1) if n != 5}
SPEC = dict(
    hall={**N([560, 0, 370, 210], 3, 8), 'gone': (dict(gone=1), [[1080, 240, 130, 90]]), 'ground': (dict(level='ground'), [[250, 610, 1260, 280]]), 'out': (dict(level='out'), [[250, 610, 1260, 280]])},
    gallery={'prised': (dict(mark='prised'), [[640, 290, 360, 260]]), 'clean': (dict(mark='clean'), [[640, 290, 360, 260]])},
    kitchen={**N([80, 240, 330, 90], 4, 9), 'gone': (dict(gone=1), [[1225, 290, 270, 150]]), **{s: (dict(state=s), [[520, 500, 260, 150], [330, 640, 1000, 260]]) for s in ('empty', 'pair', 'unclear', 'passed')}, 'sink': (dict(open='sink'), [[985, 400, 275, 280]])},
    library={**N([590, 85, 350, 235], 3, 8), 'gone': (dict(gone=1), [[940, 500, 130, 190]]), **{s: (dict(state=s), [[1000, 440, 170, 140]]) for s in ('empty', 'pair', 'unclear', 'passed')}},
    study={**N([460, 380, 135, 200], 3, 8), 'gone': (dict(gone=1), [[1180, 230, 80, 90]]), 'cabinet': (dict(open='cabinet'), [[1270, 310, 290, 380]]), 'desk': (dict(open='desk'), [[760, 540, 300, 150]])},
    attic={**N([1390, 340, 210, 410], 3, 7), 'gone': (dict(gone=1), [[270, 480, 110, 70]]), **{s: (dict(state=s), [[990, 430, 450, 235]] + ([[740, 665, 330, 235]] if s == 'passed' else [])) for s in ('empty', 'pair', 'unclear', 'passed')}, 'trunk': (dict(open='trunk'), [[1050, 480, 420, 410]])},
    conservatory={**N([100, 290, 400, 150], 3, 7), **{s: (dict(state=s), [[1040, 440, 560, 330]] + ([[840, 700, 560, 200]] if s == 'passed' else [])) for s in ('empty', 'pair', 'unclear', 'passed')}},
    boathouse={**N([1170, 530, 430, 340], 2, 6), 'gone': (dict(gone=1), [[270, 140, 120, 520]]), **{s: (dict(state=s), [[1000, 380, 240, 390]] + ([[380, 700, 800, 200]] if s in ('empty', 'passed') else [])) for s in ('empty', 'pair', 'unclear', 'passed')}},
    title={})
SPEC['conservatory'] = {k: v for k, v in SPEC['conservatory'].items()}
def job(room, tag, v, crop, samples):
    import roomshot as R; R.shoot(room, v, 1, samples, f'{OUT_}/{room}-{tag}', crop and tuple(crop))
def lay(S, C, box, m=3):
    """A window on the big picture round this crop, with the crop laid in."""
    k = S.px; x0, y0 = int(round(box[0] * k)), int(round(box[1] * k)); h, w = C.z.shape; p = int(130 * k); X0, Y0, X1, Y1 = max(0, x0 - p), max(0, y0 - p), min(S.W, x0 + w + p), min(S.H, y0 + h + p); T = copy.copy(S); a, b = y0 - Y0, x0 - X0; T.g = {}
    x_in = lambda e: m if e else 0; l, t, r, d = x_in(x0 > 0), x_in(y0 > 0), x_in(x0 + w < S.W), x_in(y0 + h < S.H)
    def put(big, small): q = big[Y0:Y1, X0:X1].copy(); q[a + t:a + h - d, b + l:b + w - r] = small[t:h - d, l:w - r]; return q
    for g in S.g: T.g[g] = put(S.g[g], C.g[g]) if g in C.g else S.g[g][Y0:Y1, X0:X1].copy()
    for n in ('alb', 'nor', 'dif', 'zz', 'ink'): setattr(T, n, put(getattr(S, n), getattr(C, n)))
    T.emit = put(S.emit, C.emit) if S.emit is not None else None; T.z = T.zz; T.H, T.W = T.zz.shape; T.o = (X0 / k, Y0 / k); T.yy = np.mgrid[0:T.H, 0:T.W][0].astype(np.float32); T.gx, T.gy = S.gx[Y0:Y1, X0:X1], S.gy[Y0:Y1, X0:X1]; return T, (a, b, h, w)
def variants(room, tags=None, S=None):
    S = S or DV.Shot(f'{OUT_}/{room}', 1); plain = {}
    for tag, (v, boxes) in SPEC[room].items():
        if tags and tag not in tags: continue
        for i, box in enumerate(boxes):
            o = f'{OUT_}/{room}-{tag}-{i}'
            if not os.path.exists(o + '.exr'): continue
            C = DV.Shot(o, 1); T, (a, b, h, w) = lay(S, C, box); f, L = T.stack(S.info['groups']); yield tag, i, box, (a, b, h, w), f, L
def feather(h, w, box, k, r=14):
    a = np.ones((h, w), np.float32); t = np.clip((np.arange(max(h, w)) - 4) / r, 0, 1); t = t * t * (3 - 2 * t)
    if box[0] > 0: a *= t[:w][None]
    if box[1] > 0: a *= t[:h][:, None]
    if (box[0] + box[2]) < 1600: a *= t[:w][::-1][None]
    if (box[1] + box[3]) < 900: a *= t[:h][::-1][:, None]
    return a
def changed(d, lo=.02):
    """Where a cut-out really differs from the plain room. The rest is left clear, so that two cut-outs can share a corner."""
    import cv2
    m = (cv2.GaussianBlur(d.astype(np.float32), (0, 0), 2) > lo).astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3))); return np.clip(cv2.GaussianBlur(cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (19, 19))).astype(np.float32), (0, 0), 3), 0, 1)
rd = lambda P: [[int(round(v)) for v in p] for p in P]
def manifest():
    """js/rooms.js: what pictures there are and where the cut-outs go."""
    M = {r: json.load(open(f'{OUT_}/{r}-man.json')) for r in SPEC if os.path.exists(f'{OUT_}/{r}-man.json')}; open(os.path.join(WEB, '..', '..', 'js', 'rooms.js'), 'w').write('/* The room pictures. Written by art-src/rooms/finals.py, so change them there. */\nwindow.ROOM_PICS = {\n' + ',\n'.join('  ' + r + ': ' + json.dumps(m, separators=(',', ':')) for r, m in M.items()) + '\n};\n'); print('MANIFEST', list(M))
def save(room, q=82):
    from PIL import Image
    os.makedirs(WEB, exist_ok=True); S = DV.Shot(f'{OUT_}/{room}', 1); full, L = S.stack(); man = dict(layers=[n for n, _ in L], cuts={}, sky=[rd(P) for P in S.info['skies']], shaft=[[rd(P), [round(v, 2) for v in c], g] for P, c, a, g in S.info['shafts']]); W = lambda n: f'{WEB}/{n}.webp'; D_ = dict(L)
    for n, im in L: DV.save(W(f'{room}-{n}'), im, quality=q + 4 if n == 'base' else q)
    Image.fromarray((full * 255 + .5).astype(np.uint8)).resize((480, 270), Image.LANCZOS).save(W(f'{room}-small'), quality=80, method=6)
    for tag, i, box, (a, b, h, w), f, V in variants(room, None, S):
        x0, y0 = int(round(box[0] * S.px)), int(round(box[1] * S.px)); al = feather(h, w, box, S.px); got = []; strip = []; mask = []
        for n, im in V:
            c = im[a:a + h, b:b + w]
            if (room, tag, n) == ('kitchen', 'n9', 'lamp'): x = np.arange(w) / S.px + box[0]; c = np.clip(c * (1 + 1.3 * np.clip((x - 319) / 4, 0, 1) * np.clip((348 - x) / 4, 0, 1))[None, :, None], 0, 1)   # the ninth jar stands in the shade of the hood
            raw = np.abs(c - D_[n][y0:y0 + h, x0:x0 + w]).max(-1); d = raw * al
            if n != 'base' and np.percentile(d, 99.7) < .035: continue
            strip.append(c); got.append(n); mask.append(al * changed(raw))
        if strip: DV.save(W(f'{room}-{tag}-{i}'), np.concatenate(strip), np.concatenate(mask), quality=q)   # one file for each cut-out: its layers, one under another
        man['cuts'].setdefault(tag, []).append([[round(x0 / S.px, 2), round(y0 / S.px, 2), round(w / S.px, 2), round(h / S.px, 2)], got])
    json.dump(man, open(f'{OUT_}/{room}-man.json', 'w')); print('SAVED', room, {k: [g for _, g in c] for k, c in man['cuts'].items()}, flush=True)
def sheet(room, tags=None, k=1.0, cols=3):
    from PIL import Image, ImageDraw
    P = [(tag + str(i), f[a:a + h, b:b + w]) for tag, i, box, (a, b, h, w), f, L in variants(room, tags)]; W = max(p.shape[1] for _, p in P); rows = []; H = max(p.shape[0] for _, p in P) + 20; cols = min(cols, len(P)); im = Image.new('RGB', (W * cols, H * -(-len(P) // cols))); d = ImageDraw.Draw(im)
    for j, (n, p) in enumerate(P): x, y = W * (j % cols), H * (j // cols); im.paste(Image.fromarray((p * 255).astype(np.uint8)), (x, y + 20)); d.text((x + 4, y + 4), n, (255, 255, 0))
    im.save(f'{OUT_}/{room}-sheet.png'); print(im.size)
if __name__ == '__main__':
    a = sys.argv[1:] + ['']; what, room = a[:2]; smp = int(a[2]) if len(a) > 2 and a[2].isdigit() else 64; tags = [t for t in a[2:] if t and not t.isdigit()]
    if what == 'render': import roomshot as R; R.shoot(room, {}, 1, smp, f'{OUT_}/{room}')
    if what == 'variants':
        for t, (v, boxes) in SPEC[room].items():
            if not tags or t in tags: [job(room, f'{t}-{i}', v, b, smp) for i, b in enumerate(boxes)]
    if what == 'sheet': sheet(room, tags)
    if what == 'save': save(room)
    if what == 'manifest': manifest()
