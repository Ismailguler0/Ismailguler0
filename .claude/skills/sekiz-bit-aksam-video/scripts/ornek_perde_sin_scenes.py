"""SAKIN PERDEYİ AÇMA · Bölüm 1 – sinematik çekimler. Her çekim: önbellekli plaka + frame(t, u)."""
import math
from functools import lru_cache
import numpy as np, cv2
from PIL import Image
from common import *
import chars

KNOCKS = [1.30, 1.52, 1.74, 6.40, 6.62, 6.84, 13.10, 13.34, 13.58, 27.45, 27.70, 27.95, 39.30, 39.55, 39.80]
WARM = C(255, 190, 120)
COLD = C(150, 175, 225)


def knock(t):
    return max([max(0.0, 1 - abs(t - k) / 0.12) for k in KNOCKS])


def shake(t, amp):
    k = knock(t); return k * amp * math.sin(t * 73), k * amp * 0.6 * math.cos(t * 61)


def pines(c, x, base, h, col=(7, 11, 11, 255), tiers=6):
    for k in range(tiers):
        w = h * 0.30 * (1 - k / (tiers + 1.5)); y = base - k * h / (tiers + 1)
        c.poly([(x - w, y), (x, y - h / (tiers - 1.2)), (x + w, y)], col)
    c.rect(x - h * 0.02, base - 10, x + h * 0.02, base + 30, col)


def lit_window(c, x0, y0, x1, y1, lit=True):
    c.rect(x0 - 10, y0 - 10, x1 + 10, y1 + 10, (40, 28, 20, 255))
    if lit:
        c.rect(x0, y0, x1, y1, (255, 200, 132, 255))
        n = max(3, int((x1 - x0) / 16))
        for i in range(n):
            xa = x0 + (x1 - x0) * i / n
            c.rect(xa, y0, xa + (x1 - x0) / n * 0.5, y1, (236, 162, 98, 255))
    else:
        c.rect(x0, y0, x1, y1, (22, 22, 28, 255))
    xm = (x0 + x1) / 2; ym = (y0 + y1) / 2
    c.line([(xm, y0), (xm, y1)], (60, 40, 26, 255), 7); c.line([(x0, ym), (x1, ym)], (60, 40, 26, 255), 7)
    c.rect(x0 - 16, y1 + 8, x1 + 16, y1 + 20, (54, 38, 28, 255))


def moon(img, x, y, r, h=H):
    Yg, Xg = (YY, XX) if h == H else np.mgrid[0:h, 0:W].astype(np.float32)
    d = np.hypot(Xg - x, Yg - y)
    img += (np.exp(-(d / (r * 5)) ** 2) * 0.22)[..., None] * C(170, 185, 220)
    m = np.clip(r + 1 - d, 0, 1)[..., None]
    return img * (1 - m) + m * C(236, 232, 214)


# ================================================================ 1) dışarıdan ev
@lru_cache(None)
def plate_house(with_moon=True):
    img = vgrad(C(6, 9, 20), C(30, 38, 58), 0, 1150)
    if with_moon:
        img = moon(img, 820, 420, 42)
    c = Cv(W, H)
    c.poly([(0, 1000), (120, 900), (260, 950), (420, 840), (600, 930), (760, 820), (920, 905), (1080, 860), (1080, 1350), (0, 1350)], (21, 28, 44, 255))
    c.poly([(0, 1090), (200, 1010), (380, 1065), (560, 990), (760, 1055), (1080, 980), (1080, 1450), (0, 1450)], (14, 20, 28, 255))
    c.poly(spline([(-50, 1310), (300, 1255), (620, 1275), (1130, 1200), (1130, 2000), (-50, 2000)]), (10, 16, 14, 255))
    # ev: taş zemin + ahşap üst kat + kırma çatı
    c.rect(330, 1060, 750, 1272, (60, 60, 66, 255))
    rng = np.random.default_rng(4)
    for row, y in enumerate(range(1064, 1268, 34)):
        x = 330 - (row % 2) * 30
        while x < 750:
            w = rng.integers(44, 70); g = int(rng.integers(52, 76))
            c.rect(max(332, x + 3), y + 3, min(748, x + w - 3), y + 31, (g, g, g + 6, 255)); x += w
    c.rect(320, 830, 760, 1062, (84, 56, 36, 255))
    for x in range(332, 760, 24):
        c.line([(x, 832), (x, 1060)], (64, 42, 28, 255), 3)
    c.rect(312, 1048, 768, 1068, (50, 34, 24, 255)); c.rect(312, 826, 334, 1068, (58, 40, 28, 255)); c.rect(746, 826, 768, 1068, (58, 40, 28, 255))
    c.rect(640, 640, 676, 730, (50, 48, 52, 255))
    c.poly([(262, 846), (400, 700), (680, 700), (818, 846)], (34, 28, 30, 255))
    c.line([(262, 846), (818, 846)], (82, 86, 104, 255), 5); c.line([(262, 846), (400, 700), (680, 700)], (60, 64, 82, 255), 4)
    lit_window(c, 385, 880, 495, 1006, True); lit_window(c, 585, 880, 695, 1006, False)
    c.rect(500, 1140, 580, 1272, (30, 22, 18, 255)); c.rect(380, 1120, 440, 1180, (24, 24, 30, 255))
    for x, b, h in [(70, 1330, 560), (170, 1320, 430), (960, 1270, 640), (1050, 1250, 480)]:
        pines(c, x, b, h)
    img = lay(img, c.arr())
    img = add_glow(img, gauss(440, 945, 200, 170), WARM, 0.30)
    img = add_glow(img, gauss(440, 1290, 160, 30), WARM, 0.10)
    return img.astype(np.float32)


def shot_house(t, u, end=False):
    img = plate_house(not end).copy()
    fl = 1 + 0.06 * math.sin(t * 11) * (knock(t) > 0)
    f = fog(t, 26) * ssa((YY - 900) / 300) * 0.12 + fog(t * 1.7 + 40, 40) * ssa((YY - 1250) / 300) * 0.10
    img = img * fl + f[..., None] * C(120, 130, 150)
    dx, dy = shake(t, 3)
    if end:
        return img
    return cam(img, 1.0 + 0.05 * u, 440, 945, dx, dy)


# ================================================================ 2) duvar boyunca 3. kata
H2 = 3300


