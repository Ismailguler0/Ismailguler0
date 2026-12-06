"""SAKIN MARTIYA SİMİT ATMA – sinematik çekimler. Her çekim: önbellekli plaka + frame(t, u)."""
import math
from functools import lru_cache
import numpy as np, cv2
from PIL import Image
from common import *
import gull as G
import chars

WARM = C(255, 190, 120)
COLD = C(150, 175, 225)
SIL = (10, 12, 18, 255)


def rgba_of(c):
    return c.arr()


def light_layer(L, lm, rim=None, rim_col=COLD, rim_k=0.6, dx=10, dy=-6):
    """Katman rengini ışık haritasıyla çarp, kenara soğuk kontur ışığı ekle."""
    out = L.copy()
    out[..., :3] = L[..., :3] * lm[..., None]
    if rim is not None:
        a = L[..., 3]
        sh = np.roll(np.roll(a, dy, 0), dx, 1)
        r = cv2.GaussianBlur(np.clip(a - sh, 0, 1), (0, 0), 3) * rim_k
        out[..., :3] += r[..., None] * rim_col * rim
    return out


def moon(img, x, y, r, k=0.22):
    d = np.hypot(XX - x, YY - y)
    img = img + (np.exp(-(d / (r * 5)) ** 2) * k)[..., None] * C(170, 185, 220)
    m = np.clip(r + 1 - d, 0, 1)[..., None]
    return img * (1 - m) + m * C(236, 232, 214)


def stars(img, n, seed, ymax=900, k=0.6):
    rng = np.random.default_rng(seed)
    for _ in range(n):
        x, y = rng.integers(0, W), rng.integers(BARS, ymax)
        img[y, x] += k * rng.random()
    return img


def mosque(c, cx, base, s, col, minarets=4):
    """Süleymaniye benzeri silüet: ana kubbe, yarım kubbeler, minareler."""
    c.rect(cx - 230 * s, base - 120 * s, cx + 230 * s, base, col)
    for dx, r in ((-150, 60), (150, 60), (-70, 90), (70, 90)):
        c.ell(cx + dx * s, base - 120 * s, r * s, r * 0.8 * s, col)
    c.ell(cx, base - 190 * s, 150 * s, 130 * s, col); c.rect(cx - 150 * s, base - 190 * s, cx + 150 * s, base - 110 * s, col)
    c.rect(cx - 4 * s, base - 380 * s, cx + 4 * s, base - 300 * s, col)
    xs = [-300, -250, 250, 300][:minarets] if minarets == 4 else [-280, 280]
    for i, dx in enumerate(xs):
        h = 520 if abs(dx) < 280 else 440
        x = cx + dx * s
        c.rect(x - 9 * s, base - h * s, x + 9 * s, base, col)
        for k in (0.55, 0.72, 0.86):
            c.rect(x - 15 * s, base - h * k * s - 6 * s, x + 15 * s, base - h * k * s, col)
        c.poly([(x - 10 * s, base - h * s), (x, base - (h + 90) * s), (x + 10 * s, base - h * s)], col)


def galata_sil(c, cx, base, s, col):
    c.rect(cx - 60 * s, base - 520 * s, cx + 60 * s, base, col)
    c.rect(cx - 72 * s, base - 540 * s, cx + 72 * s, base - 520 * s, col)
    c.poly([(cx - 64 * s, base - 540 * s), (cx, base - 700 * s), (cx + 64 * s, base - 540 * s)], col)


def hill_windows(seed, n, x0, x1, ytop_fn, ybot):
    rng = np.random.default_rng(seed); out = []
    for _ in range(n):
        x = rng.uniform(x0, x1); yt = ytop_fn(x)
        y = rng.uniform(yt + 10, ybot); out.append((x, y, rng.uniform(3, 6), rng.uniform(4, 7), rng.random()))
    return out


# ================================================================ 1) Galata + dev martı
def giant_gull():
    """Şişme dev martı: gövdesi çatıda, kalın boynu cepheye sarkıyor, gagasında simit gibi kırmızı halka."""
    c = Cv(W, H)
    white = (240, 242, 246, 255); shade = (204, 210, 222, 255)
    c.poly(spline([(70, 610), (200, 606), (360, 640), (480, 690), (566, 790), (566, 880), (470, 912), (280, 916), (150, 862), (92, 720)]), white)
    c.poly(spline([(560, 860), (470, 908), (280, 912), (160, 860), (300, 880), (470, 880)]), shade)
    c.poly(spline([(474, 704), (340, 662), (200, 636), (44, 596), (120, 690), (230, 790), (370, 846), (470, 830)]), G.GREY)
    c.poly([(160, 640), (44, 596), (100, 668), (166, 720)], G.BLACK)
    c.ell(80, 616, 8, 4, white)
    c.line(spline([(166, 720), (240, 790), (370, 846), (470, 830)], closed=False), white, 6)
    for k in range(3):
        x = 400 - k * 70
        c.line([(x, 690 - k * 14), (x - 60, 760 - k * 16)], G.GREYD, 3)
    c.poly(spline([(470, 690), (572, 770), (594, 880), (566, 980), (520, 1020), (380, 1000), (408, 920), (426, 860), (404, 790)]), white)
    c.poly(spline([(384, 996), (410, 920), (428, 862), (416, 940), (398, 990)]), shade)
    c.ell(462, 1030, 102, 88, white)
    c.ell(420, 1056, 50, 36, shade)
    c.ell(382, 1240, 72, 62, (186, 30, 34, 255)); c.ell(382, 1236, 68, 58, (222, 44, 44, 255))
    hole = c.sub(); hole.ell(382, 1240, 38, 32, (255, 255, 255, 255))
    import PIL.ImageChops as IC
    c.im.putalpha(IC.subtract(c.im.split()[3], hole.im.split()[3]))
    c.arc(382, 1232, 54, 44, 200, 320, (255, 150, 150, 255), 5)
    c.poly([(408, 1076), (478, 1094), (410, 1196), (388, 1214), (392, 1188)], G.YEL)
    c.poly([(434, 1100), (468, 1104), (414, 1186)], G.YELD)
    c.ell(414, 1170, 7, 6, G.RED)
    c.ell(508, 1004, 14, 14, G.RED); c.ell(508, 1004, 10.5, 10.5, (246, 214, 80, 255)); c.ell(506, 1006, 4.5, 4.5, G.BLACK)
    c.ell(504, 1001, 2, 2, (255, 255, 255, 255))
    gl = c.sub()
    gl.ell(300, 680, 130, 28, (255, 255, 255, 120)); gl.ell(490, 990, 36, 18, (255, 255, 255, 120)); gl.ell(548, 860, 20, 46, (255, 255, 255, 90))
    c.paste(gl, blur=10)
    a = c.arr()
    return np.concatenate([a[90:], np.zeros((90, W, 4), np.float32)], 0)


