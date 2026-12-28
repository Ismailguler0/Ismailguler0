"""SAKIN BİNME · Bölüm 2 – sinematik çekimler (Bölüm 1'in karakterleri, koridoru, asansörü, telefonu yeniden kullanılır)."""
import math, sys
from functools import lru_cache
import numpy as np, cv2
from PIL import Image
sys.path.insert(0, '/home/user/esik-araclar/asansor/sin')
from common import *
import chars
import scenes as S1

WARM, COLD, RED = S1.WARM, S1.COLD, S1.RED
flick, place, light_char = S1.flick, S1.place, S1.light_char

# ---------------------------------------------------------------- ses zamanları (kesilmiş ses)
LOCKS = [(2.30, 2.75), (11.95, 12.40), (42.30, 42.75)]       # kilit dönüşleri (başlangıç, bitiş)
DING = 7.30
INSIDE = 12.92                                              # "Bu sefer içeriden"
LIGHT_ON = 16.20                                            # "ışık"
VOICE = 21.18                                               # "senin sesin"
BUZZ = [25.30, 25.80]
BUBBLES = [27.08, 28.62, 30.18]
SLIDE = (32.80, 33.60)
END, LOOP = 34.15, 41.45
FLASH_T = [(INSIDE, 0.5), (LIGHT_ON, 0.55), (VOICE, 1.0)]


def lock_angle(t):
    """0 = yatay (kilitli), 90 = dikey (açık). Her kilit çekiminde baştan kilitli başlar."""
    for a, b in LOCKS:
        if t < a - 1.2:
            continue
        if t < a:
            return 0.0
        if t < b + 4:
            e = sm((t - a) / (b - a))
            j = 6 * math.sin((t - a) * 40) * (1 - e) if t < b else 0.0              # tutuk tutuk dönüyor
            return 90 * e + j
    return 0.0


# ================================================================ kilit (yakın plan)
@lru_cache(None)
def plate_lock():
    img = vgrad(C(70, 46, 32), C(34, 22, 16))
    tex = noise_tex(W, H, 40, 5, 3)
    grain = (np.sin(XX / 7.0 + tex * 9) * 0.5 + 0.5) * 0.10 + tex * 0.10
    img = img * (0.85 + grain)[..., None]
    c = Cv(W, H)
    c.rect(150, 0, 170, H, (40, 26, 18, 255)); c.rect(910, 0, 930, H, (40, 26, 18, 255))      # kapı panel çizgileri
    c.ell(540, 820, 190, 190, (120, 86, 40, 255)); c.ell(540, 820, 176, 176, (176, 132, 64, 255))   # pirinç rozet
    c.ell(540, 820, 150, 150, (150, 108, 50, 255))
    c.ell(540, 1210, 70, 70, (120, 86, 40, 255)); c.ell(540, 1210, 58, 58, (170, 128, 62, 255))     # silindir
    c.rect(532, 1170, 548, 1250, (40, 28, 18, 255), r=6)                                            # anahtar yuvası
    # kapı zinciri
    c.rect(690, 380, 790, 420, (150, 150, 156, 255), r=8)
    for k in range(7):
        x = 740 - k * 30; y = 430 + k * 22 + 8 * math.sin(k * 0.7)
        c.ell(x, y, 16, 11, None, (170, 170, 176, 255), 6)
    img = lay(img, c.arr())
    return img.astype(np.float32)


def stadium(cx, cy, L, R, ang):
    pts = []
    for k in range(13):
        a = math.pi / 2 + math.pi * k / 12; pts.append((L / 2 + R * math.cos(a) * -1 * -1, R * math.sin(a)))
    pts = [(-L / 2 + R * math.cos(math.pi / 2 + math.pi * k / 12), R * math.sin(math.pi / 2 + math.pi * k / 12)) for k in range(13)]
    pts += [(L / 2 + R * math.cos(-math.pi / 2 + math.pi * k / 12), R * math.sin(-math.pi / 2 + math.pi * k / 12)) for k in range(13)]
    ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    return [(cx + x * ca - y * sa, cy + x * sa + y * ca) for x, y in pts]