@lru_cache(None)
def plate_tall():
    img = vgrad(C(6, 9, 20), C(28, 36, 56), 0, 2400, h=H2)
    img = moon(img, 880, 330, 40, h=H2)
    c = Cv(W, H2)
    c.rect(260, 540, 820, 2900, (84, 56, 36, 255))
    for y in range(560, 2900, 30):
        c.line([(262, y), (818, y)], (66, 44, 30, 255), 4)
    for y in (1240, 1980):
        c.rect(250, y, 830, y + 24, (52, 36, 24, 255))
    c.rect(250, 540, 284, 2900, (60, 40, 28, 255)); c.rect(796, 540, 830, 2900, (60, 40, 28, 255))
    c.poly([(196, 560), (540, 330), (884, 560)], (34, 28, 30, 255)); c.line([(196, 560), (884, 560)], (82, 86, 104, 255), 6)
    lit_window(c, 460, 760, 620, 1020, True)
    lit_window(c, 460, 1480, 620, 1740, False); lit_window(c, 460, 2220, 620, 2480, False)
    c.rect(250, 2900, 830, 3080, (62, 62, 68, 255))
    c.poly(spline([(-50, 3070), (500, 3050), (1130, 3080), (1130, 3400), (-50, 3400)]), (10, 16, 14, 255))
    for x, b, h in [(90, 3100, 900), (1000, 3090, 1000)]:
        pines(c, x, b, h, tiers=8)
    img = lay(img, c.arr())
    img = add_glow(img, gauss(540, 890, 220, 200, h=H2), WARM, 0.34)
    return img.astype(np.float32)


def shot_tall(t, u):
    y0 = int(1380 - 1180 * sm(u / 2.1))
    img = plate_tall()[y0:y0 + H].copy()
    f = fog(t, 30) * ssa((YY + y0 - 2700) / 300) * 0.16
    img = img + f[..., None] * C(120, 130, 150)
    win = ((YY + y0 > 760) & (YY + y0 < 1020) & (XX > 460) & (XX < 620))[..., None]
    img = np.where(win, img * (1 + 0.08 * math.sin(t * 9)), img)
    dx, dy = shake(t, 4)
    return cam(img, 1.0 + 0.05 * max(0.0, u - 2.1), 540, 890 - y0, dx, dy)


# ================================================================ 3) Karadeniz köyü (paralaks) + saat
PX = 240


@lru_cache(None)
def plate_village():
    sky = vgrad(C(8, 12, 24), C(40, 48, 66), 0, 1100)
    sky = moon(sky, 760, 360, 34)
    far = Cv(W + PX, H)
    far.poly([(0, 900), (150, 760), (300, 840), (480, 700), (640, 800), (820, 680), (1000, 790), (1320, 720), (1320, 1400), (0, 1400)], (24, 32, 48, 255))
    far.poly([(0, 1000), (220, 900), (420, 960), (640, 880), (900, 950), (1320, 880), (1320, 1500), (0, 1500)], (18, 25, 36, 255))
    mid = Cv(W + PX, H)
    mid.poly(spline([(-60, 1180), (400, 1080), (800, 1150), (1380, 1060), (1380, 2000), (-60, 2000)]), (14, 22, 20, 255))
    for k in range(9):
        y = 1200 + k * 70
        mid.line(spline([(-60, y + 20), (400, y - 60 + k * 4), (800, y + 10), (1380, y - 70)], closed=False), (10, 16, 14, 255), 6)
    lights = []
    for (hx, hy, s, lit) in [(120, 1170, 1.0, 1), (330, 1120, 0.8, 0), (520, 1200, 1.2, 1), (760, 1160, 0.9, 1), (980, 1110, 0.8, 0),
                             (1180, 1150, 1.0, 1), (260, 1360, 1.3, 1), (640, 1420, 1.4, 0), (1000, 1380, 1.3, 1)]:
        w, h = 46 * s, 40 * s
        mid.rect(hx - w, hy - h, hx + w, hy, (60, 42, 30, 255))
        mid.poly([(hx - w - 12 * s, hy - h + 3), (hx - w * 0.5, hy - h - 30 * s), (hx + w * 0.5, hy - h - 30 * s), (hx + w + 12 * s, hy - h + 3)], (28, 24, 26, 255))
        wc = (255, 196, 126, 255) if lit else (22, 22, 28, 255)
        mid.rect(hx - 26 * s, hy - h + 10 * s, hx - 8 * s, hy - 12 * s, wc); mid.rect(hx + 8 * s, hy - h + 10 * s, hx + 26 * s, hy - 12 * s, wc)
        if lit:
            lights.append((hx, hy - h / 2, s))
    mid.rect(858, 900, 874, 1130, (70, 72, 80, 255)); mid.poly([(852, 900), (866, 840), (880, 900)], (70, 72, 80, 255))
    mid.rect(846, 960, 886, 972, (70, 72, 80, 255))
    near = Cv(W + PX, H)
    for x, b, h in [(40, 1950, 1000), (180, 1990, 700), (1180, 1960, 1050), (1300, 1990, 760)]:
        pines(near, x, b, h, tiers=8)
    m = mid.arr()
    for hx, hy, s in lights:
        g = gauss(hx, hy, 70 * s, 50 * s, h=H, w=W + PX)
        m[..., :3] += g[..., None] * WARM * 0.5; m[..., 3] = np.maximum(m[..., 3], g * 0.35)
    return sky.astype(np.float32), far.arr(), m, near.arr()


def shot_village(t, u):
    sky, far, mid, near = plate_village()
    def cut(L, sp):
        o = int(PX / 2 + 20 - sp * u); o = max(0, min(PX, o)); return L[:, o:o + W]
    img = lay(sky.copy(), cut(far, 6))
    img = img + (fog(t, 20) * ssa((YY - 850) / 250) * (1 - ssa((YY - 1250) / 250)) * 0.22)[..., None] * C(110, 120, 140)
    img = lay(img, cut(mid, 18))
    img = img + (fog(t * 1.4 + 9, 34) * ssa((YY - 1300) / 300) * 0.14)[..., None] * C(110, 120, 140)
    img = lay(img, cut(near, 45))
    return cam(img, 1.04, 540, 1000)


