import sys, time, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from people2 import *; from stage import *; import finish as F, traceback
def lights():
    world((.10, .13, .17), .5); light('AREA', (-2.2, -3.2, 2.6), (0, 0, 1.25), 95, (1, .80, .56), .9); light('AREA', (2.0, 1.6, 2.2), (0, 0, 1.3), 230, (.30, .74, .84), 1.0); light('AREA', (-1.6, 1.8, 2.6), (0, 0, 1.5), 34, (1, .8, .62), .8); light('AREA', (2.6, -3.4, 1.4), (0, 0, 1.1), 16, (.6, .72, .95), 2)
def shoot(name, big=False, face=True):
    t = time.time(); fresh(); p = CAST[name](); lights(); hz = p.at([p.J('head____head')], 'head')[0] * .1; o = f'{HERE}/out/{name}'
    k = 1 if big else .75 if '--mid' in sys.argv else .36
    camera((0, -8, 1.02), (0, 0, 1.02), 132, ortho=None); render(o + '.exr', int(1000 * k), int(2000 * k) if big else int(2000 * k), 96 if big else 20)
    if face: camera((hz[0], -3.2, hz[1] + .03), (hz[0], 0, hz[1] - .035), 158 if big else 158); render(o + '-face.exr', int(1080 * (1 if big else .4)), int(1200 * (1 if big else .4)), 128 if big else 24)
    for e in ['', '-face'] if face else ['']:
        img, a = F.finish(o + e + '.exr', width=2 if big else 1); F.save(o + e + '.png', img, a)
    print('SHOT', name, round(time.time() - t, 1), 'height', round(p.rest[:13380][:, 1].max() / 10, 2), flush=True)
if __name__ == '__main__':
    big = '--big' in sys.argv
    for n in [a for a in sys.argv[1:] if a[0] != '-']:
        try: shoot(n, big, '--noface' not in sys.argv)
        except Exception: print('FAILED', n); traceback.print_exc(limit=-3)
