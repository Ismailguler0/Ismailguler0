"""SAKIN BİNME · Bölüm 1 – sinematik çekimler. Her çekim: önbellekli plaka + fn(t, u)."""
import math
from functools import lru_cache
import numpy as np, cv2
from PIL import Image
from common import *
import chars

WARM = C(255, 190, 120)
COLD = C(170, 200, 230)          # floresan
RED = C(255, 60, 40)
F_LED = font('poppins/700Bold/Poppins_700Bold.ttf', 300)

# ses zamanları
DING = 1.30
FLOORS = [6.00, 6.42, 6.84, 7.26, 7.68, 8.10, 8.52]   # 1..7. kat
OPEN1 = 10.26
FLASH_T = [(15.44, 0.45), (20.60, 1.0), (36.30, 0.8)]
BUMPS = [30.70, 31.15]
MINUS4 = 33.04
BUZZ = [23.66, 24.16]
BUBBLES = [26.18, 27.48, 29.34]


def flick(t, seed=0, k=1.0):
    """Floresan titremesi: çoğunlukla 1, arada kısa sönmeler."""
    v = 1.0
    r = (math.sin(t * 13.1 + seed) + math.sin(t * 29.7 + seed * 2.3) + math.sin(t * 7.3 + seed * 0.7))
    if r > 2.35:
        v = 0.35
    elif r > 2.1:
        v = 0.7
    return 1 - (1 - v) * k


def place(char, scale=1.05, fx=500, fy=580, tx=540, ty=700):
    a = cv2.resize(char, None, fx=scale, fy=scale, interpolation=cv2.INTER_AREA)
    out = np.zeros((H, W, 4), np.float32)
    ox, oy = int(tx - fx * scale), int(ty - fy * scale)
    h, w = a.shape[:2]
    y0, x0 = max(0, oy), max(0, ox); y1, x1 = min(H, oy + h), min(W, ox + w)
    out[y0:y1, x0:x1] = a[y0 - oy:y1 - oy, x0 - ox:x1 - ox]
    return out


def light_char(L, light, rim_shift, rim_col, rim_k=0.6):
    a = L[..., 3]
    rim = np.clip(a - np.roll(a, rim_shift, axis=1), 0, 1)
    rim = cv2.GaussianBlur(rim, (0, 0), 3) * rim_k
    rgb = L[..., :3] * light + rim[..., None] * rim_col
    return np.dstack([rgb, a]).astype(np.float32)


# ================================================================ koridor + asansör kapısı (dış)
EX0, EX1, EY0, EY1 = 330, 750, 560, 1260          # asansör kapı açıklığı (ekran koordinatı)