@lru_cache(None)
def plate_clock():
    img = vgrad(C(28, 20, 16), C(12, 9, 9))
    img = bokeh(img, [(160, 420, 60, WARM, 0.25), (930, 560, 80, WARM, 0.18), (120, 1500, 90, WARM, 0.15), (980, 1400, 70, COLD, 0.10),
                      (860, 300, 40, WARM, 0.2), (300, 1700, 60, WARM, 0.12)])
    c = Cv(W, H)
    c.rect(290, 330, 790, 1540, (78, 46, 26, 255), r=40)
    c.rect(318, 360, 762, 1510, (96, 58, 32, 255), r=28)
    c.ell(540, 330, 250, 70, (78, 46, 26, 255))
    c.ell(540, 700, 222, 222, (176, 136, 70, 255)); c.ell(540, 700, 204, 204, (236, 224, 196, 255))
    for i in range(60):
        a = i / 60 * 2 * math.pi; r0 = 186 if i % 5 else 168
        c.line([(540 + math.sin(a) * r0, 700 - math.cos(a) * r0), (540 + math.sin(a) * 196, 700 - math.cos(a) * 196)], (40, 30, 24, 255), 3 if i % 5 else 6)
    F = font('lora/400Regular/Lora_400Regular.ttf', 38)
    for s, a in [('XII', 0), ('III', 90), ('VI', 180), ('IX', 270)]:
        r = math.radians(a); c.text(540 + math.sin(r) * 142, 700 - math.cos(r) * 142, s, F, (50, 36, 28, 255))
    c.rect(420, 960, 660, 1440, (34, 22, 14, 255), r=12)
    c.line([(436, 980), (520, 1420)], (90, 70, 60, 120), 6)
    img = lay(img, c.arr())
    img = img * (0.55 + 0.75 * gauss(150, 650, 700, 800))[..., None]
    return img.astype(np.float32)


def shot_clock(t, u):
    img = plate_clock().copy()
    cx, cy = 540, 700
    def hand(a, ln, w, col):
        cv2.line(img, (cx * 4, cy * 4), (int((cx + math.sin(a) * ln) * 4), int((cy - math.cos(a) * ln) * 4)), col, w, cv2.LINE_AA, shift=2)
    hand(math.pi / 2, 112, 14, (0.12, 0.09, 0.07)); hand(0.0, 168, 9, (0.12, 0.09, 0.07))
    sa = (math.floor(t) + min(1, (t % 1) * 8)) / 60 * 2 * math.pi
    hand(sa, 178, 3, (0.45, 0.12, 0.08))
    cv2.circle(img, (cx, cy), 13, (0.6, 0.46, 0.22), -1, cv2.LINE_AA)
    pa = 0.22 * math.sin(t * math.pi)
    px, py = 540 + math.sin(pa) * 340, 980 + math.cos(pa) * 340
    cv2.line(img, (540 * 4, 980 * 4), (int(px * 4), int(py * 4)), (0.55, 0.42, 0.2), 16, cv2.LINE_AA, shift=2)
    cv2.circle(img, (int(px), int(py)), 50, (0.66, 0.5, 0.24), -1, cv2.LINE_AA)
    cv2.circle(img, (int(px - 14), int(py - 16)), 14, (0.95, 0.85, 0.6), -1, cv2.LINE_AA)
    return cam(img, 1.0 + 0.07 * u, 540, 760)


# ================================================================ 4) yatakta çocuk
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


def hand_mask(cx, cy, s, blur):
    c = Cv(W, H, k=1)
    c.ell(cx, cy + 40 * s, 52 * s, 64 * s, (255, 255, 255, 255))
    for dx, ln, ang in [(-40, 120, -0.16), (-13, 150, -0.05), (14, 156, 0.04), (40, 128, 0.15)]:
        x2, y2 = cx + dx * s + math.sin(ang) * ln * s, cy - 10 * s - math.cos(ang) * ln * s
        c.line([(cx + dx * s, cy), (x2, y2)], (255, 255, 255, 255), 22 * s)
        c.ell(x2, y2, 11 * s, 11 * s, (255, 255, 255, 255))
    c.line([(cx - 44 * s, cy + 50 * s), (cx - 100 * s, cy - 10 * s)], (255, 255, 255, 255), 24 * s)
    m = c.arr()[..., 3]
    return cv2.GaussianBlur(m, (0, 0), blur)


def curtain_tex(x0, y0, x1, y1, base, k=1.0, period=26):
    L = 0.30 + 0.12 * np.sin((XX - x0) / period + 0.4 * np.sin(YY / 140)) + 0.05 * np.sin((XX - x0) / 9)
    L = L + 0.35 * gauss((x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) * 0.55, (y1 - y0) * 0.5)
    m = ((XX > x0) & (XX < x1) & (YY > y0) & (YY < y1)).astype(np.float32)
    return L, m


@lru_cache(None)
def plate_child_bg():
    img = vgrad(C(18, 18, 26), C(10, 10, 14))
    c = Cv(W, H)
    c.rect(-20, 900, 420, 1300, (30, 22, 20, 255)); c.rect(80, 300, 300, 820, (24, 22, 30, 255))
    img = lay(img, c.arr())
    L, m = curtain_tex(680, 240, 1070, 1050, None)
    img = img * (1 - m[..., None]) + m[..., None] * (L[..., None] * COLD * 1.25)
    img = cv2.GaussianBlur(img, (0, 0), 14)
    img = bokeh(img, [(140, 1450, 70, WARM, 0.35), (260, 1560, 40, WARM, 0.3), (60, 400, 50, COLD, 0.10), (980, 1250, 60, COLD, 0.12),
                      (360, 300, 30, WARM, 0.08)])
    return img.astype(np.float32), m


@lru_cache(None)
def child_layers():
    light = (0.42 + 0.55 * (gauss(120, 1500, 560, 560)[..., None] * C(255, 200, 150) +
                            0.75 * gauss(960, 620, 520, 760)[..., None] * C(140, 170, 255)))
    out = []
    for closed in (False, True):
        L = place(chars.child(closed=closed, look=1.0))
        out.append(light_char(L, light, -10, C(150, 180, 240)))
    return out


@lru_cache(None)
def hm_child():
    return hand_mask(880, 600, 1.0, 9)