def shot_lock(t, u):
    img = plate_lock().copy()
    ang = lock_angle(t)
    c = Cv(W, H)
    c.poly(stadium(546, 832, 250, 40, ang), (20, 14, 10, 150))                                      # gölge
    c.poly(stadium(540, 820, 250, 40, ang), (196, 150, 74, 255))
    c.poly(stadium(540, 812, 220, 22, ang), (226, 184, 104, 255))
    c.ell(540, 820, 30, 30, (150, 108, 50, 255))
    img = lay(img, c.arr())
    turning = any(a <= t < b for a, b in LOCKS)
    fl = flick(t, 4.0, 0.5)
    light = 0.30 + 0.85 * gauss(260, 260, 700, 900) * fl + 0.25 * gauss(540, 1900, 800, 260)
    img = img * light[..., None]
    img += gauss(540, 1880, 700, 120)[..., None] * COLD * 0.30                                        # kapının altından soğuk ışık
    img += gauss(540, 820, 230, 230)[..., None] * WARM * 0.06
    k = max([max(0.0, 1 - abs(t - b) / 0.15) for a, b in LOCKS])
    z = 1.0 + 0.07 * u + (0.10 * sm((t - LOCKS[1][0]) / 0.4) if LOCKS[1][0] <= t < LOCKS[1][0] + 3 else 0)
    return bottom_dark(cam(img, z, 540, 820, 5 * k * math.sin(t * 90), 0), 0.3)


# ================================================================ kapı deliğinden koridor (balık gözü)
@lru_cache(None)
def fish_maps():
    R = 440; cx, cy = 540, 860
    dx, dy = XX - cx, YY - cy; r = np.hypot(dx, dy) / R
    rs = np.clip(r, 0, 1); src = np.tan(rs * 1.0) / math.tan(1.0) * 1.15
    hyp = np.maximum(np.hypot(dx, dy), 1e-6)
    mx = (cx + dx / hyp * src * R * 1.05).astype(np.float32)
    my = (cy - 40 + dy / hyp * src * R * 1.05).astype(np.float32)
    mask = ssa((1 - r) / 0.04).astype(np.float32)
    return mx, my, mask


