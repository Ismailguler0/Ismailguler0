"""APARTMAN GRUBU · Bölüm 1 – sinematik çekimler."""
import math, sys
from functools import lru_cache
import numpy as np, cv2
from PIL import Image
sys.path.insert(0, '/home/user/esik-araclar/asansor/sin')
sys.path.insert(1, '/home/user/esik-araclar/asansor2/sin')
from common import *
import scenes as S1
import scenes2 as S2
import chars_ap as CA

WARM, COLD, RED = S1.WARM, S1.COLD, S1.RED
flick, place, light_char = S1.flick, S1.place, S1.light_char
PHONE_L = C(150, 185, 255)

# ---------------------------------------------------------------- ses zamanları (kesilmiş ses)
PHOTO = 2.20            # "fotoğraf düştü"
BENDIM = 10.60
TYPING = 14.40
NEW_MSG = 15.56          # "Neden içeri aldın onu?"
OLDU = 23.16
KETTLE = 24.24
BUZZ = [28.40, 28.85]
OWN = 29.96              # "mesaj benim numaramdan"
B_AC, B_DEGIL = 31.76, 32.62
FIG = 33.00
END = 34.20
FLASH_T = [(BENDIM, 0.75), (NEW_MSG, 0.5), (OLDU, 0.9), (FIG, 0.6)]
DARKEN = [NEW_MSG, 21.30]  # öncesinde 0,2 sn karartma

F = lambda w, s: font({'m': 'poppins/500Medium/Poppins_500Medium.ttf', 's': 'poppins/600SemiBold/Poppins_600SemiBold.ttf',
                       'b': 'poppins/700Bold/Poppins_700Bold.ttf'}[w], s)


# ================================================================ sahanlık (kapı deliğinden / kameradan görünen)
SQ = 1440


@lru_cache(None)
def plate_landing():
    c = Cv(SQ, SQ, (0, 0, 0, 255), k=1)
    c.poly([(0, 0), (SQ, 0), (1060, 330), (380, 330)], (150, 146, 134, 255))                    # tavan
    c.poly([(0, 0), (380, 330), (380, 1020), (0, 1440)], (150, 148, 132, 255))                  # sol duvar
    c.poly([(SQ, 0), (1060, 330), (1060, 1020), (SQ, SQ)], (144, 142, 128, 255))                # sağ duvar
    c.poly([(0, SQ), (380, 1020), (1060, 1020), (SQ, SQ)], (118, 114, 106, 255))                # mozaik zemin
    c.rect(380, 330, 1060, 1020, (160, 156, 140, 255))                                          # arka duvar
    c.rect(380, 760, 1060, 1020, (92, 110, 98, 255))                                            # yağlı boya alt kısım
    c.poly([(0, 897), (380, 760), (380, 1020), (0, SQ)], (84, 102, 90, 255))
    c.poly([(SQ, 897), (1060, 760), (1060, 1020), (SQ, SQ)], (80, 98, 86, 255))
    for p in ([(380, 760), (1060, 760)], [(0, 897), (380, 760)], [(SQ, 897), (1060, 760)]):
        c.line(p, (60, 74, 64, 255), 5)
    # komşu kapısı 8
    c.rect(588, 548, 852, 1020, (70, 54, 40, 255))
    c.rect(600, 560, 840, 1020, (104, 68, 44, 255))
    for (x0, y0, x1, y1) in [(626, 590, 814, 760), (626, 790, 814, 990)]:
        c.rect(x0, y0, x1, y1, (90, 58, 36, 255)); c.rect(x0 + 8, y0 + 8, x1 - 8, y1 - 8, (110, 72, 46, 255))
    c.rect(698, 612, 742, 660, (176, 140, 70, 255), r=6)
    c.text(720, 636, '8', F('b', 34), (70, 50, 20, 255))
    c.ell(720, 700, 7, 7, (30, 24, 20, 255))
    c.rect(796, 790, 830, 806, (186, 150, 80, 255), r=6)
    c.poly([(596, 1022), (844, 1022), (880, 1070), (560, 1070)], (90, 60, 40, 255))              # paspas
    # komşu ayakkabıları
    for x in (520, 900):
        c.ell(x, 1060, 26, 10, (40, 36, 34, 255)); c.ell(x + 30, 1064, 26, 10, (44, 40, 38, 255))
    # merdiven korkuluğu (sol, aşağı inen)
    c.line([(380, 820), (40, 1250)], (50, 44, 40, 255), 14)
    for k in range(10):
        e = k / 9; x = 380 - 340 * e; y0 = 820 + 430 * e; y1 = 1020 + 420 * e
        c.line([(x, y0), (x, y1)], (60, 54, 50, 255), 6)
    # otomatik ışık düğmesi + elektrik panosu
    c.rect(1110, 600, 1150, 660, (220, 214, 196, 255), r=4)
    c.ell(1130, 618, 6, 6, (255, 150, 40, 255))
    c.rect(1200, 420, 1330, 640, (120, 120, 112, 255))
    # tavan lambası
    c.ell(720, 190, 44, 44, (240, 232, 210, 255))
    img = c.arr()[..., :3]
    tex = noise_tex(SQ, SQ, 6, 4, 2)
    fl = ((YY_SQ > 1020 - (np.abs(XX_SQ - 720) * 0)) & (YY_SQ > 1020 + 0 * XX_SQ)).astype(np.float32)
    img = img * (0.88 + 0.22 * tex * (0.4 + 0.6 * fl))[..., None]
    return img.astype(np.float32)