def shot_child(t, u):
    bg, cm = plate_child_bg()
    img = bg.copy()
    ap = sm((u - 0.3) / 1.2)
    hm = hm_child()
    k = knock(t)
    if k:
        hm = np.roll(hm, int(5 * k), axis=1)
    img *= (1 - 0.6 * ap * hm * cv2.GaussianBlur(cm, (0, 0), 6))[..., None]
    blink = any(abs(t - b) < 0.07 for b in (13.12, 14.95))
    Lc = child_layers()[1 if blink else 0]
    dy = int(round(4 * math.sin(2 * math.pi * t / 3.4)))
    Lc = np.roll(Lc, dy, axis=0)
    img = lay(img, Lc)
    dx, dyy = shake(t, 3)
    return cam(img, 1.0 + 0.04 * u, 540, 800, dx, dyy)


# ================================================================ 5) sabah: el izi (dışarıdan / içeriden)
@lru_cache(None)
def print_mask_small():
    return hand_mask(600, 900, 0.85, 2.2)


@lru_cache(None)
def plate_print_out():
    img = vgrad(C(190, 196, 198), C(150, 154, 150))
    inside = np.ones((H, W, 3), np.float32) * C(36, 34, 36)
    lace = noise_tex(W, H, 10, 5, 2)
    inside += (lace > 0.55)[..., None] * C(40, 38, 40)
    inside = cv2.GaussianBlur(inside, (0, 0), 2)
    cond = noise_tex(W, H, 8, 9, 3)
    a = 0.72 + 0.18 * cond
    pm = print_mask_small()
    a = a * (1 - 0.86 * pm)
    glass = inside * (1 - a[..., None]) + a[..., None] * C(200, 206, 212)
    rng = np.random.default_rng(2)
    for _ in range(260):
        x, y, r = rng.integers(180, 900), rng.integers(340, 1580), rng.uniform(2, 6)
        cv2.circle(glass, (int(x), int(y)), int(r), (0.92, 0.94, 0.96), -1, cv2.LINE_AA)
        cv2.circle(glass, (int(x), int(y + r * 0.4)), max(1, int(r * 0.6)), (0.35, 0.36, 0.38), -1, cv2.LINE_AA)
    g = ((XX > 170) & (XX < 910) & (YY > 330) & (YY < 1590))[..., None]
    img = np.where(g, glass, img)
    c = Cv(W, H)
    for (x0, y0, x1, y1) in [(130, 290, 950, 336), (130, 1584, 950, 1640), (130, 290, 176, 1640), (904, 290, 950, 1640), (527, 330, 553, 1590), (170, 947, 910, 973)]:
        c.rect(x0, y0, x1, y1, (214, 212, 204, 255))
    c.rect(100, 1640, 980, 1690, (180, 176, 168, 255))
    img = lay(img, c.arr())
    img += gauss(300, 420, 700)[..., None] * C(255, 245, 225) * 0.12
    return img.astype(np.float32)


def shot_print_out(t, u):
    return bottom_dark(cam(plate_print_out(), 1.0 + 0.05 * u, 600, 900), 0.4)


@lru_cache(None)
def plate_print_in():
    out = vgrad(C(204, 216, 224), C(176, 190, 196), 0, 900)
    hills = mask_poly(spline([(-50, 980), (300, 900), (640, 960), (1130, 880), (1130, 2000), (-50, 2000)]))
    out = out * (1 - hills[..., None]) + hills[..., None] * vgrad(C(96, 124, 92), C(52, 76, 54), 900, 1800)
    for x in (260, 470, 820):
        out = out * (1 - mask_poly([(x - 40, 1000), (x + 40, 1000), (x + 40, 940), (x, 905), (x - 40, 940)])[..., None]) + \
            mask_poly([(x - 40, 1000), (x + 40, 1000), (x + 40, 940), (x, 905), (x - 40, 940)])[..., None] * C(120, 100, 86)
    out = cv2.GaussianBlur(out, (0, 0), 16)
    cond = noise_tex(W, H, 8, 13, 3)
    a = 0.55 + 0.2 * cond
    pm = print_mask_small()
    drag = np.zeros((H, W), np.float32)
    for dx in (-30, -10, 10, 30):
        cv2.line(drag, (600 + dx, 810), (600 + dx + 4, 1060), 1.0, 9, cv2.LINE_AA)
    drag = cv2.GaussianBlur(drag, (0, 0), 3) * np.clip(1 - (YY - 820) / 260, 0, 1)
    a = a * (1 - 0.85 * np.maximum(pm, 0.75 * drag))
    img = out * (1 - a[..., None]) + a[..., None] * C(186, 192, 196)
    img *= (1 - 0.5 * np.maximum(pm, 0.8 * drag))[..., None]
    c = Cv(W, H)
    for (x0, y0, x1, y1) in [(527, 0, 553, H), (0, 947, W, 973)]:
        c.rect(x0, y0, x1, y1, (120, 118, 112, 255))
    img = lay(img, c.arr())
    cur = 0.18 + 0.06 * np.sin(XX / 15) + 0.03 * np.sin(YY / 90)
    edge = ((XX < 150 + 14 * np.sin(YY / 70)) | (XX > 930 + 14 * np.sin(YY / 60)))[..., None]
    img = np.where(edge, cur[..., None] * C(255, 170, 150), img)
    img = img * (0.75 + 0.25 * gauss(560, 900, 600, 900))[..., None]
    return img.astype(np.float32)


def shot_print_in(t, u):
    return bottom_dark(cam(plate_print_in(), 1.20 + 0.06 * u, 600, 880), 0.45)


# ================================================================ 6) kilitli kapı
@lru_cache(None)
def plate_door():
    img = np.ones((H, W, 3), np.float32) * C(36, 30, 28)
    pat = noise_tex(W, H, 30, 21, 2)
    img *= (0.9 + 0.12 * pat)[..., None]
    c = Cv(W, H)
    c.rect(270, 270, 850, 1650, (60, 40, 28, 255))
    c.rect(300, 300, 820, 1640, (92, 62, 40, 255))
    for (a, b, cc, d) in [(350, 360, 770, 920), (350, 980, 770, 1580)]:
        c.rect(a, b, cc, d, (70, 46, 30, 255)); c.rect(a + 14, b + 14, cc - 14, d - 14, (102, 70, 46, 255))
        c.line([(a + 14, b + 14), (cc - 14, b + 14)], (130, 92, 62, 255), 4)
    c.ell(750, 1000, 24, 24, (196, 156, 78, 255)); c.ell(744, 993, 8, 8, (250, 220, 150, 255))
    c.rect(736, 1050, 764, 1130, (150, 116, 56, 255), r=6)
    c.rect(745, 1100, 755, 1150, (200, 162, 86, 255))
    c.ell(750, 1182, 34, 34, (210, 170, 90, 255)); c.ell(750, 1182, 13, 13, (40, 30, 24, 255)); c.ell(740, 1170, 6, 6, (255, 230, 170, 255))
    img = lay(img, c.arr())
    img = img * (0.22 + 1.0 * gauss(60, 1250, 760, 820)[..., None] * C(255, 210, 160))
    return img.astype(np.float32)