@lru_cache(None)
def plate_galata():
    img = vgrad(C(14, 26, 62), C(70, 80, 130), 0, 900)
    img = img * 1.0
    low = vgrad(C(70, 80, 130), C(236, 150, 104), 900, 1300)
    img = np.where((YY >= 900)[..., None], low, img)
    img = stars(img, 60, 2, 700, 0.4)
    c = Cv(W, H)
    # uzak tepe + Galata Kulesi
    c.poly(spline([(-40, 1260), (200, 1200), (420, 1230), (700, 1190), (1120, 1230), (1120, 1500), (-40, 1500)]), (40, 40, 64, 255))
    tx = 790
    c.rect(tx - 104, 640, tx + 104, 1300, (150, 126, 108, 255))
    for k in range(0, 13):
        y = 660 + k * 50
        c.line([(tx - 104, y), (tx + 104, y)], (134, 112, 96, 255), 2)
    for y in (760, 900, 1040):
        for dx in (-50, 0, 50):
            c.rect(tx + dx - 9, y, tx + dx + 9, y + 34, (44, 34, 34, 255), r=8)
    c.rect(tx - 118, 610, tx + 118, 650, (120, 100, 88, 255))
    for dx in range(-96, 100, 32):
        c.rect(tx + dx - 10, 560, tx + dx + 10, 606, (255, 196, 120, 255), r=9)
    c.rect(tx - 112, 548, tx + 112, 560, (90, 80, 80, 255))
    c.poly([(tx - 112, 552), (tx, 300), (tx + 112, 552)], (58, 64, 84, 255))
    c.poly([(tx, 300), (tx + 112, 552), (tx + 30, 552)], (44, 48, 64, 255))
    c.rect(tx - 3, 270, tx + 3, 304, (180, 170, 140, 255)); c.ell(tx, 268, 6, 6, (200, 180, 120, 255))
    # ön binalar: mağaza binası (sol) + yan bina
    c.rect(-10, 810, 620, 1700, (58, 48, 52, 255)); c.rect(-20, 794, 632, 818, (40, 32, 38, 255))
    c.rect(900, 1230, 1090, 1700, (46, 40, 48, 255)); c.rect(890, 1218, 1090, 1236, (34, 28, 34, 255))
    rng = np.random.default_rng(3)
    for x0, x1, y0, y1 in ((30, 600, 860, 1340), (920, 1070, 1280, 1560)):
        for y in range(y0, y1, 100):
            for x in range(x0, x1 - 50, 96):
                lit = rng.random() < 0.5
                c.rect(x, y, x + 50, y + 66, (255, 196, 120, 255) if lit else (30, 26, 32, 255))
                c.rect(x - 4, y + 66, x + 54, y + 72, (80, 66, 70, 255))
    c.rect(-10, 1370, 620, 1416, (28, 22, 22, 255))                               # tabela bandı (yazısız)
    for x in range(20, 610, 40):
        c.ell(x, 1393, 3, 3, (255, 210, 150, 255))
    c.rect(10, 1430, 600, 1560, (255, 200, 140, 255))                             # vitrin
    for x in range(10, 600, 148):
        c.rect(x, 1430, x + 8, 1560, (60, 46, 40, 255))
    c.rect(-10, 1560, 1090, 1700, (24, 22, 26, 255))
    for x in (650, 684, 720, 760, 300, 330):
        c.ell(x, 1548, 6, 7, (18, 16, 20, 255)); c.rect(x - 6, 1554, x + 6, 1586, (18, 16, 20, 255), r=4)
    img = lay(img, c.arr())
    img = add_glow(img, gauss(tx, 1260, 180, 380), WARM, 0.22)
    img = add_glow(img, gauss(tx, 580, 160, 40), WARM, 0.25)
    img = add_glow(img, gauss(300, 1500, 360, 90), WARM, 0.22)
    for x0, x1 in ((120, 260), (560, 420)):                                       # projektör huzmeleri (sokaktan martıya)
        m = mask_poly([(x0 - 12, 1560), (x0 + 12, 1560), (x1 + 160, 700), (x1 - 160, 700)], 30)
        img = img + m[..., None] * C(255, 220, 170) * 0.07
    L = giant_gull()
    lm = 0.6 + 0.5 * gauss(350, 1250, 420, 500) + 0.15 * gauss(300, 600, 300)
    L = light_layer(L, lm, 1.0, C(255, 200, 150), 0.45, dx=-8, dy=8)
    img = lay(img, L)
    return bottom_dark(img, 0.3).astype(np.float32)


def shot_galata(t, u):
    return cam(plate_galata(), 1.0 + 0.05 * u, 480, 900)


# ================================================================ 2) vinç kancası iniyor
def shot_crane(t, u):
    img = cam(plate_galata(), 1.40 + 0.04 * u, 420, 940, -40, -60)
    c = Cv(W, H)
    c.poly([(-40, 120), (160, 120), (420, -40), (300, -40)], (204, 160, 40, 255))
    for k in range(6):
        x = 0 + k * 70
        c.line([(x, 120), (x + 120, -40)], (150, 116, 30, 255), 6)
    hx = 236; hy = 100 + 230 * sm(u / 1.5)
    c.line([(hx - 6, 0), (hx - 6, hy - 40)], (30, 30, 34, 255), 6); c.line([(hx + 6, 0), (hx + 6, hy - 40)], (30, 30, 34, 255), 6)
    c.rect(hx - 20, hy - 50, hx + 20, hy, (180, 140, 36, 255), r=6)
    c.arc(hx, hy + 40, 26, 34, 300, 200, (40, 40, 44, 255), 12)
    for sx in (-1, 1):
        c.line([(hx, hy + 10), (hx + sx * 170, hy + 200)], (230, 120, 30, 255), 9)
    for k in range(-3, 16):                                                         # ikaz şeridi
        x = k * 90 - (u * 60) % 90
        c.poly([(x, 1560), (x + 45, 1560), (x + 85, 1610), (x + 40, 1610)], (230, 40, 40, 255))
        c.poly([(x + 45, 1560), (x + 90, 1560), (x + 130, 1610), (x + 85, 1610)], (240, 236, 230, 255))
    L = c.arr()
    img = lay(img, L)
    if int(t * 3) % 2 == 0:
        img = add_glow(img, gauss(150, 150, 50), C(255, 40, 30), 0.9)
    return img


