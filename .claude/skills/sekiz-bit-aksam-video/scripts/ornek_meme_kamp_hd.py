"""EŞİK – Meme: "Bu adam bir daha kampa gitmez 💀" – HD piksel sürüm (ilk kamp videosunun akışı aynen; 2 kat çözünürlük,
kontur + gölge, dokulu zemin, detaylı karakter). Seslendirmesiz, 16.5 sn döngü. Araya giren yüzler özgün (gerçek kişi yok)."""
import math, sys, importlib.util
import numpy as np, cv2
from PIL import Image, ImageDraw
sys.path.insert(0, '/home/user/Ismailguler0/.claude/skills/sekiz-bit-aksam-video/scripts')
_sp = importlib.util.spec_from_file_location('memenap', '/home/user/esik-araclar/meme/meme_nap.py')
N = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(N)
I = int

DUR, FPS = 16.5, 30
SHOW, SIT, RISE, R1, R2, BEND, R3, DRINK, R4, LOOP = 0.7, 2.7, 7.0, 8.3, 9.0, 9.7, 11.3, 12.3, 14.7, 16.0
MUSIC = dict(style='yok'); CAPS = []
SFX = [(0.05, 'crash'), (0.4, 'crash'), (SHOW, 'whoosh'), (SIT, 'whoosh'), (RISE + 0.4, 'whoosh'), (R1, 'boom'), (R1 + 0.05, 'glare'), (R2, 'farboom'),
       (BEND, 'wind'), (BEND + 0.7, 'whoosh'), (R3, 'boom'), (R3 + 0.05, 'glare'), (R4, 'farboom'), (R4 + 0.05, 'crash'), (LOOP + 0.05, 'crash')]
TOP = "Bu adam bir daha kampa gitmez"
SUBS = [(0.0, SHOW, "İşte bu kadar."), (SHOW, 1.7, "Kamp sandalyesi."), (1.7, SIT + 0.9, "Plastiğe niye para vereyim?"),
        (SIT + 0.9, 5.6, "Bu varken?"), (5.6, RISE, "Ha, bir şey daha var."), (DRINK + 0.6, R4, "Şimdi keyfini çıkar."), (LOOP, DUR, "İşte bu kadar.")]

W, H = 360, 640                      # HD tuval (çıktıda x3)
WY0, WY1 = 132, 492                  # kare pencere
OUT = (34, 24, 22)
SKIN, SKIND, SKINL = (226, 170, 130), (190, 132, 98), (240, 194, 158)
SHIRT, SHIRTD, SHIRTL = (196, 206, 182), (150, 162, 140), (220, 228, 208)
SHORTS, SHORTSD = (118, 112, 96), (88, 84, 72)
HAT, HATD, HATL = (138, 96, 60), (96, 64, 40), (168, 122, 80)
BOOT, BOOTD = (84, 58, 40), (52, 36, 26)
WOOD, WOODD, WOODL, BARK = (182, 124, 74), (124, 80, 46), (218, 170, 116), (92, 62, 40)
STAKE, STAKEL = (70, 48, 32), (150, 112, 76)
WHITE = (246, 242, 232)
KEY = np.array([255, 0, 255], np.uint8)
STX = 70                             # kazık (dünya birimi)


# ---------------------------------------------------------------- yardımcılar
class Cam:
    """Dünya birimi (eski 180x320 tuval) -> piksel. f: ölçek, ox/oy: kaydırma."""
    def __init__(s, f, ox=0.0, oy=0.0):
        s.f, s.ox, s.oy = f, ox, oy

    def p(s, x, y):
        return (I(round((x - s.ox) * s.f)), I(round((y - s.oy) * s.f)))

    def d(s, v):
        return max(1, I(round(v * s.f)))


def layer(img, fn, *a, outline=OUT, rim=True, **kw):
    """Karakteri ayrı katmana çiz: kontur + soldan ışık / sağdan gölge."""
    L = np.empty_like(img); L[:] = KEY
    ret = fn(L, *a, **kw)
    m = np.any(L != KEY, axis=2)
    if not m.any():
        return ret
    if rim:
        Lf = L.astype(np.float32)
        sh = m & ~np.roll(m, -3, axis=1); li = m & ~np.roll(m, 2, axis=1)
        Lf[sh] *= 0.8; Lf[li] = np.minimum(255, Lf[li] * 1.1)
        L = Lf.astype(np.uint8)
    o = cv2.dilate(m.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool) & ~m
    img[o] = outline; img[m] = L[m]
    return ret


def shadow(img, c, x, y, rx, ry, a=0.55):
    m = np.zeros(img.shape[:2], np.uint8); cv2.ellipse(m, c.p(x, y), (c.d(rx), c.d(ry)), 0, 0, 360, 1, -1)
    img[m > 0] = (img[m > 0] * a).astype(np.uint8)


def dither_grad(img, y0, y1, c0, c1):
    for y in range(y0, y1):
        t = (y - y0) / max(1, y1 - y0)
        for x in range(0, img.shape[1], 1):
            pass
    ys = np.arange(y0, y1)[:, None]; xs = np.arange(img.shape[1])[None, :]
    t = (ys - y0) / max(1, y1 - y0)
    bayer = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16.0
    th = bayer[ys % 4, xs % 4]
    steps = 5; q = np.floor(t * steps + th) / steps
    q = np.clip(q, 0, 1)[..., None]
    img[y0:y1] = (np.array(c0) * (1 - q) + np.array(c1) * q).astype(np.uint8)