def shot_door(t, u):
    img = plate_door().copy()
    feet = 1.0
    if u > 2.85:
        f = sm((u - 2.85) / 0.25) * (gauss(500, 1646, 34, 400) + gauss(625, 1646, 34, 400))
        feet = 1 - 0.95 * np.clip(f, 0, 1)
    strip = np.clip(1 - np.abs(YY - 1646) / 7, 0, 1) * ((XX > 300) & (XX < 820))
    img += ((strip * 1.2 + gauss(560, 1668, 300, 26) * 0.35 * (YY > 1646)) * feet)[..., None] * C(200, 216, 245)
    return cam(img, 1.0 + 0.25 * sm(u / 3.6), 750, 1150)


# ================================================================ 7) köylüler + susturan nine
@lru_cache(None)
def plate_villagers():
    img = vgrad(C(66, 76, 92), C(108, 112, 120), 0, 1200)
    c = Cv(W, H)
    for (x, w, h) in [(120, 90, 100), (300, 120, 130), (520, 100, 110), (780, 130, 120), (980, 100, 110)]:
        c.rect(x - w, 1180 - h, x + w, 1180, (82, 88, 102, 255)); c.poly([(x - w - 14, 1180 - h), (x, 1180 - h - 60), (x + w + 14, 1180 - h)], (76, 82, 96, 255))
    c.rect(652, 820, 668, 1180, (82, 88, 102, 255)); c.poly([(646, 820), (660, 760), (674, 820)], (82, 88, 102, 255))
    c.rect(0, 1180, W, H, (42, 44, 50, 255))
    img = lay(img, c.arr())
    f = Cv(W, H)
    for i, (cx, s, kind) in enumerate([(150, 0.92, 'scarf'), (330, 1.06, 'cap'), (520, 1.12, 'scarf'), (720, 1.0, 'cap'), (920, 0.95, 'cane')]):
        base = 1380; hh = 520 * s; top = base - hh; col = (22, 22, 28, 255)
        sy = top + 120 * s                                                               # omuz hizası
        f.poly(spline([(cx - 92 * s, base), (cx - 78 * s, sy + 120 * s), (cx - 70 * s, sy + 20 * s), (cx - 34 * s, sy - 6 * s),
                       (cx + 34 * s, sy - 6 * s), (cx + 70 * s, sy + 20 * s), (cx + 78 * s, sy + 120 * s), (cx + 92 * s, base)]), col)
        hx, hy = cx + 12 * s, top + 70 * s                                               # baş öne eğik
        f.rect(cx - 14 * s, hy + 20 * s, cx + 18 * s, sy + 4, col)
        if kind == 'scarf':
            f.poly(spline([(hx - 40 * s, hy + 30 * s), (hx - 34 * s, hy - 30 * s), (hx, hy - 46 * s), (hx + 34 * s, hy - 30 * s),
                           (hx + 40 * s, hy + 30 * s), (hx + 70 * s, sy + 60 * s), (hx - 80 * s, sy + 60 * s)]), col)
        else:
            f.ell(hx, hy, 32 * s, 36 * s, col); f.ell(hx + 4 * s, hy - 24 * s, 44 * s, 13 * s, col)
            f.rect(hx - 32 * s, hy - 34 * s, hx + 30 * s, hy - 20 * s, col)
        if kind == 'cane':
            f.line([(cx + 76 * s, sy + 150 * s), (cx + 100 * s, base + 10)], col, 9)
    fa = f.arr()
    a = fa[..., 3]
    rim = cv2.GaussianBlur(np.clip(a - np.roll(a, 9, axis=0), 0, 1), (0, 0), 2.5)
    fa[..., :3] += rim[..., None] * C(160, 170, 190) * 0.5
    img = lay(img, fa)
    return img.astype(np.float32)


def shot_villagers(t, u):
    img = plate_villagers() + (fog(t, 22) * ssa((YY - 1100) / 300) * 0.30)[..., None] * C(130, 136, 146)
    return bottom_dark(cam(img, 1.0 + 0.03 * u, 540, 1100), 0.3)


@lru_cache(None)
def nine_layers():
    bg = vgrad(C(34, 24, 18), C(14, 10, 10))
    bg = bokeh(bg, [(120, 600, 90, WARM, 0.35), (210, 380, 50, WARM, 0.25), (960, 420, 60, WARM, 0.12), (900, 1300, 80, COLD, 0.08),
                    (90, 1300, 70, WARM, 0.2)])
    light = 0.42 + 0.55 * gauss(150, 650, 640, 820)[..., None] * C(255, 205, 160)
    L = light_char(place(chars.nine(), 1.05, 500, 600, 540, 720), light, 10, C(255, 200, 150), 0.5)
    return bg.astype(np.float32), L


def shot_nine(t, u):
    bg, L = nine_layers()
    dy = int(round(4 * math.sin(2 * math.pi * t / 3.4)))
    img = lay(bg.copy(), np.roll(L, dy, axis=0))
    return cam(img, 1.0 + 0.04 * u, 540, 760)


# ================================================================ 8) kurallar: perde + el gölgesi, gaz lambası, kapanan perde
@lru_cache(None)
def plate_curtain():
    img = np.ones((H, W, 3), np.float32) * C(16, 18, 24)
    c = Cv(W, H)
    c.rect(150, 230, 930, 1560, (40, 34, 30, 255))
    img = lay(img, c.arr())
    L, m = curtain_tex(180, 260, 900, 1530, None)
    img = img * (1 - m[..., None]) + m[..., None] * (L[..., None] * COLD * 1.45)
    c2 = Cv(W, H)
    c2.rect(140, 236, 940, 256, (30, 24, 22, 255))
    for x in range(190, 900, 60):
        c2.ell(x, 260, 9, 9, (60, 50, 44, 255))
    img = lay(img, c2.arr())
    return img.astype(np.float32), m