# ================================================================ 3) gerçek martı (yakın), baş kameraya döner
@lru_cache(None)
def plate_harbor():
    img = vgrad(C(6, 10, 22), C(20, 30, 50), 0, 1100)
    img = np.where((YY > 1000)[..., None], vgrad(C(10, 18, 30), C(4, 8, 14), 1000, 1700), img)
    rng = np.random.default_rng(8)
    for _ in range(40):
        x, y = rng.uniform(0, W), rng.uniform(880, 1040)
        col = WARM if rng.random() < 0.7 else COLD
        img = add_glow(img, gauss(x, y, rng.uniform(14, 34)), col, rng.uniform(0.2, 0.6))
        img = add_glow(img, gauss(x, y + 160, 8, 90), col, 0.08)
    img = cv2.GaussianBlur(img, (0, 0), 6)
    return img.astype(np.float32)


@lru_cache(None)
def gull_big(head):
    g = Cv(W, H); G.side(g, 266, 1502, 3.2, head=head, eye_glow=(head == 'front'))
    c = g.sub(); c.rect(-10, 1360, 1090, 1460, (60, 44, 32, 255)); c.rect(-10, 1360, 1090, 1376, (84, 62, 44, 255))
    L = g.arr()
    lm = 0.5 + 0.45 * gauss(900, 300, 700) + 0.25 * gauss(100, 1000, 500)
    L = light_layer(L, lm, 1.2, COLD, 0.7, dx=12, dy=8)
    P = c.arr(); P[..., :3] *= 0.5
    return L.astype(np.float32), P.astype(np.float32)


def shot_real(t, u):
    head = 'front' if t >= 6.36 else 'side'
    L, P = gull_big(head)
    img = plate_harbor().copy()
    img = lay(img, P); img = lay(img, L)
    f = fog(t, 20) * 0.08
    img = img + f[..., None] * C(120, 130, 150)
    z = 1.0 + 0.04 * u + (0.14 * sm((t - 6.36) / 0.25) if t >= 6.36 else 0)
    if t >= 6.36:
        img = add_glow(img, gauss(560, 750, 120, 50), C(255, 220, 120), 0.12 * (1 - sm((t - 6.36) / 0.8)))
    jit = 6 * math.exp(-max(0, t - 6.36) * 10) * math.sin(t * 90) if t >= 6.36 else 0
    return cam(img, z, 560, 760, jit, 0)


# ================================================================ 3b) dev martının gözü bize döner, kamera gözbebeğine dalar
EYE_W = (508.0, 914.0)


def eye_frame(t, z, look, lidk=1.0):
    ex, ey = EYE_W; sx, sy = 540.0, 800.0
    img = cam(plate_galata(), z, ex, ey, sx - ex, sy - ey)
    R = 10.5 * z
    wc = img[int(max(130, sy - R * 2.3)), min(W - 1, int(sx + 0.6 * R))].copy()
    d = np.hypot(XX - sx, YY - sy); a = np.arctan2(YY - sy, XX - sx)
    ring = np.clip(R * 1.34 - d + 0.5, 0, 1)[..., None]
    img = img * (1 - ring) + ring * C(196, 50, 40) * (0.8 + 0.2 * np.cos(a * 3 + 1))[..., None] * 0.9
    iris = np.clip(R - d + 0.5, 0, 1)[..., None]
    rr = np.clip(d / R, 0, 1)
    ic = C(244, 206, 76) * ((0.84 + 0.16 * np.sin(a * 64 + rr * 9) * rr) * (1 - 0.4 * rr ** 3))[..., None] * (1.12 if look else 0.95)
    img = img * (1 - iris) + iris * ic
    px, py = (sx, sy) if look else (sx - 0.30 * R, sy + 0.34 * R)               # bakmadan önce: aşağıya, boş boş
    pr = R * (0.40 if look else 0.36)
    dp = np.hypot(XX - px, YY - py)
    pup = np.clip(pr - dp + 0.5, 0, 1)[..., None]
    img = img * (1 - pup) + pup * C(6, 6, 8)
    img = img + (gauss(px - 0.35 * pr, py - 0.4 * pr, max(1.5, 0.22 * pr), max(1.2, 0.18 * pr)) * 0.9)[..., None]
    if look:
        k = lidk
        lidp = [(sx - 1.6 * R, sy - 1.6 * R), (sx + 1.6 * R, sy - 1.6 * R), (sx + 1.6 * R, sy - 0.15 * R * k - 0.9 * R * (1 - k)),
                (sx - 1.6 * R, sy - 0.75 * R * k - 1.5 * R * (1 - k))]
        lim = np.clip(R * 1.42 - d + 1, 0, 1)
        lid = mask_poly(lidp, max(1.0, 0.04 * R)) * lim
        img = img * (1 - lid[..., None]) + lid[..., None] * wc
        edge = mask_poly([lidp[3], lidp[2], (lidp[2][0], lidp[2][1] + 0.12 * R), (lidp[3][0], lidp[3][1] + 0.12 * R)], max(1.0, 0.03 * R)) * lim
        img = img * (1 - 0.45 * edge[..., None])
    else:                                                                       # gevşek, yarı düşük kapak (mal mal bakış)
        lim = np.clip(R * 1.42 - d + 1, 0, 1)
        lid = mask_poly([(sx - 1.6 * R, sy - 1.6 * R), (sx + 1.6 * R, sy - 1.6 * R), (sx + 1.6 * R, sy - 0.55 * R), (sx - 1.6 * R, sy - 0.55 * R)], max(1.0, 0.04 * R)) * lim
        img = img * (1 - lid[..., None]) + lid[..., None] * wc
    return img


def zoom_blur(img, k, n=6, cx=540.0, cy=800.0):
    acc = img.copy()
    for i in range(1, n):
        acc += cam(img, 1 + k * i / n, cx, cy)
    return acc / n


def shot_eyezoom(t, u):
    if t < 6.36:
        return eye_frame(t, 1.7 + 0.5 * sm(u / 2.02), False)
    if t < 6.62:                                                                # dördüncü duvar: bize bakar
        k = sm((t - 6.36) / 0.06)
        img = eye_frame(t, 2.2 + 0.7 * sm((t - 6.36) / 0.08), True, k)
        j = 6 * math.exp(-(t - 6.36) * 14) * math.sin(t * 90)
        return cam(img, 1.0, 540, 800, j, 0)
    if t < 6.80:                                                                # efektli hızlı yaklaşma
        e = (t - 6.62) / 0.18
        img = eye_frame(t, 2.9 * (34 / 2.9) ** (e ** 1.6), True)
        img = zoom_blur(img, 0.10 + 0.25 * e)
        return img * (1 + 0.6 * e ** 3)
    # kesme: göz yakın çekim
    v = t - 6.80
    img = plate_eye().copy()
    pr = 100 - 28 * sm(v / 0.5)                                                 # gözbebeği daralır
    d = np.hypot(XX - 540, YY - 760); a = np.arctan2(YY - 760, XX - 540)
    ann = ((d < 101) & (d >= pr)).astype(np.float32)[..., None]
    ic = C(244, 206, 76) * (0.82 + 0.18 * np.sin(a * 70 + d / 18) * (d / 226))[..., None]
    img = img * (1 - ann) + ann * ic
    img = img + (gauss(540, 760, 300) * 0.10 * (0.5 + 0.5 * math.sin(v * 9)))[..., None] * C(255, 60, 40)
    j = 8 * math.exp(-v * 6) * math.sin(v * 70)
    return cam(img, 1.12 + 0.10 * v, 540, 760, j, 0.6 * j)