@lru_cache(None)
def plate_corridor():
    """Koridorun sonunda asansör. Tek nokta perspektif; tavanda floresan, yerde karo."""
    img = np.zeros((H, W, 3), np.float32) + C(26, 28, 30)
    c = Cv(W, H)
    vx, vy = 540, 880
    c.poly([(0, 0), (W, 0), (860, 380), (220, 380)], (40, 42, 44, 255))                   # tavan
    c.poly([(0, 0), (220, 380), (220, 1380), (0, H)], (58, 60, 58, 255))                   # sol duvar
    c.poly([(W, 0), (860, 380), (860, 1380), (W, H)], (52, 54, 52, 255))                   # sağ duvar
    c.poly([(0, H), (220, 1380), (860, 1380), (W, H)], (70, 66, 60, 255))                  # zemin
    for k in range(1, 9):                                                                  # karo çizgileri
        e = (k / 9) ** 1.6; y = 1380 + (H - 1380) * e
        x0 = 220 - 220 * e; x1 = 860 + 220 * e
        c.line([(x0, y), (x1, y)], (54, 50, 46, 255), 3)
    for k in range(-5, 6):
        c.line([(540 + k * 64, 1380), (540 + k * 220, H)], (54, 50, 46, 255), 3)
    c.rect(220, 380, 860, 1380, (66, 68, 66, 255))                                         # arka duvar
    for x in (180, 120, 40):                                                               # yan kapılar (komşular)
        pass
    c.poly([(40, 300), (150, 470), (150, 1420), (40, 1640)], (74, 52, 38, 255))           # sol daire kapısı
    c.poly([(1040, 300), (930, 470), (930, 1420), (1040, 1640)], (70, 50, 36, 255))       # sağ daire kapısı
    c.ell(130, 960, 7, 10, (170, 150, 90, 255)); c.ell(950, 960, 7, 10, (170, 150, 90, 255))
    # asansör çerçevesi (paslanmaz çelik)
    c.rect(EX0 - 40, EY0 - 40, EX1 + 40, EY1, (120, 124, 128, 255))
    c.rect(EX0 - 30, EY0 - 30, EX1 + 30, EY1, (150, 154, 158, 255))
    c.rect(EX0, EY0, EX1, EY1, (20, 20, 22, 255))
    # kat göstergesi kutusu
    c.rect(480, 420, 600, 500, (16, 12, 12, 255), r=8)
    # çağırma düğmesi
    c.rect(800, 860, 840, 960, (130, 134, 138, 255), r=6); c.ell(820, 910, 12, 12, (90, 94, 98, 255))
    # tavan floresanı
    c.poly([(420, 120), (660, 120), (640, 200), (440, 200)], (230, 236, 240, 255))
    img = lay(img, c.arr())
    yy = (YY - 1380) / (H - 1380)
    return img.astype(np.float32)


def door_layer(open_e):
    """Kapı kanatları: açıklık 0..1. Açılınca ortadan iki yana kayar."""
    c = Cv(W, H)
    half = (EX1 - EX0) / 2; sl = half * open_e
    for side in (-1, 1):
        if side < 0:
            x0, x1 = EX0, EX0 + half - sl
        else:
            x0, x1 = EX0 + half + sl, EX1
        if x1 - x0 < 1:
            continue
        c.rect(x0, EY0, x1, EY1, (128, 132, 138, 255))
        for k in range(int(x0) + 6, int(x1), 9):                                         # fırçalanmış çelik
            c.line([(k, EY0), (k, EY1)], (118, 122, 128, 255), 2)
        c.line([(x1 if side < 0 else x0, EY0), (x1 if side < 0 else x0, EY1)], (60, 62, 66, 255), 4)
    return c.arr()


@lru_cache(None)
def plate_cabin_view():
    """Açık kapıdan görünen kabin içi: parlak floresan tavan, ayna arka duvar, yan paneller."""
    img = np.zeros((H, W, 3), np.float32)
    c = Cv(W, H)
    c.rect(EX0, EY0, EX1, EY1, (150, 156, 160, 255))
    c.poly([(EX0, EY0), (EX1, EY0), (690, 640), (390, 640)], (220, 228, 232, 255))        # ışıklı tavan
    c.poly([(EX0, EY0), (390, 640), (390, 1150), (EX0, EY1)], (128, 134, 140, 255))       # sol duvar
    c.poly([(EX1, EY0), (690, 640), (690, 1150), (EX1, EY1)], (118, 124, 130, 255))       # sağ duvar
    c.poly([(EX0, EY1), (390, 1150), (690, 1150), (EX1, EY1)], (70, 64, 60, 255))         # zemin
    c.rect(390, 640, 690, 1150, (96, 104, 112, 255))                                       # ayna
    c.rect(400, 650, 680, 1140, (70, 80, 92, 255))
    c.line([(420, 680), (520, 900)], (130, 140, 150, 255), 6)                              # ayna parlaması
    c.rect(700, 820, 712, 980, (90, 94, 100, 255))                                         # düğme paneli şeridi
    return lay(img, c.arr()).astype(np.float32)