def poster(img):
    return ((img.astype(np.uint16) // 8) * 8 + 4).clip(0, 255).astype(np.uint8)


# ---------------------------------------------------------------- arka plan
def camp_bg(img, c, t):
    hh, ww = img.shape[:2]
    gy = c.p(0, 138)[1]
    dither_grad(img, 0, max(1, gy), (196, 220, 232), (244, 236, 214))
    rng = np.random.default_rng(4)
    for _ in range(30):                                                                   # uzak ağaç sırası (soluk)
        x, y, r = rng.uniform(-20, 200), rng.uniform(96, 128), rng.uniform(8, 14)
        cv2.circle(img, c.p(x, y), c.d(r), (128, 150, 112), -1)
    for _ in range(26):                                                                   # yakın çalı ağaçları
        x, y, r = rng.uniform(-20, 200), rng.uniform(102, 134), rng.uniform(9, 16)
        cv2.circle(img, c.p(x, y), c.d(r), (74, 102, 54), -1)
        cv2.circle(img, c.p(x - r * 0.3, y - r * 0.35), c.d(r * 0.5), (104, 132, 70), -1)
    for x in (18, 64, 112, 160):
        cv2.line(img, c.p(x, 118), c.p(x + 3, 140), (86, 66, 52), c.d(2))
    img[gy:] = (186, 120, 86)
    ys = np.arange(gy, hh)[:, None]; xs = np.arange(ww)[None, :]
    n = ((xs * 7 + ys * 13) % 23 < 3) | ((xs * 3 + ys * 5) % 31 < 2)
    reg = img[gy:]; reg[n] = (166, 104, 74)
    for _ in range(40):                                                                   # çakıl, çubuk, ot
        x, y = rng.uniform(0, 180), rng.uniform(142, 320)
        k = rng.integers(3)
        if k == 0:
            cv2.ellipse(img, c.p(x, y), (c.d(1.6), c.d(1)), 0, 0, 360, (140, 120, 104), -1)
        elif k == 1:
            cv2.line(img, c.p(x, y), c.p(x + 5, y + 1), (110, 76, 50), c.d(0.7))
        else:
            for dx in (-1, 0, 1):
                cv2.line(img, c.p(x, y), c.p(x + dx * 1.5, y - 3), (120, 140, 70), c.d(0.6))
    # çadır
    tent = [(112, 196), (132, 140), (182, 148), (182, 200)]
    cv2.fillPoly(img, [np.array([c.p(*q) for q in tent])], (58, 102, 80))
    cv2.fillPoly(img, [np.array([c.p(*q) for q in [(132, 140), (150, 198), (112, 196)]])], (44, 82, 64))
    cv2.fillPoly(img, [np.array([c.p(*q) for q in [(132, 140), (141, 197), (150, 198)]])], (30, 52, 42))
    for a, b in (((132, 140), (104, 204)), ((182, 148), (186, 204))):
        cv2.line(img, c.p(*a), c.p(*b), (220, 210, 180), c.d(0.5))
    cv2.polylines(img, [np.array([c.p(*q) for q in tent])], True, OUT, c.d(0.6))


def campfire(img, c, t, x=46, y=216):
    rng = np.random.default_rng(I(t * 12))
    glowm = np.zeros(img.shape[:2], np.float32); cv2.circle(glowm, c.p(x, y - 4), c.d(34), 1.0, -1)
    glowm = cv2.GaussianBlur(glowm, (0, 0), c.d(10))
    img[:] = np.clip(img + glowm[..., None] * np.array([60, 30, 0]), 0, 255).astype(np.uint8)
    for a in range(0, 360, 45):                                                           # taş halkası
        cv2.ellipse(img, c.p(x + math.cos(math.radians(a)) * 11, y + 2 + math.sin(math.radians(a)) * 3.5), (c.d(2.6), c.d(1.8)), 0, 0, 360, (128, 124, 120), -1)
    cv2.line(img, c.p(x - 9, y + 2), c.p(x + 9, y - 1), (90, 60, 40), c.d(2.4)); cv2.line(img, c.p(x - 9, y - 1), c.p(x + 9, y + 2), (74, 50, 34), c.d(2.4))
    fl = 10 + 3 * math.sin(t * 13)
    for (rx, ry, col) in ((7, fl, (236, 96, 36)), (5, fl * 0.75, (255, 160, 50)), (2.6, fl * 0.45, (255, 236, 160))):
        cv2.ellipse(img, c.p(x + math.sin(t * 9) * 0.8, y - ry / 2), (c.d(rx), c.d(ry)), 0, 0, 360, col, -1)
    for k in range(3):                                                                    # kıvılcım
        sx = x + rng.uniform(-6, 6); sy = y - 12 - ((t * 20 + k * 7) % 18)
        cv2.circle(img, c.p(sx, sy), c.d(0.5), (255, 200, 90), -1)


def stool(img, c, x, yb, k=1.0, disc=True):
    top = yb - 22 * k
    cv2.line(img, c.p(x, yb), c.p(x, top), STAKE, c.d(3 * k))
    cv2.line(img, c.p(x - 1.0 * k, yb), c.p(x - 1.0 * k, top), STAKEL, c.d(0.6))
    if disc:
        cv2.ellipse(img, c.p(x, top + 2 * k), (c.d(14 * k), c.d(3.4 * k)), 0, 0, 180, BARK, -1)
        cv2.ellipse(img, c.p(x, top), (c.d(14 * k), c.d(4 * k)), 0, 0, 360, WOOD, -1)
        cv2.ellipse(img, c.p(x, top), (c.d(9 * k), c.d(2.5 * k)), 0, 0, 360, WOODL, c.d(0.5))
        cv2.ellipse(img, c.p(x, top), (c.d(4 * k), c.d(1.2 * k)), 0, 0, 360, WOODD, c.d(0.5))
    else:
        cv2.fillPoly(img, [np.array([c.p(x - 1.6 * k, top), c.p(x + 1.6 * k, top), c.p(x, top - 7 * k)])], STAKE)
        cv2.line(img, c.p(x - 0.6 * k, top), c.p(x, top - 6 * k), STAKEL, c.d(0.4))
    return top


def disc_upright(img, c, x, yb, t):
    cv2.ellipse(img, c.p(x, yb - 12), (c.d(5), c.d(12)), 0, 0, 360, BARK, -1)
    cv2.ellipse(img, c.p(x + 1, yb - 12), (c.d(4), c.d(11)), 0, 0, 360, WOOD, -1)
    a = t * 12
    cv2.line(img, c.p(x + 1, yb - 12), c.p(x + 1 + math.sin(a) * 3, yb - 12 + math.cos(a) * 9), WOODD, c.d(0.6))


def disc_flat(img, c, x, yb):
    cv2.ellipse(img, c.p(x, yb + 1), (c.d(14), c.d(3.4)), 0, 0, 180, BARK, -1)
    cv2.ellipse(img, c.p(x, yb), (c.d(14), c.d(4)), 0, 0, 360, WOOD, -1)
    cv2.ellipse(img, c.p(x, yb), (c.d(9), c.d(2.5)), 0, 0, 360, WOODL, c.d(0.5))


# ---------------------------------------------------------------- çay seti
TEAX, TEAY = 132, 226


def tea_glass(img, c, x, yb, t, k=1.0, steam=True):
    P = lambda u, v: c.p(x + u * k, yb + v * k)
    cv2.ellipse(img, P(0, 0), (c.d(3.8 * k), c.d(1.1 * k)), 0, 0, 360, (236, 232, 222), -1)           # tabak
    cv2.ellipse(img, P(0, 0.4), (c.d(3.8 * k), c.d(0.8 * k)), 0, 0, 180, (180, 176, 170), -1)
    gl = [P(-1.8, -0.7), P(1.8, -0.7), P(1.0, -3.2), P(2.0, -6.8), P(-2.0, -6.8), P(-1.0, -3.2)]
    cv2.fillPoly(img, [np.array(gl)], (178, 44, 22))                                                    # çay
    cv2.fillPoly(img, [np.array([P(-2.0, -6.8), P(2.0, -6.8), P(1.8, -6.0), P(-1.8, -6.0)])], (232, 226, 220))
    cv2.line(img, P(-1.2, -5.6), P(-0.6, -3.6), (236, 140, 100), c.d(0.4))                              # parıltı
    cv2.polylines(img, [np.array(gl)], True, (90, 30, 20), c.d(0.3))
    if steam:
        for j in range(2):
            ph = t * 4 + j * 2
            pts = [P(-0.8 + j * 1.6 + math.sin(ph + q * 0.9) * 0.9, -8 - q * 1.6) for q in range(5)]
            cv2.polylines(img, [np.array(pts)], False, (250, 250, 250), c.d(0.35))


def tea_set(img, c, t, glass=True):
    x, y = TEAX, TEAY
    cv2.rectangle(img, c.p(x - 15, y - 2), c.p(x + 15, y + 13), (236, 236, 240), -1)                   # soğutucu (önde)
    cv2.rectangle(img, c.p(x - 15, y - 2), c.p(x + 15, y + 2.5), (80, 124, 196), -1)
    cv2.rectangle(img, c.p(x - 4, y + 5), c.p(x + 4, y + 7), (60, 60, 66), -1)
    cv2.rectangle(img, c.p(x - 15, y - 2), c.p(x + 15, y + 13), OUT, c.d(0.6))
    tx = x - 7                                                                                          # çaydanlık
    cv2.ellipse(img, c.p(tx, y - 6.5), (c.d(6), c.d(4.8)), 0, 0, 360, (196, 52, 36), -1)
    cv2.ellipse(img, c.p(tx, y - 13), (c.d(4), c.d(3.4)), 0, 0, 360, (214, 70, 46), -1)
    cv2.circle(img, c.p(tx, y - 16.6), c.d(1), (40, 30, 30), -1)
    cv2.line(img, c.p(tx + 5, y - 7), c.p(tx + 9, y - 11), (196, 52, 36), c.d(1.4))
    cv2.ellipse(img, c.p(tx - 6, y - 7), (c.d(2.6), c.d(3)), 0, 90, 270, (40, 30, 30), c.d(0.8))
    cv2.circle(img, c.p(tx - 2, y - 8), c.d(0.8), (250, 220, 200), -1); cv2.circle(img, c.p(tx - 1.4, y - 14), c.d(0.6), (250, 220, 200), -1)
    for j in range(2):
        ph = t * 3 + j
        pts = [c.p(tx + 0.5 + math.sin(ph + q) * 1.0, y - 18 - q * 2) for q in range(4)]
        cv2.polylines(img, [np.array(pts)], False, (250, 250, 250), c.d(0.4))
    if glass:
        tea_glass(img, c, x + 7, y - 2.4, t)


# ---------------------------------------------------------------- kampçı (önden, detaylı)
def bush_man(img, c, x, yb, k, t, lower=0.0, bend=False, arm='down', talk=False, can=False, b=None, hold=False):
    if b is None:
        b = 1.0 if bend else 0.0
    P = lambda u, v: c.p(x + u * k, yb + v * k)
    D = lambda v: c.d(v * k)
    hip = -(40 - 12 * lower)
    kx, ky = 6 + 9 * lower, hip + 20 - 16 * lower
    fx = 7 + 7 * lower
    for sx in (-1, 1):
        cv2.line(img, P(sx * 4, hip), P(sx * kx, ky), SKIN, D(6))                         # uyluk
        cv2.line(img, P(sx * kx, ky), P(sx * fx, -6), SKIN, D(5))                          # baldır
        cv2.circle(img, P(sx * kx, ky), D(3), SKIND, -1); cv2.circle(img, P(sx * kx - sx * 0.6, ky - 0.6), D(2.4), SKIN, -1)
        cv2.line(img, P(sx * fx, -8), P(sx * fx, -5), (200, 196, 186), D(5.2))             # çorap
        cv2.rectangle(img, P(sx * fx - 4, -5), P(sx * fx + 4.5, 0), BOOT, -1)               # bot
        cv2.rectangle(img, P(sx * fx - 4, -1.2), P(sx * fx + 4.5, 0), BOOTD, -1)
        cv2.circle(img, P(sx * fx, -3.6), D(0.5), (220, 200, 160), -1)
        sx_end = (sx * (4 + (kx - 4) * 0.55), hip + (ky - hip) * 0.55)                     # şort paçası
        cv2.line(img, P(sx * 4, hip), P(*sx_end), SHORTS, D(8.4))
        cv2.line(img, P(sx_end[0] - 3, sx_end[1] + 1.5), P(sx_end[0] + 3, sx_end[1] + 1.5), SHORTSD, D(1))
    tl = 34 - 12 * b
    top = hip - tl
    cv2.rectangle(img, P(-12 - 2 * b, top), P(12 + 2 * b, hip + 1), SHIRT, -1)                    # gömlek
    cv2.rectangle(img, P(-12, hip - 2), P(12, hip + 1), (94, 70, 46), -1)                   # kemer
    cv2.rectangle(img, P(-1.6, hip - 2.2), P(1.6, hip + 1.2), (214, 180, 80), -1)
    cv2.line(img, P(0, top + 3), P(0, hip - 2), SHIRTD, D(0.8))
    for by in range(I(top + 6), I(hip - 3), 6):
        cv2.circle(img, P(0.9, by), D(0.5), (240, 240, 230), -1)
    if b < 0.6:
        for sx in (-1, 1):
            cv2.rectangle(img, P(sx * 7 - 3.2, top + 6), P(sx * 7 + 3.2, top + 12), SHIRTD, D(0.6))   # cepler
            cv2.line(img, P(sx * 7 - 3.2, top + 8), P(sx * 7 + 3.2, top + 8), SHIRTD, D(0.6))
    for sx in (-1, 1):
        cv2.fillPoly(img, [np.array([P(0, top + 4), P(sx * 5, top - 1), P(sx * 2, top)])], SHIRTL)   # yaka
    hy = top - (9 - 6 * b)
    cv2.rectangle(img, P(-3, top - 4), P(3, top), SKIND, -1)
    for sx in (-1, 1):
        cv2.ellipse(img, P(sx * 8, hy + 1), (D(1.8), D(2.6)), 0, 0, 360, SKIND, -1)        # kulak
    cv2.ellipse(img, P(0, hy), (D(8), D(9)), 0, 0, 360, SKIN, -1)
    jaw = np.zeros(img.shape[:2], np.uint8); cv2.ellipse(jaw, P(0, hy + 4), (D(7.4), D(5)), 0, 0, 180, 1, -1)
    yy, xx = np.nonzero(jaw); sel = (xx + yy) % 2 == 0; img[yy[sel], xx[sel]] = (178, 124, 94)   # sakal
    if b < 0.45:
        for sx in (-1, 1):
            cv2.line(img, P(sx * 5.6, hy - 3.4), P(sx * 1.8, hy - 3.8), (80, 54, 40), D(1.1))
            cv2.circle(img, P(sx * 3.5, hy - 0.6), D(1.1), (24, 18, 18), -1)
        cv2.line(img, P(0.6, hy), P(1.2, hy + 2.4), SKIND, D(0.9))
    if talk and I(t * 8) % 2:
        cv2.ellipse(img, P(0, hy + 5), (D(2.4), D(1.8)), 0, 0, 360, (96, 40, 40), -1)
    else:
        cv2.line(img, P(-2.6, hy + 5), P(2.6, hy + 5), (120, 66, 54), D(0.9))
    bry = 4 + 3.5 * b                                                                         # eğildikçe şapkanın üstü görünür
    cv2.ellipse(img, P(0, hy - 6 + 2 * b), (D(17), D(bry)), 0, 0, 360, HAT, -1)
    cv2.ellipse(img, P(0, hy - 5 + 2 * b), (D(17), D(bry * 0.85)), 0, 0, 180, HATD, -1)
    if b < 0.5:
        cv2.ellipse(img, P(0, hy - 8), (D(9), D(8)), 0, 180, 360, HAT, -1)
        cv2.line(img, P(-2, hy - 15), P(2, hy - 13), HATD, D(1))
        cv2.ellipse(img, P(-3, hy - 11), (D(3), D(2)), 0, 180, 300, HATL, D(0.8))
        cv2.rectangle(img, P(-9, hy - 10), P(9, hy - 7.5), HATD, -1)
    else:
        cy_ = hy - 6 + 2 * b - (8 - 6 * b)
        cv2.ellipse(img, P(0, cy_), (D(9), D(6 * b)), 0, 0, 360, HATD, -1)                   # bant (yukarıdan)
        cv2.ellipse(img, P(0, cy_ - 1), (D(8), D(5.4 * b)), 0, 0, 360, HAT, -1)                # tepe
        cv2.line(img, P(-3, cy_ - 1), P(3, cy_ - 1), HATD, D(1))
        cv2.ellipse(img, P(-3, cy_ - 3), (D(3), D(2)), 0, 180, 300, HATL, D(0.8))
    sh = top + 3

    def hand_for(sx):
        if sx == 1 and arm in ('talk', 'finger', 'can', 'drink'):
            if arm == 'talk':
                h = (12 + 4 * math.sin(t * 9), sh + 4)
            elif arm == 'finger':
                h = (18, sh - 6)
            elif arm == 'drink':
                h = (5, hy + 7)
            else:
                h = (9, sh + 9)
        else:
            h = (sx * 14, hip + 3)
        if b > 0:
            tr = (7 if sx > 0 else -8, -3)                                                  # öndeki soğutucuya uzanır
            h = (h[0] + (tr[0] - h[0]) * b, h[1] + (tr[1] - h[1]) * b)
        return h
    for sx in (-1, 1):
        hx, hy2 = hand_for(sx)
        ex, ey = (sx * 11 + hx) / 2 + sx * 4, (sh + hy2) / 2 + 2
        cv2.line(img, P(sx * 11, sh), P(ex, ey), SHIRT, D(5.4))
        cv2.circle(img, P(ex, ey), D(2.9), SHIRTD, -1)                                      # kıvrık kol
        cv2.line(img, P(ex, ey), P(hx, hy2), SKIN, D(4.2))
        cv2.circle(img, P(hx, hy2), D(2.8), SKIN, -1)
        if sx == 1 and arm == 'finger' and b == 0:
            cv2.line(img, P(hx, hy2), P(hx, hy2 - 5), SKIN, D(1.6))
        if sx == 1 and (hold or arm in ('can', 'drink')):
            tea_glass(img, c, x + (hx + 0.5) * k, yb + (hy2 + 2.6) * k, t, k * 1.15, steam=arm != 'drink')
    return c.p(x, yb + hip * k)[1]


def stake_front(img, c, x, yb, hip_px, t):
    tmp = img.copy(); stool(tmp, c, x, yb, disc=False)
    img[hip_px + 2:] = tmp[hip_px + 2:]


# ---------------------------------------------------------------- yakın planlar
def hammer_close(img, t):
    c = Cam(2.0)
    img[:] = SHIRT
    for x in range(0, 180, 22):                                                           # gömlek kıvrımları
        cv2.line(img, c.p(x + 8, 60), c.p(x + 13, 170), SHIRTD, c.d(1.2))
        cv2.line(img, c.p(x + 10, 60), c.p(x + 15, 170), SHIRTL, c.d(0.6))
    cv2.ellipse(img, c.p(96, 216), (c.d(88), c.d(36)), 0, 0, 360, BARK, -1)                # kütük disk
    for k in range(40):
        a = k / 40 * math.pi; cv2.line(img, c.p(96 + math.cos(a) * 86, 214 + math.sin(a) * 34), c.p(96 + math.cos(a) * 86, 222 + math.sin(a) * 34), (70, 46, 30), c.d(0.6))
    cv2.ellipse(img, c.p(96, 206), (c.d(86), c.d(32)), 0, 0, 360, WOOD, -1)
    for r in (16, 30, 44, 58, 72):
        cv2.ellipse(img, c.p(96 + (r % 7) * 0.3, 206), (c.d(r), c.d(r * 0.37)), 0, 0, 360, WOODL if r % 2 else (196, 140, 88), c.d(0.6))
    for k in range(6):
        a = k / 6 * 6.28 + 0.4; cv2.line(img, c.p(96 + math.cos(a) * 10, 206 + math.sin(a) * 4), c.p(96 + math.cos(a) * 60, 206 + math.sin(a) * 22), WOODD, c.d(0.6))
    peg = 6 - 4 * min(1.0, (t % LOOP if t < LOOP else t - LOOP) / 0.6)
    cv2.rectangle(img, c.p(88, 206 - peg), c.p(104, 206), STAKE, -1)
    cv2.ellipse(img, c.p(96, 206 - peg), (c.d(8), c.d(3.4)), 0, 0, 360, (110, 80, 54), -1)
    sw = abs(math.sin(t * 9)); ang = -0.35 + 1.1 * sw; px, py = 150, 182
    hx, hy = px + math.cos(ang + math.pi) * 53, py + math.sin(ang + math.pi) * 53
    cv2.line(img, c.p(px, py), c.p(hx, hy), (128, 92, 58), c.d(5.5))                       # çekiç sapı
    cv2.line(img, c.p(px, py), c.p(hx, hy), (160, 120, 80), c.d(1.5))
    ex, ey = math.sin(ang) * 14, -math.cos(ang) * 14
    cv2.line(img, c.p(hx - ex, hy - ey), c.p(hx + ex, hy + ey), (84, 88, 96), c.d(10))      # çekiç başı
    cv2.line(img, c.p(hx - ex * 0.8, hy - ey * 0.8 - 3), c.p(hx + ex * 0.8, hy + ey * 0.8 - 3), (150, 156, 166), c.d(2))
    cv2.ellipse(img, c.p(px + 6, py + 8), (c.d(20), c.d(14)), 0, 0, 360, SKIN, -1)          # yumruk
    for f in range(4):
        cv2.line(img, c.p(px - 8 + f * 6, py + 2), c.p(px - 8 + f * 6, py + 12), SKIND, c.d(0.8))
    cv2.ellipse(img, c.p(px + 26, py + 10), (c.d(10), c.d(16)), 0, 0, 360, SHIRT, -1)       # kol
    if sw < 0.15:
        img[:] = np.clip(img.astype(np.int16) + 40, 0, 255).astype(np.uint8)


def show_close(img, t):
    c = Cam(2.0)
    camp_bg(img, c, t)
    layer(img, bush_man, c, 80, 320, 2.6, t, talk=True)
    cx, cy = 92, 216
    cv2.ellipse(img, c.p(cx, cy + 5), (c.d(60), c.d(16)), 0, 0, 360, BARK, -1)
    cv2.ellipse(img, c.p(cx, cy), (c.d(60), c.d(15)), 0, 0, 360, WOOD, -1)
    for r in (14, 28, 42, 54):
        cv2.ellipse(img, c.p(cx, cy), (c.d(r), c.d(r * 0.25)), 0, 0, 360, WOODL if r % 28 else (196, 140, 88), c.d(0.6))
    cv2.ellipse(img, c.p(cx, cy), (c.d(60), c.d(15)), 0, 0, 360, OUT, c.d(0.6))
    hx = 120 + 8 * math.sin(t * 6)
    cv2.ellipse(img, c.p(hx, 213), (c.d(12), c.d(6)), 0, 0, 360, SKIN, -1)
    for f in range(3):
        cv2.line(img, c.p(hx - 6 + f * 5, 210), c.p(hx - 8 + f * 5, 216), SKIND, c.d(0.6))


# ---------------------------------------------------------------- geniş plan
CAM_WIDE = (95, 182, 1.6)


def tea_close(img, t, p):
    """Yakın plan: el yukarıdan iner, ince belli bardağı kavrar, kaldırır. p: 0..1"""
    f = 10.0
    c = Cam(f, TEAX + 1 - (W / 2) / f, TEAY - 7 - (WY0 + WY1) / 2 / f)
    img[:] = (176, 112, 80)                                                     # toprak (yakından)
    rng = np.random.default_rng(7)
    for _ in range(140):
        u, v = rng.uniform(TEAX - 22, TEAX + 22), rng.uniform(TEAY - 30, TEAY + 20)
        cv2.circle(img, c.p(u, v), c.d(rng.uniform(0.15, 0.4)), (150, 92, 64) if rng.random() < .7 else (196, 136, 100), -1)
    glow = np.zeros(img.shape[:2], np.float32); cv2.circle(glow, c.p(TEAX - 30, TEAY - 10), c.d(30), 1.0, -1)
    glow = cv2.GaussianBlur(glow, (0, 0), c.d(8))[..., None]                     # ateşin turuncu ışığı
    img[:] = np.clip(img * (1 - 0.25 * glow) + np.array((250, 150, 70)) * 0.25 * glow, 0, 255).astype(np.uint8)
    gx, gy = TEAX + 7, TEAY - 2.4
    down = min(1.0, p / 0.4)                                                    # iniş
    lift = max(0.0, (p - 0.6) / 0.4)                                            # kaldırış
    hx, hy = gx + 0.6 + (1 - down) * 6, gy - 4 - (1 - down) * 14 - lift * 12
    tea_set(img, c, t, glass=p < 0.6)

    def hand(img, c):
        P = lambda u, v: c.p(u, v)
        cv2.line(img, P(hx + 9, hy - 22), P(hx + 2.6, hy - 2), SHIRT, c.d(5.4))                     # kol
        cv2.line(img, P(hx + 7.4, hy - 13), P(hx + 4.2, hy - 4), SHIRTD, c.d(0.4))
        cv2.ellipse(img, P(hx + 2.4, hy - 1.2), (c.d(2.6), c.d(1.4)), -20, 0, 360, SHIRTD, -1)    # kol ağzı
        cv2.line(img, P(hx + 2.2, hy - 1), P(hx + 0.6, hy + 1.2), SKIN, c.d(2.4))                  # bilek
        grip = p >= 0.45
        if p >= 0.6:
            tea_glass(img, c, hx - 0.6, hy + 6.4, t, 1.0, steam=True)
        cv2.ellipse(img, P(hx, hy + 2.2), (c.d(2.6), c.d(2.2)), 0, 0, 360, SKIN, -1)               # avuç
        for i in range(3):                                                                          # parmaklar
            yy = hy + 2.0 + i * 1.0
            x2 = hx - (2.4 if grip else 1.4) - (0 if grip else i * 0.3)
            cv2.line(img, P(hx - 0.4, yy), P(x2, yy + (0.2 if grip else 0.9)), SKIN, c.d(0.9))
            cv2.line(img, P(hx - 0.4, yy + 0.45), P(x2, yy + 0.6), SKIND, c.d(0.15))
        cv2.line(img, P(hx + 1.2, hy + 2.6), P(hx + 2.2, hy + 4.4), SKIN, c.d(0.9))                 # başparmak
    layer(img, hand, c)
    if 0.45 <= p < 0.6:                                                                             # "tık" parıltısı
        for a in range(6):
            ang = a / 6 * 6.28
            cv2.line(img, c.p(gx - 4 + math.cos(ang) * 3.5, gy - 4 + math.sin(ang) * 3.5),
                     c.p(gx - 4 + math.cos(ang) * 5, gy - 4 + math.sin(ang) * 5), (255, 255, 255), c.d(0.3))


def wide(t):
    cx, cy, z = CAM_WIDE
    f = 2.0 * z
    c = Cam(f, cx - (W / 2) / f, cy - (WY0 + WY1) / 2 / f)
    img = np.zeros((H, W, 3), np.uint8); camp_bg(img, c, t); campfire(img, c, t)
    if t < RISE:
        stool(img, c, STX, 224)
        shadow(img, c, STX, 226, 18, 3)
        layer(img, bush_man, c, STX, 226, 1.0, t, lower=1.0, arm='finger' if t >= 5.6 else 'talk', talk=True)
        tea_set(img, c, t)
        return img
    if t < R1:
        u = t - RISE
        stool(img, c, STX, 224, disc=u < 0.4)
        if u >= 0.4:
            disc_upright(img, c, STX - (u - 0.4) * 28, 228, t)
        mx = STX + max(0, u - 0.3) * 30
        shadow(img, c, mx, 227, 16, 3)
        layer(img, bush_man, c, mx, 226, 1.0, t, lower=max(0.0, 1 - u / 0.3))
        tea_set(img, c, t)
        return img
    if t < DRINK:
        u = t - BEND
        if 0.7 <= u < 1.15:                                                  # yakın plan: bardağı al
            tea_close(img, t, (u - 0.7) / 0.45)
            return img
        stool(img, c, STX, 224, disc=False); disc_flat(img, c, 44, 228)
        x = 100 + min(1.0, u / 0.4) * (TEAX - 100)
        if u < 0.4:
            bb = 0.0
        elif u < 0.7:
            bb = (u - 0.4) / 0.3
        else:
            bb = max(0.0, 1 - (u - 1.15) / 0.3)
        got = u >= 1.15
        yb = 226 - (abs(math.sin(u * 14)) * 1.2 if u < 0.4 else 0)
        shadow(img, c, x, 227, 16, 3)
        layer(img, bush_man, c, x, yb, 1.0, t, lower=0.22 * bb, b=bb, arm='can' if got else 'down', hold=got)
        tea_set(img, c, t, glass=not got)
        return img
    u = t - DRINK
    stool(img, c, STX, 224, disc=False); disc_flat(img, c, 44, 228)
    x = TEAX - min(1.0, u / 0.5) * (TEAX - STX)
    low = 0.0 if u < 1.7 else min(0.6, (u - 1.7) * 0.85)
    shadow(img, c, x, 227, 16, 3)
    hip = layer(img, bush_man, c, x, 226, 1.0, t, lower=low, arm='drink' if 1.0 < u < 1.6 else 'can', talk=u > 0.6)
    if abs(x - STX) < 3:
        stake_front(img, c, STX, 224, hip, t)
    tea_set(img, c, t, glass=False)
    return img


# ---------------------------------------------------------------- özgün dehşet bakışları (HD)
def grain_bw(img, t, keep=None, seed=0):
    g = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY).astype(np.float32)
    g = (g - 128) * 1.35 + 118
    yy, xx = np.mgrid[0:H, 0:W]; v = 1 - 0.75 * np.clip(((xx - 180) / 220) ** 2 + ((yy - 312) / 220) ** 2, 0, 1)
    g = g * v + np.random.default_rng(I(t * 30) + seed).normal(0, 10, g.shape)
    out = np.repeat(np.clip(g, 0, 255).astype(np.uint8)[:, :, None], 3, 2)
    if keep is not None:
        out[keep] = img[keep]
    return out


def zoom(img, u, z0, z1, cx, cy):
    z = z0 + (z1 - z0) * min(1.0, u / 0.7)
    M = cv2.getRotationMatrix2D((cx, cy), 0, z)
    return cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_NEAREST, borderMode=cv2.BORDER_REPLICATE)


