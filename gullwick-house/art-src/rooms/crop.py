"""A close look at part of a room at full size: crop.py ROOM x y w h [samples] [key=value]. Leaves crop-ROOM.png."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from roomshot import *
a = [q for q in sys.argv[1:] if '=' not in q]; v = {q.split('=')[0]: (int(q.split('=')[1]) if q.split('=')[1].isdigit() else q.split('=')[1]) for q in sys.argv[1:] if '=' in q}; o = f'{T.HERE}/out/crop-{a[0]}'; shoot(a[0], v, 1, int(a[5]) if len(a) > 5 else 40, o, tuple(map(int, a[1:5]))); S = DV.Shot(o, 1); f, L = S.stack(); DV.save(o + '.png', f)
