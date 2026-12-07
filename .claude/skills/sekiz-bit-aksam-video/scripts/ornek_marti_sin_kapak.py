import sys; sys.path.insert(0, '.')
import numpy as np, scenes as S
from common import *
import common; common.BARS = 0
from PIL import Image, ImageDraw
img = S.eye_frame(6.5, 1.85, True)
img = add_glow(img, gauss(540, 800, 70), C(255, 170, 80), 0.35)                 # bakan göze dikkat
fr = post(img, 3)
im = Image.fromarray((np.clip(fr, 0, 1) * 255).astype(np.uint8)); d = ImageDraw.Draw(im)
def fit(rel, txt, maxw, start):
    sz = start
    while font(rel, sz).getlength(txt) > maxw:
        sz -= 2
    return font(rel, sz)
B = 'poppins/700Bold/Poppins_700Bold.ttf'
F1 = font(B, 180); F2 = fit(B, "MARTIYA SİMİT ATMA", 1000, 130)
F3 = fit('poppins/500Medium/Poppins_500Medium.ttf', "Eski denizciler bunu bilirdi…", 940, 64); F4 = font('lora/400Regular/Lora_400Regular.ttf', 60)
def ct(y, s, f, fill, sw=7):
    d.text((540, y), s, font=f, fill=fill, anchor='mm', stroke_width=sw, stroke_fill=(8, 6, 6))
ct(400, "SAKIN", F1, (246, 240, 230), 9); ct(548, "MARTIYA SİMİT ATMA", F2, (232, 160, 80), 8)
ct(1400, "Eski denizciler bunu bilirdi…", F3, (246, 240, 230), 6)
# EŞİK imzası: videodaki gibi Lora 92, harf aralıklı, altında amber çizgi; arkasında yumuşak gölge
FS = font('lora/400Regular/Lora_400Regular.ttf', 104)
sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); ds = ImageDraw.Draw(sh)
ds.ellipse([300, 1440, 780, 1680], fill=(0, 0, 0, 150))
from PIL import ImageFilter
im = Image.alpha_composite(im.convert('RGBA'), sh.filter(ImageFilter.GaussianBlur(40))); d = ImageDraw.Draw(im)
txt = "EŞİK"; sp = 38
ws = [FS.getlength(ch) for ch in txt]; x = 540 - (sum(ws) + sp * (len(txt) - 1)) / 2
for ch, w in zip(txt, ws):
    d.text((x, 1545), ch, font=FS, fill=(250, 234, 204), anchor='lm', stroke_width=3, stroke_fill=(8, 6, 6)); x += w + sp
d.rectangle([540 - 100, 1630, 540 + 100, 1637], fill=(232, 160, 80))
for p in ('/home/user/Ismailguler0/kapak_marti.jpg', '/tmp/claude-0/-home-user-Ismailguler0/7f5cfe57-830c-5aca-8aff-9dfb95ecb1bc/scratchpad/kapak_marti.jpg'):
    im.convert('RGB').save(p, quality=92)
print('ok')