# ================================================================ 4) vapur: simit tutan el, uçuşan martılar
@lru_cache(None)
def plate_ferry():
    img = vgrad(C(48, 58, 84), C(214, 150, 120), 120, 1000)
    c = Cv(W, H)
    mosque(c, 330, 1000, 0.75, (40, 40, 60, 255)); galata_sil(c, 860, 1000, 0.55, (40, 40, 60, 255))
    c.rect(-10, 990, 1090, 1004, (40, 40, 60, 255))
    img = lay(img, c.arr())
    sea = vgrad(C(70, 76, 100), C(26, 34, 50), 1000, 1500)
    img = np.where((YY > 1000)[..., None], sea, img)
    n = noise_tex(W, 500, 24, 5)
    img[1000:1500] += (ssa((n - 0.55) / 0.2) * 0.04 * np.linspace(0.4, 1, 500)[:, None])[..., None] * C(255, 200, 160)
    img = add_glow(img, gauss(540, 980, 500, 60), C(255, 170, 120), 0.18)
    r = Cv(W, H)
    r.rect(-10, 1330, 1090, 1352, (226, 226, 220, 255)); r.rect(-10, 1352, 1090, 1700, (40, 38, 40, 255))
    for x in range(40, 1080, 170):
        r.rect(x, 1352, x + 16, 1600, (200, 200, 196, 255))
    r.rect(-10, 1450, 1090, 1462, (200, 200, 196, 255))
    img = lay(img, r.arr())
    return img.astype(np.float32)


GULLS4 = [(260, 520, 0.55, 5.1, 0.0), (760, 430, 0.62, 4.3, 1.3), (480, 300, 0.40, 5.7, 2.2), (900, 720, 0.48, 4.8, 0.7), (120, 820, 0.35, 6.2, 1.9)]


def hand_simit(c, x, y, show_simit=True):
    sleeve = (36, 54, 90, 255); skin = (226, 180, 146, 255)
    c.poly([(x + 40, y + 70), (x + 120, y + 70), (x + 300, y + 700), (x + 160, y + 700)], sleeve)
    if show_simit:
        c.ell(x, y - 30, 120, 96, (176, 104, 48, 255)); c.ell(x, y - 30, 110, 86, (204, 132, 64, 255))
        c.ell(x, y - 30, 52, 38, (0, 0, 0, 0))
        rng = np.random.default_rng(1)
        for _ in range(60):
            a = rng.uniform(0, 6.28); rr = rng.uniform(62, 104)
            c.ell(x + math.cos(a) * rr, y - 30 + math.sin(a) * rr * 0.8, 3, 2, (246, 228, 190, 255))
    c.ell(x + 60, y + 60, 64, 54, skin)
    for k in range(4):
        c.ell(x + 10 + k * 30, y + 20, 18, 26, skin); c.line([(x + 10 + k * 30, y + 6), (x + 10 + k * 30, y + 34)], (196, 150, 118, 255), 2)


def simit_layer(x, y, hole=True):
    c = Cv(W, H)
    c.ell(x, y, 120, 96, (176, 104, 48, 255)); c.ell(x, y, 110, 86, (204, 132, 64, 255))
    rng = np.random.default_rng(1)
    for _ in range(60):
        a = rng.uniform(0, 6.28); rr = rng.uniform(62, 104)
        c.ell(x + math.cos(a) * rr, y + math.sin(a) * rr * 0.8, 3, 2, (246, 228, 190, 255))
    L = c.arr()
    m = gauss(x, y, 46, 34) > 0.5
    L[m] = 0
    return L


def shot_ferry(t, u):
    img = plate_ferry().copy()
    c = Cv(W, H)
    for i in range(6):
        G.far_gull(c, 100 + i * 170 + 20 * math.sin(t + i), 640 + 40 * math.sin(i * 2.1), 16, math.sin(t * 6 + i), (40, 40, 56, 255))
    for x, y, s, f, ph in GULLS4:
        G.fly(c, x + 30 * math.sin(t * 0.8 + ph), y + 18 * math.sin(t * 1.3 + ph), s, math.sin(t * f + ph), tilt=0.12 * math.sin(t + ph))
    L = c.arr()
    lm = 0.75 + 0.35 * gauss(540, 900, 600)
    img = lay(img, light_layer(L, lm, 0.8, C(255, 190, 150), 0.4))
    h = Cv(W, H); hand_simit(h, 780, 1150 + 8 * math.sin(t * 2))
    img = lay(img, light_layer(h.arr(), np.full((H, W), 0.85, np.float32), 0.6, C(255, 190, 150), 0.4))
    return cam(img, 1.0 + 0.04 * u, 540, 900)


# ================================================================ 5) korkulukta martılar başlarını çevirir
@lru_cache(None)
def plate_rail():
    bg = cv2.GaussianBlur(plate_ferry(), (0, 0), 14) * 0.55
    c = Cv(W, H)
    c.rect(-10, 1150, 1090, 1176, (210, 210, 206, 255)); c.rect(-10, 1176, 1090, 1700, (30, 30, 34, 255))
    for x in range(60, 1080, 240):
        c.rect(x, 1176, x + 18, 1500, (180, 180, 176, 255))
    return lay(bg, c.arr()).astype(np.float32)


RAILG = [(240, 0.86, False), (610, 0.90, False), (980, 0.84, False)]


@lru_cache(None)
def rail_gull(i, front):
    x, s, fl = RAILG[i]
    c = Cv(W, H); G.side(c, x, 1152, s, flip=fl, head='front' if front else 'side', eye_glow=front)
    L = c.arr()
    return light_layer(L, np.full((H, W), 0.7, np.float32), 1.0, C(255, 190, 150), 0.5)


def shot_rail(t, u):
    img = plate_rail().copy()
    for i in range(3):
        img = lay(img, rail_gull(i, t >= 10.30 + i * 0.10))
    return cam(img, 1.0 + 0.05 * u, 540, 900)


