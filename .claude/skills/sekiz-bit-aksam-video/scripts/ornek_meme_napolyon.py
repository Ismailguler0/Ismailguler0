"""EŞİK – Meme formatı #1: "Napolyon bir daha ava çıkmaz 💀" (seslendirmesiz, ~15 sn, başa dönen döngü).
Format: üstte siyah alanda beyaz meme yazısı, ortada kare 8-bit sahne + altyazı (karakterin sözleri),
kilit anlarda siyah-beyaz, karlı 'dehşet bakışı' yakın planları. Napolyon tavşan olayı: anı, "anlatılır ki"."""
import math, sys, importlib.util
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, '/home/user/Ismailguler0/.claude/skills/sekiz-bit-aksam-video/scripts')
_sp = importlib.util.spec_from_file_location('eksi1m', '/home/user/esik-araclar/aura/eksi1.py')
E = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(E)
from ymotor import CW, CH, pal8, flash, shake, glow
I = int

DUR, FPS = 15.0, 30
R1, R2, R3 = 5.0, 7.6, 10.0                       # dehşet yakın planları (her biri ~0.7 sn)
OPEN, RELEASE, SIT, TURN, LEAP, FLEE, LOOP = 0.0, 1.6, 3.4, 5.7, 8.3, 10.8, 13.6
MUSIC = dict(style='yok')
CAPS = []
SFX = [(0.0, 'whoosh'), (RELEASE, 'flutter'), (R1, 'boom'), (R1 + 0.05, 'glare'), (TURN, 'wind'), (R2, 'boom'), (R2 + 0.05, 'glare'),
       (LEAP, 'crash'), (R3, 'farboom'), (R3 + 0.05, 'crash'), (FLEE, 'whoosh'), (LOOP, 'whoosh')]
WY0, WY1 = 66, 246                                # kare pencere (tuval satırları)
TOP = "Napolyon bir daha ava çıkmaz"
SUBS = [(OPEN, RELEASE, "Bugün tavşan avı var."), (RELEASE, SIT, "Salın tavşanları!"), (SIT, R1, "Hadi bakalım, kaçın..."),
        (TURN, R2, "...neden bana geliyorlar?"), (LEAP, R3, "ARABAYI HAZIRLAYIN!"), (FLEE, LOOP, "1807. Anlatılır ki gerçekten yaşandı."),
        (LOOP, DUR, "Bugün tavşan avı var.")]
FD = '/home/user/esik-araclar/fontlar/node_modules/@expo-google-fonts/poppins/'
F_TOP = ImageFont.truetype(FD + '500Medium/Poppins_500Medium.ttf', 58)
F_SUB = ImageFont.truetype(FD + '700Bold/Poppins_700Bold.ttf', 50)
_emo = ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf', 109)
_ei = Image.new('RGBA', (136, 128), (0, 0, 0, 0)); ImageDraw.Draw(_ei).text((0, 0), "💀", font=_emo, embedded_color=True)
SKULL = _ei.crop(_ei.getbbox()).resize((62, 62), Image.LANCZOS)
RAB = E._RAB