YY_SQ, XX_SQ = np.mgrid[0:SQ, 0:SQ].astype(np.float32)


def landing_lit(t, lamp=1.0):
    img = plate_landing().copy()
    g = np.exp(-((XX_SQ - 720) / 700) ** 2 - ((YY_SQ - 300) / 760) ** 2)
    light = 0.18 + 0.85 * g * lamp
    img = img * light[..., None] * np.array([1.0, 0.93, 0.80], np.float32)
    img += np.exp(-((XX_SQ - 720) / 70) ** 2 - ((YY_SQ - 190) / 70) ** 2)[..., None] * np.array([1.0, 0.9, 0.7], np.float32) * 0.9 * lamp
    img += np.exp(-((XX_SQ - 1130) / 16) ** 2 - ((YY_SQ - 618) / 16) ** 2)[..., None] * np.array([1.0, 0.55, 0.1], np.float32) * 0.8
    return img


# ================================================================ kapı kamerası görüntüsü (gri, kızılötesi)
@lru_cache(None)
def cctv_full():
    img = landing_lit(0.0, 0.8)
    fig = CA.pman(ir=True)
    c = Cv(1000, 1700)
    CA.bandaged_hand(c, 860, 880, 1.0)
    hand = c.arr()
    L = place(fig, 0.80, 500, 580, 720, 780)[:SQ, :SQ] if False else None
    big = np.zeros((SQ, SQ, 4), np.float32)
    for lay_ in (fig, hand):
        a = cv2.resize(lay_, None, fx=0.80, fy=0.80, interpolation=cv2.INTER_AREA)
        ox, oy = int(720 - 500 * 0.80), int(780 - 580 * 0.80)
        h, w = a.shape[:2]; y1 = min(SQ, oy + h); x1 = min(SQ, ox + w)
        sub = big[oy:y1, ox:x1]
        aa = a[:y1 - oy, :x1 - ox]
        big[oy:y1, ox:x1] = aa * aa[..., 3:4] + sub * (1 - aa[..., 3:4])
    light = 0.30 + 0.45 * np.exp(-((XX_SQ - 720) / 600) ** 2 - ((YY_SQ - 700) / 600) ** 2)     # IR projektör yüze vuruyor
    img = img * (1 - big[..., 3:4]) + big[..., :3] * light[..., None] * big[..., 3:4]
    crop = img[180:1260, :]                                                                     # 4:3
    g = (crop * LUMW).sum(2)
    g = np.clip((g - 0.06) * 1.35, 0, 1) ** 0.85
    h, w = g.shape
    Yc, Xc = np.mgrid[0:h, 0:w].astype(np.float32)
    nx, ny = (Xc - w / 2) / (w / 2), (Yc - h / 2) / (h / 2); r2 = nx * nx + ny * ny
    mx = (w / 2 + nx * (1 - 0.12 * r2) * w / 2).astype(np.float32); my = (h / 2 + ny * (1 - 0.12 * r2) * h / 2).astype(np.float32)
    g = cv2.remap(g, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)
    g = cv2.GaussianBlur(g, (0, 0), 1.3)
    g = g * np.clip(1 - 0.55 * r2, 0.2, 1)
    g += np.random.default_rng(5).normal(0, 0.035, g.shape).astype(np.float32)
    for ex in (672, 768):                                                                       # kızılötesinde parlayan gözler
        g += 1.1 * np.exp(-((Xc - ex) / 9) ** 2 - ((Yc - 594) / 7) ** 2) + 0.25 * np.exp(-((Xc - ex) / 30) ** 2 - ((Yc - 594) / 24) ** 2)
    g[::4] *= 0.9
    rgb = np.dstack([g * 0.92, g * 1.0, g * 0.94])
    im = Image.fromarray((np.clip(rgb, 0, 1) * 255).astype(np.uint8)); from PIL import ImageDraw
    d = ImageDraw.Draw(im); fo = F('s', 40)
    d.text((40, 40), 'KAM-2  ·  KAPI 7', font=fo, fill=(235, 240, 235))
    d.text((w - 40, 40), '03:07:12', font=fo, fill=(235, 240, 235), anchor='ra')
    d.ellipse([40, h - 86, 70, h - 56], fill=(220, 40, 40)); d.text((84, h - 92), 'REC', font=fo, fill=(235, 240, 235))
    return np.asarray(im).astype(np.float32) / 255                                              # 1080 x 1440