# ================================================================ 6) eski denizci + martı
@lru_cache(None)
def plate_sailor():
    img = vgrad(C(14, 20, 30), C(26, 30, 38), 0, H)
    rng = np.random.default_rng(12)
    for _ in range(18):
        img = add_glow(img, gauss(rng.uniform(0, W), rng.uniform(500, 1200), rng.uniform(20, 50)), WARM if rng.random() < 0.6 else COLD, rng.uniform(0.1, 0.3))
    img = cv2.GaussianBlur(img, (0, 0), 10)
    img = add_glow(img, gauss(140, 900, 260), WARM, 0.35)
    F = chars.fisherman(1.0)
    Fi = np.zeros((H, W, 4), np.float32)
    small = cv2.resize(F, (int(1000 * 0.95), int(1700 * 0.95)), interpolation=cv2.INTER_AREA)
    ox, oy = 410 - int(500 * 0.95), 700 - int(600 * 0.95)
    hh, ww = small.shape[:2]
    y0, y1 = max(0, oy), min(H, oy + hh); x0, x1 = max(0, ox), min(W, ox + ww)
    Fi[y0:y1, x0:x1] = small[y0 - oy:y1 - oy, x0 - ox:x1 - ox]
    lm = 0.42 + 0.7 * gauss(140, 800, 520, 700)
    Fi = light_layer(Fi, lm, 1.0, COLD, 0.6, dx=-10, dy=-4)
    img = lay(img, Fi)
    c = Cv(W, H)
    c.rect(700, 1230, 1100, 1272, (70, 50, 36, 255)); c.rect(860, 1272, 900, 1700, (56, 40, 30, 255))
    G.side(c, 900, 1236, 0.95, flip=True)
    L = c.arr()
    lm2 = 0.45 + 0.55 * gauss(300, 900, 600)
    img = lay(img, light_layer(L, lm2, 1.0, COLD, 0.6, dx=8, dy=-6))
    # fener
    l = Cv(W, H)
    l.line([(140, 640), (140, 800)], (30, 24, 20, 255), 6); l.rect(110, 800, 170, 900, (40, 32, 26, 255), r=8)
    l.rect(118, 812, 162, 888, (255, 200, 120, 255), r=6)
    img = lay(img, l.arr())
    return bottom_dark(img, 0.35).astype(np.float32)


def shot_sailor(t, u):
    img = plate_sailor().copy()
    fl = 1 + 0.05 * math.sin(t * 13) + 0.03 * math.sin(t * 29)
    img = add_glow(img, gauss(140, 850, 240), WARM, 0.12 * (fl - 1) * 10)
    f = fog(t, 24) * 0.10
    img = img + f[..., None] * C(110, 120, 140)
    return cam(img, 1.0 + 0.05 * u, 600, 800)


# ================================================================ 7) fırtınalı deniz, tek martı
_RAIN = None


def rain(t, k=0.25):
    global _RAIN
    if _RAIN is None:
        rng = np.random.default_rng(4); _RAIN = (rng.uniform(0, W, 500), rng.uniform(0, H, 500), rng.uniform(40, 90, 500))
    xs, ys, ls = _RAIN
    m = np.zeros((H, W), np.float32)
    for x, y, l in zip(xs, ys, ls):
        yy = (y + t * 1900) % (H + 200) - 100; xx = (x - t * 500) % W
        cv2.line(m, (int(xx), int(yy)), (int(xx - l * 0.26), int(yy + l)), 1.0, 1, cv2.LINE_AA)
    return m * k


@lru_cache(None)
def storm_sky():
    img = vgrad(C(8, 12, 20), C(20, 28, 40), 0, 1000)
    n = noise_tex(W, H, 300, 3)
    img = img * (0.7 + 0.6 * n)[..., None]
    return img.astype(np.float32)


def waves(t, img, y0=1000):
    c = Cv(W, H)
    for k, (yb, amp, sp, col, fo) in enumerate([(1000, 34, 0.6, (24, 42, 54, 255), (90, 110, 120, 255)), (1140, 60, 0.9, (18, 34, 44, 255), (120, 140, 150, 255)),
                                                 (1320, 90, 1.3, (14, 28, 36, 255), (150, 170, 176, 255)), (1520, 120, 1.8, (10, 20, 28, 255), (170, 186, 190, 255))]):
        pts = [(x, yb + amp * math.sin(x / (150 + k * 60) + t * sp + k) + amp * 0.4 * math.sin(x / 70 - t * sp * 1.7)) for x in range(-20, W + 40, 20)]
        c.poly(pts + [(W + 40, H), (-20, H)], col)
        top = [(x, y + 18 + 6 * k) for x, y in pts]
        c.poly(pts + top[::-1], tuple(int(v * 0.6) for v in fo[:3]) + (255,))
        c.line(pts, fo, 4 + 2 * k)
    return lay(img, c.arr())


def shot_storm(t, u):
    img = storm_sky().copy()
    lt = max([max(0.0, 1 - abs(t - x) / 0.08) for x in (15.25, 15.40, 16.45)])
    img = img * (1 + 2.2 * lt * (YY < 1050)[..., None])
    img = waves(t, img)
    c = Cv(W, H)
    G.fly(c, 540 + 60 * math.sin(t * 0.9), 720 + 30 * math.sin(t * 1.7), 0.75, math.sin(t * 5.2), tilt=0.2 * math.sin(t * 1.1))
    L = c.arr()
    img = lay(img, light_layer(L, np.full((H, W), 0.55 + lt, np.float32), 1.0, COLD, 0.7))
    img = img + rain(t)[..., None] * C(160, 170, 190)
    dx = 5 * math.sin(t * 7); dy = 4 * math.cos(t * 5)
    return cam(img, 1.04 + 0.04 * u, 540, 800, dx, dy, 1.2 * math.sin(t * 1.3))


# ================================================================ 8) su altı: boğulan denizci, ruhu martıya dönüşür
@lru_cache(None)
def plate_under():
    img = vgrad(C(34, 96, 104), C(2, 8, 12), 100, 1500)
    for x0, w in ((300, 80), (520, 120), (760, 70)):
        m = mask_poly([(x0, 0), (x0 + w, 0), (x0 + w * 3 + 200, H), (x0 + 200, H)], 30)
        img = img + (m * np.exp(-YY / 900))[..., None] * C(120, 200, 200) * 0.12
    return img.astype(np.float32)


@lru_cache(None)
def drowned():
    c = Cv(W, H)
    col = (6, 16, 20, 255); cx, cy = 540, 1000
    c.ell(cx, cy - 120, 40, 44, col); c.poly([(cx - 46, cy - 150), (cx + 46, cy - 150), (cx + 40, cy - 180), (cx - 40, cy - 180)], col)
    c.poly([(cx - 60, cy - 80), (cx + 60, cy - 80), (cx + 80, cy + 120), (cx - 80, cy + 120)], col)
    for sx in (-1, 1):
        c.line([(cx + sx * 54, cy - 70), (cx + sx * 150, cy - 40), (cx + sx * 230, cy - 90)], col, 26)
        c.line([(cx + sx * 34, cy + 110), (cx + sx * 70, cy + 250), (cx + sx * 40 + 30, cy + 360)], col, 30)
    c.poly([(cx - 30, cy - 330), (cx + 50, cy - 340), (cx + 40, cy - 300), (cx - 26, cy - 296)], col)          # süzülen kasket
    a = c.arr()
    a = np.asarray(Image.fromarray((a * 255).astype(np.uint8)).rotate(28, resample=Image.BICUBIC, center=(cx, cy))).astype(np.float32) / 255
    return cv2.GaussianBlur(a, (0, 0), 2.5)