def led_digit(img, txt, cx, cy, size=1.0, col=(255, 70, 50), alpha=1.0):
    c = Cv(W, H, k=1)
    f = font('poppins/700Bold/Poppins_700Bold.ttf', int(64 * size))
    c.text(cx, cy, txt, f, col + (255,))
    a = c.arr()
    g = cv2.GaussianBlur(a[..., 3], (0, 0), 6 * size)
    img = img + g[..., None] * np.array(col, np.float32) / 255 * 0.8 * alpha
    return lay(img, a * np.array([1, 1, 1, alpha], np.float32))


def corridor(t, open_e, inside_flick=1.0, floor_txt='7', dark=1.0):
    img = plate_corridor().copy()
    fl = flick(t, 1.0)
    light = 0.30 + 0.75 * gauss(540, 200, 520, 900) * fl
    light += 0.25 * gauss(540, 900, 380, 600) * open_e * inside_flick
    img = img * light[..., None] * dark
    m = ((XX >= EX0) & (XX < EX1) & (YY >= EY0) & (YY < EY1)).astype(np.float32)[..., None]
    if open_e > 0:
        cab = plate_cabin_view() * (0.9 * inside_flick)
        img = img * (1 - m) + cab * m
        img += gauss(540, 1380, 260, 90)[..., None] * COLD * 0.25 * open_e * inside_flick   # yere düşen ışık
    img = lay(img, door_layer(open_e) * np.array([fl * 0.85 + 0.1] * 3 + [1], np.float32))
    img = led_digit(img, floor_txt, 540, 458, 1.0, alpha=1.0)
    img = add_glow(img, gauss(540, 160, 260, 90), COLD, 0.35 * fl)
    return bottom_dark(img, 0.35)


def shot_corridor(t, u):
    img = corridor(t, 0.0)
    if abs(t - DING) < 0.25:                                                               # ding: göstergenin üstünde ok yanar
        img = add_glow(img, gauss(540, 458, 60, 40), RED, 0.5 * (1 - abs(t - DING) / 0.25))
    return cam(img, 1.0 + 0.06 * u, 540, 900)


def shot_open(t, u):
    e = sm((t - OPEN1) / 0.8)
    img = corridor(t, e)
    return cam(img, 1.02 + 0.05 * u, 540, 900)


def shot_open_dark(t, u):
    ff = flick(t * 2.2, 3.0, 1.0) * (0.55 + 0.45 * flick(t * 3.1, 7.0))
    img = corridor(t, 1.0, inside_flick=ff, dark=0.85)
    z = 1.05 + 0.5 * sm(u / 3.4)
    return cam(img, z, 540, 900, 0, 0)


def shot_bump(t, u):
    e = 1.0
    for b in BUMPS:
        d = t - (b - 0.45)
        if 0 <= d < 0.45:
            e = 1 - 0.75 * sm(d / 0.45)
        elif 0.45 <= d < 0.7:
            e = 0.25 + 0.75 * sm((d - 0.45) / 0.25)
    ff = flick(t * 2.2, 5.0, 1.0)
    img = corridor(t, e, inside_flick=ff, dark=0.85)
    k = max([max(0.0, 1 - abs(t - b) / 0.12) for b in BUMPS])
    return cam(img, 1.2, 540, 900, 6 * k * math.sin(t * 80), 0)


# ================================================================ kat göstergesi (insert)
@lru_cache(None)
def plate_display():
    img = np.zeros((H, W, 3), np.float32) + C(120, 124, 128)
    tex = noise_tex(W, H, 6, 3, 2)[..., None]
    img = img * (0.75 + 0.25 * cv2.resize(tex[:, :, 0], (W, H))[..., None])
    img = img + (np.sin(XX / 3.0) * 0.02)[..., None]
    c = Cv(W, H)
    c.rect(250, 520, 830, 1180, (40, 40, 44, 255), r=30)
    c.rect(270, 540, 810, 1160, (10, 8, 8, 255), r=22)
    img = lay(img, c.arr())
    return cv2.GaussianBlur(img, (0, 0), 1.0).astype(np.float32)


