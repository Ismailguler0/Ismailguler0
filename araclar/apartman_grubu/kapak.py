import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(1, '/home/user/esik-araclar/asansor/sin')
import numpy as np, scenes_ap as S
from common import *
import common; common.BARS = 0
from PIL import Image, ImageDraw
out = sys.argv[1]
img = S.viewer(S.FACE_IN[0], S.FACE_IN[1] + 120, 2.1, 540, 1180)                # kapı kamerası: parlayan gözler
img = img * (1 - 0.7 * ssa((700 - YY) / 380))[..., None]
im = Image.fromarray((np.clip(post(img, 3), 0, 1) * 255).astype(np.uint8)); d = ImageDraw.Draw(im)
B = 'poppins/700Bold/Poppins_700Bold.ttf'
F2 = font('lora/400Regular/Lora_400Regular.ttf', 52); F3 = font('poppins/500Medium/Poppins_500Medium.ttf', 40)
FC = font('poppins/600SemiBold/Poppins_600SemiBold.ttf', 46)
def ct(y, s, f, fill, sw=7):
    d.text((540, y), s, font=f, fill=fill, anchor='mm', stroke_width=sw, stroke_fill=(8, 6, 6))
def fit(txt, mx, w=780):
    sz = mx
    while font(B, sz).getlength(txt) > w: sz -= 2
    return font(B, sz)
ct(290, "GECE 03:07 · APARTMAN GRUBU", FC, (255, 80, 60), 4)
ct(395, "KAPIMDAKİ ADAM", fit("KAPIMDAKİ ADAM", 104), (246, 240, 230))
ct(515, "KİM?", fit("KİM?", 140), (232, 160, 80))
ct(1700, "APARTMAN GRUBU · BÖLÜM 1", F3, (246, 240, 230), 4)
ct(1770, "E Ş İ K", F2, (246, 228, 196), 3)
im.convert('RGB').save(out, quality=92)
print('ok')