def shot_under(t, u):
    img = plate_under().copy()
    sway = 0.04 * math.sin(t * 1.6)
    rays = 0.06 * (0.5 + 0.5 * np.sin(XX / 90 + t * 0.8 + YY / 400))
    img = img + (rays * np.exp(-YY / 700))[..., None] * C(140, 220, 220)
    D = drowned()
    dy = 60 * u
    Dm = cam(D, 0.9 - 0.05 * u, 540, 1000, 0, dy, 6 * math.sin(t * 0.7))
    Dm[..., 3] *= 0.8
    img = lay(img, Dm)
    # yükselen kabarcıklar
    rng = np.random.default_rng(9)
    m = np.zeros((H, W), np.float32)
    for i in range(40):
        st = rng.uniform(0, 3); x0 = 540 + rng.normal(0, 30); r = rng.uniform(4, 12)
        y = 900 + dy - (u - st) * 420 if u > st else -99
        if 120 < y < H:
            cv2.circle(m, (int(x0 + 20 * math.sin(y / 60 + i)), int(y)), int(r), 1.0, 2, cv2.LINE_AA)
    img = img + m[..., None] * C(170, 230, 230) * 0.5
    # ruh: ışık yükselir ve yüzeyde martıya dönüşür
    if t > 18.3:
        e = sm((t - 18.3) / 0.8)
        y = 900 + dy - e * 620
        img = add_glow(img, gauss(540, y, 40 + 30 * e), C(220, 245, 245), 0.9)
        if t > 18.9:
            k = sm((t - 18.9) / 0.5)
            c = Cv(W, H); G.fly(c, 540, y - 10, 0.55 + 0.1 * k, math.sin(t * 4), sil=(235, 250, 250, 255))
            L = c.arr(); L[..., 3] *= k
            img = lay(img, L)
            img = add_glow(img, gauss(540, y, 260, 120), C(200, 240, 240), 0.25 * k)
    img = img + fog(t, 14)[..., None] * C(40, 90, 90) * 0.08
    return cam(img, 1.0 + 0.05 * u, 540, 800, 0, 0, sway)


# ================================================================ 9) sise giden kayık, şimşekte kaybolur
@lru_cache(None)
def plate_boatsea():
    img = vgrad(C(16, 20, 28), C(40, 46, 56), 0, 1050)
    img = np.where((YY > 1050)[..., None], vgrad(C(26, 30, 38), C(6, 8, 12), 1050, 1700), img)
    return img.astype(np.float32)


@lru_cache(None)
def boat_layer():
    c = Cv(W, H)
    hull = (38, 30, 26, 255)
    c.poly(spline([(380, 1030), (700, 1030), (760, 1000), (720, 1080), (420, 1090), (350, 1010)]), hull)
    c.rect(400, 1020, 690, 1030, (90, 60, 40, 255))
    c.line([(470, 1030), (470, 880)], (30, 24, 20, 255), 5)
    c.ell(600, 990, 22, 24, (14, 14, 16, 255)); c.poly([(570, 1030), (630, 1030), (624, 1000), (576, 1000)], (14, 14, 16, 255))
    c.rect(586, 960, 614, 970, (14, 14, 16, 255))
    return c.arr()


def shot_boat(t, u):
    img = plate_boatsea().copy()
    gone = t >= 23.78
    if not gone:
        fade = 1 - 0.55 * sm((t - 22.4) / 1.3)
        B = cam(boat_layer(), 1.6 - 0.16 * u, 560, 1040, 50 * u, -6 * u)
        B[..., 3] *= fade
        img = lay(img, B)
        fl = 0.8 + 0.2 * math.sin(t * 17) * math.sin(t * 5)
        if 23.2 < t < 23.78:
            fl *= 0.5 + 0.5 * (int(t * 20) % 2)
        zb = 1.6 - 0.16 * u
        lx = 560 + (470 - 560) * zb + 50 * u
        ly = 1040 + (880 - 1040) * zb - 6 * u
        img = add_glow(img, gauss(lx, ly, 14), C(255, 210, 130), 1.6 * fl * fade)
        img = add_glow(img, gauss(lx, ly, 90), WARM, 0.25 * fl * fade)
        img = add_glow(img, gauss(lx, 1120, 20, 120), WARM, 0.12 * fl * fade)
    f1 = fog(t, 40) * 0.22 + fog(t * 0.6 + 30, 22) * 0.18 * ssa((YY - 700) / 500)
    img = img + f1[..., None] * C(110, 118, 130)
    if not gone and t < 22.6:                                                   # düşen tüy
        e = (t - 20.32) / 2.3
        x = 300 + 120 * math.sin(e * 6); y = 200 + e * 1300
        c = Cv(W, H)
        ang = 0.6 * math.sin(e * 7)
        pts = [(0, -60), (10, -20), (12, 30), (0, 60), (-12, 30), (-10, -20)]
        ca, sa = math.cos(ang), math.sin(ang)
        c.poly(spline([(x + px * ca - py * sa, y + px * sa + py * ca) for px, py in pts]), (200, 206, 214, 255))
        c.line([(x + 60 * sa, y - 60 * ca), (x - 70 * sa, y + 70 * ca)], (150, 156, 166, 255), 2)
        img = lay(img, c.arr())
    if gone:
        img = img * (1 - 0.25 * (1 - sm((t - 23.78) / 0.6)))
    return cam(img, 1.0 + 0.03 * u, 540, 1000)


# ================================================================ 10) gece İstanbul, ışıklar söner
@lru_cache(None)
def plate_city(with_moon=True):
    img = vgrad(C(4, 8, 22), C(26, 34, 62), 0, 1050)
    img = stars(img, 120, 6, 800, 0.5)
    if with_moon:
        img = moon(img, 820, 380, 46)
    c = Cv(W, H)
    hill = lambda x: 880 - 90 * math.sin(x / 400 + 0.3)
    c.poly([(x, hill(x)) for x in range(-20, 1110, 30)] + [(1110, 1060), (-20, 1060)], (16, 18, 30, 255))
    mosque(c, 330, 880, 0.62, (14, 16, 26, 255))
    galata_sil(c, 860, 1000, 0.62, (14, 16, 26, 255))
    c.rect(-10, 1040, 1090, 1062, (12, 14, 22, 255))
    img = lay(img, c.arr())
    sea = vgrad(C(10, 14, 28), C(2, 4, 10), 1060, 1700)
    img = np.where((YY > 1060)[..., None], sea, img)
    return img.astype(np.float32)


