"""EŞİK – Meme formatı: "Bu adam bir daha kampa gitmez 💀" (referans videodaki olayın 8-bit yeniden çizimi; seslendirmesiz, 16.5 sn döngü).
Olay: adam tahta diske kazık çakıp tek ayaklı kamp taburesi yapar, oturur. Kalkınca disk düşer, sivri kazık açıkta kalır;
adam fark etmeden içeceğini alır ve tekrar oturmaya gider. Araya özgün siyah-beyaz 'dehşet bakışı' yakın planları girer (gerçek kişi yok)."""
import math, sys, importlib.util
import numpy as np, cv2
from PIL import Image, ImageDraw
sys.path.insert(0, '/home/user/Ismailguler0/.claude/skills/sekiz-bit-aksam-video/scripts')
_sp = importlib.util.spec_from_file_location('memenap', '/home/user/esik-araclar/meme/meme_nap.py')
N = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(N)
E = N.E
from ymotor import CW, CH, pal8, flash, shake, glow, vgrad
I = int

DUR, FPS = 16.5, 30
SHOW, SIT, RISE, R1, R2, BEND, R3, DRINK, R4, LOOP = 0.7, 2.7, 7.0, 8.3, 9.0, 9.7, 11.3, 12.3, 14.7, 16.0
MUSIC = dict(style='yok'); CAPS = []
SFX = [(0.05, 'crash'), (0.4, 'crash'), (SHOW, 'whoosh'), (SIT, 'whoosh'), (RISE + 0.4, 'whoosh'), (R1, 'boom'), (R1 + 0.05, 'glare'), (R2, 'farboom'),
       (BEND, 'wind'), (R3, 'boom'), (R3 + 0.05, 'glare'), (DRINK + 0.8, 'flutter'), (R4, 'farboom'), (R4 + 0.05, 'crash'), (LOOP + 0.05, 'crash')]
WY0, WY1 = N.WY0, N.WY1
TOP = "Bu adam bir daha kampa gitmez"
SUBS = [(0.0, SHOW, "İşte bu kadar."), (SHOW, 1.7, "Kamp sandalyesi."), (1.7, SIT + 0.9, "Plastiğe niye para vereyim?"),
        (SIT + 0.9, 5.6, "Bu varken?"), (5.6, RISE, "Ha, bir şey daha var."), (DRINK + 0.6, R4, "Şimdi keyfini çıkar."), (LOOP, DUR, "İşte bu kadar.")]
SKIN, WHITE = (226, 170, 130), (246, 242, 232)
SHIRT, SHIRTD, SHORTS, HAT, HATD, BOOT = (200, 210, 188), (156, 168, 146), (116, 112, 100), (132, 92, 58), (90, 62, 40), (70, 50, 36)
WOOD, WOODD, WOODL = (176, 120, 72), (120, 76, 44), (214, 166, 112)
STX = 70                                                                                  # kazığın yeri


def camp_bg(img, t):
    vgrad(img, [(226, 232, 226), (238, 236, 222)], 0, 136)
    rng = np.random.default_rng(4)
    for _ in range(26):                                                                   # çalı ağaçları
        cx, cy, r = I(rng.uniform(0, CW)), I(rng.uniform(86, 132)), I(rng.uniform(8, 16))
        cv2.circle(img, (cx, cy), r, (70 + I(rng.uniform(0, 30)), 104, 56), -1)
    for x in (18, 64, 112, 160):
        cv2.line(img, (x, 112), (x + 4, 140), (90, 70, 56), 2)
    img[138:] = (184, 118, 86)
    for _ in range(140):
        img[I(rng.uniform(140, CH)), I(rng.uniform(0, CW))] = (160, 98, 70)
    cv2.fillPoly(img, [np.array([(112, 196), (130, 142), (CW, 150), (CW, 200)])], (50, 92, 72))     # çadır
    cv2.fillPoly(img, [np.array([(130, 142), (150, 198), (112, 196)])], (40, 76, 60))
    cv2.rectangle(img, (122, 202), (144, 216), (232, 232, 236), -1); cv2.rectangle(img, (122, 202), (144, 205), (90, 130, 200), -1)   # soğutucu