@lru_cache(None)
def hm_big():
    return hand_mask(560, 800, 1.45, 7)


def shot_curtain(t, u, z0=1.0):
    img, m = plate_curtain()
    hm = hm_big(); k = knock(t)
    if k:
        hm = np.roll(np.roll(hm, int(-6 * k), axis=0), int(4 * k), axis=1)
    img = img * (1 - 0.68 * hm * m)[..., None]
    dx, dy = shake(t, 3)
    return bottom_dark(cam(img, z0 + 0.04 * u, 560, 820, dx, dy), 0.3)


@lru_cache(None)
def plate_lamp():
    room = vgrad(C(26, 22, 22), C(14, 12, 14))
    c = Cv(W, H)
    c.rect(-40, 1330, 1120, 1380, (92, 62, 40, 255)); c.rect(-40, 1380, 1120, H, (58, 38, 26, 255))
    c.rect(100, 400, 360, 1000, (40, 34, 36, 255)); c.rect(760, 500, 1000, 1330, (34, 30, 30, 255))
    c.ell(540, 1320, 120, 22, (120, 88, 40, 255))
    c.poly(spline([(440, 1318), (470, 1220), (520, 1180), (560, 1180), (610, 1220), (640, 1318)]), (150, 112, 52, 255))
    c.rect(488, 1140, 592, 1182, (110, 88, 48, 255))
    c.line([(470, 1240), (610, 1240)], (196, 160, 90, 255), 5)
    img = lay(room, c.arr())
    gl = Cv(W, H)
    gl.poly(spline([(500, 1140), (468, 1060), (472, 980), (500, 930), (510, 840), (570, 840), (580, 930), (608, 980), (612, 1060), (580, 1140)]), (220, 230, 232, 60))
    gl.line([(492, 1120), (482, 1000), (514, 860)], (255, 255, 255, 140), 4)
    return img.astype(np.float32), gl.arr()


def shot_lamp(t, u, out_at=30.75):
    base, glass = plate_lamp()
    lit = 1 - sm((t - out_at) / 0.15)
    fl = 1 + 0.05 * math.sin(t * 17) + 0.03 * math.sin(t * 41)
    light = 0.16 + 1.05 * lit * fl * gauss(540, 1040, 560, 600)[..., None] * C(255, 196, 140)
    img = base * (light + C(20, 24, 40) * 0.6)
    img = lay(img, glass)
    if lit > 0:
        img = add_glow(img, gauss(540, 1040, 15, 42), C(255, 230, 170), 2.2 * lit * fl)
        img = add_glow(img, gauss(540, 1050, 90, 110), WARM, 0.35 * lit)
    if t > out_at:
        e = t - out_at
        col = gauss(540 + 18 * math.sin(e * 3), 1000 - 260 * e, 30 + 40 * e, 260)
        sm_ = fog(t, 5) * col * np.clip(1.3 - e, 0, 1)
        img += (sm_ * 0.5)[..., None] * C(150, 150, 160)
    return cam(img, 1.0 + 0.05 * u, 540, 1040)


@lru_cache(None)
def plate_close():
    img = vgrad(C(8, 12, 26), C(24, 30, 50), 200, 1500)
    img = moon(img, 640, 620, 40)
    c = Cv(W, H)
    c.poly([(150, 1300), (300, 1240), (500, 1270), (700, 1220), (930, 1260), (930, 1560), (150, 1560)], (12, 18, 20, 255))
    img = lay(img, c.arr())
    for x, y in [(260, 1265), (420, 1280), (760, 1240)]:
        img = add_glow(img, gauss(x, y, 10), WARM, 0.8)
    fr = Cv(W, H); fr.rect(120, 200, 960, 1600, (40, 34, 30, 255)); fr.rect(160, 240, 920, 1560, (0, 0, 0, 0))
    a = fr.arr(); a[240:1560, 160:920, 3] = 0
    img = lay(img, a)
    tex = (0.32 + 0.10 * np.sin(XX / 13) + 0.03 * np.sin(YY / 70))
    return img.astype(np.float32), tex


def shot_close(t, u):
    img, tex = plate_close(); img = img.copy()
    cl = sm(u / 1.0)
    le = 170 + (540 - 170) * cl; re = 910 - (910 - 540) * cl
    m = (((XX < le) | (XX > re)) & (YY > 230) & (YY < 1600)).astype(np.float32)
    m = cv2.GaussianBlur(m, (0, 0), 2)
    cur = tex[..., None] * C(150, 130, 120) * 0.9
    img = img * (1 - m[..., None]) + m[..., None] * cur
    img[200:236] = C(30, 24, 22)
    return bottom_dark(cam(img, 1.0 + 0.04 * u, 540, 900), 0.3)


# ================================================================ 9) camın içindeki yüz