WINS = hill_windows(14, 220, 0, W, lambda x: 900 - 90 * math.sin(x / 400 + 0.3), 1035)
_OFF = np.random.default_rng(15).permutation(len(WINS))


def shot_city(t, u):
    img = plate_city().copy()
    if t < 27.18:
        n_on = len(WINS)
    else:
        n_on = int(len(WINS) * (1 - 0.9 * sm((t - 27.18) / 2.4)))
    on = set(_OFF[:n_on].tolist())
    m = np.zeros((H, W), np.float32); rf = np.zeros((H, W), np.float32)
    for i, (x, y, w, h, b) in enumerate(WINS):
        if i in on:
            cv2.rectangle(m, (int(x), int(y)), (int(x + w), int(y + h)), 0.6 + 0.4 * b, -1)
            yy = int(1060 + (1060 - y) * 0.9)
            if yy < H - 120:
                cv2.line(rf, (int(x), yy), (int(x + 2 * math.sin(t * 2 + i)), yy + 30), 0.12, 3)
    img = img + m[..., None] * C(255, 196, 120) + cv2.GaussianBlur(m, (0, 0), 6)[..., None] * WARM * 0.8
    img = img + cv2.GaussianBlur(rf, (0, 0), 3)[..., None] * WARM
    img = add_glow(img, gauss(820, 1300, 30, 260), C(200, 210, 230), 0.10)
    if t < 24.98:
        img = img * sm((t - 24.58) / 0.4)
    return cam(img, 1.0 + 0.012 * (t - 24.58), 540, 950)


# ================================================================ 11) ayın önünde bağıran martı
@lru_cache(None)
def plate_moonroof():
    img = vgrad(C(6, 10, 24), C(22, 30, 54), 0, H)
    img = stars(img, 80, 21, 1300, 0.4)
    d = np.hypot(XX - 560, YY - 720)
    img = img + (np.exp(-(d / 900) ** 2) * 0.35)[..., None] * C(170, 185, 220)
    m = np.clip(260 - d, 0, 1)[..., None]
    n = noise_tex(W, H, 90, 4)
    mc = C(236, 232, 214) * (0.88 + 0.16 * n)[..., None]
    img = img * (1 - m) + m * mc
    c = Cv(W, H)
    c.poly([(-20, 1250), (540, 1080), (1100, 1250), (1100, 1800), (-20, 1800)], SIL)
    c.rect(470, 900, 610, 1180, SIL); c.rect(452, 880, 628, 910, SIL)
    c.line([(820, 1130), (820, 760)], SIL, 6); c.line([(760, 820), (880, 820)], SIL, 5); c.line([(780, 880), (860, 880)], SIL, 5)
    img = lay(img, c.arr())
    return img.astype(np.float32)


def shot_scream(t, u):
    img = plate_moonroof().copy()
    b = max(sm((t - 30.84) / 0.12) * (1 - sm((t - 31.5) / 0.15)), sm((t - 31.95) / 0.12) * (1 - sm((t - 32.6) / 0.15)))
    c = Cv(W, H); G.side(c, 520, 884, 1.05, beak=b, sil=SIL, eye_glow=True)
    L = c.arr()
    if b > 0:
        L = cam(L, 1.0, 560, 884, 0, 0, 16 * b)
    img = lay(img, L)
    cl = fog(t, 50) * ssa((900 - np.abs(YY - 700)) / 400) * 0.16
    img = img + cl[..., None] * C(60, 70, 100)
    return cam(img, 1.0 + 0.04 * u, 560, 800, 4 * b * math.sin(t * 60), 0)


# ================================================================ 12) pencerede martı: içeri bakıyor
@lru_cache(None)
def plate_window():
    img = np.full((H, W, 3), 0.0, np.float32) + C(10, 10, 14)
    out = vgrad(C(20, 34, 64), C(50, 70, 110), 450, 1150)
    win = ((XX > 290) & (XX < 790) & (YY > 450) & (YY < 1150))[..., None]
    img = np.where(win, out, img)
    img = img + (gauss(540, 1500, 300, 260) * 0.25)[..., None] * C(90, 110, 160)
    c = Cv(W, H)
    c.rect(270, 430, 810, 1170, (0, 0, 0, 0))
    for r in ((270, 430, 810, 450), (270, 1150, 810, 1190), (270, 430, 290, 1170), (790, 430, 810, 1170), (530, 450, 550, 1150), (290, 790, 790, 806)):
        c.rect(*r, (30, 30, 36, 255))
    for sx in (-1, 1):
        x0 = 0 if sx < 0 else 760
        pts = [(x0, 300), (x0 + 320, 300), (x0 + (300 if sx < 0 else 30), 1650), (x0, 1650)]
        c.poly(pts, (22, 18, 26, 255))
        for k in range(5):
            xx = x0 + 40 + k * 60
            c.line([(xx, 300), (xx + (sx * -10), 1650)], (14, 12, 18, 255), 10)
    img = lay(img, c.arr())
    return img.astype(np.float32)


def shot_window(t, u):
    img = plate_window().copy()
    c = Cv(W, H); G.side(c, 440, 1150, 1.35, head='front', sil=SIL, eye_glow=True)
    L = c.arr()
    gm = ((XX > 290) & (XX < 790) & (YY > 450) & (YY < 1150)).astype(np.float32)
    L[..., 3] *= gm
    img = lay(img, L)
    img = img + fog(t, 10)[..., None] * C(60, 70, 100) * 0.05
    return cam(img, 1.0 + 0.08 * u, 540, 860)


# ================================================================ 13) vapurda simit atılır, martı kapar
def shot_catch(t, u):
    img = plate_ferry().copy()
    c = Cv(W, H)
    for i in range(6):
        G.far_gull(c, 100 + i * 170 + 20 * math.sin(t + i), 640 + 40 * math.sin(i * 2.1), 16, math.sin(t * 6 + i), (40, 40, 56, 255))
    for x, y, s, f, ph in GULLS4[2:4]:
        G.fly(c, x + 30 * math.sin(t * 0.8 + ph), y + 18 * math.sin(t * 1.3 + ph), s, math.sin(t * f + ph))
    img = lay(img, light_layer(c.arr(), np.full((H, W), 0.85, np.float32), 0.8, C(255, 190, 150), 0.4))
    tt = 35.7; tc = 36.5
    if t < tt:
        h = Cv(W, H); hand_simit(h, 780, 1150); img = lay(img, h.arr())
    else:
        h = Cv(W, H); hand_simit(h, 780, 1180, show_simit=False); img = lay(img, h.arr())
        e = min(1.0, (t - tt) / (tc - tt))
        sx = 780 + (430 - 780) * e; sy = 1120 - 600 * e + 300 * e * e
        if t < tc:
            img = lay(img, simit_layer(sx, sy))
    # dalış yapan martı
    if t > 35.2:
        e = sm((t - 35.2) / (tc - 35.2))
        gx = -200 + (430 + 200) * e; gy = 200 + (620 - 200) * e
        if t > tc:
            k = (t - tc)
            gx = 430 - 260 * k; gy = 620 - 380 * k
        c2 = Cv(W, H); G.fly(c2, gx, gy, 1.2, math.sin(t * 7), tilt=0.5 if t < tc else -0.3)
        L = c2.arr()
        if t > tc:
            L = lay(L[..., :3] * 0, L) if False else L
            img = lay(img, light_layer(L, np.full((H, W), 0.85, np.float32), 0.8, C(255, 190, 150), 0.4))
            img = lay(img, simit_layer(gx, gy - 60))
        else:
            img = lay(img, light_layer(L, np.full((H, W), 0.85, np.float32), 0.8, C(255, 190, 150), 0.4))
    return cam(img, 1.0 + 0.03 * u, 540, 900)