# ================================================================ telefon (anlatıcının sargılı elinde)
PX0, PY0, PX1, PY1 = 300, 440, 780, 1650
SX0, SY0, SX1, SY1 = 316, 456, 764, 1634


def hand_under(p):
    sk = (230, 190, 162, 255); skd = (200, 156, 132, 255)
    p.poly(spline([(360, 1990), (330, 1560), (400, 1480), (700, 1480), (780, 1600), (760, 1990)]), sk)
    gz = (232, 230, 222, 255); gl = (196, 194, 186, 255)
    for j in range(6):
        y = 1580 + j * 52
        p.poly([(334, y), (782, y - 26), (786, y + 18), (338, y + 46)], gz)
        p.line([(338, y + 46), (786, y + 18)], gl, 3)
    p.ell(560, 1640, 40, 22, (170, 60, 56, 140))


def hand_over(p):
    sk = (230, 190, 162, 255); skd = (200, 156, 132, 255)
    for k in range(4):
        p.ell(304, 1120 + k * 74, 30, 32, sk); p.line([(290, 1120 + k * 74), (318, 1120 + k * 74)], skd, 3)
    p.ell(790, 1260, 28, 74, sk)


def phone_body(p):
    p.rect(PX0, PY0, PX1, PY1, (12, 12, 14, 255), r=54)
    p.rect(SX0, SY0, SX1, SY1, (14, 16, 20, 255), r=42)
    p.text(354, 482, '03:07', F('s', 24), (230, 230, 236, 255), anchor='lm')
    p.rect(700, 472, 736, 490, (230, 230, 236, 255), r=4)


def chat_header(p, name, sub, avatar='grup'):
    p.rect(SX0, 500, SX1, 590, (26, 30, 36, 255))
    p.text(336, 545, '‹', F('m', 50), (120, 190, 255, 255), anchor='lm')
    if avatar == 'grup':
        p.ell(392, 545, 30, 30, (70, 110, 90, 255))
        p.poly([(374, 548), (392, 530), (410, 548)], (230, 236, 230, 255)); p.rect(378, 548, 406, 564, (230, 236, 230, 255))
    else:
        p.ell(392, 545, 30, 30, (90, 96, 110, 255))
        p.ell(392, 536, 11, 11, (200, 204, 214, 255)); p.ell(392, 566, 19, 12, (200, 204, 214, 255))
    p.text(436, 530, name, F('s', 28), (240, 240, 244, 255), anchor='lm')
    p.text(436, 564, sub, F('m', 20), (150, 156, 168, 255), anchor='lm')


def bubble_text(p, y, sender, txt, tm, col=(232, 150, 80), mine=False):
    fo = F('m', 30); lines = txt.split('\n')
    bw = max(max(fo.getlength(l) for l in lines), F('s', 22).getlength(sender) if sender else 0) + 56
    hgt = 30 + (34 if sender else 0) + 42 * len(lines)
    x0 = SX1 - 24 - bw if mine else 336
    p.rect(x0, y, x0 + bw, y + hgt, (30, 74, 60, 255) if mine else (40, 44, 52, 255), r=20)
    yy = y + 30
    if sender:
        p.text(x0 + 22, yy, sender, F('s', 22), col + (255,), anchor='lm'); yy += 34
    for ln in lines:
        p.text(x0 + 22, yy + 6, ln, fo, (236, 236, 240, 255), anchor='lm'); yy += 42
    p.text(x0 + bw - 14, y + hgt - 14, tm, F('m', 18), (150, 156, 166, 255), anchor='rm')
    return y + hgt + 18


@lru_cache(None)
def cctv_thumb(w, h):
    a = cctv_full()
    return cv2.resize(a, (w, h), interpolation=cv2.INTER_AREA)


def bubble_photo(p, y, sender, caption, tm, pw=380):
    ph = int(pw * 0.75)
    bw = pw + 24; hgt = 34 + ph + 20 + 48
    p.rect(336, y, 336 + bw, y + hgt, (40, 44, 52, 255), r=20)
    p.text(358, y + 26, sender, F('s', 22), (232, 150, 80, 255), anchor='lm')
    p.text(358, y + 52 + ph + 28, caption, F('m', 24), (236, 236, 240, 255), anchor='lm')
    p.text(336 + bw - 14, y + hgt - 14, tm, F('m', 18), (150, 156, 166, 255), anchor='rm')
    return y + hgt + 18, (348, y + 46, pw, ph)


def paste_rgb(P, img, x, y):
    h, w = img.shape[:2]
    P[y:y + h, x:x + w, :3] = img; P[y:y + h, x:x + w, 3] = 1.0