def stare_wide(t, u):
    img = np.zeros((H, W, 3), np.uint8); img[:] = (16, 16, 18)
    x, y = 180, 300
    cv2.ellipse(img, (x, y + 20), (104, 124), 0, 0, 360, (150, 110, 86), -1)
    cv2.ellipse(img, (x - 30, y), (60, 100), 0, 0, 360, (172, 130, 104), -1)              # ışık alan yan
    cv2.ellipse(img, (x, y - 80), (110, 60), 0, 180, 360, (36, 30, 28), -1)
    for sx in (-1, 1):
        cv2.ellipse(img, (x + sx * 116, y + 8), (24, 52), 0, 0, 360, (30, 30, 34), -1)
        cv2.ellipse(img, (x + sx * 116, y + 8), (14, 40), 0, 0, 360, (60, 60, 66), -1)
        cv2.ellipse(img, (x + sx * 44, y - 4), (30, 22), 0, 0, 360, (250, 250, 250), -1)
        cv2.circle(img, (x + sx * 44, y - 4), 7, (10, 8, 12), -1)
        cv2.circle(img, (x + sx * 44 - 3, y - 7), 2, (255, 255, 255), -1)
        cv2.ellipse(img, (x + sx * 44, y - 4), (30, 22), 0, 190, 350, (90, 60, 50), 3)
        cv2.line(img, (x + sx * 74, y - 50), (x + sx * 20, y - 62), (50, 36, 30), 8)
        cv2.circle(img, (x + sx * 12, y + 62), 7, (80, 52, 42), -1)
    cv2.ellipse(img, (x, 192), (128, 120), 0, 200, 340, (30, 30, 34), 10)
    cv2.ellipse(img, (x, y + 96), (16, 9), 0, 0, 360, (80, 50, 46), -1)
    return zoom(grain_bw(img, t), u, 1.05, 1.45, 180, y)