# ================================================================ 14) martının gözü: içinde sen
@lru_cache(None)
def plate_eye():
    n = noise_tex(W, H, 60, 31)
    img = (0.80 + 0.10 * n)[..., None] * C(232, 234, 240)
    f = np.zeros((H, W), np.float32)
    rng = np.random.default_rng(5)
    for _ in range(1400):                                                       # ince tüy çizgileri, gözden dışa doğru
        x, y = rng.uniform(0, W), rng.uniform(0, H)
        a = math.atan2(y - 760, x - 540) + rng.normal(0, 0.25); l = rng.uniform(30, 80)
        cv2.line(f, (int(x), int(y)), (int(x + math.cos(a) * l), int(y + math.sin(a) * l)), 1.0, 2, cv2.LINE_AA)
    f = cv2.GaussianBlur(f, (0, 0), 1.2)
    img = img * (1 - 0.10 * f)[..., None] + (cv2.GaussianBlur(f, (0, 0), 4) * 0.03)[..., None]
    img = img * (1 - 0.35 * ssa((YY - 1000) / 700))[..., None]
    cx, cy = 540, 760
    d = np.hypot(XX - cx, YY - cy); a = np.arctan2(YY - cy, XX - cx)
    img = img * (1 - 0.45 * np.exp(-((d - 300) / 60) ** 2) * (d > 270))[..., None]
    ring = np.clip(272 - d, 0, 1)[..., None]
    img = img * (1 - ring) + ring * C(196, 50, 40) * (0.75 + 0.15 * np.cos(a * 5) + 0.1 * n[..., None] if False else 1) * (0.78 + 0.22 * np.cos(a * 3 + 1))[..., None]
    iris = np.clip(226 - d, 0, 1)[..., None]
    streak = 0.82 + 0.18 * np.sin(a * 70 + d / 18 + n * 6) * (d / 226)
    ic = C(244, 206, 76) * (streak * (1 - 0.4 * (d / 226) ** 3))[..., None]
    ic = ic + (np.exp(-((d - 130) / 30) ** 2) * 0.08)[..., None] * C(255, 160, 60)
    img = img * (1 - iris) + iris * ic
    pupil = np.clip(100 - d, 0, 1)[..., None]
    img = img * (1 - pupil) + pupil * C(8, 8, 10)
    img = img * (1 - 0.5 * ssa((cy - 40 - YY) / 200) * (d < 280))[..., None]      # kapağın gölgesi
    img = img + (gauss(cx - 70, cy - 40, 30, 22) * 0.9)[..., None] + (gauss(cx + 90, cy + 80, 12, 10) * 0.3)[..., None]
    lidp = [(0, 0), (W, 0), (W, 520)] + [(x, 600 - 0.00042 * (x - 600) ** 2 * 1.0 + (x - 540) * -0.18) for x in range(1080, -1, -40)] + [(0, 520)]
    lid = mask_poly(lidp, 4)
    lc = (0.84 + 0.08 * n)[..., None] * C(232, 234, 240) * (1 - 0.10 * f)[..., None]
    img = img * (1 - lid[..., None]) + lid[..., None] * lc
    edge = mask_poly([(x, 600 - 0.00042 * (x - 600) ** 2 + (x - 540) * -0.18) for x in range(0, 1081, 40)] + [(x, 618 - 0.00042 * (x - 600) ** 2 + (x - 540) * -0.18) for x in range(1080, -1, -40)], 3)
    img = img * (1 - 0.4 * edge[..., None])
    return img.astype(np.float32)


def shot_eye(t, u):
    img = plate_eye().copy()
    if t > 38.4:                                                                # gözbebeğinde yansıma: vapurda sen
        k = sm((t - 38.4) / 0.4)
        c = Cv(W, H)
        c.rect(470, 800, 610, 806, (90, 96, 110, 255))
        c.ell(540, 768, 9, 10, (110, 116, 130, 255)); c.rect(530, 778, 550, 806, (110, 116, 130, 255), r=5)
        L = c.arr(); L[..., 3] *= k * np.clip(100 - np.hypot(XX - 540, YY - 760), 0, 1)
        img = lay(img, L)
    b = max(0.0, 1 - abs(t - 39.3) / 0.14)
    if b > 0:                                                                   # üçüncü göz kapağı (yarı saydam) yandan süpürür
        xe = 200 + 700 * sm((t - 39.16) / 0.28)
        m = cv2.GaussianBlur(((XX < xe + 40 * np.sin((YY - 760) / 180)) & (np.hypot(XX - 540, YY - 760) < 274)).astype(np.float32), (0, 0), 6)
        img = img * (1 - 0.6 * m[..., None]) + m[..., None] * C(200, 214, 226) * 0.6
    return cam(img, 1.0 + 0.10 * u, 540, 760)


# ================================================================ kurgu
END = 40.12
SHOTS = [(0.00, shot_galata), (2.36, shot_crane), (4.34, shot_eyezoom), (8.02, shot_ferry), (10.22, shot_rail),
         (11.76, shot_sailor), (14.56, shot_storm), (17.06, shot_under), (20.30, shot_boat), (24.58, shot_city),
         (29.68, shot_scream), (32.84, shot_window), (34.22, shot_catch), (37.52, shot_eye), (END, None)]


def scene(t):
    i = max(k for k in range(len(SHOTS)) if SHOTS[k][0] <= t)
    t0, fn = SHOTS[i]
    if fn is None:
        M = cv2.getRotationMatrix2D((540, 960), 0, 0.62); M[1, 2] += 300
        img = cv2.warpAffine(plate_city(False), M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0.015, 0.03, 0.08))
        img *= 0.55
        img *= (1 - 0.55 * gauss(540, 640, 600, 420) - 0.6 * gauss(540, 1520, 380, 150))[..., None]
        return img
    return fn(t, t - t0)