def shot_display(t, u):
    img = plate_display().copy()
    img *= (0.55 + 0.5 * gauss(540, 300, 700, 900))[..., None] * flick(t, 2, 0.6)
    n = sum(1 for f in FLOORS if t >= f)
    txt = str(max(0, n))
    c = Cv(W, H, k=1)
    c.text(540, 860, txt, F_LED, (255, 60, 40, 255))
    if n < 7:
        c.poly([(540, 600), (590, 670), (490, 670)], (255, 60, 40, 255))                   # yukarı ok
    a = c.arr()
    g = cv2.GaussianBlur(a[..., 3], (0, 0), 18)
    img = img + g[..., None] * RED * 0.6
    img = lay(img, a)
    last = max([f for f in FLOORS if f <= t] or [-9])
    img = img + gauss(540, 860, 300, 300)[..., None] * RED * 0.25 * max(0, 1 - (t - last) / 0.2)
    return bottom_dark(cam(img, 1.0 + 0.08 * u, 540, 860), 0.3)


# ================================================================ 'sen' yakın plan
@lru_cache(None)
def plate_face_bg():
    img = vgrad(C(22, 22, 26), C(10, 10, 12))
    c = Cv(W, H)
    c.rect(700, 200, 1100, 1500, (60, 62, 66, 255))                                        # aralık kapı: koridor ışığı
    c.rect(-50, 900, 300, 1400, (40, 30, 24, 255))
    img = lay(img, c.arr())
    img = cv2.GaussianBlur(img, (0, 0), 22)
    img = bokeh(img, [(900, 300, 60, COLD, 0.25), (960, 700, 80, COLD, 0.18), (120, 1200, 70, WARM, 0.25), (220, 1450, 40, WARM, 0.2)])
    return img.astype(np.float32)


@lru_cache(None)
def man_layers(scale=1.05, ty=700):
    light = 0.40 + 0.6 * (0.9 * gauss(1000, 600, 560, 900)[..., None] * C(190, 210, 240) +
                          0.45 * gauss(80, 1300, 520, 520)[..., None] * C(255, 190, 140))
    out = {}
    for key, kw in [('o', {}), ('c', {'closed': True}), ('l', {'look': 1.0, 'fear': 1}), ('f', {'fear': 1, 'pale': 0.7, 'look': 0.6}), ('fc', {'fear': 1, 'pale': 0.7, 'closed': True})]:
        L = place(chars.man(**kw), scale, 500, 580, 540, ty)
        out[key] = light_char(L, light, -10, C(180, 210, 250), 0.7)
    return out


def shot_face(t, u):
    img = plate_face_bg().copy()
    img = img * flick(t, 1.0, 0.5)
    blink = any(abs(t - b) < 0.07 for b in (0.9, 2.5))
    L = man_layers()['c' if blink else ('l' if t >= DING else 'o')]
    dy = int(round(4 * math.sin(2 * math.pi * t / 3.4)))
    img = lay(img, np.roll(L, dy, axis=0))
    if t >= DING:                                                                          # ding: sağdan kırmızı ışık yüze vuruyor
        g = 0.35 + 0.65 * max(0.0, 1 - (t - DING) / 0.6)
        img = img + gauss(1080, 650, 420, 700)[..., None] * RED * 0.4 * g
    z = 1.0 + 0.05 * u + (0.08 * sm((t - DING) / 0.3) if t >= DING else 0)
    return bottom_dark(cam(img, z, 540, 760), 0.3)


def shot_face_pale(t, u):
    img = plate_face_bg().copy() * 0.7
    L = man_layers(1.45, 800)['f']
    sx = int(round(3 * math.sin(t * 47))); sy = int(round(2 * math.cos(t * 39)))
    img = lay(img, np.roll(np.roll(L, sy, 0), sx, 1))
    return bottom_dark(cam(img, 1.0 + 0.04 * u, 540, 760), 0.3)


