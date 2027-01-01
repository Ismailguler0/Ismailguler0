import numpy as np, cv2, math
from PIL import Image, ImageDraw, ImageFont
FD = '/home/user/esik-araclar/fontlar/node_modules/@expo-google-fonts/'
LORA = FD + 'lora/400Regular/Lora_400Regular.ttf'; LORAB = FD + 'lora/700Bold/Lora_700Bold.ttf'
POP = FD + 'poppins/700Bold/Poppins_700Bold.ttf'; COINY = '/home/user/esik-araclar/fontlar/gf/Coiny.ttf'

def vnoise(h, w, scale, seed):
    rng = np.random.default_rng(seed)
    small = rng.random((max(2, int(h / scale) + 2), max(2, int(w / scale) + 2))).astype(np.float32)
    return cv2.resize(small, (w, h), interpolation=cv2.INTER_CUBIC)

def fbm(h, w, scale, seed, oct=3):
    n = np.zeros((h, w), np.float32); a = 1; t = 0
    for i in range(oct):
        n += a * vnoise(h, w, scale / 2 ** i, seed + i); t += a; a *= .5
    return n / t

def text_mask(W, H, lines):
    """lines: [(metin, font_yolu, boyut, (cx, cy), harf_arası)] -> float maske"""
    im = Image.new('L', (W, H), 0); d = ImageDraw.Draw(im)
    for txt, fp, size, (cx, cy), sp in lines:
        f = ImageFont.truetype(fp, size)
        ws = [d.textlength(ch, font=f) for ch in txt]; tw = sum(ws) + sp * (len(txt) - 1)
        x = cx - tw / 2
        for ch, w in zip(txt, ws):
            d.text((x, cy), ch, font=f, fill=255, anchor='lm'); x += w + sp
    return np.asarray(im).astype(np.float32) / 255

def text_width(txt, fp, size, sp=0):
    f = ImageFont.truetype(fp, size); d = ImageDraw.Draw(Image.new('L', (10, 10)))
    return sum(d.textlength(ch, font=f) for ch in txt) + sp * (len(txt) - 1)