@lru_cache(None)
def phone_chat(state):
    """state: 'photo' | 'typing' | 'new' | 'own0' | 'own1' | 'own2'"""
    p = Cv(W, H)
    hand_under(p); phone_body(p)
    photo_rect = None
    if state.startswith('own'):
        chat_header(p, '+90 5•• ••• •• 07', 'Sen · yazıyor…' if state == 'own0' else 'Sen · çevrimiçi', avatar='kisi')
        y = 640
        p.rect(470, y, 610, y + 40, (34, 38, 46, 255), r=20); p.text(540, y + 20, 'Bugün', F('m', 20), (170, 176, 186, 255)); y += 70
        if state >= 'own1':
            y = bubble_text(p, y, '', 'Kapıyı aç.', '03:07')
        if state >= 'own2':
            y = bubble_text(p, y, '', 'Mutfaktaki ben\ndeğilim.', '03:07')
    else:
        chat_header(p, 'Gül Apt. Sakinleri', '24 üye')
        y = 630
        if state == 'photo':
            y = bubble_text(p, y, 'Nermin Teyze (5)', 'Yarın 10-14 arası\nsu kesintisi var 🙏'.replace(' 🙏', ''), '23:14', col=(150, 200, 255))
        y, photo_rect = bubble_photo(p, y, 'Recep Efendi (Kapıcı)', '7 numara, kapında biri var.', '03:07')
        if state == 'typing':
            p.text(340, y + 20, 'Recep Efendi yazıyor…', F('m', 24), (120, 210, 150, 255), anchor='lm')
        if state == 'new':
            y = bubble_text(p, y, 'Recep Efendi (Kapıcı)', 'Neden içeri aldın onu?', '03:07')
    hand_over(p)
    P = p.arr()
    if photo_rect:
        x, yy, pw, ph = photo_rect
        th = cctv_thumb(pw, ph)
        P[yy:yy + ph, x:x + pw, :3] = th
    P = np.asarray(Image.fromarray((np.clip(P, 0, 1) * 255).astype(np.uint8)).rotate(-4, resample=Image.BICUBIC, center=(540, 1100))).astype(np.float32) / 255
    return P


@lru_cache(None)
def plate_dark_room():
    img = S1.plate_face_bg().copy() * 0.55
    return img


def phone_shot(P, t, u, buzz=()):
    img = plate_dark_room().copy()
    img += gauss(540, 1000, 420, 700)[..., None] * PHONE_L * 0.10
    bz = max([max(0.0, 1 - abs(t - b) / 0.3) for b in buzz] + [0])
    dx = 8 * bz * math.sin(t * 140)
    Pm = cam(P, 1.0 + 0.03 * u, 540, 1100, dx, 40)
    L = Pm.copy(); L[..., :3] *= 0.92
    out = lay(img, L)
    return out


def shot_chat_photo(t, u):
    img = phone_shot(phone_chat('photo'), t, u)
    return bottom_dark(cam(img, 1.0 + 0.22 * sm(u / 2.4), 540, 985), 0.2)


def shot_chat_new(t, u):
    st = 'new' if t >= NEW_MSG else ('typing' if t >= TYPING else 'photo')
    P = phone_chat(st)
    img = phone_shot(P, t, u, buzz=(NEW_MSG,))
    if t >= NEW_MSG:
        img = cam(img, 1.0 + 0.10 * sm((t - NEW_MSG) / 0.25), 540, 1000)
    return img


def shot_chat_me(t, u):
    st = 'own2' if t >= B_DEGIL else ('own1' if t >= B_AC else 'own0')
    if t < OWN - 0.5:
        st = 'photo'
    P = phone_chat(st)
    img = phone_shot(P, t, u, buzz=BUZZ)
    if t < OWN - 0.5 and t >= BUZZ[0]:                                                          # bildirim şeridi
        img = notif_banner(img, t - BUZZ[0], 'Yeni mesaj', '+90 5•• ••• •• 07  (Sen)', y=640)
    return img


# ================================================================ bildirim şeridi
@lru_cache(None)
def banner_sprite(title, line, thumb):
    c = Cv(W, 230)
    c.rect(90, 20, 990, 210, (30, 32, 38, 236), r=36)
    c.ell(160, 115, 42, 42, (70, 110, 90, 255))
    c.poly([(134, 118), (160, 92), (186, 118)], (230, 236, 230, 255)); c.rect(140, 118, 180, 142, (230, 236, 230, 255))
    c.text(222, 82, title, F('s', 34), (244, 244, 248, 255), anchor='lm')
    c.text(222, 134, line, F('m', 28), (200, 204, 214, 255), anchor='lm')
    c.text(222, 176, 'şimdi', F('m', 22), (140, 146, 156, 255), anchor='lm')
    A = c.arr()
    if thumb:
        th = cctv_thumb(200, 150)
        A[40:190, 770:970, :3] = th; A[40:190, 770:970, 3] = 1.0
    return A