def ghost_layer():
    """Korkunç yüz: yumuşak gölgeli solgun ten, derin göz çukurları, uzamış ağız, ıslak saç telleri, uzun ince parmaklar."""
    cx, cy = 540, 800
    ed = np.sqrt(((XX - cx) / 165) ** 2 + ((YY - cy) / 290) ** 2)                     # uzun, dar yüz
    face = np.clip((1.06 - ed) / 0.12, 0, 1)
    F = 0.62 + 0.18 * gauss(cx - 30, cy - 120, 130, 160) - 0.25 * ssa((ed - 0.55) / 0.5)   # alın ışıklı, kenarlar gölgede
    for sx, ey in ((-1, 0), (1, 10)):                                                  # göz çukurları (biri biraz aşağıda: tekinsiz)
        ex = cx + sx * 74
        F -= 0.75 * gauss(ex, cy - 60 + ey, 62, 50) + 0.35 * gauss(ex, cy - 52 + ey, 30, 22)
        F -= 0.18 * gauss(ex - sx * 6, cy - 128, 70, 18, sx * 0.25)                     # kaş kemiği gölgesi
        F += 0.10 * gauss(cx + sx * 104, cy + 30, 34, 24)                               # elmacık
        F -= 0.32 * gauss(cx + sx * 110, cy + 120, 44, 90)                              # çökük yanaklar
    F -= 0.16 * gauss(cx + 10, cy + 40, 12, 52) + 0.30 * gauss(cx - 12, cy + 92, 9, 6) + 0.30 * gauss(cx + 14, cy + 92, 9, 6)
    F -= 0.95 * gauss(cx, cy + 215, 34, 92) + 0.4 * gauss(cx, cy + 210, 70, 120)        # aşağı uzamış, kapkara açık ağız
    F -= 0.20 * ssa((YY - (cy + 230)) / 120)                                           # çene altı karanlık
    nz = noise_tex(W, H, 26, 41, 3)
    F *= 0.82 + 0.32 * nz                                                               # lekeli, ölü ten
    F = np.clip(F, 0, 1)
    rgb = F[..., None] * C(176, 192, 186)
    rgb += (0.5 * gauss(cx - 72, cy - 60, 3.0) + 0.42 * gauss(cx + 76, cy - 50, 2.6))[..., None] * C(255, 255, 240)   # gözlerdeki minik parıltı
    a = face.copy()
    # saç: yüzü çevreleyen ıslak siyah kütle + yüze yapışmış ince teller
    hn = noise_tex(W, H, 40, 77, 3)
    hair = np.clip(1 - (np.abs(XX - cx - 6 * np.sin(YY / 90)) / (215 + 40 * hn)) ** 3, 0, 1)
    hair *= ssa((YY - (cy - 340)) / 60) * (1 - ssa((YY - (cy + 420 + 120 * hn)) / 160))
    hair = cv2.GaussianBlur(np.clip(hair * (0.75 + 0.5 * hn) - face * 0.95, 0, 1), (0, 0), 5)
    strands = np.zeros((H, W), np.float32)
    rng = np.random.default_rng(12)
    for i in range(70):
        side = rng.choice([-1, 1]); x0 = cx + side * rng.uniform(60, 190); y0 = cy - rng.uniform(250, 320)
        pts = []; x = x0
        for k in range(14):
            y = y0 + k * rng.uniform(55, 75)
            x += rng.normal(0, 7) + side * rng.uniform(-3, 6)
            pts.append((x, y))
        cv2.polylines(strands, [np.round(np.array(pts) * 4).astype(np.int32)], False, 1.0, int(rng.uniform(2, 7)), cv2.LINE_AA, shift=2)
    for i in range(9):                                                                  # yüzün üstüne düşen birkaç tel
        x0 = cx + rng.uniform(-120, 120); pts = [(x0 + rng.normal(0, 4) * k, cy - 300 + k * 60) for k in range(10)]
        cv2.polylines(strands, [np.round(np.array(pts) * 4).astype(np.int32)], False, 1.0, int(rng.uniform(2, 5)), cv2.LINE_AA, shift=2)
    strands = cv2.GaussianBlur(strands, (0, 0), 0.8)
    hk = np.clip(hair + strands * 0.9, 0, 1)
    rgb = rgb * (1 - hk[..., None]) + hk[..., None] * C(8, 9, 11)
    a = np.clip(np.maximum(a, hk), 0, 1)
    # cama bastırılmış eller: uzun ince parmaklar, morarmış uçlar
    hand = np.zeros((H, W), np.float32); tips = np.zeros((H, W), np.float32)
    for hx, side in ((235, -1), (845, 1)):
        cv2.ellipse(hand, (hx, 1080), (50, 66), 0, 0, 360, 1.0, -1, cv2.LINE_AA)
        for dx, ln, ang in [(-40, 205, -0.32), (-14, 240, -0.11), (12, 246, 0.07), (38, 215, 0.27)]:
            x0, y0 = hx + dx, 1035
            xm, ym = x0 + math.sin(ang) * ln * 0.55, y0 - math.cos(ang) * ln * 0.55
            x2, y2 = x0 + math.sin(ang * 1.2) * ln, y0 - math.cos(ang * 1.2) * ln
            cv2.line(hand, (x0, y0), (int(xm), int(ym)), 1.0, 15, cv2.LINE_AA); cv2.line(hand, (int(xm), int(ym)), (int(x2), int(y2)), 1.0, 12, cv2.LINE_AA)
            cv2.circle(tips, (int(xm), int(ym)), 9, 0.35, -1, cv2.LINE_AA)
            cv2.circle(tips, (int(x2), int(y2)), 8, 1.0, -1, cv2.LINE_AA)
        tx, ty = hx - side * 95, 1000
        cv2.line(hand, (hx - side * 30, 1100), (tx, ty), 1.0, 22, cv2.LINE_AA)
        cv2.circle(tips, (tx, ty), 10, 1.0, -1, cv2.LINE_AA)
    hand = cv2.GaussianBlur(hand, (0, 0), 2.0); tips = cv2.GaussianBlur(tips, (0, 0), 2.5) * hand
    hl = (0.30 + 0.22 * nz) * (0.8 + 0.2 * gauss(540, 1080, 400, 120))
    hrgb = hl[..., None] * C(176, 192, 186) * (1 - tips[..., None] * 0.7) + tips[..., None] * C(40, 26, 40) * 0.6
    rgb = rgb * (1 - hand[..., None]) + hrgb * hand[..., None]
    a = np.maximum(a, hand)
    light = 0.55 + 0.6 * gauss(540, 1300, 420, 520)                                     # alttan soğuk, zayıf ışık
    rgb *= light[..., None]
    press = np.clip(cv2.GaussianBlur(hand, (0, 0), 18) * 1.6 + cv2.GaussianBlur(face, (0, 0), 30) * 0.5, 0, 1)
    return np.dstack([rgb, a]).astype(np.float32), press