def scene(t):
    img = np.zeros((CH, CW, 3), np.uint8); E.meadow(img, t)
    if t < RELEASE or t >= LOOP:
        E.big_nap(img, 56, 212, 1.0, t); E.crate(img, 140, 212, 46, 34); return img
    if t < SIT:
        u = t - RELEASE
        E.big_nap(img, 56, 212, 1.0, t); E.crate(img, 150, 216, 40, 30, min(1.0, u / 0.3))
        for k, (rx, ry) in enumerate(RAB):
            p = min(1.0, max(0.0, (u - 0.2 - k * 0.1) / 0.5))
            if p > 0:
                E.big_rabbit(img, I(150 + (rx - 150) * p), I(196 + (ry - 196) * p), 1.25, t, k)
        return img
    if t < TURN:                                                                          # tavşanlar oturuyor, Napolyon gururlu
        E.big_nap(img, 56, 212, 1.0, t); E.crate(img, 150, 216, 40, 30, 1.0)
        for k, (rx, ry) in enumerate(RAB):
            E.big_rabbit(img, rx, ry, 1.25, t, k, hop=False, d=1)
        return img
    if t < LEAP:                                                                          # hepsi dönüp Napolyon'a geliyor
        u = t - TURN
        hy = E.big_nap(img, 56, 212, 1.0, t, scared=u > 0.5)
        for k, (rx, ry) in enumerate(RAB):
            E.big_rabbit(img, I(rx - u * 12), ry, 1.25, t * 1.6, k, d=-1, angry=True)
        E.qmark(img, 56, hy - 34, t, E.GOLD); return img
    if t < FLEE:                                                                          # üstüne atlıyorlar (dalga dalga)
        u = (t - LEAP) % 0.55
        E.big_nap(img, I(56 + 3 * math.sin(t * 30)), 212, 1.0, t, scared=True)
        for k, (rx, ry) in enumerate(RAB):
            p = min(1.0, u / 0.4)
            E.big_rabbit(img, I(rx - 22 - (rx - 60) * p), I(ry - math.sin(p * 3.14) * 46 - p * (k % 4) * 16), 1.25, t, k, hop=False, d=-1, angry=True)
        if u < 0.12:
            flash(img, E.BAD, 0.35 * (1 - u / 0.12))
        return np.roll(img, shake(t, LEAP, 0.4, 4), 1)
    u = t - FLEE                                                                          # arabayla kaçış
    cx = I(60 + u * 34); E.coach(img, cx, 206, 1.6, t)
    for k in range(9):
        E.big_rabbit(img, I(cx - 60 - (k % 3) * 18 - (k // 3) * 8 + 4 * math.sin(t * 8 + k)), 214 + (k // 3) * 4, 1.1, t * 1.5, k, d=1, angry=True)
    return img


def grain_bw(img, t, red_mask=None):
    g = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY).astype(np.float32)
    g = (g - 128) * 1.35 + 118
    yy, xx = np.mgrid[0:CH, 0:CW]; v = 1 - 0.75 * np.clip(((xx - 90) / 110) ** 2 + ((yy - 156) / 110) ** 2, 0, 1)
    g = g * v + np.random.default_rng(I(t * 30)).normal(0, 9, g.shape)
    out = np.repeat(np.clip(g, 0, 255).astype(np.uint8)[:, :, None], 3, 2)
    if red_mask is not None:
        out[red_mask] = (230, 30, 36)
    return out


def zoom(img, u, z0=1.0, z1=1.25, cx=90, cy=156):
    z = z0 + (z1 - z0) * min(1.0, u / 0.7)
    M = cv2.getRotationMatrix2D((cx, cy), 0, z); return cv2.warpAffine(img, M, (CW, CH), flags=cv2.INTER_NEAREST, borderMode=cv2.BORDER_REPLICATE)


def stare_rabbit(t, u):
    img = np.zeros((CH, CW, 3), np.uint8); img[:] = (40, 40, 44)
    E.big_rabbit(img, 44, 252, 8.0, t, 0, hop=False, d=1, angry=True)
    m = (img[:, :, 0] > 150) & (img[:, :, 1] < 80)                                         # kırmızı gözü koru
    return zoom(grain_bw(img, t, m), u, 1.0, 1.3, 92, 150)


def stare_nap(t, u):
    img = np.zeros((CH, CW, 3), np.uint8); img[:] = (70, 66, 64)
    for k in range(5):                                                                    # duman
        cv2.circle(img, (I(20 + k * 36 + 6 * math.sin(t + k)), I(80 + (k % 2) * 20)), 26, (120, 116, 110), -1)
    k = 4.0; yb = 504; x = 90
    E.big_nap(img, x, yb, k, t)
    hy = yb - I(78 * k) - I(9 * k)
    for sx in (-1, 1):                                                                    # kocaman açılmış gözler, minik göz bebekleri
        cv2.circle(img, (x + sx * 14, hy), 10, (250, 250, 250), -1); cv2.circle(img, (x + sx * 14, hy), 3, (10, 8, 12), -1)
        cv2.line(img, (x + sx * 26, hy - 18), (x + sx * 6, hy - 14), (40, 30, 24), 4)
    cv2.rectangle(img, (x - 10, hy + 22), (x + 10, hy + 25), (90, 50, 50), -1)
    dy = I((u * 30) % 24); cv2.ellipse(img, (x + 34, hy - 6 + dy), (4, 7), 0, 0, 360, (200, 220, 240), -1)
    return zoom(grain_bw(img, t), u, 1.0, 1.35, 90, hy)


def scream(t, u):
    img = np.zeros((CH, CW, 3), np.uint8); E.meadow(img, t); E.face_scream(img, t, u)
    return np.roll(img, shake(t, R3, 0.7, 5), 1)


def frame_at(t):
    if R1 <= t < R1 + 0.7:
        img = stare_rabbit(t, t - R1)
    elif R2 <= t < R2 + 0.7:
        img = stare_nap(t, t - R2)
    elif R3 <= t < FLEE:
        img = pal8(scream(t, t - R3))
    else:
        img = pal8(scene(t))
    img = img.copy(); img[:WY0] = 0; img[WY1:] = 0
    fr = np.ascontiguousarray(cv2.resize(img, (1080, 1920), interpolation=cv2.INTER_NEAREST))
    im = Image.fromarray(fr); d = ImageDraw.Draw(im)
    d.text((34, WY0 * 6 - 96), TOP, font=F_TOP, fill=(255, 255, 255))
    im.paste(SKULL, (34 + I(F_TOP.getlength(TOP)) + 14, WY0 * 6 - 92), SKULL)
    for a, b, txt in SUBS:
        if a <= t < b and not (R1 <= t < R1 + 0.7 or R2 <= t < R2 + 0.7):
            w = F_SUB.getlength(txt)
            d.text((540 - w / 2, WY1 * 6 - 130), txt, font=F_SUB, fill=(255, 255, 255), stroke_width=6, stroke_fill=(0, 0, 0))
    return np.array(im)
