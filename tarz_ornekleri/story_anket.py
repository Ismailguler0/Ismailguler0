"""Story anket görselleri: Aura Bölüm 4 vs Paranormal korku. Üst üste ve yan yana iki düzen (1080x1920)."""
import importlib.util, math, sys
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, '/home/user/Ismailguler0/.claude/skills/sekiz-bit-aksam-video/scripts')
from ymotor import CW, CH, BAY, set_palette, pal8, glow, vgrad

sp = importlib.util.spec_from_file_location('a4', '/home/user/esik-araclar/aura/aura4.py')
A4 = importlib.util.module_from_spec(sp); sp.loader.exec_module(A4)
A4.CAPS[:] = []
FD = '/home/user/esik-araclar/fontlar/node_modules/@expo-google-fonts/'
PIX = FD + 'pixelify-sans/700Bold/PixelifySans_700Bold.ttf'
POP = FD + 'poppins/700Bold/Poppins_700Bold.ttf'
CIN = FD + 'cinzel/700Bold/Cinzel_700Bold.ttf'
OUT = sys.argv[1]


def paranormal():
    """8-bit terk edilmiş ev, pencerede bembeyaz gözlü uzun siluet, sis."""
    img = np.zeros((CH, CW, 3), np.uint8)
    vgrad(img, [(6, 4, 12), (16, 10, 26), (30, 18, 40), (50, 24, 50)], 0, 240)
    rng = np.random.default_rng(3)
    for _ in range(50):
        img[int(rng.uniform(0, 160)), int(rng.uniform(0, CW))] = (150, 150, 170)
    cv2.circle(img, (140, 50), 14, (210, 214, 222), -1)
    cv2.ellipse(img, (128, 54), (30, 5), 0, 0, 360, (30, 18, 40), -1)
    img[240:] = (14, 10, 16)
    cv2.fillPoly(img, [np.array([(30, 240), (30, 150), (90, 104), (150, 150), (150, 240)])], (24, 18, 26))   # ev
    cv2.fillPoly(img, [np.array([(22, 152), (90, 98), (158, 152)])], (16, 12, 18))
    cv2.rectangle(img, (110, 112), (122, 140), (20, 14, 20), -1)                                            # baca
    for (x, y) in ((46, 172), (114, 172)):                                                                  # karanlık camlar
        cv2.rectangle(img, (x, y), (x + 18, y + 22), (10, 8, 12), -1)
        cv2.line(img, (x, y + 11), (x + 18, y + 11), (30, 22, 30), 1); cv2.line(img, (x + 9, y), (x + 9, y + 22), (30, 22, 30), 1)
    cv2.rectangle(img, (80, 122), (100, 146), (120, 20, 26), -1)                                            # kırmızı ışıklı pencere
    glow(img, 90, 134, 30, (226, 52, 44), 0.35)
    cv2.ellipse(img, (90, 132), (5, 6), 0, 0, 360, (10, 6, 10), -1)                                         # siluet
    cv2.rectangle(img, (85, 136), (95, 146), (10, 6, 10), -1)
    img[131, 88] = (255, 255, 255); img[131, 92] = (255, 255, 255)                                          # gözler
    cv2.rectangle(img, (82, 200), (98, 240), (8, 6, 10), -1)                                                # aralık kapı
    cv2.line(img, (98, 200), (104, 240), (60, 20, 24), 1)
    cv2.line(img, (170, 240), (164, 150), (20, 14, 20), 3)                                                  # kuru ağaç
    for a, l in ((-2.2, 22), (-1.0, 18), (-2.8, 14), (-0.6, 12)):
        cv2.line(img, (166, 170), (int(166 + math.cos(a) * l), int(170 + math.sin(a) * l)), (20, 14, 20), 2)
    m = (np.arange(CH)[:, None] > 210) & (BAY < 0.25 + 0.2 * np.sin(np.arange(CW)[None, :] / 9))           # sis
    img[m] = (img[m] * 0.4 + np.array((110, 106, 120)) * 0.6).astype(np.uint8)
    return cv2.resize(img, (1080, 1920), interpolation=cv2.INTER_NEAREST)