def stare_soldier(t, u):
    img = np.zeros((H, W, 3), np.uint8)
    dither_grad(img, 0, H, (96, 74, 60), (176, 112, 70))
    rng = np.random.default_rng(9)
    for _ in range(16):
        cv2.circle(img, (I(rng.uniform(0, W)), I(rng.uniform(120, 360))), I(rng.uniform(20, 46)), (150, 140, 130), -1)
    for _ in range(6):
        cx, cy = I(rng.uniform(0, W)), I(rng.uniform(300, 420)); fl = 10 + I(4 * math.sin(t * 12 + cx))
        cv2.ellipse(img, (cx, cy), (10, fl), 0, 0, 360, (255, 140, 40), -1); cv2.ellipse(img, (cx, cy + 3), (5, fl // 2), 0, 0, 360, (255, 230, 140), -1)
    x, y = 200, 340
    cv2.ellipse(img, (x, y + 20), (78, 98), 0, 0, 360, (184, 116, 82), -1)
    cv2.ellipse(img, (x - 20, y + 10), (40, 70), 0, 0, 360, (204, 136, 98), -1)
    cv2.ellipse(img, (x, y - 44), (112, 88), 0, 180, 360, (84, 100, 56), -1)
    cv2.ellipse(img, (x - 30, y - 80), (40, 24), -20, 180, 360, (110, 128, 72), -1)
    cv2.ellipse(img, (x, y - 44), (120, 18), 0, 0, 180, (60, 74, 40), -1)
    for sx in (-1, 1):
        cv2.ellipse(img, (x + sx * 32, y + 8), (22, 17), 0, 0, 360, (250, 236, 230), -1)
        cv2.ellipse(img, (x + sx * 32, y + 8), (22, 17), 0, 0, 360, (200, 70, 60), 4)
        cv2.circle(img, (x + sx * 32, y + 4), 6, (30, 20, 16), -1)
        cv2.line(img, (x + sx * 56, y - 20), (x + sx * 12, y - 28), (60, 36, 26), 6)
    cv2.line(img, (x - 16, y + 70), (x + 16, y + 70), (100, 54, 44), 4)
    for k in range(3):
        dy = (u * 60 + k * 20) % 60
        cv2.ellipse(img, (x + 64, I(y - 20 + dy)), (4, 7), 0, 0, 360, (210, 230, 240), -1)
    return zoom(img, u, 1.0, 1.3, x, y)


def stare_side(t, u):
    img = np.zeros((H, W, 3), np.uint8); img[:] = (26, 26, 30)
    cv2.rectangle(img, (0, 180), (120, 440), (66, 66, 72), -1); cv2.circle(img, (60, 300), 52, (44, 44, 50), -1)
    cv2.circle(img, (60, 300), 30, (90, 90, 98), 4)
    x, y = 280, 312
    cv2.ellipse(img, (x, y), (88, 112), 0, 0, 360, (196, 160, 136), -1)
    cv2.ellipse(img, (x - 30, y + 10), (40, 80), 0, 0, 360, (214, 180, 156), -1)
    cv2.ellipse(img, (x + 8, y - 92), (96, 44), 0, 180, 360, (36, 30, 28), -1)
    cv2.ellipse(img, (x - 36, y - 12), (24, 16), 0, 0, 360, (250, 250, 250), -1)
    e = min(1.0, u / 0.3); cv2.circle(img, (I(x - 36 - 12 * e), y - 12), 8, (10, 8, 12), -1)
    cv2.line(img, (x - 68, y - 44), (x - 12, y - 52 + I(8 * e)), (40, 30, 26), 8)
    cv2.line(img, (x - 60, y + 60), (x - 28, y + 60), (110, 70, 64), 4)
    cv2.ellipse(img, (x - 82, y + 20), (10, 18), 0, 0, 360, (176, 140, 116), -1)
    return zoom(grain_bw(img, t, seed=3), u, 1.0, 1.25, 220, y)


def scream_gremlin(t, u):
    img = np.zeros((H, W, 3), np.uint8); img[:] = (10, 10, 12)
    x, y = 180, 320
    rng = np.random.default_rng(2)
    for _ in range(260):                                                                  # dağınık tüyler
        cv2.circle(img, (I(x + rng.normal(0, 70)), I(y - 70 + rng.normal(0, 46))), 3, (100, 96, 90), -1)
    cv2.ellipse(img, (x, y), (80, 92), 0, 0, 360, (156, 150, 144), -1)
    for _ in range(140):
        cv2.circle(img, (I(x + rng.normal(0, 40)), I(y + rng.normal(0, 46))), 2, (120, 116, 110), -1)
    for sx in (-1, 1):
        cv2.ellipse(img, (x + sx * 30, y - 20), (16, 12), sx * 20, 0, 360, (16, 16, 18), -1)
        hx = x + sx * (140 + I(8 * math.sin(t * 20))); hy = y - 20
        cv2.line(img, (x + sx * 66, y + 40), (hx, hy + 12), (156, 150, 144), 18)
        cv2.circle(img, (hx, hy), 24, (156, 150, 144), -1)
        for fi in range(4):
            a = -1.9 + fi * 0.45 if sx < 0 else -1.25 - fi * 0.45
            tip = (I(hx + math.cos(a) * 50), I(hy + math.sin(a) * 50))
            cv2.line(img, (hx, hy), tip, (156, 150, 144), 8); cv2.circle(img, tip, 3, (230, 230, 220), -1)
    mo = 44 + I(8 * math.sin(t * 25))
    cv2.ellipse(img, (x, y + 36), (36, mo), 0, 0, 360, (20, 10, 12), -1)
    cv2.ellipse(img, (x, y + 36 + mo // 2), (20, 12), 0, 0, 360, (210, 110, 140), -1)
    for sx in (-1, 1):
        cv2.fillPoly(img, [np.array([(x + sx * 14, y + 36 - mo + 6), (x + sx * 22, y + 36 - mo + 6), (x + sx * 18, y + 36 - mo + 20)])], (236, 232, 220))
    keep = (img[:, :, 0] > 190) & (img[:, :, 2] > 120)
    out = grain_bw(img, t, keep, seed=5)
    dx = I(6 * math.sin(t * 60)) if u < 1.2 else 0
    return np.roll(zoom(out, u, 1.0, 1.2, 180, 300), dx, 1)


# ---------------------------------------------------------------- kare
def frame_at(t):
    stare = True
    if R1 <= t < R2:
        img = stare_wide(t, t - R1)
    elif R2 <= t < BEND:
        img = poster(stare_soldier(t, t - R2))
    elif R3 <= t < DRINK:
        img = stare_side(t, t - R3)
    elif R4 <= t < LOOP:
        img = scream_gremlin(t, t - R4)
    else:
        stare = False
        img = np.zeros((H, W, 3), np.uint8)
        if t < SHOW or t >= LOOP:
            hammer_close(img, t)
        elif t < SIT:
            show_close(img, t)
        else:
            img = wide(t)
        img = poster(img)
    img = img.copy(); img[:WY0] = 0; img[WY1:] = 0
    fr = np.ascontiguousarray(cv2.resize(img, (1080, 1920), interpolation=cv2.INTER_NEAREST))
    im = Image.fromarray(fr); d = ImageDraw.Draw(im)
    d.text((34, WY0 * 3 - 96), TOP, font=N.F_TOP, fill=(255, 255, 255))
    im.paste(N.SKULL, (34 + I(N.F_TOP.getlength(TOP)) + 14, WY0 * 3 - 92), N.SKULL)
    if not stare:
        for a, b, txt in SUBS:
            if a <= t < b:
                w = N.F_SUB.getlength(txt)
                d.text((540 - w / 2, WY1 * 3 - 130), txt, font=N.F_SUB, fill=(255, 255, 255), stroke_width=4, stroke_fill=(0, 0, 0))
    return np.array(im)


# ================================================================ AÇILIŞ: KAZIĞI SİVRİLTME (v3)
# Video artık bıçakla kazığın ucunun sivriltilmesiyle açılır; sonra eski akış aynen devam eder.
SH = 1.8                                       # sivriltme sahnesi süresi
STROKES = [0.1 + 0.26 * i for i in range(6)]   # bıçak darbeleri (ses için de kullanılır)
_old_frame_at = frame_at
_OLD_SFX = SFX
DUR = SH + LOOP                                # 17.8 sn (son kart yerine döngü sivriltmeye döner)
SFX = [(a + SH, k) for a, k in _OLD_SFX if a < LOOP] + [(SH - 0.32, 'sparkle')]
SHARP_SUB = "Önce kazığı sivrilt."
_A = -0.38
_AX, _NX = (math.cos(_A), math.sin(_A)), (-math.sin(_A), math.cos(_A))
_O = (6, 216)


def _pt(c, s, w):
    return c.p(_O[0] + s * _AX[0] + w * _NX[0], _O[1] + s * _AX[1] + w * _NX[1])


def _sharp(t):
    u = min(1.0, max(0.0, (t - 0.1) / 1.45))
    return u * u * (3 - 2 * u)


def _tip(t):
    sp = _sharp(t)
    return 116 + (1 - sp) * 22, 146 + 10 * sp, 9.5 * (1 - sp) + 0.3      # oyma başlangıcı, uç, uç kalınlığı


def stick_hands(img, c, t):
    w0 = 9.5
    Lc, Le, wt = _tip(t)
    P = lambda s, w: _pt(c, s, w)
    cv2.fillPoly(img, [np.array([P(-30, -w0), P(Lc + 2, -w0), P(Lc + 2, w0), P(-30, w0)])], BARK)   # kabuklu gövde
    for s in range(-24, I(Lc), 9):
        cv2.line(img, P(s, -w0 * 0.5), P(s + 6, -w0 * 0.4), (66, 44, 28), c.d(0.7))
        cv2.line(img, P(s + 4, w0 * 0.3), P(s + 9, w0 * 0.45), (66, 44, 28), c.d(0.7))
    cv2.line(img, P(-30, -w0 + 1.2), P(Lc, -w0 + 1.2), (128, 90, 60), c.d(1))             # kabuk parlaklığı
    tip = [P(Lc, -w0), P(Le, -wt), P(Le, wt), P(Lc, w0)]
    cv2.fillPoly(img, [np.array(tip)], WOODL)                                              # oyulmuş açık ahşap
    cv2.fillPoly(img, [np.array([P(Lc, 0), P(Le, 0), P(Le, wt), P(Lc, w0)])], WOOD)       # alt yüz (gölge)
    for f in (-0.55, 0.45):
        cv2.line(img, P(Lc + 3, w0 * f), P(Le - 1, wt * f), (200, 150, 98), c.d(0.5))       # yontu yüzleri
    for k in range(5):                                                                     # kabuğun tırtıklı kesiği
        s0 = Lc - 1 + (k % 2) * 2.5
        cv2.line(img, P(s0, -w0 + k * w0 * 0.5), P(s0 + 2, -w0 + (k + 1) * w0 * 0.5), WOODD, c.d(0.8))
    if wt > 2:                                                                             # kör uçta kesik yüz
        cv2.ellipse(img, P(Le, 0), (c.d(1.6), c.d(wt)), math.degrees(_A), 0, 360, (196, 146, 96), -1)
    # sol el kazığı tutar
    cv2.ellipse(img, P(22, 0), (c.d(12), c.d(10.5)), math.degrees(_A), 0, 360, SKIN, -1)
    for k in range(4):
        cv2.line(img, P(15 + k * 4.6, -9), P(15 + k * 4.6, 8), SKIND, c.d(0.7))
    cv2.ellipse(img, P(32, -7), (c.d(5.5), c.d(3)), math.degrees(_A) + 30, 0, 360, SKIN, -1)   # başparmak
    cv2.line(img, P(10, 20), P(14, 8), SHIRT, c.d(13))                                     # sol kol
    # sağ el + çakı: her darbede uca doğru kayar
    ph = ((t - 0.1) % 0.26) / 0.26 if 0.1 <= t < STROKES[-1] + 0.26 else 0.95
    if ph < 0.6:
        s_b, lift = Lc - 10 + (Le - Lc + 4) * (ph / 0.6), 0
    else:
        q = (ph - 0.6) / 0.4; s_b, lift = Le - 6 - (Le - Lc + 4) * q, 4 * math.sin(q * math.pi)
    wb = -w0 - 1.2 - lift
    cv2.fillPoly(img, [np.array([P(s_b - 14, wb), P(s_b + 9, wb - 0.5), P(s_b + 13, wb - 3.6), P(s_b - 14, wb - 4)])], (196, 202, 210))   # bıçak
    cv2.line(img, P(s_b - 14, wb - 4), P(s_b + 13, wb - 3.6), (120, 126, 136), c.d(0.6))
    cv2.line(img, P(s_b - 12, wb - 1.4), P(s_b + 8, wb - 1.6), (240, 244, 250), c.d(0.5))
    cv2.fillPoly(img, [np.array([P(s_b - 32, wb - 0.4), P(s_b - 14, wb), P(s_b - 14, wb - 4.4), P(s_b - 32, wb - 5)])], (150, 40, 36))   # kırmızı sap
    cv2.circle(img, P(s_b - 18, wb - 2.2), c.d(0.7), (230, 230, 236), -1)
    hx, hy = s_b - 24, wb - 3
    cv2.line(img, P(hx - 14, hy - 70), P(hx, hy - 4), SHIRT, c.d(12))                         # sağ kol (üstten)
    cv2.ellipse(img, P(hx, hy - 1), (c.d(9), c.d(7)), math.degrees(_A), 0, 360, SKIN, -1)  # yumruk
    for k in range(3):
        cv2.line(img, P(hx - 4 + k * 3.6, hy + 1), P(hx - 4 + k * 3.6, hy + 5.5), SKIND, c.d(0.6))


def sharpen_close(img, t):
    c = Cam(2.5, 100 - (W / 2) / 2.5, 168 - (WY0 + WY1) / 2 / 2.5)
    camp_bg(img, c, t)
    img[:] = cv2.GaussianBlur(img, (0, 0), 4)                                             # arka plan flu (odak kazıkta)
    layer(img, stick_hands, c, t)
    Lc, Le, wt = _tip(t)
    for i, s0 in enumerate(STROKES):                                                       # uçuşan talaşlar
        age = t - (s0 + 0.16)
        if 0 <= age < 0.9:
            for j in range(2):
                bx, by = _O[0] + (Le - 8) * _AX[0] + (-9) * _NX[0], _O[1] + (Le - 8) * _AX[1] + (-9) * _NX[1]
                x = bx + (14 + 6 * j + i * 2) * age; y = by - (34 - 10 * j) * age + 70 * age * age
                ang = I(age * 700 + i * 60 + j * 90)
                cv2.ellipse(img, c.p(x, y), (c.d(3.2), c.d(2)), ang, 20, 300, WOODL, c.d(1.4))
                cv2.ellipse(img, c.p(x, y), (c.d(3.2), c.d(2)), ang, 20, 300, WOODD, c.d(0.4))
    if t > SH - 0.4:                                                                       # sivri uçta parıltı "ting"
        g = (t - (SH - 0.4)) / 0.4; r = 9 * math.sin(min(1.0, g) * math.pi) + 2
        tx, ty = _O[0] + Le * _AX[0], _O[1] + Le * _AX[1]
        for dx, dy in ((1, 0), (0, 1), (-1, 0), (0, -1)):
            cv2.line(img, c.p(tx, ty), c.p(tx + dx * r, ty + dy * r), (255, 255, 255), c.d(1.2))
        for dx, dy in ((1, 1), (-1, 1), (1, -1), (-1, -1)):
            cv2.line(img, c.p(tx, ty), c.p(tx + dx * r * 0.45, ty + dy * r * 0.45), (255, 250, 210), c.d(0.7))
        cv2.circle(img, c.p(tx, ty), c.d(1.6), (255, 255, 255), -1)


def frame_at(t):
    if t >= SH:
        return _old_frame_at(t - SH)
    img = np.zeros((H, W, 3), np.uint8)
    sharpen_close(img, t)
    img = poster(img); img[:WY0] = 0; img[WY1:] = 0
    fr = np.ascontiguousarray(cv2.resize(img, (1080, 1920), interpolation=cv2.INTER_NEAREST))
    im = Image.fromarray(fr); d = ImageDraw.Draw(im)
    d.text((34, WY0 * 3 - 96), TOP, font=N.F_TOP, fill=(255, 255, 255))
    im.paste(N.SKULL, (34 + I(N.F_TOP.getlength(TOP)) + 14, WY0 * 3 - 92), N.SKULL)
    w = N.F_SUB.getlength(SHARP_SUB)
    d.text((540 - w / 2, WY1 * 3 - 130), SHARP_SUB, font=N.F_SUB, fill=(255, 255, 255), stroke_width=4, stroke_fill=(0, 0, 0))
    return np.array(im)
