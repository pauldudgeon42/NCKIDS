import sys, os
from PIL import Image
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/out/'; n = sys.argv[2:]; ims = [Image.open(H + x + '.png').convert('RGBA') for x in n]; h = max(i.height for i in ims); W = sum(i.width for i in ims); S = Image.new('RGB', (W, h), (38, 58, 62)); x = 0
for i in ims: S.paste(i, (x, 0), i); x += i.width
S.save(H + sys.argv[1] + '.png'); print(S.size)
