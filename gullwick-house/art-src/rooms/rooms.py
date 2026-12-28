"""The eight rooms and the title. Each takes v: n (how many of the counted thing), gone (is the tool missing), mark (how the case was opened),
   state (what the room says about nine o'clock), level (where the tracks go), open (a door or drawer you have opened)."""
from things import *
def V(**k): return {**dict(n=5, gone=False, mark='picked', state='occupied', level='up', open=''), **k}
def gallery(v):
    """Music Room. Plum and brass. Showpiece: the glass case under a sunburst lamp, and the grand piano."""
    world((.05, .09, .12), .55); tile = T.fans('plum', (74, 28, 60), (206, 146, 78), r=128, seed=2, shade=.2); wd = wood((.055, .022, .012), 'z', .34); wx = wood((.06, .024, .012), 'x', .34); b = brass(.28)
    old = oldwall(T.wall('plumold', tile, 1.45, seed=2, damp=((3.3, 1.5, 1.5), (-3.3, .9, 1.1), (.75, .5, .8)), peel=((3.35, 3.35, 1.0, .9), (-3.62, 1.62, .5, .55), (.62, 1.38, .34, .3)), soot=((.12, 2.75, .7), (-3.12, 2.6, .5)), ghost=((2.35, 2.5, .5, .72),), cracks=5, grime=.42)); fl = floorboards((.10, .046, .022), .16, .18, 1, wet=.85); [q for q in fl.node_tree.nodes if q.type == 'MAPPING'][0].inputs['Rotation'].default_value = (0, 0, math.pi / 2)
    shell(old, fl, side=paper(tile, .8, rep=(.62, .62), tint=(.7, .7, .68))); wainscot(wd); rail(0, SKIRT, wx); rail(1.12, DADO, b); panels(.32, .68, np.arange(-3.6, 3.9, .72), .6, wx, m=.05)
    red = cloth((.23, .012, .022), 'velvet'); wb = window(-1.62, .42, 1.36, 3.1, paint((.05, .10, .10), .35), T.sky('sky', seed=3), 4, 6, bright=1.5, sill=wx)
    with spot('curtain'): curtain(-2.72, -2.02, .02, 3.85, red, -.2, 6, .06, (.62, .36), -1, tie=b, seed=1)
    with spot('curtain2'): curtain(-1.22, -.52, .02, 3.85, red, -.2, 6, .06, (.62, .36), 1, tie=b, seed=2)
    curtain(-2.78, -.46, 3.42, 3.95, red, -.27, 15, .035, None, 1, 8, seed=3); box(-1.62, -.24, 3.92, 2.5, .3, .1, b, .02); moonlight(wb, 95, (.34, .70, .88), (-.6, -4.2, 0), shaft=.55, land=[(-1.9, -3.2, 0), (.5, -4.4, 0)], bolt_=13)
    column(-3.72, -.28); column(3.74, -.28); column(1.02, -.12, r=.13)
    with spot('horn'): gramophone(-3.02, -.62)
    for i in range(7): box(-2.52 + .012 * (i % 3), -.42 + .035 * i * .4, .31 * 0 + .0 + .012 * i, .31, .31, .010, paint(((.10, .05, .03), (.03, .06, .07), (.16, .12, .06))[i % 3], .7), .002, 5 * i)
    with spot('case'): case(.12, -.56, v['mark'])
    with lit('lamp'):
        light('SPOT', (.12, -1.5, 4.3), (.12, -.55, 1.0), 900, (1, .74, .42), .12, 30, blend=.7); shaft([(-.06, -.9, 4.4), (.30, -.9, 4.4), (.92, -.6, .9), (-.68, -.6, .9)])
        with spot('sun'): sunburst(.12, 2.55, .62, b, n=19); sconce(.12, 2.46, power=36, k=.9)
        light('AREA', (3.2, -4.5, 3.4), (1.8, -1, .8), 45, (1, .62, .32), 1.2)
    with lit('buzz'): sconce(-3.12, 2.35, power=32, k=.8)
    fills(110, 60); [hollow(rect(q, 1.35, 1.22, 2.6), rect(q, 1.372, 1.176, 2.556), -.008, .016, b, .003) for q in (1.65, 3.02)]; gilt = worn('gilt', (.6, .37, .12), .36, .9)
    with spot('sea'):
        framed(1.65, 2.55, .82, .62, paper(T.oil('pic1', T.Image.open(T.sky('sea1', 900, 700, 8, .42)).convert('RGB')), .5), gilt, .08); rod([(1.65, -.02, 2.98), (1.65, -.16, 3.04), (1.65, -.26, 2.98)], .01, b, 8, 12); turn(1.52, -.27, 2.96, [(0, 0), (.022, 0), (.022, .26), (0, .26)], b, 14, axis='x')
    with lit('lamp'): light('SPOT', (1.65, -.7, 3.4), (1.65, 0, 2.4), 24, (1, .76, .46), .1, 60)
    with spot('painting'):
        with group((3.02, 0, 2.46), 0, 0) as e: e.rotation_euler = (0, math.radians(3.2), 0); framed(0, 0, .78, 1.04, paper(T.portrait('first', 'lady-face', shape=.75), .5, tint=(.86, .8, .7)), gilt, .1)
    with lit('lamp'): light('SPOT', (2.75, -.9, 3.6), (3.02, 0, 2.5), 11, (1, .72, .42), .1, 55)
    with spot('piano'): piano_('candle')
    with spot('metronome'): metronome(2.02, -1.30, 1.02)
    stool(1.36, -2.42, .5); pages(1.05, -2.6, .4, 5, 3); pages(2.0, -3.3, .35, 3, 5)
    with spot('rope'): stanchion(-.62, -2.0); stanchion(.88, -2.0); swag((-.62, -2.0, .88), (.88, -2.0, .88), .26, cloth((.3, .015, .03), 'velvet'), .024)
    with spot('cello'):
        with group((1.34, -.44, 0), 0, 0, 1.16): cello(0, 0, -8, 9)
    with spot('harp'): harp(-3.42, -2.0, 1.72, 16)
    palm(-3.75, -1.25, 0, 1.45, 11, 3, pot=b, c=(.05, .09, .035))
    with spot('bucket'): bucket(.62, -1.06, 0, .12, .2)
    puddle(.62, -1.15, .3, .16, 4); puddle(-1.4, -1.0, .5, .22, 2); rubble(3.2, -.35, .3, 20, 2); rubble(-3.4, -.25, .2, 12, 5)
    cobweb(-3.52, -.25, 3.76, .8, seed=1); cobweb(1.16, -.1, 3.76, .6, seed=2); cobweb(3.55, -.2, 3.76, .7, True, seed=3); cobweb(1.26, -.09, 2.24, .22, flipz=False, seed=2); cobweb(-.46, -.35, 0.9, .3, seed=4); strand((3.4, -.06, 1.95), (3.6, -.3, 1.4)); strand((-3.0, -.15, 2.3), (-3.5, -.35, 2.5), .1)
    weather(.5, .4)
def piano_(circuit):
    piano(2.15, -1.75, -52, circuit)
ROOMS = dict(gallery=gallery)
import things
ROOMS['hall'] = things.hall
ROOMS['kitchen'] = things.kitchen
ROOMS['library'] = things.library
ROOMS['study'] = things.study
ROOMS['attic'] = things.attic
ROOMS['conservatory'] = things.conservatory
ROOMS['boathouse'] = things.boathouse
ROOMS['title'] = things.title