def notif_banner(img, u, title, line, y=440, thumb=False):
    if u < 0:
        return img
    A = banner_sprite(title, line, thumb)
    off = int(-240 * (1 - sm(u / 0.22)))
    yy = y + off
    out = np.zeros((H, W, 4), np.float32)
    y0, y1 = max(0, yy), min(H, yy + A.shape[0])
    if y1 > y0:
        out[y0:y1] = A[y0 - yy:y1 - yy]
    return lay(img, out)


# ================================================================ anlatıcının yüzü (telefon ışığında)
@lru_cache(None)
def pman_layers(scale=1.05, ty=900, cold=1.0):
    light = 0.16 + 0.62 * gauss(540, 1250, 560, 700)[..., None] * C(175, 200, 255) * cold + 0.22 * gauss(80, 700, 400, 600)[..., None] * C(255, 190, 140)
    out = {}
    for key, kw in [('o', {}), ('c', {'closed': True}), ('f', {'fear': 1, 'pale': 0.6, 'look': 0.0}),
                    ('fl', {'fear': 1, 'pale': 0.7, 'look': -1.0}), ('fc', {'fear': 1, 'pale': 0.6, 'closed': True})]:
        L = place(CA.pman(**kw), scale, 500, 580, 540, ty)
        out[key] = light_char(L, light, -10, C(170, 200, 250), 0.7)
    return out


@lru_cache(None)
def phone_back():
    c = Cv(W, H)
    c.rect(400, 1420, 680, 1900, (20, 20, 24, 255), r=40)
    c.rect(430, 1450, 520, 1560, (36, 36, 42, 255), r=20); c.ell(456, 1478, 16, 16, (10, 10, 12, 255)); c.ell(496, 1530, 16, 16, (10, 10, 12, 255))
    c.ell(380, 1600, 40, 60, (200, 160, 134, 255)); c.ell(700, 1620, 40, 60, (200, 160, 134, 255))
    return c.arr()


def shot_face_phone(t, u):
    img = plate_dark_room().copy()
    pulse = 0.65 + 0.35 * sm(t / 0.2) + 0.5 * max(0.0, 1 - abs(t - PHOTO) / 0.4)
    blink = abs(t - 1.6) < 0.07
    L = pman_layers()['c' if blink else 'o'].copy()
    L[..., :3] *= (0.55 + 0.45 * pulse)
    dy = int(round(4 * math.sin(2 * math.pi * t / 3.4)))
    img = lay(img, np.roll(L, dy, axis=0))
    img += gauss(540, 1300, 400, 300)[..., None] * PHONE_L * 0.25 * pulse
    img = lay(img, phone_back())
    img = cam(img, 1.0 + 0.05 * u, 540, 900)
    img = notif_banner(img, t, 'Gül Apt. Sakinleri', 'Recep Efendi: Fotoğraf', y=520, thumb=t >= PHOTO - 0.1)
    return bottom_dark(img, 0.25)


def shot_face_fear(t, u):
    img = plate_dark_room().copy() * 0.8
    L = pman_layers(1.35, 860)['f']
    sx = int(round(3 * math.sin(t * 47))); sy = int(round(2 * math.cos(t * 39)))
    img = lay(img, np.roll(np.roll(L, sy, 0), sx, 1))
    img += gauss(540, 1500, 420, 300)[..., None] * PHONE_L * 0.2
    return bottom_dark(cam(img, 1.0 + 0.05 * u, 540, 860), 0.3)


# ================================================================ kapı deliği (boş sahanlık)
@lru_cache(None)
def landing_portrait(lamp):
    sq = landing_lit(0.0, lamp)
    sq = cv2.resize(sq, (1080, 1080), interpolation=cv2.INTER_AREA)
    img = np.zeros((H, W, 3), np.float32); img[320:1400] = sq
    img[:320] = sq[:1].mean(0) * 0.6; img[1400:] = sq[-1:].mean(0) * 0.8
    return img


def shot_peep(t, u):
    lamp = 1.0 if (t < 7.95 or (8.05 < t < 8.12)) else 0.15                                  # "bomboş" — otomatik ışık sönüyor
    cor = landing_portrait(lamp)
    cor = cam(cor, 1.18, 540, 860)
    mx, my, mask = S2.fish_maps()
    img = cv2.remap(cor, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    img = img * (0.35 + 0.65 * ssa(1 - np.hypot(XX - 540, YY - 860) / 520))[..., None]
    img = img * mask[..., None]
    c = Cv(W, H); c.ell(540, 860, 452, 452, None, (60, 50, 34, 255), 14)
    img = lay(img, c.arr())
    return cam(img, 1.0 + 0.04 * u, 540, 860, 3 * math.sin(t * 1.7), 2 * math.sin(t * 1.3))


# ================================================================ fotoğrafı büyütme (tam ekran)
FACE_IN = (720, 600)          # 1440x1080 görüntüde yüz
HAND_IN = (1008, 900)


def viewer(cx, cy, z, tx=540, ty=860):
    a = cctv_full()
    M = np.float32([[z * 0.75, 0, tx - cx * z * 0.75], [0, z * 0.75, ty - cy * z * 0.75]])
    return cv2.warpAffine(a, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0))


