import sys; sys.path.insert(0, '.')
import numpy as np, scenes as S
from common import *
import common; common.BARS = 0
from PIL import Image, ImageDraw
img = S.eye_frame(6.5, 1.85, True)
img = add_glow(img, gauss(540, 800, 70), C(255, 170, 80), 0.35)                 # bakan göze dikkat
fr = post(img, 3)
im = Image.fromarray((np.clip(fr, 0, 1) * 255).astype(np.uint8)); d = ImageDraw.Draw(im)
F1 = font('poppins/700Bold/Poppins_700Bold.ttf', 120); F2 = font('poppins/700Bold/Poppins_700Bold.ttf', 84)
F3 = font('poppins/500Medium/Poppins_500Medium.ttf', 44); F4 = font('lora/400Regular/Lora_400Regular.ttf', 52)
def ct(y, s, f, fill, sw=6):
    d.text((540, y), s, font=f, fill=fill, anchor='mm', stroke_width=sw, stroke_fill=(8, 6, 6))
ct(230, "SAKIN", F1, (246, 240, 230)); ct(340, "MARTIYA SİMİT ATMA", F2, (232, 160, 80))
ct(1600, "Eski denizciler bunu bilirdi…", F3, (246, 240, 230), 5)
ct(1710, "E Ş İ K", F4, (246, 228, 196), 3)
for p in ('/home/user/Ismailguler0/kapak_marti.jpg', '/tmp/claude-0/-home-user-Ismailguler0/7f5cfe57-830c-5aca-8aff-9dfb95ecb1bc/scratchpad/kapak_marti.jpg'):
    im.convert('RGB').save(p, quality=92)
print('ok')