def shot_peep(t, u):
    ff = S1.flick(t * 2.2, 3.0, 1.0) * (0.6 + 0.4 * S1.flick(t * 3.1, 7.0))
    cor = S1.corridor(t, 1.0, inside_flick=ff, dark=0.9)
    cor = cam(cor, 1.25, 540, 900)
    mx, my, mask = fish_maps()
    img = cv2.remap(cor, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    img = img * (0.35 + 0.65 * ssa(1 - np.hypot(XX - 540, YY - 860) / 520))[..., None]
    img = img * mask[..., None]
    c = Cv(W, H); c.ell(540, 860, 452, 452, None, (60, 50, 34, 255), 14)
    img = lay(img, c.arr())
    return cam(img, 1.0 + 0.04 * u, 540, 860, 3 * math.sin(t * 1.7), 2 * math.sin(t * 1.3))


# ================================================================ hol + mutfak kapısı
KX0, KX1, KY0, KY1 = 410, 670, 600, 1260


@lru_cache(None)
def plate_hall():
    img = np.zeros((H, W, 3), np.float32)
    c = Cv(W, H)
    c.poly([(0, 0), (W, 0), (KX1 + 80, KY0 - 120), (KX0 - 80, KY0 - 120)], (34, 34, 32, 255))            # tavan
    c.poly([(0, 0), (KX0 - 80, KY0 - 120), (KX0 - 80, KY1 + 80), (0, H)], (52, 58, 50, 255))             # sol duvar (duvar kâğıdı)
    c.poly([(W, 0), (KX1 + 80, KY0 - 120), (KX1 + 80, KY1 + 80), (W, H)], (48, 54, 46, 255))
    c.poly([(0, H), (KX0 - 80, KY1 + 80), (KX1 + 80, KY1 + 80), (W, H)], (70, 48, 32, 255))              # ahşap zemin
    for k in range(-6, 7):
        c.line([(540 + k * 40, KY1 + 80), (540 + k * 170, H)], (54, 36, 24, 255), 3)
    c.rect(KX0 - 80, KY0 - 120, KX1 + 80, KY1 + 80, (60, 66, 58, 255))                                    # arka duvar
    c.rect(KX0 - 16, KY0 - 16, KX1 + 16, KY1, (90, 70, 52, 255))                                          # kapı kasası
    for x in (60, 1020):                                                                                  # duvarda çerçeveler
        pass
    c.poly([(60, 420), (230, 560), (230, 860), (60, 800)], (30, 26, 22, 255))
    c.poly([(1020, 420), (850, 560), (850, 860), (1020, 800)], (30, 26, 22, 255))
    img = lay(img, c.arr())
    wall = noise_tex(W, H, 18, 9, 2)
    img = img * (0.9 + 0.12 * wall)[..., None]
    return img.astype(np.float32)


@lru_cache(None)
def plate_kitchen_in():
    img = np.zeros((H, W, 3), np.float32) + C(150, 104, 66)
    c = Cv(W, H)
    c.rect(KX0, KY0, KX1, KY0 + 140, (170, 120, 76, 255))
    c.rect(KX0, 1010, KX1, KY1, (90, 60, 40, 255))                                                        # masa
    c.rect(KX0, 1000, KX1, 1020, (120, 82, 54, 255))
    for x in (500, 590):                                                                                  # iki bardak
        c.poly([(x - 12, 960), (x + 12, 960), (x + 8, 1000), (x - 8, 1000)], (110, 30, 16, 255))
    c.line([(540, KY0), (540, 690)], (40, 30, 24, 255), 3)                                                # sarkan lamba
    c.poly([(510, 690), (570, 690), (590, 720), (490, 720)], (60, 44, 32, 255))
    img = lay(img, c.arr())
    return img.astype(np.float32)


@lru_cache(None)
def shadow_in_door():
    L = place(chars.shadow_man(), 0.62, 500, 580, 540, 930)
    return L


def hall(t, lit, figure=0.0):
    img = plate_hall().copy()
    ff = flick(t, 6.0, 0.6) if lit else 1.0
    m = ((XX >= KX0) & (XX < KX1) & (YY >= KY0) & (YY < KY1)).astype(np.float32)[..., None]
    amb = 0.16
    img = img * amb
    img += gauss(80, 500, 260, 700)[..., None] * C(120, 140, 190) * 0.10 * img.mean() * 0 + gauss(0, 700, 300, 900)[..., None] * C(60, 70, 100) * 0.08
    if lit > 0:
        kin = plate_kitchen_in() * (0.35 + 0.75 * gauss(540, 700, 240, 420)[..., None]) * lit * ff
        kin += gauss(540, 712, 40, 26)[..., None] * C(255, 220, 160) * 1.2 * lit * ff
        img = img * (1 - m) + kin * m
        spill = np.zeros((H, W), np.float32)
        pts = np.array([(KX0, KY1), (KX1, KY1), (KX1 + 260, H), (KX0 - 260, H)], np.int32)
        cv2.fillPoly(spill, [pts], 1.0); spill = cv2.GaussianBlur(spill, (0, 0), 40)
        img += spill[..., None] * WARM * 0.22 * lit * ff
        img += gauss(540, 900, 380, 600)[..., None] * WARM * 0.10 * lit * ff
    else:
        img = img * (1 - m) + C(8, 7, 7) * m
    if figure > 0:
        L = shadow_in_door().copy()
        L[..., :3] *= 0.15
        a = L[..., 3]; rim = np.clip(a - np.roll(a, 8, axis=1), 0, 1) + np.clip(a - np.roll(a, -8, axis=1), 0, 1)
        L[..., 3] *= figure * m[..., 0]
        img = lay(img, L)
        img += cv2.GaussianBlur(rim, (0, 0), 3)[..., None] * WARM * 0.5 * figure * lit * m
    return bottom_dark(img, 0.35)


def shot_hall_light(t, u):
    lit = 0.0
    if t >= LIGHT_ON:
        d = t - LIGHT_ON
        lit = 1.0 if (d > 0.35 or int(d * 30) % 3 != 1) else 0.2                   # floresan gibi titreyerek yanıyor
    img = hall(t, lit)
    z = 1.0 + 0.05 * u + (0.10 * sm((t - LIGHT_ON) / 0.25) if t >= LIGHT_ON else 0)
    return cam(img, z, 540, 930)


def shot_hall_dim(t, u):
    img = hall(t, 0.75)
    return cam(img, 1.08 + 0.10 * u, 540, 930)


def shot_hall_figure(t, u):
    img = hall(t, 0.85, figure=sm(u / 0.5))
    sx = 2 * math.sin(t * 31)
    return cam(img, 1.12 + 0.14 * sm(u / 2.4), 540, 930, sx, 0)


# ================================================================ iki çay bardağı (yakın plan)
YS = [0, .03, .10, .22, .32, .44, .56, .64, .76, .88, .97, 1]
RS = [.50, .70, .84, .90, .88, .76, .64, .64, .74, .88, .98, 1]


def glass_layer(cx, yb, R, Hh, spoon=False):
    c = Cv(W, H)
    prof = [(np.interp(y, YS, RS) * R, yb - y * Hh) for y in np.linspace(0, 1, 40)]
    left = [(cx - r, y) for r, y in prof]; right = [(cx + r, y) for r, y in prof][::-1]
    c.ell(cx, yb + 8, R * 1.9, R * 0.36, (236, 232, 226, 255))                                             # tabak
    c.ell(cx, yb + 8, R * 1.9, R * 0.36, None, (200, 160, 70, 255), 4)
    for k in range(12):
        a = k / 12 * 2 * math.pi
        c.ell(cx + math.cos(a) * R * 1.55, yb + 8 + math.sin(a) * R * 0.28, 7, 4, (196, 40, 40, 255))
    c.poly(left + right, (210, 220, 226, 70))                                                              # cam gövde
    tea = [(cx - r * 0.96, y) for r, y in prof if y >= yb - 0.86 * Hh]
    tea += [(cx + r * 0.96, y) for r, y in prof if y >= yb - 0.86 * Hh][::-1]
    c.poly(tea, (92, 20, 10, 245))
    ty = yb - 0.86 * Hh; tr = np.interp(0.86, YS, RS) * R * 0.96
    c.ell(cx, ty, tr, tr * 0.16, (120, 34, 16, 255))
    if spoon:
        c.line([(cx + 10, ty + 40), (cx + R * 0.7, yb - Hh * 1.18)], (200, 204, 210, 255), 6)
    c.line([(cx - R * 0.62, yb - Hh * 0.2), (cx - R * 0.55, yb - Hh * 0.45)], (255, 255, 255, 200), 5)    # parlamalar
    c.line([(cx - R * 0.7, yb - Hh * 0.72), (cx - R * 0.82, yb - Hh * 0.92)], (255, 255, 255, 180), 5)
    c.line(left, (230, 236, 240, 160), 3); c.line(right, (230, 236, 240, 160), 3)
    c.ell(cx, yb - Hh, R, R * 0.16, None, (240, 244, 246, 200), 3)
    return c.arr()


@lru_cache(None)
def plate_tea():
    img = vgrad(C(52, 36, 24), C(24, 16, 12))
    img = bokeh(img, [(160, 380, 90, WARM, 0.35), (880, 300, 70, WARM, 0.25), (540, 220, 120, C(255, 200, 130), 0.45),
                      (980, 760, 60, COLD, 0.12), (90, 860, 70, WARM, 0.18)])
    img = cv2.GaussianBlur(img, (0, 0), 6)
    c = Cv(W, H); c.rect(0, 1120, W, H, (78, 52, 34, 255))
    img = lay(img, c.arr())
    for x, sp in ((350, True), (730, False)):
        img = lay(img, glass_layer(x, 1150, 118, 300, sp))
    img += (gauss(350, 1000, 80, 120) + gauss(730, 1000, 80, 120))[..., None] * C(255, 110, 50) * 0.18   # çayın içinden parıltı
    return img.astype(np.float32)


def steam(t, x, y, seed):
    s = np.zeros((H, W), np.float32)
    for k in range(9):
        p = ((t * 0.35 + k / 9 + seed * 0.13) % 1.0)
        sx = x + 40 * math.sin(p * 6 + k + seed) * p
        sy = y - p * 520
        s += gauss(sx, sy, 26 + 60 * p, 40 + 50 * p) * (1 - p) * 0.25 * min(1, p * 6)
    return s


def shot_tea(t, u):
    img = plate_tea().copy()
    img *= (0.55 + 0.55 * gauss(540, 300, 600, 900))[..., None] * flick(t, 8.0, 0.3)
    st = steam(t, 350, 820, 1) + steam(t, 730, 820, 2)
    img += st[..., None] * C(220, 226, 232) * 0.5
    return bottom_dark(cam(img, 1.0 + 0.07 * u, 540, 960, -12 * u, 0), 0.3)


# ================================================================ sandalye geri kayıyor
@lru_cache(None)
def plate_kitchen():
    img = vgrad(C(120, 84, 56), C(70, 48, 34), 0, 1100)
    c = Cv(W, H)
    c.rect(0, 1080, W, H, (66, 44, 30, 255))                                                              # zemin
    for k in range(9):
        c.line([(0, 1100 + k * 60), (W, 1100 + k * 60)], (54, 36, 24, 255), 3)
    c.rect(700, 300, 980, 700, (40, 54, 80, 255)); c.rect(712, 312, 968, 688, (24, 34, 56, 255))         # gece penceresi
    c.line([(840, 312), (840, 688)], (60, 70, 90, 255), 6)
    c.line([(540, 0), (540, 330)], (40, 30, 24, 255), 4)                                                  # sarkan lamba
    c.poly([(470, 330), (610, 330), (660, 400), (420, 400)], (60, 44, 32, 255))
    c.rect(120, 880, 700, 910, (110, 74, 48, 255))                                                        # masa üstü
    c.rect(140, 910, 168, 1220, (80, 54, 36, 255)); c.rect(652, 910, 680, 1220, (80, 54, 36, 255))       # masa ayakları
    img = lay(img, c.arr())
    for x in (300, 470):
        g = glass_layer(x, 880, 34, 86, False)
        img = lay(img, g)
    return img.astype(np.float32)


def chair_layer(dx, tilt):
    c = Cv(W, H)
    x0 = 610 + dx
    col, cold = (120, 80, 50, 255), (90, 60, 38, 255)
    c.rect(x0, 960, x0 + 200, 990, col)                                                                   # oturak
    c.rect(x0 + 6, 990, x0 + 24, 1230, cold); c.rect(x0 + 176, 990, x0 + 194, 1230, cold)                # ayaklar
    c.rect(x0 + 176, 660, x0 + 200, 990, col)                                                             # arkalık dikmesi
    for y in (690, 760, 830):
        c.rect(x0 + 150, y, x0 + 200, y + 18, cold)
    L = c.arr()
    if tilt:
        L = cam(L, 1.0, x0 + 100, 1230, 0, 0, tilt)
    return L


def shot_chair(t, u):
    img = plate_kitchen().copy()
    a, b = SLIDE
    e = 0.0
    if t >= a:
        p = min(1.0, (t - a) / (b - a))
        e = sm(p) + 0.04 * math.sin(p * 30) * (1 - p)                                                     # sarsıntılı kayma
    dx = 230 * e
    ff = flick(t * (3.0 if a <= t < b + 0.3 else 1.0), 2.0, 1.0 if a <= t < b + 0.4 else 0.3)
    light = 0.25 + 0.9 * gauss(540, 420, 520, 700) * ff
    img = img * light[..., None]
    img += gauss(540, 380, 90, 50)[..., None] * C(255, 220, 160) * 0.9 * ff
    sh = gauss(720 + dx, 1232, 140, 16)
    img *= (1 - 0.55 * sh)[..., None]
    L = chair_layer(dx, 2.0 * math.sin(t * 25) * (1 if a <= t < b else 0))
    L[..., :3] *= (0.35 + 0.7 * gauss(540, 420, 520, 700)[..., None] * ff)
    img = lay(img, L)
    img += (steam(t, 300, 800, 3) + steam(t, 470, 800, 4))[..., None] * C(220, 226, 232) * 0.18
    z = 1.0 + 0.04 * u + (0.08 * sm((t - a) / 0.6) if t >= a else 0)
    return bottom_dark(cam(img, z, 600, 980), 0.32)


# ================================================================ yüz çekimleri
def shot_face_open(t, u):
    """İlk kare: büyük yüz; 0,7. sn'de kilit sesi, gözler kapıya kayıyor."""
    img = S1.plate_face_bg().copy() * flick(t, 1.0, 0.4)
    blink = abs(t - 0.35) < 0.07
    L = S1.man_layers()['c' if blink else ('l' if t >= 0.7 else 'o')]
    dy = int(round(4 * math.sin(2 * math.pi * t / 3.4)))
    img = lay(img, np.roll(L, dy, axis=0))
    img = img + gauss(0, 1500, 500, 600)[..., None] * COLD * 0.25
    z = 1.0 + 0.05 * u + (0.07 * sm((t - 0.7) / 0.25) if t >= 0.7 else 0)
    return bottom_dark(cam(img, z, 540, 760), 0.3)


def shot_face_pale(t, u):
    img = S1.plate_face_bg().copy() * 0.6
    L = S1.man_layers(1.45, 800)['f']
    sx = int(round(3 * math.sin(t * 47))); sy = int(round(2 * math.cos(t * 39)))
    img = lay(img, np.roll(np.roll(L, sy, 0), sx, 1))
    if t >= VOICE - 0.05:
        img += gauss(1080, 700, 500, 800)[..., None] * WARM * 0.3
    return bottom_dark(cam(img, 1.0 + 0.06 * u, 540, 760), 0.3)


def shot_turn(t, u):
    """Arkanı dönüyorsun: hızlı yatay kayma (whip) + yüz yan bakıyor."""
    img = S1.plate_face_bg().copy() * 0.7
    L = S1.man_layers()['l']
    img = lay(img, L)
    w = sm(u / 0.35)
    return bottom_dark(cam(img, 1.08, 540, 760, -260 * (1 - w) * (u < 0.35), 0), 0.3)


# ================================================================ telefon (yeni mesajlar)
F_PH, F_PHB = S1.F_PH, S1.F_PHB


@lru_cache(None)
def plate_phone_bg2():
    img = hall(0.0, 0.8)
    return (cv2.GaussianBlur(img, (0, 0), 14) * 0.55).astype(np.float32)


@lru_cache(None)
def phone_sprite2(n_bubbles, notif):
    p = Cv(W, H)
    sk = (230, 190, 162, 255); skd = (200, 156, 132, 255)
    p.poly(spline([(360, 1950), (340, 1460), (400, 1330), (700, 1330), (770, 1480), (750, 1950)]), sk)
    p.rect(330, 300, 750, 1440, (14, 14, 16, 255), r=50)
    p.rect(346, 316, 734, 1424, (16, 18, 22, 255), r=38)
    p.rect(346, 316, 734, 430, (30, 34, 40, 255), r=38)
    p.ell(400, 376, 28, 28, (140, 120, 90, 255))
    p.text(445, 362, 'Rıza Amca', F_PH, (240, 240, 244, 255), anchor='lm')
    p.text(445, 398, 'kapıcı · çevrimiçi', font('poppins/500Medium/Poppins_500Medium.ttf', 24), (120, 220, 140, 255), anchor='lm')
    msgs = ['SAKIN mutfağa\ngirme.', 'Az önce seni\ngördüm...', 'Kendi evine\ngiriyordun.']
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
        p.text(450, 382, 'Rıza Amca', F_PH, (20, 20, 24, 255), anchor='lm')
        p.text(450, 428, '1 yeni mesaj', font('poppins/500Medium/Poppins_500Medium.ttf', 28), (80, 80, 90, 255), anchor='lm')
    for k in range(4):
        p.ell(336, 1100 + k * 70, 32, 30, sk); p.line([(322, 1100 + k * 70), (352, 1100 + k * 70)], skd, 3)
    p.ell(752, 1180, 30, 70, sk)
    P = p.arr()
    P = np.asarray(Image.fromarray((P * 255).astype(np.uint8)).rotate(-5, resample=Image.BICUBIC, center=(540, 1100))).astype(np.float32) / 255
    P[..., :3] += gauss(540, 800, 260, 420)[..., None] * C(90, 100, 140) * 0.35 * P[..., 3:4]
    return P


def shot_phone(t, u):
    img = plate_phone_bg2().copy()
    n = sum(1 for b in BUBBLES if t >= b)
    P = phone_sprite2(n, n == 0 and t >= BUZZ[0])
    bz = max([max(0.0, 1 - abs(t - b) / 0.35) for b in BUZZ] + [0])
    dx = 7 * bz * math.sin(t * 140)
    img += gauss(540, 800, 380, 600)[..., None] * C(80, 90, 130) * 0.25
    Pm = cam(P, 1.0 + 0.03 * u, 540, 1100, dx, 300)
    return lay(img, Pm)


# ================================================================ son kart: apartman, kırmızı ışık YUKARI çıkıyor
def shot_building(t, u):
    img = S1.plate_building().copy()
    by0, by1 = 280, 1560; fh = (by1 - by0 - 80) / 8
    k = int(max(0, 7 - (u - 0.3) / 0.7))                                                                   # aşağıdan 7. kata çıkıyor
    y = by0 + 40 + k * fh
    img += gauss(573, y + fh / 2, 30, fh * 0.45)[..., None] * RED * (0.6 + (0.3 * math.sin(t * 6) if k == 0 else 0))
    img = cam(img, 0.82, 540, 960, 0, 260) * 0.55
    img *= (1 - 0.55 * gauss(540, 640, 600, 420) - 0.6 * gauss(540, 1520, 380, 150))[..., None]
    return img


# ================================================================ kurgu
SHOTS = [(0.00, shot_face_open), (1.50, shot_lock), (3.70, shot_peep), (6.45, S1.shot_corridor), (8.85, S1.shot_open_dark),
         (11.40, shot_lock), (12.90, shot_face_pale), (14.50, shot_turn), (15.75, shot_hall_light), (17.25, shot_tea),
         (20.10, shot_hall_dim), (21.15, shot_face_pale), (22.75, shot_hall_figure), (25.15, shot_phone), (31.55, shot_chair),
         (END, shot_building), (LOOP, shot_lock)]


def scene(t):
    i = max(k for k in range(len(SHOTS)) if SHOTS[k][0] <= t)
    t0, fn = SHOTS[i]
    if fn is S1.shot_corridor:                                                                             # "ding": Bölüm 1 çekimi kendi saatini kullanıyor
        img = S1.corridor(t, 1.0, dark=0.9)
        if abs(t - DING) < 0.3:
            img = add_glow(img, gauss(540, 458, 70, 50), RED, 0.6 * (1 - abs(t - DING) / 0.3))
        return cam(img, 1.0 + 0.05 * (t - t0), 540, 900)
    return fn(t, t - t0)