# ================================================================ Rıza Amca
@lru_cache(None)
def riza_layers():
    bg = vgrad(C(40, 28, 20), C(16, 12, 10))
    bg = bokeh(bg, [(130, 520, 90, WARM, 0.4), (220, 330, 50, WARM, 0.25), (950, 450, 70, WARM, 0.15), (900, 1250, 90, C(255, 120, 60), 0.12),
                    (100, 1250, 70, WARM, 0.2)])
    light = 0.42 + 0.58 * gauss(120, 560, 680, 860)[..., None] * C(255, 205, 160)
    L = light_char(place(chars.riza(), 1.0, 500, 620, 520, 720), light, 10, C(255, 200, 150), 0.5)
    return bg.astype(np.float32), L


_ENV = None


def voice_env():
    global _ENV
    if _ENV is None:
        import subprocess
        a = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', '/home/user/esik-araclar/asansor/ses.wav', '-f', 'f32le', '-ac', '1',
                                          '-ar', '24000', '-'], capture_output=True).stdout, np.float32)
        hop = 400; n = len(a) // hop
        r = np.sqrt((a[:n * hop].reshape(n, hop) ** 2).mean(1))
        r = r / (np.percentile(r, 95) + 1e-9)
        _ENV = np.convolve(r, np.ones(3) / 3, 'same')
    return _ENV


def mouth_open(t, a, b):
    if not (a <= t <= b):
        return 0.0
    e = voice_env(); i = int(t * 60)
    return float(np.clip(e[min(i, len(e) - 1)], 0, 1))


def shot_riza(t, u):
    bg, L = riza_layers()
    dy = int(round(4 * math.sin(2 * math.pi * t / 3.4)))
    img = lay(bg.copy(), np.roll(L, dy, axis=0))
    mo = mouth_open(t, 14.10, 16.90)
    mx = int(520 + (chars.RIZA_MOUTH[0] - 500) * 1.0); my = int(720 + (chars.RIZA_MOUTH[1] - 620) * 1.0) + dy
    u8 = (np.clip(img, 0, 1) * 255).astype(np.uint8).copy()
    h = 3 + 14 * mo
    cv2.ellipse(u8, (mx * 4, int(my * 4)), (int(26 * 4), int(h * 4)), 0, 0, 360, (130, 70, 66), -1, cv2.LINE_AA, shift=2)
    if mo > 0.15:
        cv2.ellipse(u8, (mx * 4, int(my * 4)), (int(20 * 4), int((h - 3) * 4)), 0, 0, 360, (40, 16, 16), -1, cv2.LINE_AA, shift=2)
        cv2.ellipse(u8, (mx * 4, int((my - h + 4) * 4)), (int(14 * 4), int(3 * 4)), 0, 0, 360, (220, 214, 200), -1, cv2.LINE_AA, shift=2)
    img = u8.astype(np.float32) / 255
    z = 1.0 + 0.04 * u
    if t >= 15.44:                                                                         # "sakın": ani yakınlaşma
        z += 0.22 * sm((t - 15.44) / 0.18)
    return bottom_dark(cam(img, z, 540, 760), 0.3)


# ================================================================ ayna: içeride karaltı
@lru_cache(None)
def plate_mirror():
    img = np.zeros((H, W, 3), np.float32) + C(110, 118, 126)
    c = Cv(W, H)
    c.rect(120, 160, 960, 1500, (60, 66, 74, 255))                                         # ayna çerçeve
    c.rect(140, 180, 940, 1480, (36, 42, 50, 255))
    c.poly([(140, 180), (940, 180), (760, 330), (320, 330)], (70, 78, 88, 255))            # aynada tavan yansıması
    c.rect(330, 236, 750, 300, (200, 210, 220, 255))
    c.poly([(140, 1480), (320, 1300), (760, 1300), (940, 1480)], (40, 38, 38, 255))
    img = lay(img, c.arr())
    L = place(chars.shadow_man(), 0.95, 500, 580, 560, 820)
    L = np.asarray(Image.fromarray((L * 255).astype(np.uint8)).rotate(4, resample=Image.BICUBIC, center=(560, 820))).astype(np.float32) / 255
    m = ((XX > 140) & (XX < 940) & (YY > 180) & (YY < 1480)).astype(np.float32)
    L[..., 3] *= m
    return img.astype(np.float32), L