def shot_zoom(t, u):
    e = sm(u / 1.6)
    z = 1.0 + 1.2 * e + (0.8 * sm((t - BENDIM + 0.15) / 0.25) if t >= BENDIM - 0.15 else 0)
    cx = 720 + (FACE_IN[0] - 720) * e; cy = 540 + (FACE_IN[1] - 540) * e
    img = viewer(cx, cy, z, 540, 860)
    if t >= BENDIM:
        img = img + np.random.default_rng(int(t * 30)).normal(0, 0.04, (H, W, 1)).astype(np.float32)
    return img


def shot_hand(t, u):
    """Telefon ekranında fotoğraftaki sargılı el; altta benim sargılı elim."""
    p = Cv(W, H); hand_under(p); phone_body(p); hand_over(p)
    P = p.arr()
    e = sm(u / 1.2); e2 = sm((t - 12.88) / 0.6)
    cx = FACE_IN[0] + (HAND_IN[0] - FACE_IN[0]) * e2; cy = FACE_IN[1] + 260 * e * (1 - e2) + (HAND_IN[1] - FACE_IN[1]) * e2
    v = viewer(cx, cy, 2.2 + 0.4 * e2, (SX0 + SX1) / 2, 1040)
    m = np.zeros((H, W), np.float32); m[SY0 + 50:SY1 - 20, SX0:SX1] = 1
    P[..., :3] = P[..., :3] * (1 - m[..., None]) + v * m[..., None]
    P = np.asarray(Image.fromarray((np.clip(P, 0, 1) * 255).astype(np.uint8)).rotate(-4, resample=Image.BICUBIC, center=(540, 1100))).astype(np.float32) / 255
    img = plate_dark_room().copy()
    out = lay(img, cam(P, 1.0 + 0.04 * u, 540, 1100, 0, 40))
    return bottom_dark(out, 0.15)


