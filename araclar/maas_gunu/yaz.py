# Kullanım: python yaz.py klasor t1 t2 ...   (ya da "hepsi")
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sahne import frame_svg, DUR, FPS
d = sys.argv[1]; os.makedirs(d, exist_ok=True)
ts = [i / FPS for i in range(int(DUR * FPS))] if sys.argv[2] == 'hepsi' else [float(x) for x in sys.argv[2:]]
for i, t in enumerate(ts):
    open(os.path.join(d, f'f_{i:04d}.svg'), 'w').write(frame_svg(t))
print(len(ts))