def shot_mirror(t, u):
    img, L = plate_mirror()
    ff = flick(t * 2.5, 9.0, 1.0)
    img = img * (0.25 + 0.75 * gauss(540, 260, 500, 700)[..., None]) * ff
    a = sm(u / 0.6)
    LL = L.copy(); LL[..., 3] *= a * (0.9 if ff > 0.5 else 0.6)
    img = lay(img, LL)
    img += gauss(540, 300, 360, 140)[..., None] * COLD * 0.3 * ff
    return bottom_dark(cam(img, 1.0 + 0.06 * u, 540, 800), 0.3)


# ================================================================ telefon (POV)
F_PH = font('poppins/500Medium/Poppins_500Medium.ttf', 34)
F_PHB = font('poppins/600SemiBold/Poppins_600SemiBold.ttf', 34)


@lru_cache(None)
def plate_phone_bg():
    img = corridor(0.0, 1.0)
    img = cv2.GaussianBlur(img, (0, 0), 14) * 0.6
    return img.astype(np.float32)


@lru_cache(None)
def phone_sprite(n_bubbles, notif):
    p = Cv(W, H)
    sk = (230, 190, 162, 255); skd = (200, 156, 132, 255)
    p.poly(spline([(360, 1950), (340, 1460), (400, 1330), (700, 1330), (770, 1480), (750, 1950)]), sk)
    p.rect(330, 300, 750, 1440, (14, 14, 16, 255), r=50)
    p.rect(346, 316, 734, 1424, (16, 18, 22, 255), r=38)
    p.rect(346, 316, 734, 430, (30, 34, 40, 255), r=38)
    p.ell(400, 376, 28, 28, (140, 120, 90, 255))
    p.text(445, 362, 'Rıza Amca (Kapıcı)', F_PH, (240, 240, 244, 255), anchor='lm')
    p.text(445, 398, 'çevrimiçi', font('poppins/500Medium/Poppins_500Medium.ttf', 24), (120, 220, 140, 255), anchor='lm')
    msgs = ['Neredesin?', 'Az önce seni\nasansörde gördüm', 'Aşağı iniyordun.']
    y = 500
    for i in range(n_bubbles):
        lines = msgs[i].split('\n'); hgt = 30 + 46 * len(lines)
        bw = max(F_PHB.getlength(l) for l in lines) + 60
        p.rect(370, y, 370 + bw, y + hgt, (44, 48, 56, 255), r=22)
        for j, ln in enumerate(lines):
            p.text(392, y + 38 + j * 46, ln, F_PHB, (236, 236, 240, 255), anchor='lm')
        p.text(370 + bw - 14, y + hgt - 14, '03:00', font('poppins/500Medium/Poppins_500Medium.ttf', 20), (150, 150, 160, 255), anchor='rm')
        y += hgt + 24
    if notif:
        p.rect(366, 340, 714, 470, (240, 240, 244, 255), r=24)
        p.ell(410, 405, 26, 26, (60, 180, 90, 255))
        p.text(450, 382, 'Rıza Amca (Kapıcı)', F_PH, (20, 20, 24, 255), anchor='lm')
        p.text(450, 428, '1 yeni mesaj', font('poppins/500Medium/Poppins_500Medium.ttf', 28), (80, 80, 90, 255), anchor='lm')
    for k in range(4):
        p.ell(336, 1100 + k * 70, 32, 30, sk); p.line([(322, 1100 + k * 70), (352, 1100 + k * 70)], skd, 3)
    p.ell(752, 1180, 30, 70, sk)
    P = p.arr()
    P = np.asarray(Image.fromarray((P * 255).astype(np.uint8)).rotate(-5, resample=Image.BICUBIC, center=(540, 1100))).astype(np.float32) / 255
    P[..., :3] += gauss(540, 800, 260, 420)[..., None] * C(90, 100, 140) * 0.35 * P[..., 3:4]
    return P