# ================================================================ Recep Efendi profili + vefat mesajı
@lru_cache(None)
def recep_avatar(d, gray=False):
    L = CA.recep()
    L = cv2.resize(L, None, fx=0.62, fy=0.62, interpolation=cv2.INTER_AREA)
    # 620x1054; yüz merkezi ~(310, 384)
    bg = np.zeros((d, d, 3), np.float32) + C(150, 160, 150)
    bg += gauss(d * 0.3, d * 0.2, d * 0.6, h=d, w=d)[..., None] * 0.15
    ox, oy = int(d / 2 - 310), int(d * 0.47 - 384)
    out = bg.copy()
    h, w = L.shape[:2]
    y0, x0 = max(0, oy), max(0, ox); y1, x1 = min(d, oy + h), min(d, ox + w)
    sub = L[y0 - oy:y1 - oy, x0 - ox:x1 - ox]
    out[y0:y1, x0:x1] = out[y0:y1, x0:x1] * (1 - sub[..., 3:4]) + sub[..., :3] * sub[..., 3:4]
    if gray:
        g = (out * LUMW).sum(2, keepdims=True); out = np.repeat(g, 3, 2) * np.array([1.0, 0.96, 0.88], np.float32)
    m = np.zeros((d, d), np.float32); cv2.circle(m, (d // 2, d // 2), d // 2 - 2, 1.0, -1, cv2.LINE_AA)
    return np.dstack([out, m])


@lru_cache(None)
def phone_profile():
    p = Cv(W, H); hand_under(p); phone_body(p)
    p.rect(SX0, 500, SX1, 590, (26, 30, 36, 255))
    p.text(336, 545, '‹', F('m', 50), (120, 190, 255, 255), anchor='lm')
    p.text(540, 545, 'Kişi bilgisi', F('s', 26), (240, 240, 244, 255))
    p.text(540, 990, 'Recep Efendi', F('s', 40), (244, 244, 248, 255))
    p.text(540, 1040, 'Kapıcı · Gül Apt.', F('m', 26), (170, 176, 186, 255))
    p.rect(360, 1090, 720, 1140, (30, 60, 46, 255), r=25)
    p.text(540, 1115, 'son görülme: bugün 03:07', F('m', 22), (130, 220, 160, 255))
    p.rect(340, 1180, 740, 1320, (30, 34, 40, 255), r=20)
    p.text(366, 1222, 'Hakkında', F('m', 22), (150, 156, 166, 255), anchor='lm')
    p.text(366, 1272, '“Gece de olsa yazın.”', F('m', 26), (230, 230, 236, 255), anchor='lm')
    hand_over(p)
    P = p.arr()
    av = recep_avatar(300)
    a = av[..., 3:4]; P[640:940, 390:690, :3] = P[640:940, 390:690, :3] * (1 - a) + av[..., :3] * a
    P = np.asarray(Image.fromarray((np.clip(P, 0, 1) * 255).astype(np.uint8)).rotate(-4, resample=Image.BICUBIC, center=(540, 1100))).astype(np.float32) / 255
    return P


def shot_profile(t, u):
    img = phone_shot(phone_profile(), t, u)
    return cam(img, 1.0 + 0.10 * sm(u / 2.6), 540, 820)


@lru_cache(None)
def phone_obit():
    p = Cv(W, H); hand_under(p); phone_body(p)
    chat_header(p, 'Gül Apt. Sakinleri', '24 üye')
    y = 630
    p.rect(450, y, 630, y + 40, (34, 38, 46, 255), r=20); p.text(540, y + 20, '14 Ocak', F('m', 20), (170, 176, 186, 255)); y += 66
    bw = 420; ph = 300
    p.rect(336, y, 336 + bw, y + 34 + ph + 168, (40, 44, 52, 255), r=20)
    p.text(358, y + 26, 'Hakan Bey (Yönetici)', F('s', 22), (150, 200, 255, 255), anchor='lm')
    p.rect(348, y + 46, 348 + bw - 24, y + 46 + ph, (232, 228, 218, 255))
    lines = ['Kapıcımız Recep Efendi’yi', 'bu sabah kaybettik.', 'Mekânı cennet olsun.']
    for k, ln in enumerate(lines):
        p.text(358, y + 46 + ph + 34 + k * 40, ln, F('m', 26), (236, 236, 240, 255), anchor='lm')
    p.text(336 + bw - 14, y + 34 + ph + 154, '08:12', F('m', 18), (150, 156, 166, 255), anchor='rm')
    y2 = y + 34 + ph + 190
    p.rect(336, y2, 336 + 300, y2 + 80, (40, 44, 52, 255), r=20)
    p.text(358, y2 + 26, 'Nermin Teyze (5)', F('s', 22), (150, 200, 255, 255), anchor='lm')
    p.text(358, y2 + 58, 'Allah rahmet eylesin', F('m', 24), (236, 236, 240, 255), anchor='lm')
    hand_over(p)
    P = p.arr()
    av = recep_avatar(220, gray=True)
    a = av[..., 3:4]; x0, y0 = 348 + (bw - 24) // 2 - 110, y + 46 + 24
    P[y0:y0 + 220, x0:x0 + 220, :3] = P[y0:y0 + 220, x0:x0 + 220, :3] * (1 - a) + av[..., :3] * a
    c = Cv(W, H)                                                                                 # siyah kurdele
    c.poly([(x0 + 150, y0 - 6), (x0 + 196, y0 - 6), (x0 + 236, y0 + 34), (x0 + 236, y0 + 80)], (16, 16, 18, 255))
    c.text(x0 + 110, y0 + 252, 'RECEP ÖZTÜRK', F('s', 22), (40, 36, 30, 255))
    c.text(x0 + 110, y0 + 280, '1951 – 2026', F('m', 20), (70, 64, 56, 255))
    R = c.arr(); P = lay(P[..., :3], R) if False else np.dstack([lay(P[..., :3], R), np.maximum(P[..., 3], R[..., 3])])
    P = np.asarray(Image.fromarray((np.clip(P, 0, 1) * 255).astype(np.uint8)).rotate(-4, resample=Image.BICUBIC, center=(540, 1100))).astype(np.float32) / 255
    return P


def shot_obit(t, u):
    img = phone_shot(phone_obit(), t, u)
    z = 1.0 + 0.12 * sm(u / 1.6) + (0.25 * sm((t - OLDU) / 0.3) if t >= OLDU else 0)
    img = cam(img, z, 540, 1100)
    if t >= OLDU:
        g = (img * LUMW).sum(2, keepdims=True); k = sm((t - OLDU) / 0.3) * 0.8
        img = img * (1 - k) + g * k
    return img


# ================================================================ hol + mutfak / çaydanlık
def shot_hall_kitchen(t, u):
    lit = 0.0
    if t >= KETTLE:
        d = t - KETTLE
        lit = 1.0 if (d > 0.35 or int(d * 30) % 3 != 1) else 0.2
    img = S2.hall(t, lit)
    z = 1.0 + 0.05 * u + (0.08 * sm((t - KETTLE) / 0.25) if t >= KETTLE else 0)
    return cam(img, z, 540, 930)


@lru_cache(None)
def plate_stove():
    img = vgrad(C(60, 56, 52), C(30, 28, 26), 0, 1200)
    c = Cv(W, H)
    for y in range(0, 1200, 120):                                                                 # fayans
        for x in range(-60 * ((y // 120) % 2), W, 120):
            c.rect(x + 3, y + 3, x + 117, y + 117, (196, 194, 186, 255), r=6)
    c.rect(0, 1180, W, H, (40, 40, 44, 255))                                                      # ocak üstü
    c.rect(0, 1170, W, 1196, (90, 92, 98, 255))
    for x in (250, 830):
        c.ell(x, 1236, 120, 26, (24, 24, 26, 255))
    c.ell(540, 1236, 170, 34, (20, 20, 22, 255))
    img = lay(img, c.arr())
    return img.astype(np.float32)


@lru_cache(None)
def caydanlik():
    """Çift katlı çaydanlık: altta geniş su ısıtıcısı, üstte demlik; emzikler solda, kulplar sağda."""
    c = Cv(W, H)
    st, sd, sl = (150, 156, 164, 255), (84, 88, 96, 255), (226, 230, 236, 255)
    c.poly(spline([(392, 1062), (300, 930), (282, 900), (300, 906), (330, 950), (410, 1010)]), sd)                # alt emzik
    c.arc(700, 1030, 70, 90, 280, 80, sd, 18)                                                                      # alt kulp
    c.poly(spline([(380, 1180), (372, 1040), (400, 960), (540, 940), (680, 960), (708, 1040), (700, 1180)], 12), st)  # alt gövde
    c.ell(540, 950, 140, 20, sd)
    c.poly(spline([(470, 840), (398, 770), (380, 748), (396, 752), (420, 776), (482, 812)]), sd)                  # demlik emziği
    c.arc(628, 850, 46, 60, 280, 80, sd, 14)                                                                       # demlik kulbu
    c.poly(spline([(458, 945), (452, 860), (474, 800), (540, 786), (606, 800), (628, 860), (622, 945)], 12), st)    # demlik
    c.ell(540, 790, 70, 13, sd); c.ell(540, 772, 14, 12, (40, 34, 30, 255))
    for x0, y0, y1, w in [(410, 990, 1160, 12), (440, 980, 1160, 6), (482, 820, 930, 9)]:
        c.line([(x0, y0), (x0 - 4, y1)], sl, w)
    L = c.arr()
    sh = np.clip((XX - 380) / 330, 0, 1)                                                                           # sağa doğru koyulaşan çelik
    L[..., :3] *= (1.05 - 0.55 * sh)[..., None]
    return L


@lru_cache(None)
def wall_shadow():
    A = place(S2.chars.shadow_man(), 0.9, 500, 580, 860, 620)[..., 3]
    return cv2.GaussianBlur(A, (0, 0), 14)


def shot_kettle(t, u):
    img = plate_stove().copy()
    light = 0.10 + 0.55 * gauss(540, 300, 600, 600) * flick(t, 9.0, 0.3)
    img = img * light[..., None]
    sh = wall_shadow()
    dx = int(-50 * sm(u / 1.5) + 8 * math.sin(t * 2.3))
    sh = np.roll(sh, dx, axis=1) * (YY < 1170)
    img *= (1 - 0.75 * sh)[..., None]
    L = caydanlik().copy()
    L[..., :3] *= (0.30 + 0.55 * gauss(540, 500, 600, 700) + 0.5 * gauss(540, 1200, 260, 120))[..., None]
    img = lay(img, L)
    fl = 0.8 + 0.2 * math.sin(t * 37) * math.sin(t * 11)
    img += gauss(540, 1196, 190, 18)[..., None] * C(80, 140, 255) * 1.2 * fl                          # mavi alev
    img += gauss(540, 1130, 300, 140)[..., None] * C(60, 110, 255) * 0.30 * fl
    st = S2.steam(t, 290, 880, 5) + S2.steam(t, 385, 740, 6) * 0.7
    img += st[..., None] * C(230, 232, 236) * 0.35
    return bottom_dark(cam(img, 1.04 + 0.06 * u, 540, 960, 0, 0), 0.32)


def shot_hall_figure(t, u):
    img = S2.hall(t, 0.85, figure=sm(u / 0.4))
    sx = 2 * math.sin(t * 31)
    return cam(img, 1.12 + 0.14 * sm(u / 1.2), 540, 930, sx, 0)


# ================================================================ bina (son kart)
def shot_building(t, u):
    img = S1.plate_building().copy()
    fl = 0.75 + 0.25 * flick(t, 3.0, 1.0)
    img = img * fl
    img = cam(img, 0.82, 540, 960, 0, 260) * 0.55
    img *= (1 - 0.55 * gauss(540, 640, 600, 420) - 0.6 * gauss(540, 1520, 380, 150))[..., None]
    return img


# ================================================================ kurgu
SHOTS = [(0.00, shot_face_phone), (3.30, shot_chat_photo), (5.75, shot_peep), (8.55, shot_zoom), (11.85, shot_hand),
         (14.30, shot_chat_new), (16.95, shot_face_fear), (18.60, shot_profile), (21.30, shot_obit), (23.85, shot_hall_kitchen),
         (26.45, shot_kettle), (28.30, shot_chat_me), (FIG, shot_hall_figure), (END, shot_building)]


def scene(t):
    i = max(k for k in range(len(SHOTS)) if SHOTS[k][0] <= t)
    t0, fn = SHOTS[i]
    img = fn(t, t - t0)
    for d in DARKEN:
        if d - 0.2 <= t < d:
            img = img * 0.25
    return img
