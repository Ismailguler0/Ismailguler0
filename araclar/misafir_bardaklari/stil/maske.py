import numpy as np, glob, os
from PIL import Image
def load(d='parts_png'):
    M = {}
    for f in sorted(glob.glob(f'{d}/*.png')):
        k = os.path.basename(f)[3:-4]
        M[k] = np.asarray(Image.open(f).convert('RGBA'))[..., 3].astype(np.float32) / 255.0
    return M