def campfire(img, t, x=46, y=216):
    fl = 9 + I(3 * math.sin(t * 13))
    cv2.line(img, (x - 10, y + 2), (x + 10, y - 1), (80, 56, 40), 3); cv2.line(img, (x - 10, y - 1), (x + 10, y + 2), (80, 56, 40), 3)
    cv2.ellipse(img, (x, y - fl // 2), (7, fl), 0, 0, 360, (255, 130, 40), -1); cv2.ellipse(img, (x, y - fl // 3), (3, fl // 2), 0, 0, 360, (255, 230, 140), -1)
    glow(img, x, y - 6, 30, (255, 180, 100), 0.35)


def stool(img, x, yb, k=1.0, disc=True):
    top = yb - I(30 * k)
    cv2.line(img, (x, yb), (x, top), (64, 44, 30), max(2, I(3 * k)))
    cv2.line(img, (x - 1, yb), (x - 1, top), (150, 116, 80), 1)
    if disc:
        cv2.ellipse(img, (x, top), (I(14 * k), I(4 * k)), 0, 0, 360, WOOD, -1)
        cv2.ellipse(img, (x, top + I(2 * k)), (I(14 * k), I(3 * k)), 0, 0, 180, WOODD, -1)
        cv2.ellipse(img, (x, top), (I(7 * k), I(2 * k)), 0, 0, 360, WOODL, 1)
    else:                                                                                 # açıkta sivri kazık
        cv2.fillPoly(img, [np.array([(x - I(2 * k), top), (x + I(2 * k), top), (x, top - I(7 * k))])], (64, 44, 30))
        cv2.circle(img, (x, top - I(7 * k)), 1, (255, 255, 240), -1)


def Z(img):
    return E.Z(img, 95, 182, 1.6)


def stake_front(img, x, yb, hip, t, k=1.0):
    """Kazığı adamın bacaklarının arasında, kalçanın altında görünür çiz (+ ucunda parıltı)."""
    top = yb - I(30 * k); tmp = img.copy(); stool(tmp, x, yb, k, disc=False)
    img[hip + 2:] = tmp[hip + 2:]
    if I(t * 6) % 2:
        tx, ty = x, top - I(7 * k)
        if ty > hip + 2:
            cv2.line(img, (tx - 3, ty), (tx + 3, ty), (255, 255, 240), 1); cv2.line(img, (tx, ty - 3), (tx, ty + 3), (255, 255, 240), 1)


def rolling_disc(img, x, yb, t):
    cv2.ellipse(img, (x, yb - 12), (5, 12), 0, 0, 360, WOOD, -1); cv2.ellipse(img, (x, yb - 12), (5, 12), 0, 0, 360, WOODD, 1)
    a = t * 12; cv2.line(img, (x, yb - 12), (I(x + math.sin(a) * 4), I(yb - 12 + math.cos(a) * 10)), WOODD, 1)


def bush_man(img, x, yb, k, t, lower=0.0, bend=False, arm='down', talk=False, can=False):
    hip = yb - I((40 - 12 * lower) * k)
    kx, ky = I((6 + 9 * lower) * k), hip + I((20 - 16 * lower) * k)
    fx = I((7 + 7 * lower) * k)
    for sx in (-1, 1):
        cv2.line(img, (x + sx * I(4 * k), hip), (x + sx * kx, ky), SKIN, max(2, I(6 * k)))
        cv2.line(img, (x + sx * I(4 * k), hip), (I(x + sx * (4 * k + (kx - 4 * k) * 0.6)), I(hip + (ky - hip) * 0.6)), SHORTS, max(3, I(8 * k)))
        cv2.line(img, (x + sx * kx, ky), (x + sx * fx, yb - I(3 * k)), SKIN, max(2, I(5 * k)))
        cv2.rectangle(img, (x + sx * fx - I(4 * k), yb - I(5 * k)), (x + sx * fx + I(4 * k), yb), BOOT, -1)
    tl = 16 if bend else 34
    tt_ = hip - I(tl * k)
    cv2.rectangle(img, (x - I(12 * k), tt_), (x + I(12 * k), hip), SHIRT, -1)
    cv2.line(img, (x, tt_ + I(3 * k)), (x, hip), SHIRTD, 1)
    for sx in (-1, 1):
        cv2.rectangle(img, (x + sx * I(7 * k) - I(3 * k), tt_ + I(6 * k)), (x + sx * I(7 * k) + I(3 * k), tt_ + I(11 * k)), SHIRTD, 1)
    hy = tt_ - I((9 if not bend else 2) * k)
    cv2.rectangle(img, (x - I(3 * k), tt_ - I(4 * k)), (x + I(3 * k), tt_), SKIN, -1)
    cv2.ellipse(img, (x, hy), (I(8 * k), I(9 * k)), 0, 0, 360, SKIN, -1)
    cv2.ellipse(img, (x, hy + I(5 * k)), (I(7 * k), I(4 * k)), 0, 0, 180, (180, 128, 98), -1)   # sakal gölgesi
    if not bend:
        for sx in (-1, 1):
            cv2.circle(img, (x + sx * I(3.5 * k), hy), max(1, I(1.1 * k)), (20, 16, 20), -1)
        if talk and I(t * 8) % 2:
            cv2.ellipse(img, (x, hy + I(5 * k)), (I(2.5 * k), I(2 * k)), 0, 0, 360, (90, 40, 40), -1)
        else:
            cv2.line(img, (x - I(3 * k), hy + I(5 * k)), (x + I(3 * k), hy + I(5 * k)), (110, 60, 50), max(1, I(1 * k)))
    cv2.ellipse(img, (x, hy - I(6 * k)), (I(17 * k), I(4 * k)), 0, 0, 360, HAT, -1)        # geniş kenarlı şapka
    cv2.ellipse(img, (x, hy - I(8 * k)), (I(9 * k), I(8 * k)), 0, 180, 360, HAT, -1)
    cv2.line(img, (x - I(9 * k), hy - I(8 * k)), (x + I(9 * k), hy - I(8 * k)), HATD, max(1, I(2 * k)))
    sh = tt_ + I(3 * k)
    for sx in (-1, 1):
        if bend:
            cv2.line(img, (x + sx * I(11 * k), sh), (x + sx * I(14 * k), yb - I(8 * k)), SHIRT, max(2, I(5 * k)))
            cv2.circle(img, (x + sx * I(14 * k), yb - I(7 * k)), max(2, I(3 * k)), SKIN, -1)
        elif sx == 1 and arm in ('talk', 'finger', 'can', 'drink'):
            ex, ey = x + I(17 * k), sh + I(14 * k)
            cv2.line(img, (x + I(11 * k), sh), (ex, ey), SHIRT, max(2, I(5 * k)))
            if arm == 'talk':
                hx, hy2 = x + I((12 + 4 * math.sin(t * 9)) * k), sh + I(4 * k)
            elif arm == 'finger':
                hx, hy2 = x + I(18 * k), sh - I(6 * k)
            elif arm == 'drink':
                hx, hy2 = x + I(5 * k), hy + I(6 * k)
            else:
                hx, hy2 = x + I(8 * k), sh + I(8 * k)
            cv2.line(img, (ex, ey), (hx, hy2), SKIN, max(2, I(4 * k)))
            if arm == 'finger':
                cv2.line(img, (hx, hy2), (hx, hy2 - I(5 * k)), SKIN, max(1, I(1.5 * k)))
            if arm in ('can', 'drink'):
                cv2.rectangle(img, (hx - I(2.5 * k), hy2 - I(5 * k)), (hx + I(2.5 * k), hy2 + I(2 * k)), (210, 40, 44), -1)
                cv2.rectangle(img, (hx - I(2.5 * k), hy2 - I(5 * k)), (hx + I(2.5 * k), hy2 - I(4 * k)), (220, 220, 226), -1)
        else:
            cv2.line(img, (x + sx * I(11 * k), sh), (x + sx * I(14 * k), hip + I(2 * k)), SHIRT, max(2, I(5 * k)))
            cv2.circle(img, (x + sx * I(14 * k), hip + I(3 * k)), max(2, I(3 * k)), SKIN, -1)
    if bend and can:
        cv2.rectangle(img, (x + I(12 * k), yb - I(14 * k)), (x + I(16 * k), yb - I(7 * k)), (210, 40, 44), -1)
    return hip


def hammer_close(img, t):
    img[:] = SHIRT
    for x in range(0, CW, 30):
        cv2.line(img, (x + 10, WY0), (x + 14, 160), SHIRTD, 1)
    cv2.ellipse(img, (96, 214), (86, 34), 0, 0, 360, WOODD, -1)                            # yatık tahta disk
    cv2.ellipse(img, (96, 206), (86, 32), 0, 0, 360, WOOD, -1)
    for r in (20, 40, 60, 78):
        cv2.ellipse(img, (96, 206), (r, I(r * 0.37)), 0, 0, 360, WOODL, 1)
    for k in range(8):
        a = k / 8 * 6.28; cv2.line(img, (96, 206), (I(96 + math.cos(a) * 80), I(206 + math.sin(a) * 30)), WOODD, 1)
    cv2.rectangle(img, (90, 176), (102, 206), (150, 124, 96), -1)                          # kazık
    sw = abs(math.sin(t * 9))                                                             # çekiç vuruşu
    ang = -0.4 - 1.1 * sw; px, py = 150, 200
    hx, hy = I(px + math.cos(ang + 3.14) * 56), I(py + math.sin(ang + 3.14) * 56)
    cv2.line(img, (px, py), (hx, hy), (110, 80, 50), 6)
    cv2.line(img, (I(hx - math.sin(ang) * 14), I(hy + math.cos(ang) * 14)), (I(hx + math.sin(ang) * 14), I(hy - math.cos(ang) * 14)), (90, 92, 98), 10)
    cv2.ellipse(img, (px + 6, py + 6), (20, 14), 0, 0, 360, SKIN, -1)                      # yumruk
    if sw < 0.15:
        flash(img, WHITE, 0.25)


def show_close(img, t, u):
    camp_bg(img, t)
    bush_man(img, 80, 320, 2.6, t, arm='down', talk=True)
    cv2.ellipse(img, (92, 222), (60, 16), 0, 0, 360, WOODD, -1)                            # diski gösteriyor
    cv2.ellipse(img, (92, 216), (60, 15), 0, 0, 360, WOOD, -1)
    for r in (14, 30, 46):
        cv2.ellipse(img, (92, 216), (r, I(r * 0.25)), 0, 0, 360, WOODL, 1)
    cv2.ellipse(img, (I(120 + 8 * math.sin(t * 6)), 214), (12, 6), 0, 0, 360, SKIN, -1)     # el diski okşuyor


def scene(t):
    img = np.zeros((CH, CW, 3), np.uint8)
    if t < SHOW or t >= LOOP:
        hammer_close(img, t); return img
    if t < SIT:
        show_close(img, t, t - SHOW); return img
    camp_bg(img, t); campfire(img, t)
    if t < RISE:                                                                          # tabureye oturmuş, anlatıyor
        stool(img, STX, 224)
        arm = 'finger' if t >= 5.6 else 'talk'
        bush_man(img, STX, 226, 1.0, t, lower=1.0, arm=arm, talk=True)
        return Z(img)
    if t < R1:                                                                            # kalkıyor, disk düşüp yuvarlanıyor
        u = t - RISE
        stool(img, STX, 224, disc=False)
        if u < 0.4:
            stool(img, STX, 224)
        else:
            rolling_disc(img, I(STX - (u - 0.4) * 28), 228, t)
        bush_man(img, I(STX + max(0, u - 0.3) * 30), 226, 1.0, t, lower=max(0.0, 1 - u / 0.3))
        return Z(img)
    if t < DRINK:                                                                         # soğutucudan içecek alıyor (kazık açıkta)
        stool(img, STX, 224, disc=False); rolling_disc(img, 44, 228, 0)
        bush_man(img, 130, 230, 1.0, t, bend=True, can=t > BEND + 0.9)
        return Z(img)
    u = t - DRINK                                                                         # geri dönüp kazığın üstüne oturmaya gidiyor
    stool(img, STX, 224, disc=False); rolling_disc(img, 44, 228, 0)
    x = I(130 - min(1.0, u / 0.5) * (130 - STX))
    low = 0.0 if u < 1.7 else min(0.55, (u - 1.7) * 0.8)
    hip = bush_man(img, x, 226, 1.0, t, lower=low, arm='drink' if 1.0 < u < 1.6 else 'can', talk=u > 0.6)
    if abs(x - STX) < 3:
        stake_front(img, STX, 224, hip, t)
    if 0.8 < u < 1.0:
        cv2.circle(img, (x + 8, 150), 3, WHITE, -1)                                       # kutu açılıyor 'pıss'
    return Z(img)


# --------- özgün 'dehşet bakışı' yakın planları
def stare_wide(t, u):
    img = np.zeros((CH, CW, 3), np.uint8); img[:] = (20, 20, 22)
    x, hy = 90, 150
    cv2.ellipse(img, (x, hy + 10), (52, 62), 0, 0, 360, (150, 110, 86), -1)
    cv2.ellipse(img, (x, hy - 40), (54, 30), 0, 180, 360, (40, 34, 30), -1)                # saç
    for sx in (-1, 1):
        cv2.ellipse(img, (x + sx * 58, hy + 4), (12, 26), 0, 0, 360, (30, 30, 34), -1)    # kulaklık
        cv2.ellipse(img, (x + sx * 22, hy - 2), (14, 11), 0, 0, 360, (250, 250, 250), -1)
        cv2.circle(img, (x + sx * 22, hy - 2), 4, (10, 8, 12), -1)
        cv2.line(img, (x + sx * 36, hy - 24), (x + sx * 10, hy - 30), (50, 36, 30), 4)
        cv2.circle(img, (x + sx * 6, hy + 30), 3, (70, 48, 40), -1)
    cv2.ellipse(img, (x, 96), (64, 60), 0, 200, 340, (30, 30, 34), 5)
    cv2.ellipse(img, (x, hy + 46), (8, 4), 0, 0, 360, (80, 50, 46), -1)
    return N.zoom(N.grain_bw(img, t), u, 1.05, 1.45, 90, hy)


def stare_soldier(t, u):
    img = np.zeros((CH, CW, 3), np.uint8); vgrad(img, [(90, 70, 60), (170, 110, 70), (120, 100, 90)], 0, CH)
    rng = np.random.default_rng(9)
    for _ in range(14):
        cv2.circle(img, (I(rng.uniform(0, CW)), I(rng.uniform(60, 180))), I(rng.uniform(10, 24)), (150, 140, 130), -1)
    for _ in range(5):
        cv2.circle(img, (I(rng.uniform(0, CW)), I(rng.uniform(150, 200))), 6, (255, 150, 50), -1)
    x, hy = 100, 170
    cv2.ellipse(img, (x, hy), (40, 50), 0, 0, 360, (190, 120, 86), -1)
    cv2.ellipse(img, (x, hy - 22), (56, 44), 0, 180, 360, (84, 100, 56), -1)               # miğfer
    cv2.ellipse(img, (x, hy - 22), (60, 10), 0, 0, 180, (64, 78, 44), -1)
    for sx in (-1, 1):
        cv2.ellipse(img, (x + sx * 16, hy + 4), (11, 9), 0, 0, 360, (250, 236, 230), -1)
        cv2.ellipse(img, (x + sx * 16, hy + 4), (11, 9), 0, 0, 360, (200, 70, 60), 2)
        cv2.circle(img, (x + sx * 16, hy + 2), 3, (30, 20, 16), -1)
        cv2.line(img, (x + sx * 28, hy - 10), (x + sx * 6, hy - 14), (60, 36, 26), 3)
    cv2.line(img, (x - 8, hy + 34), (x + 8, hy + 34), (90, 50, 40), 2)
    return N.zoom(img, u, 1.0, 1.3, x, hy)


def stare_side(t, u):
    img = np.zeros((CH, CW, 3), np.uint8); img[:] = (30, 30, 34)
    cv2.rectangle(img, (0, 90), (60, 220), (70, 70, 76), -1); cv2.circle(img, (30, 150), 26, (50, 50, 56), -1)   # arkada kamera
    x, hy = 140, 156
    cv2.ellipse(img, (x, hy), (44, 56), 0, 0, 360, (196, 160, 136), -1)
    cv2.ellipse(img, (x + 4, hy - 46), (48, 22), 0, 180, 360, (36, 30, 28), -1)
    cv2.ellipse(img, (x - 18, hy - 6), (12, 8), 0, 0, 360, (250, 250, 250), -1)
    e = min(1.0, u / 0.3); cv2.circle(img, (I(x - 18 - 6 * e), hy - 6), 4, (10, 8, 12), -1)   # göz yana kayıyor
    cv2.line(img, (x - 34, hy - 22), (x - 6, hy - 26 + I(4 * e)), (40, 30, 26), 4)
    cv2.line(img, (x - 30, hy + 30), (x - 14, hy + 30), (110, 70, 64), 2)
    return N.zoom(N.grain_bw(img, t), u, 1.0, 1.25, 110, hy)


def scream_gremlin(t, u):
    img = np.zeros((CH, CW, 3), np.uint8); img[:] = (12, 12, 14)
    x, hy = 90, 160
    cv2.ellipse(img, (x, hy), (40, 46), 0, 0, 360, (150, 146, 140), -1)
    rng = np.random.default_rng(2)
    for _ in range(60):
        cv2.circle(img, (I(x + rng.normal(0, 30)), I(hy - 30 + rng.normal(0, 20))), 2, (110, 106, 100), -1)
    for sx in (-1, 1):
        cv2.ellipse(img, (x + sx * 15, hy - 10), (8, 6), sx * 20, 0, 360, (20, 20, 22), -1)
        hx = x + sx * (70 + I(4 * math.sin(t * 20))); hyy = hy - 10
        cv2.circle(img, (hx, hyy), 12, (150, 146, 140), -1)                               # pençeli eller
        for f in range(4):
            a = -1.9 + f * 0.45 if sx < 0 else -1.25 - f * 0.45
            cv2.line(img, (hx, hyy), (I(hx + math.cos(a) * 24), I(hyy + math.sin(a) * 24)), (150, 146, 140), 4)
        cv2.line(img, (x + sx * 34, hy + 20), (hx, hyy + 6), (150, 146, 140), 9)
    mo = 22 + I(4 * math.sin(t * 25))
    cv2.ellipse(img, (x, hy + 18), (18, mo), 0, 0, 360, (20, 10, 12), -1)
    cv2.ellipse(img, (x, hy + 18 + mo // 2), (10, 6), 0, 0, 360, (200, 110, 140), -1)
    out = N.grain_bw(img, t); m = (img[:, :, 0] > 180) & (img[:, :, 2] > 120)
    out[m] = (200, 110, 140)
    return np.roll(N.zoom(out, u, 1.0, 1.2, 90, 150), shake(t, R4, 1.2, 3), 1)


def frame_at(t):
    stare = True
    if R1 <= t < R2:
        img = stare_wide(t, t - R1)
    elif R2 <= t < BEND:
        img = pal8(stare_soldier(t, t - R2))
    elif R3 <= t < DRINK:
        img = stare_side(t, t - R3)
    elif R4 <= t < LOOP:
        img = scream_gremlin(t, t - R4)
    else:
        img = pal8(scene(t)); stare = False
    img = img.copy(); img[:WY0] = 0; img[WY1:] = 0
    fr = np.ascontiguousarray(cv2.resize(img, (1080, 1920), interpolation=cv2.INTER_NEAREST))
    im = Image.fromarray(fr); d = ImageDraw.Draw(im)
    d.text((34, WY0 * 6 - 96), TOP, font=N.F_TOP, fill=(255, 255, 255))
    im.paste(N.SKULL, (34 + I(N.F_TOP.getlength(TOP)) + 14, WY0 * 6 - 92), N.SKULL)
    if not stare:
        for a, b, txt in SUBS:
            if a <= t < b:
                w = N.F_SUB.getlength(txt)
                d.text((540 - w / 2, WY1 * 6 - 130), txt, font=N.F_SUB, fill=(255, 255, 255), stroke_width=4, stroke_fill=(0, 0, 0))
    return np.array(im)