@lru_cache(None)
def plate_ghost():
    wall = np.ones((H, W, 3), np.float32) * C(58, 52, 52)
    for y in range(0, H, 30):
        wall[y:y + 4] *= 0.75
    wall *= (0.5 + 0.6 * gauss(900, 300, 900, 1100))[..., None] * C(170, 190, 230) / C(170, 190, 230).max()
    glass = ((XX > 160) & (XX < 920) & (YY > 310) & (YY < 1510))[..., None]
    inside = np.ones((H, W, 3), np.float32) * C(14, 16, 20)
    for x0, x1 in [(160, 300), (780, 920)]:
        cm = ((XX > x0) & (XX < x1)).astype(np.float32)
        inside = inside * (1 - cm[..., None]) + cm[..., None] * ((0.22 + 0.06 * np.sin(XX / 12))[..., None] * C(130, 140, 170) * 0.7)
    img = np.where(glass, inside, wall)
    G, press = ghost_layer()
    G[..., :3] = cv2.GaussianBlur(G[..., :3], (0, 0), 1.6)
    G[..., 3] = cv2.GaussianBlur(G[..., 3], (0, 0), 1.6) * glass[..., 0]
    cond = noise_tex(W, H, 9, 17, 3)
    buğu = (0.10 + 0.12 * cond) * (1 - press) * glass[..., 0]
    G = np.concatenate([G, buğu[..., None]], axis=2)
    refl = np.zeros((H, W), np.float32)
    cv2.line(refl, (260, 330), (520, 1500), 1.0, 60, cv2.LINE_AA); cv2.line(refl, (600, 330), (720, 900), 1.0, 26, cv2.LINE_AA)
    refl = cv2.GaussianBlur(refl, (0, 0), 30) * 0.10 * glass[..., 0]
    fr = Cv(W, H)
    for (x0, y0, x1, y1) in [(120, 270, 960, 316), (120, 1504, 960, 1560), (120, 270, 166, 1560), (914, 270, 960, 1560)]:
        fr.rect(x0, y0, x1, y1, (46, 36, 30, 255))
    fr.rect(90, 1556, 990, 1600, (70, 56, 46, 255))
    return img.astype(np.float32), G, refl, fr.arr(), noise_tex(W, H, 120, 31)


def shot_ghost(t, u):
    img, G, refl, fr, nz = plate_ghost()
    img = img.copy()
    ap = np.clip((t - 33.7) / 0.92, 0, 1)
    if ap > 0:
        a = G[..., 3] * np.clip(ap * 1.7 - (1 - nz) * 0.9, 0, 1) if ap < 1 else G[..., 3]
        img = img * (1 - a[..., None]) + G[..., :3] * a[..., None]
    img = img * (1 - G[..., 4:5]) + G[..., 4:5] * C(120, 132, 150)                       # buğulu cam
    img += refl[..., None] * C(180, 200, 240)
    img = lay(img, fr)
    if t < 34.62:
        return bottom_dark(cam(img, 1.0 + 0.03 * u, 540, 860), 0.3)
    e = t - 34.62
    return bottom_dark(cam(img, 1.18 + 0.06 * e, 540, 760, 3 * math.sin(t * 50) * max(0, 1 - e), 0), 0.3)


# ================================================================ 10) bu gece: telefonda 03:00
@lru_cache(None)
def plate_phone():
    L, m = curtain_tex(260, 160, 860, 1250, None)
    bg = np.ones((H, W, 3), np.float32) * C(14, 14, 20)
    bg = bg * (1 - m[..., None]) + m[..., None] * (L[..., None] * COLD * 1.2)
    c = Cv(W, H)
    c.rect(-50, 1250, 1130, H, (30, 24, 24, 255))
    bg = lay(bg, c.arr())
    hm = hand_mask(600, 640, 1.2, 4)
    p = Cv(W, H)
    sk = (232, 192, 166, 255); skd = (204, 160, 136, 255)
    p.poly(spline([(380, 1950), (360, 1500), (420, 1380), (700, 1380), (760, 1520), (740, 1950)]), sk)
    p.rect(368, 790, 712, 1540, (14, 14, 16, 255), r=46)
    p.rect(384, 806, 696, 1524, (28, 34, 64, 255), r=34)
    sc = p.sub(); sc.rect(384, 806, 696, 1524, (70, 44, 96, 120), r=34); p.paste(sc, blur=40)
    p.text(540, 960, '03:00', font('poppins/600SemiBold/Poppins_600SemiBold.ttf', 112), (244, 244, 250, 255))
    p.text(540, 1050, 'Cumartesi, 6 Aralık', font('poppins/500Medium/Poppins_500Medium.ttf', 30), (220, 220, 236, 255))
    p.rect(520, 860, 560, 884, (220, 220, 236, 255), r=6)
    for k in range(4):
        p.ell(352, 1180 + k * 70, 34, 30, sk); p.line([(340, 1180 + k * 70), (370, 1180 + k * 70)], skd, 3)
    p.ell(722, 1250, 30, 70, sk)
    P = p.arr()
    P = np.asarray(Image.fromarray((P * 255).astype(np.uint8)).rotate(-6, resample=Image.BICUBIC, center=(540, 1200))).astype(np.float32) / 255
    glow = gauss(540, 1300, 260, 360) * 0.35
    P[..., :3] += glow[..., None] * C(120, 110, 220) * P[..., 3:4]
    return bg.astype(np.float32), m, hm, P


def shot_phone(t, u):
    bg, m, hm, P = plate_phone()
    img = bg.copy()
    ap = sm((t - 39.30) / 0.35)
    if ap:
        img = img * (1 - 0.65 * ap * hm * m)[..., None]
    dx, dy = shake(t, 6)
    img = cv2.GaussianBlur(img, (0, 0), 9)
    img = cam(img, 1.0 + 0.03 * u, 540, 700, dx * 0.5, dy * 0.5)
    Pm = cam(P, 1.0 + 0.02 * u, 540, 1200, dx, dy) if (dx or dy or u) else P
    return lay(img, Pm)


# ================================================================ kurgu
END = 42.2
SHOTS = [(0.00, shot_house), (4.00, shot_tall), (6.90, shot_village), (10.00, shot_clock), (12.40, shot_child),
         (15.55, shot_print_out), (18.46, shot_print_in), (19.55, shot_door), (23.20, shot_villagers), (25.40, shot_nine),
         (27.30, shot_curtain), (30.20, shot_lamp), (31.50, shot_close), (32.90, shot_ghost), (36.25, shot_phone),
         (39.92, lambda t, u: shot_curtain(t, u, 1.12)), (END, None)]


def scene(t):
    i = max(k for k in range(len(SHOTS)) if SHOTS[k][0] <= t)
    t0, fn = SHOTS[i]
    if fn is None:
        img = shot_house(t, 0, end=True)
        img = cam(img, 0.6, 540, 960, 0, 246)
        img *= 0.6
        img *= (1 - 0.55 * gauss(540, 640, 600, 420) - 0.6 * gauss(540, 1520, 380, 150))[..., None]
        return img
    return fn(t, t - t0)