def label(im, txt, cx, y, size, col, font=PIX, stroke=8):
    d = ImageDraw.Draw(im); f = ImageFont.truetype(font, size); w = f.getlength(txt)
    gl = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(gl).text((cx - w / 2, y), txt, font=f, fill=col + (255,))
    gl = gl.filter(ImageFilter.GaussianBlur(18)); im.alpha_composite(gl)
    d.text((cx - w / 2, y), txt, font=f, fill=col + (255,), stroke_width=stroke, stroke_fill=(16, 10, 20, 255))


def panel(arr, w, h, focus_y=0.45):
    """1080x1920 kareden w x h kırp (odak dikeyde)."""
    H, W = arr.shape[:2]
    s = max(w / W, h / H); r = cv2.resize(arr, (int(W * s), int(H * s)), interpolation=cv2.INTER_NEAREST)
    y0 = int(min(max(0, r.shape[0] * focus_y - h / 2), r.shape[0] - h)); x0 = (r.shape[1] - w) // 2
    return r[y0:y0 + h, x0:x0 + w]


aura = A4.frame_at(2.6)                     # yakın çekim darağacı, "3" ve aura ışınları
para = paranormal()
BG = (12, 8, 16)

# ---------- 1) ÜST ÜSTE ----------
im = Image.new('RGBA', (1080, 1920), BG + (255,))
top = panel(aura, 1080, 740, 0.30); bot = panel(para, 1080, 740, 0.40)
im.paste(Image.fromarray(top), (0, 270)); im.paste(Image.fromarray(bot), (0, 1170))
d = ImageDraw.Draw(im)
d.rectangle([0, 1010, 1080, 1170], fill=BG + (255,))
label(im, "SIRADAKİ VİDEO HANGİSİ?", 540, 150, 76, (255, 236, 190), stroke=7)
label(im, "AURA BÖLÜM 4", 540, 890, 92, (255, 214, 60))
label(im, "PARANORMAL", 540, 1190, 92, (226, 52, 44))
label(im, "KORKU", 540, 1300, 70, (230, 230, 240), stroke=6)
label(im, "ANKETTEN SEÇ", 540, 1050, 56, (230, 230, 240), POP, 5)
im.convert('RGB').save(f'{OUT}/story_anket_ust_uste.jpg', quality=93)

# ---------- 2) YAN YANA (paranormal: sinematik tarz) ----------
import story_para_sin2
para = story_para_sin2.para_cinematic2()
im = Image.new('RGBA', (1080, 1920), BG + (255,))
left = panel(aura, 530, 1080, 0.32); right = panel(para, 530, 1080, 0.42)
im.paste(Image.fromarray(left), (0, 360)); im.paste(Image.fromarray(right), (550, 360))
d = ImageDraw.Draw(im)
d.rectangle([530, 360, 550, 1440], fill=(255, 236, 190, 255))
label(im, "SIRADAKİ VİDEO", 540, 130, 84, (250, 244, 232), POP, 5)
label(im, "HANGİSİ?", 540, 230, 84, (250, 244, 232), POP, 5)
label(im, "AURA", 265, 1180, 96, (255, 214, 60))
label(im, "BÖLÜM 4", 265, 1290, 64, (255, 214, 60), stroke=6)
label(im, "PARANORMAL", 815, 1196, 60, (232, 60, 50), CIN, 3)
label(im, "KORKU", 815, 1290, 66, (240, 230, 220), CIN, 3)
label(im, "VS", 540, 820, 110, (255, 236, 190), POP, 6)
label(im, "ANKETTEN SEÇ", 540, 1480, 60, (250, 244, 232), POP, 5)
im.convert('RGB').save(f'{OUT}/story_anket_yan_yana.jpg', quality=93)
print('tamam')