def shot_phone(t, u):
    img = plate_phone_bg().copy()
    n = sum(1 for b in BUBBLES if t >= b)
    P = phone_sprite(n, n == 0 and t >= 25.0)
    bz = max([max(0.0, 1 - abs(t - b) / 0.35) for b in BUZZ] + [0])
    dx = 7 * bz * math.sin(t * 140)
    img += gauss(540, 800, 380, 600)[..., None] * C(80, 90, 130) * 0.25
    Pm = cam(P, 1.0 + 0.03 * u, 540, 1100, dx, 150)
    return lay(img, Pm)


# ================================================================ düğme paneli: eksi 4
@lru_cache(None)
def plate_panel():
    img = np.zeros((H, W, 3), np.float32) + C(130, 134, 140)
    img = img + (np.sin(XX / 2.5) * 0.015 + np.sin(XX / 11.0) * 0.01)[..., None]
    c = Cv(W, H)
    c.rect(300, 220, 780, 1400, (100, 104, 110, 255), r=20)
    c.rect(310, 230, 770, 1390, (150, 154, 160, 255), r=16)
    f = font('poppins/600SemiBold/Poppins_600SemiBold.ttf', 50)
    labels = ['7', '6', '5', '4', '3', '2', '1', '0']
    for i, lb in enumerate(labels):
        x = 440 if i % 2 == 0 else 640; y = 320 + (i // 2) * 200
        c.ell(x, y, 62, 62, (90, 94, 100, 255)); c.ell(x, y, 54, 54, (196, 200, 206, 255))
        c.ell(x, y, 44, 44, (176, 180, 186, 255)); c.text(x, y, lb, f, (50, 52, 58, 255))
    c.ell(540, 1180, 62, 62, (90, 94, 100, 255)); c.ell(540, 1180, 54, 54, (196, 200, 206, 255))
    c.ell(540, 1180, 44, 44, (176, 180, 186, 255))
    img = lay(img, c.arr())
    return img.astype(np.float32)


def shot_panel(t, u):
    img = plate_panel().copy()
    img *= (0.35 + 0.7 * gauss(540, 300, 600, 900))[..., None] * flick(t, 4, 0.7)
    on = t >= MINUS4
    col = (255, 60, 40) if on else (60, 62, 68)
    c = Cv(W, H, k=1)
    c.text(540, 1180, '-4', font('poppins/700Bold/Poppins_700Bold.ttf', 58), col + (255,))
    a = c.arr()
    if on:
        p = 0.85 + 0.15 * math.sin(t * 9)
        img += gauss(540, 1180, 120, 120)[..., None] * RED * 0.7 * p
        img += cv2.GaussianBlur(a[..., 3], (0, 0), 10)[..., None] * RED * 0.9
        img *= 1 - 0.0 * 0
    img = lay(img, a)
    z = 1.0 + 0.08 * u
    if on:
        z += 0.55 * sm((t - MINUS4) / 1.1)
    cy = 760 + 420 * sm((t - MINUS4) / 1.1) if on else 760
    return bottom_dark(cam(img, z, 540, cy, 0, 760 - cy), 0.25)


# ================================================================ asansör boşluğu (aşağı bakış)
@lru_cache(None)
def plate_shaft():
    img = np.zeros((H, W, 3), np.float32) + C(8, 8, 10)
    vx, vy = 540, 980
    # dört duvar perspektif: halkalar
    for k in range(26, 0, -1):
        e = (k / 26) ** 2.2
        hw, hh = 40 + 560 * e, 60 + 1100 * e
        g = 0.03 + 0.10 * e
        if k % 4 == 0:
            cv2.rectangle(img, (int(vx - hw), int(vy - hh)), (int(vx + hw), int(vy + hh)), (g * 0.95, g, g * 1.08), 4)
    c = Cv(W, H)
    for sx in (-1, 1):                                                                     # raylar
        c.poly([(vx + sx * 30, vy), (vx + sx * 36, vy), (vx + sx * 420, -100), (vx + sx * 380, -100)], (70, 72, 76, 255))
        c.poly([(vx + sx * 30, vy), (vx + sx * 36, vy), (vx + sx * 420, 2100), (vx + sx * 380, 2100)], (60, 62, 66, 255))
    for dx in (-60, -20, 20, 60):                                                          # halatlar
        c.line([(vx + dx * 0.15, vy), (vx + dx * 3.5, -100)], (30, 30, 32, 255), 5)
    img = lay(img, c.arr())
    img *= (0.25 + 0.9 * (1 - ssa(np.hypot(XX - vx, (YY - vy) * 0.55) / 700)))[..., None] * 0.9 + 0.1
    return img.astype(np.float32)


def shot_shaft(t, u):
    img = plate_shaft().copy()
    g = 0.15 + 0.85 * sm((t - 35.0) / 1.4)
    img += gauss(540, 980, 70, 90)[..., None] * RED * 0.9 * g
    img += gauss(540, 980, 260, 380)[..., None] * RED * 0.18 * g
    rot = 2.0 * math.sin(u * 0.8)
    return bottom_dark(cam(img, 1.0 + 0.18 * u, 540, 980, 0, 0, rot), 0.25)


# ================================================================ son kart: dışarıdan apartman
@lru_cache(None)
def plate_building():
    img = vgrad(C(6, 8, 18), C(26, 30, 46), 0, 1500)
    img += gauss(860, 360, 300)[..., None] * C(120, 130, 170) * 0.15
    c = Cv(W, H)
    c.poly([(0, 1200), (140, 1150), (160, 1000), (260, 1000), (280, 1120), (1080, 1100), (1080, H), (0, H)], (14, 16, 22, 255))
    bx0, bx1, by0, by1 = 300, 780, 280, 1560
    c.rect(bx0, by0, bx1, by1, (40, 40, 46, 255))
    c.rect(bx0 - 14, by0 - 20, bx1 + 14, by0, (30, 30, 36, 255))
    rows = 8; fh = (by1 - by0 - 80) / rows
    for r in range(rows):
        y = by0 + 40 + r * fh
        for k, x in enumerate((340, 450, 630, 700)):
            lit = (r == 0 and k == 1)
            c.rect(x, y + 18, x + 54, y + fh - 40, (255, 196, 130, 255) if lit else (16, 18, 24, 255))
        c.rect(546, y + 10, 600, y + fh - 10, (24, 26, 30, 255))                          # asansör kuyusu camı
    c.rect(510, by1 - 130, 570, by1, (30, 24, 20, 255))
    img = lay(img, c.arr())
    img = add_glow(img, gauss(477, 280 + 40 + fh / 2 + 10, 120, 90), WARM, 0.25)
    return img.astype(np.float32)


def shot_building(t, u):
    img = plate_building().copy()
    by0, by1 = 280, 1560; fh = (by1 - by0 - 80) / 8
    k = int(min(7, max(0, (u - 0.5) / 0.9)))                                               # asansör ışığı aşağı iniyor
    y = by0 + 40 + k * fh
    img += gauss(573, y + fh / 2, 30, fh * 0.45)[..., None] * RED * 0.6
    img = cam(img, 0.82, 540, 960, 0, 260) * 0.55
    img *= (1 - 0.55 * gauss(540, 640, 600, 420) - 0.6 * gauss(540, 1520, 380, 150))[..., None]
    return img


# ================================================================ kurgu
END = 37.0
SHOTS = [(0.00, shot_face), (2.98, shot_corridor), (5.80, shot_display), (10.10, shot_open), (12.20, shot_riza),
         (17.10, shot_open_dark), (20.55, shot_face_pale), (21.50, shot_mirror), (23.55, shot_phone), (30.45, shot_bump),
         (31.70, shot_panel), (34.55, shot_shaft), (END, shot_building)]


def scene(t):
    i = max(k for k in range(len(SHOTS)) if SHOTS[k][0] <= t)
    t0, fn = SHOTS[i]
    return fn(t, t - t0)
