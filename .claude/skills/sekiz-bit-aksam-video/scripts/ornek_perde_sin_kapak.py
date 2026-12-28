import sys; sys.path.insert(0,'.')
import numpy as np, scenes as S
from common import *
import common; common.BARS = 0
from PIL import Image, ImageDraw
img = S.scene(35.3)
fr = post(img, 3)
fr[:118] = fr[118:119]*0; 
im = Image.fromarray((np.clip(fr,0,1)*255).astype(np.uint8)); d = ImageDraw.Draw(im)
# kapakta siyah bant yok: üst/alt bantları sahneyle doldur
src = Image.fromarray((np.clip(post(img,3),0,1)*255).astype(np.uint8))
F1 = font('poppins/700Bold/Poppins_700Bold.ttf', 92); F2 = font('lora/400Regular/Lora_400Regular.ttf', 52)
F3 = font('poppins/500Medium/Poppins_500Medium.ttf', 40)
def ct(y, s, f, fill, sw=6):
    d.text((540, y), s, font=f, fill=fill, anchor='mm', stroke_width=sw, stroke_fill=(8, 6, 6))
ct(250, "EL İZİ", F1, (246, 240, 230)); ct(355, "CAMIN İÇİNDEYDİ", F1, (232, 160, 80))
ct(1660, "SAKIN PERDEYİ AÇMA · BÖLÜM 1", F3, (246, 240, 230), 4)
ct(1730, "E Ş İ K", F2, (246, 228, 196), 3)
im.convert('RGB').save('/home/user/Ismailguler0/kapak_perde_1.jpg', quality=92)
im.convert('RGB').save('/tmp/claude-0/-home-user-Ismailguler0/7f5cfe57-830c-5aca-8aff-9dfb95ecb1bc/scratchpad/kapak_perde_1.jpg', quality=92)
print('ok')
