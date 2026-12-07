"""EŞİK – Meme: "Bu adam bir daha kampa gitmez 💀" – İZOMETRİK PİKSEL ADA sürümü.
Ana sahneler havada süzülen bir kamp adasında (2:1 izometrik, dokulu kutular, çibi piksel kampçı).
Yakın planlar (sivriltme, çekiç, çay alma) ve siyah-beyaz tepki yüzleri HD piksel sürümden gelir (meme_kamp_hd.py).
Kamera yalnız tam sayı kırpma ile yaklaşır (z=1/2/3), piksel bozulmaz."""
import math, importlib.util
import numpy as np, cv2
from PIL import Image, ImageDraw

_sp = importlib.util.spec_from_file_location('kamphd', '/home/user/esik-araclar/meme/meme_kamp_hd.py')
H = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(H)
N = H.N
FPS, DUR, SH = 30, H.DUR, H.SH
SHOW, SIT, RISE, R1, R2, BEND, R3, DRINK, R4, LOOP = H.SHOW, H.SIT, H.RISE, H.R1, H.R2, H.BEND, H.R3, H.DRINK, H.R4, H.LOOP
MUSIC = dict(style='yok'); CAPS = []
SFX = H.SFX
TOP = H.TOP
SUBS = [(SH + SHOW, SH + 1.7, "Kamp sandalyesi."), (SH + 1.7, SH + SIT + 0.9, "Plastiğe niye para vereyim?"),
        (SH + SIT + 0.9, SH + 5.6, "Bu varken?"), (SH + 5.6, SH + RISE, "Ha, bir şey daha var."),
        (SH + DRINK + 0.6, SH + R4, "Şimdi keyfini çıkar.")]
WY0, WY1 = 396, 1476
C = 360                                        # pencere tuvali (piksel), çıktıda x3
K, OX, OY = 1.5, 180, 92
OUTL = (44, 30, 38)


def P(x, y, z=0.0):
    return (int(round(OX + (x - y) * K)), int(round(OY + (x + y) * K / 2 - z * K)))


def mul(col, f):
    return tuple(int(max(0, min(255, c * f))) for c in col)


class Layer:
    def __init__(s):
        s.img = np.zeros((C, C, 3), np.uint8); s.a = np.zeros((C, C), np.uint8)

    def poly(s, pts, col, outline=None):
        p = np.array(pts, np.int32)
        cv2.fillPoly(s.img, [p], col, cv2.LINE_8); cv2.fillPoly(s.a, [p], 255, cv2.LINE_8)
        if outline is not None:
            cv2.polylines(s.img, [p], True, outline, 1, cv2.LINE_8)

    def mask(s, pts):
        m = np.zeros((C, C), np.uint8); cv2.fillPoly(m, [np.array(pts, np.int32)], 1, cv2.LINE_8); return m.astype(bool)

    def px(s, x, y, col):
        if 0 <= x < C and 0 <= y < C:
            s.img[y, x] = col; s.a[y, x] = 255

    def ellipse(s, c, ax, col, ang=0, a0=0, a1=360, th=-1):
        cv2.ellipse(s.img, c, ax, ang, a0, a1, col, th, cv2.LINE_8); cv2.ellipse(s.a, c, ax, ang, a0, a1, 255, th, cv2.LINE_8)

    def line(s, p0, p1, col, th=1):
        cv2.line(s.img, p0, p1, col, th, cv2.LINE_8); cv2.line(s.a, p0, p1, 255, th, cv2.LINE_8)

    def paste(s, spr, x, y):
        """RGBA sprite, (x, y) sol üst."""
        h, w = spr.shape[:2]
        x0, y0 = max(0, x), max(0, y); x1, y1 = min(C, x + w), min(C, y + h)
        if x1 <= x0 or y1 <= y0:
            return
        sub = spr[y0 - y:y1 - y, x0 - x:x1 - x]; m = sub[:, :, 3] > 0
        s.img[y0:y1, x0:x1][m] = sub[:, :, :3][m]; s.a[y0:y1, x0:x1][m] = 255


def speckle(L, m, cols, dens, seed):
    rng = np.random.default_rng(seed)
    yy, xx = np.nonzero(m)
    if len(yy) == 0:
        return
    sel = rng.random(len(yy)) < dens
    ch = rng.integers(0, len(cols), sel.sum())
    for (y, x, c) in zip(yy[sel], xx[sel], ch):
        L.img[y, x] = cols[c]


def tbox(L, x, y, z, w, d, h, col, tex=None, seed=0, top=None):
    """Dokulu izometrik kutu: üst x1.12, sol yüz (y+d) x0.92, sağ yüz (x+w) x0.72; kontur kendi renginin koyusu."""
    tc = top if top is not None else mul(col, 1.12)
    faces = [([P(x, y + d, z), P(x + w, y + d, z), P(x + w, y + d, z + h), P(x, y + d, z + h)], mul(col, 0.92)),
             ([P(x + w, y, z), P(x + w, y + d, z), P(x + w, y + d, z + h), P(x + w, y, z + h)], mul(col, 0.72)),
             ([P(x, y, z + h), P(x + w, y, z + h), P(x + w, y + d, z + h), P(x, y + d, z + h)], tc)]
    for i, (pts, c) in enumerate(faces):
        L.poly(pts, c)
        if tex:
            tex(L, L.mask(pts), c, i, seed + i)
        cv2.polylines(L.img, [np.array(pts, np.int32)], True, mul(c, 0.55), 1, cv2.LINE_8)
    L.line(P(x, y + d, z + h), P(x + w, y + d, z + h), mul(tc, 1.15))                  # ışık kenarı
    return faces


def iso_ellipse(cx, cy, z, rx, ry, n=28):
    return [P(cx + rx * math.cos(a), cy + ry * math.sin(a), z) for a in np.linspace(0, 2 * math.pi, n, endpoint=False)]


def outline_sprite(spr, col=OUTL):
    a = spr[:, :, 3] > 0
    k = np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]], np.uint8)
    o = cv2.dilate(a.astype(np.uint8), k).astype(bool) & ~a
    spr[o, :3] = col; spr[o, 3] = 255
    return spr


# ---------------------------------------------------------------- renkler
SKY0, SKY1 = (120, 176, 232), (250, 206, 214)
GRASS = [(112, 186, 74), (98, 168, 64), (130, 200, 88), (86, 150, 58)]
DIRT, DIRTD = (196, 150, 98), (170, 124, 78)
SOIL = (150, 100, 62)
SKIN, SKIND = (242, 188, 148), (210, 146, 110)
SHIRT, SHIRTD, SHIRTL = (216, 198, 140), (178, 158, 104), (236, 222, 176)
SHORTS, SHORTSD = (112, 106, 86), (86, 80, 64)
HAT, HATD, HATL = (146, 96, 54), (102, 64, 38), (182, 130, 82)
BEARD, BEARDD = (136, 84, 52), (104, 62, 38)
BOOT, SOCK = (82, 56, 38), (238, 232, 218)
WOOD, WOODD, WOODL, BARK = (204, 146, 88), (150, 98, 54), (232, 186, 124), (110, 74, 46)
EYE, BLUSH = (34, 24, 30), (240, 140, 140)

# dünya yerleşimi
STK = (52, 57)                                  # kazık
STK_H = 9                                       # kazık yüksekliği (birim)
COOL = (81, 46)                                 # soğutucu
TEA_STAND = (79, 42)                            # adamın çay alırken durduğu yer
FIRE = (27, 60)
DISC_FALL = (40, 67)


# ---------------------------------------------------------------- statik ada (bir kez çizilir)
def tex_soil(L, m, c, face, seed):
    speckle(L, m, [mul(c, 0.8), mul(c, 1.15), (130, 126, 120), mul(c, 0.65)], 0.16, seed)
    yy, xx = np.nonzero(m)
    rng = np.random.default_rng(seed + 5)
    for _ in range(18):                                                                 # taşlar
        i = rng.integers(len(yy)); y, x = yy[i], xx[i]
        cv2.rectangle(L.img, (x, y), (x + 2, y + 1), (150, 146, 138), -1)
        L.img[y, x] = (186, 182, 174)


def tex_grass(L, m, c, face, seed):
    if face == 2:
        speckle(L, m, GRASS, 0.5, seed)
    else:
        speckle(L, m, [mul(c, 0.85), mul(c, 1.1)], 0.3, seed)


def pine(L, x, y, s=1.0, seed=0):
    bx, by = P(x, y, 0)
    cv2.rectangle(L.img, (bx - 1, by - 6), (bx + 1, by), BARK, -1); L.a[by - 6:by + 1, bx - 1:bx + 2] = 255
    rng = np.random.default_rng(seed)
    for i, (w, h, yy) in enumerate([(14, 14, 6), (11, 12, 15), (8, 10, 23), (5, 8, 30)]):
        w, h, yy = int(w * s), int(h * s), int(yy * s)
        pts = [(bx - w, by - yy), (bx + w, by - yy), (bx, by - yy - h)]
        L.poly(pts, (58, 128, 70))
        L.poly([(bx, by - yy), (bx + w, by - yy), (bx, by - yy - h)], (44, 104, 58))          # gölge yarısı
        cv2.polylines(L.img, [np.array(pts, np.int32)], True, (30, 70, 40), 1, cv2.LINE_8)
        for _ in range(4):
            px_, py_ = bx - rng.integers(1, max(2, w)), by - yy - rng.integers(1, max(2, h // 2))
            L.px(px_, py_, (96, 168, 92))


def round_tree(L, x, y, s=1.0, seed=0, autumn=False):
    bx, by = P(x, y, 0)
    cv2.rectangle(L.img, (bx - 2, by - 12), (bx + 1, by), BARK, -1); L.a[by - 12:by + 1, bx - 2:bx + 2] = 255
    base = (216, 132, 52) if autumn else (84, 156, 62)
    dark, light = mul(base, 0.72), mul(base, 1.22)
    rng = np.random.default_rng(seed)
    blobs = [(0, -24, 12), (-8, -18, 9), (8, -18, 9), (-4, -31, 8), (5, -30, 8)]
    for dx, dy, r in blobs:
        r = int(r * s); L.ellipse((bx + int(dx * s), by + int(dy * s)), (r, r), base)
    for dx, dy, r in blobs:
        r = int(r * s); L.ellipse((bx + int(dx * s) + 2, by + int(dy * s) + 2), (max(1, r - 3), max(1, r - 3)), dark, 0, -10, 120)
    mm = (L.a > 0)
    for _ in range(30):
        px_, py_ = bx + rng.integers(-16, 16), by - rng.integers(14, 40)
        if 0 <= px_ < C and 0 <= py_ < C and np.all(L.img[py_, px_] == base):
            L.img[py_, px_] = light if px_ < bx else dark
    cnt = cv2.findContours(((np.abs(L.img.astype(int) - base).sum(2) < 1) | (np.abs(L.img.astype(int) - dark).sum(2) < 1)).astype(np.uint8),
                           cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0]


def flower_dots(L, m, seed, n=60):
    rng = np.random.default_rng(seed)
    yy, xx = np.nonzero(m)
    cols = [(250, 240, 120), (250, 250, 250), (240, 120, 160), (180, 140, 240), (250, 160, 80)]
    for _ in range(n):
        i = rng.integers(len(yy)); y, x = yy[i], xx[i]
        c = cols[rng.integers(len(cols))]
        L.img[y, x] = c
        if rng.random() < 0.5 and y + 1 < C:
            L.img[y + 1, x] = (60, 120, 50)


def tent(L, x0, y0, x1, y1, h, col=(232, 120, 64)):
    xm = (x0 + x1) / 2
    L.poly([P(x0, y0, 0), P(x0, y1, 0), P(xm, y1, h), P(xm, y0, h)], mul(col, 0.8), mul(col, 0.45))   # sol yamaç (arka)
    L.poly([P(xm, y0, h), P(xm, y1, h), P(x1, y1, 0), P(x1, y0, 0)], mul(col, 0.72), mul(col, 0.45))  # sağ yamaç
    for k in range(1, 4):                                                                  # dikiş çizgileri
        f = k / 4
        L.line(P(lerp(xm, x1, f), y0, h * (1 - f)), P(lerp(xm, x1, f), y1, h * (1 - f)), mul(col, 0.62))
    gab = [P(x0, y1, 0), P(x1, y1, 0), P(xm, y1, h)]
    L.poly(gab, mul(col, 1.0), mul(col, 0.45))                                             # ön üçgen
    L.poly([P(xm - 4, y1, 0), P(xm + 4, y1, 0), P(xm, y1, h * 0.62)], (70, 40, 34))         # kapı
    L.poly([P(xm, y1, 0), P(xm + 4, y1, 0), P(xm, y1, h * 0.62)], mul(col, 1.15), mul(col, 0.5))  # açık kapak
    L.line(P(xm, y1, h), P(xm, y1, h + 4), (90, 70, 50))
    L.line(P(x0, y1, 0), P(x0 - 4, y1 + 5, 0), (230, 226, 210)); L.line(P(x1, y1, 0), P(x1 + 4, y1 + 4, 0), (230, 226, 210))


def lerp(a, b, k):
    return a + (b - a) * k


def build_static():
    back, front = Layer(), Layer()
    # gövde (toprak dilim) + çimen üst
    tbox(back, 0, 0, -22, 100, 100, 22, SOIL, tex_soil, 1)
    top = [P(0, 0, 0), P(100, 0, 0), P(100, 100, 0), P(0, 100, 0)]
    back.poly(top, GRASS[0]); speckle(back, back.mask(top), GRASS, 0.5, 2)
    for edge in ([P(0, 100, 0), P(100, 100, 0)], [P(100, 100, 0), P(100, 0, 0)]):            # çimen saçağı
        p0, p1 = edge
        for i in range(0, 101, 1):
            xx = int(lerp(p0[0], p1[0], i / 100)); yy = int(lerp(p0[1], p1[1], i / 100))
            for d in range(1, 3 + (i * 7) % 3):
                back.px(xx, yy + d, GRASS[3] if d > 1 else GRASS[1])
    # kamp alanı toprak açıklık
    clear = iso_ellipse(50, 55, 0, 30, 24)
    back.poly(clear, DIRT); speckle(back, back.mask(clear), [DIRTD, (210, 168, 116), (180, 140, 96)], 0.35, 3)
    path = [P(60, 70, 0), P(70, 70, 0), P(98, 99, 0), P(88, 99, 0)]
    back.poly(path, DIRT); speckle(back, back.mask(path), [DIRTD, (210, 168, 116)], 0.3, 4)
    flower_dots(back, back.mask(top) & ~back.mask(clear) & ~back.mask(path), 5, 160)
    # arka ağaçlar
    for (x, y, kind, s) in [(6, 8, 'p', 1.1), (22, 4, 'r', 1.0), (40, 5, 'p', 1.2), (58, 4, 'r', 1.05), (75, 5, 'p', 1.0),
                            (92, 7, 'p', 1.15), (5, 26, 'r', 0.95), (6, 44, 'p', 1.0), (94, 24, 'r', 0.9), (95, 38, 'pa', 0.9)]:
        if kind == 'p':
            pine(back, x, y, s, int(x * 7 + y))
        else:
            round_tree(back, x, y, s, int(x * 3 + y), autumn=(kind == 'pa' or (x + y) % 3 == 0))
    tent(back, 12, 18, 36, 38, 22)
    # odun yığını, kütük + balta, fener direği
    for i in range(3):
        tbox(back, 40 + i * 0.5, 20 + i * 3.2, 0, 10, 3, 3, BARK)
        back.ellipse(P(40 + i * 0.5, 23.2 + i * 3.2, 1.5), (1, 1), WOODL)
    cyl = iso_ellipse(62, 26, 4, 4, 4)
    back.poly(iso_ellipse(62, 26, 0, 4, 4), BARK); tbox(back, 58.5, 22.5, 0, 7, 7, 4, BARK)
    back.poly(cyl, WOODL, WOODD)
    back.line(P(62, 26, 4), P(60, 28, 11), (120, 84, 50), 2); back.poly([P(59, 27, 11), P(62, 27, 11), P(62, 27, 13), P(59, 27, 13)], (170, 176, 186))
    # kamp ateşi kütük oturağı
    tbox(back, 16, 66, 0, 10, 4, 4, BARK)
    back.ellipse(P(16, 68, 2), (1, 2), WOODL)
    # taşlar
    rng = np.random.default_rng(11)
    for _ in range(14):
        x, y = rng.uniform(5, 95), rng.uniform(55, 95)
        c = P(x, y, 0); back.ellipse(c, (2, 1), (150, 146, 140)); back.px(c[0] - 1, c[1] - 1, (190, 186, 180))
    # ÖN KATMAN: gölet, çalılar, sazlar (adamın önünde kalır)
    pond = iso_ellipse(84, 84, 0, 11, 9)
    front.poly(iso_ellipse(84, 84.6, 0, 12, 10), (120, 110, 96))
    front.poly(pond, (90, 160, 214))
    m = front.mask(pond); speckle(front, m, [(120, 186, 232), (70, 140, 200)], 0.08, 7)
    for (x, y) in [(80, 82), (88, 87), (83, 89)]:
        c = P(x, y, 0); front.ellipse(c, (3, 1), (80, 160, 70)); front.px(c[0] + 1, c[1], (240, 140, 170))
    for i in range(7):
        x, y = P(72 + i * 1.3, 90 + i * 0.6, 0); front.line((x, y), (x, y - 6 - i % 3), (70, 130, 60))
        if i % 2:
            front.ellipse((x, y - 7 - i % 3), (0, 1), (130, 84, 50))
    for (x, y, s) in [(12, 88, 1.0), (26, 95, 0.8), (60, 96, 0.9), (95, 62, 0.8)]:
        c = P(x, y, 0)
        for dx, dy, r in ((0, -4, 5), (-4, -2, 4), (4, -2, 4)):
            front.ellipse((c[0] + dx, c[1] + dy), (int(r * s) + 1, int(r * s)), (86, 160, 66))
        for dx, dy, r in ((1, -3, 4), (-3, -1, 3)):
            front.ellipse((c[0] + dx + 1, c[1] + dy + 1), (int(r * s), max(1, int(r * s) - 1)), (66, 130, 52), 0, 0, 120)
        for k in range(4):
            front.px(c[0] - 4 + k * 3, c[1] - 5 + (k % 2) * 2, (250, 200, 220) if k % 2 else (250, 250, 250))
    return back, front


def sky_img(t):
    img = np.zeros((C, C, 3), np.uint8)
    for y in range(C):
        f = y / C; img[y] = [int(lerp(SKY0[i], SKY1[i], f)) for i in range(3)]
    for b in range(0, C, 6):                                                               # bant dither
        pass
    for (x0, y0, w) in [(30, 40, 50), (220, 60, 64), (300, 26, 40)]:
        x = int((x0 + t * 4) % (C + 80)) - 40
        for dx, dy, r in ((0, 0, 9), (12, -5, 11), (25, 0, 9), (12, 3, 9)):
            cv2.ellipse(img, (x + dx, y0 + dy), (r + 3, r - 2), 0, 0, 360, (255, 255, 255), -1, cv2.LINE_8)
        cv2.line(img, (x - 10, y0 + 6), (x + 36, y0 + 6), (222, 228, 246), 1)
    for i in range(3):                                                                     # kuşlar
        bx = int((60 + i * 90 + t * 22) % (C + 40)) - 20; by = 70 + i * 14 + int(3 * math.sin(t * 2 + i))
        if int(t * 6 + i) % 2:
            cv2.line(img, (bx - 3, by - 2), (bx, by), (60, 60, 80), 1); cv2.line(img, (bx, by), (bx + 3, by - 2), (60, 60, 80), 1)
        else:
            cv2.line(img, (bx - 3, by), (bx + 3, by), (60, 60, 80), 1)
    return img


BACK, FRONT = build_static()


# ---------------------------------------------------------------- çibi kampçı sprite'ı
def camper(pose='stand', f=0, arm='down', talk=False, tea=False, face='smug', t=0.0):
    """Önden bakan kampçı. Döner (rgba, ankraj_x, ankraj_y) — ankraj: iki ayak arası yer noktası."""
    W, Hh = 48, 58
    img = np.zeros((Hh, W, 3), np.uint8); A = np.zeros((Hh, W), np.uint8)
    pack = lambda: outline_sprite(np.dstack([img, A]).copy())
    cx, fy = 24, 55

    def R(x0, y0, x1, y1, col):
        cv2.rectangle(img, (x0, y0), (x1, y1), col, -1); cv2.rectangle(A, (x0, y0), (x1, y1), 255, -1)

    def E(c, ax, col, a0=0, a1=360):
        cv2.ellipse(img, c, ax, 0, a0, a1, col, -1, cv2.LINE_8); cv2.ellipse(A, c, ax, 0, a0, a1, 255, -1, cv2.LINE_8)

    def Pp(x, y, col):
        img[y, x] = col; A[y, x] = 255

    sit = pose in ('sit',); bend = pose == 'bend'
    bob = 1 if (pose == 'walk' and f % 2 == 1) else 0
    if sit:
        dy = 6
        for sx in (-1, 1):
            R(cx + sx * 9 - 3, fy - 4, cx + sx * 9 + 3, fy, BOOT)                          # botlar (açık)
            R(cx + sx * 9 - 2, fy - 7, cx + sx * 9 + 2, fy - 5, SOCK)
            R(cx + sx * 9 - 2, fy - 13, cx + sx * 9 + 2, fy - 8, SKIN)                      # baldır
            R(cx + sx * 9 - 3, fy - 15, cx + sx * 9 + 3, fy - 13, SKIND)                    # diz
        R(cx - 10, fy - 19, cx + 10, fy - 14, SHORTS); R(cx + 5, fy - 19, cx + 10, fy - 14, SHORTSD)
        Pp(cx, fy - 15, SHORTSD); Pp(cx, fy - 14, SHORTSD)
        hipy = fy - 19
    else:
        dy = 0
        lift = [0, 2, 0, 0][f % 4] if pose == 'walk' else 0
        lift2 = [0, 0, 0, 2][f % 4] if pose == 'walk' else 0
        for sx, lf in ((-1, lift), (1, lift2)):
            x = cx + sx * 4
            R(x - 3, fy - 3 - lf, x + 3, fy - lf, BOOT)
            R(x - 2, fy - 5 - lf, x + 2, fy - 4 - lf, SOCK)
            R(x - 2, fy - 11 - lf, x + 2, fy - 6 - lf, SKIN)
        R(cx - 7, fy - 17 - bob, cx + 7, fy - 11 - bob, SHORTS); R(cx + 4, fy - 17 - bob, cx + 7, fy - 11 - bob, SHORTSD)
        R(cx, fy - 13 - bob, cx, fy - 11 - bob, SHORTSD)
        hipy = fy - 17 - bob
    if bend:
        # eğilmiş: kısa gövde, kafa önde, şapkanın tepesi görünür, eller aşağıda
        R(cx - 8, hipy - 7, cx + 8, hipy, SHIRT); R(cx + 5, hipy - 7, cx + 8, hipy, SHIRTD)
        R(cx - 8, hipy - 1, cx + 8, hipy, (100, 70, 44))
        for sx in (-1, 1):
            R(cx + sx * 9 - 2, hipy - 6, cx + sx * 9 + 1, hipy - 1, SHIRT)
            R(cx + sx * 8 - 1, hipy, cx + sx * 8 + 1, hipy + 6, SKIN)
            R(cx + sx * 8 - 2, hipy + 7, cx + sx * 8 + 2, hipy + 9, SKIN)
        E((cx, hipy - 9), (7, 4), SKIN)
        E((cx, hipy - 11), (13, 6), HAT); E((cx, hipy - 10), (13, 5), HATD, 0, 180)
        E((cx, hipy - 12), (7, 4), HATD); E((cx, hipy - 13), (6, 3), HAT)
        Pp(cx - 3, hipy - 14, HATL); Pp(cx - 2, hipy - 14, HATL)
        return pack(), cx, fy
    top = hipy - 12
    # gövde
    R(cx - 8, top, cx + 8, hipy, SHIRT); R(cx + 5, top, cx + 8, hipy, SHIRTD)
    img[top, cx - 8] = (0, 0, 0); A[top, cx - 8] = 0; A[top, cx + 8] = 0
    R(cx - 8, hipy - 1, cx + 8, hipy, (100, 70, 44)); R(cx - 1, hipy - 1, cx + 1, hipy, (232, 192, 80))
    R(cx - 6, top + 3, cx - 3, top + 5, SHIRTD); R(cx + 2, top + 3, cx + 5, top + 5, SHIRTD)
    for y in range(top + 2, hipy - 1, 3):
        Pp(cx, y, (250, 246, 236))
    Pp(cx - 1, top, SHIRTL); Pp(cx + 1, top, SHIRTL); Pp(cx, top + 1, SKIND)
    sh = top + 1

    def arm_to(sx, hx, hy, sleeve_len=4):
        x0 = cx + sx * 9
        R(min(x0, x0 + sx * 2), sh, max(x0, x0 + sx * 2), sh + sleeve_len, SHIRT)
        ex, ey = x0 + sx, sh + sleeve_len
        cv2.line(img, (ex, ey), (hx, hy), SKIN, 2, cv2.LINE_8); cv2.line(A, (ex, ey), (hx, hy), 255, 2, cv2.LINE_8)
        R(hx - 1, hy - 1, hx + 1, hy + 1, SKIN)
        return hx, hy

    # sol kol (ekranda sol)
    if sit:
        arm_to(-1, cx - 9, hipy + 3)
    elif arm == 'present':
        arm_to(-1, cx - 19, sh + 3, 3)
    else:
        sw = [0, 1, 0, -1][f % 4] if pose == 'walk' else 0
        arm_to(-1, cx - 10, hipy + 1 + sw)
    # sağ kol
    hand = None
    if arm == 'talk':
        hand = arm_to(1, cx + 14, sh + 2 - (2 if int(t * 8) % 2 else 0), 3)
    elif arm == 'point':
        hand = arm_to(1, cx + 12, sh - 7, 3)
        R(cx + 12, sh - 11, cx + 12, sh - 8, SKIN)
    elif arm == 'hold':
        hand = arm_to(1, cx + 6, sh + 7, 3)
    elif arm == 'drink':
        hand = arm_to(1, cx + 3, top - 4, 3)
    elif sit:
        hand = arm_to(1, cx + 9, hipy + 3)
    else:
        sw = [0, -1, 0, 1][f % 4] if pose == 'walk' else 0
        hand = arm_to(1, cx + 10, hipy + 1 + sw)
    # kafa
    hy = top - 8
    R(cx - 2, top - 2, cx + 2, top, SKIND)
    E((cx - 9, hy + 1), (1, 2), SKIN); E((cx + 9, hy + 1), (1, 2), SKIND)
    E((cx, hy), (9, 8), SKIN)
    E((cx, hy + 4), (8, 4), BEARD, 0, 180)                                                 # sakal
    R(cx - 7, hy + 2, cx + 7, hy + 3, BEARD)
    R(cx - 3, hy + 2, cx + 3, hy + 2, BEARDD)                                              # bıyık
    if talk and int(t * 9) % 2:
        R(cx - 1, hy + 4, cx + 1, hy + 5, (120, 40, 40))
    elif face == 'happy':
        R(cx - 2, hy + 4, cx + 2, hy + 4, (120, 40, 40))
    for sx in (-1, 1):
        ex = cx + sx * 4 - (1 if sx > 0 else 0)
        if face == 'happy':
            Pp(ex, hy - 2, EYE); Pp(ex + 1, hy - 3, EYE); Pp(ex + 2, hy - 2, EYE) if ex + 2 < W else None
        else:
            R(ex, hy - 3, ex + 1, hy - 1, EYE); Pp(ex + 1, hy - 3, (255, 255, 255))
        R(ex - 1, hy - 5 - (1 if face == 'smug' and sx > 0 else 0), ex + 2, hy - 5 - (1 if face == 'smug' and sx > 0 else 0), BEARDD)
        Pp(cx + sx * 6, hy, BLUSH); Pp(cx + sx * 6 + (1 if sx < 0 else -1), hy, BLUSH)
    Pp(cx, hy, SKIND); Pp(cx, hy + 1, SKIND)
    # şapka
    E((cx, hy - 6), (14, 3), HAT); R(cx - 13, hy - 5, cx + 13, hy - 5, HATD)
    E((cx, hy - 9), (7, 5), HAT, 180, 360); R(cx - 7, hy - 9, cx + 7, hy - 7, HAT)
    R(cx - 7, hy - 8, cx + 7, hy - 7, HATD)
    Pp(cx - 4, hy - 12, HATL); Pp(cx - 3, hy - 12, HATL); Pp(cx - 5, hy - 11, HATL)
    if tea and hand is not None:
        gx, gy = hand
        if arm == 'drink':
            gx, gy = cx + 2, hy + 4
        R(gx - 1, gy - 5, gx + 1, gy - 1, (184, 52, 28)); R(gx - 1, gy - 5, gx + 1, gy - 5, (250, 244, 236))
        img[gy - 3, gx - 1] = (150, 36, 20); img[gy - 3, gx + 1] = (150, 36, 20)
        R(gx - 3, gy, gx + 3, gy, (250, 248, 242))
        if arm != 'drink':
            for k in range(3):
                yy = gy - 7 - k * 2; xx = gx + (1 if (k + int(t * 4)) % 2 else -1)
                if yy >= 0:
                    img[yy, xx] = (250, 250, 250); A[yy, xx] = 255
        R(hand[0] - 1, hand[1] - 1, hand[0] + 1, hand[1] + 1, SKIN)
    return pack(), cx, fy


# ---------------------------------------------------------------- dinamik nesneler
def draw_stake(L, disc=True, clip_y=None):
    x, y = STK
    tmp = Layer() if clip_y is not None else L
    tbox(tmp, x - 1, y - 1, 0, 2, 2, STK_H, BARK)
    if not disc:
        tip = P(x, y, STK_H + 3)
        tmp.poly([P(x - 1, y + 1, STK_H), P(x + 1, y + 1, STK_H), tip], WOODL, WOODD)
        tmp.poly([P(x + 1, y + 1, STK_H), P(x + 1, y - 1, STK_H), tip], WOOD, WOODD)
    if clip_y is not None:
        m = tmp.a > 0; m[:clip_y] = False
        L.img[m] = tmp.img[m]; L.a[m] = 255


def draw_disc(L, cx, cy, z, tilt=0.0):
    r = 6
    if tilt == 0:
        side = iso_ellipse(cx, cy, z, r, r)
        L.poly(iso_ellipse(cx, cy, z - 1.6, r, r), BARK)
        c0, c1 = P(cx - r * 0.7, cy + r * 0.7, z), P(cx + r * 0.7, cy - r * 0.7, z)
        L.poly([P(cx - r * 0.7, cy + r * 0.7, z), P(cx + r * 0.7, cy - r * 0.7, z), P(cx + r * 0.7, cy - r * 0.7, z - 1.6),
                P(cx - r * 0.7, cy + r * 0.7, z - 1.6)], BARK)
        L.poly(side, WOOD, WOODD)
        cxp = P(cx, cy, z)
        L.ellipse(cxp, (6, 3), WOODL, th=1); L.ellipse(cxp, (3, 1), WOODD, th=1)
    else:
        c = P(cx, cy, z)
        L.ellipse((c[0], c[1] + 1), (12, 6), BARK, ang=tilt * 40)
        L.ellipse(c, (12, 6), WOOD, ang=tilt * 40); L.ellipse(c, (7, 3), WOODL, ang=tilt * 40, th=1)
        cv2.ellipse(L.img, c, (12, 6), tilt * 40, 0, 360, WOODD, 1, cv2.LINE_8)


def draw_cooler(L, t, glass=True):
    x, y = COOL
    tbox(L, x, y, 0, 10, 7, 6, (236, 236, 240))
    tbox(L, x, y, 5, 10, 7, 1.5, (84, 128, 200))
    L.poly([P(x + 3, y + 7, 2.5), P(x + 7, y + 7, 2.5), P(x + 7, y + 7, 3.3), P(x + 3, y + 7, 3.3)], (60, 60, 70))
    tx, ty = P(x + 3, y + 3, 6.5)                                                          # çaydanlık
    L.ellipse((tx, ty - 3), (4, 3), (206, 58, 40)); L.ellipse((tx, ty - 7), (3, 2), (226, 82, 58))
    L.px(tx, ty - 10, (40, 30, 30)); L.line((tx + 4, ty - 4), (tx + 6, ty - 6), (206, 58, 40))
    cv2.ellipse(L.img, (tx, ty - 3), (4, 3), 0, 0, 360, (120, 30, 24), 1, cv2.LINE_8)
    L.px(tx - 1, ty - 4, (255, 210, 200))
    for k in range(3):
        L.px(tx + 6 + (1 if (k + int(t * 4)) % 2 else 0), ty - 8 - k * 2, (250, 250, 250))
    if glass:
        gx, gy = P(x + 8, y + 3, 6.5)
        L.line((gx - 2, gy), (gx + 2, gy), (250, 248, 242))
        cv2.rectangle(L.img, (gx - 1, gy - 4), (gx + 1, gy - 1), (184, 52, 28), -1); L.img[gy - 4, gx - 1:gx + 2] = (250, 244, 236)
        for k in range(3):
            L.px(gx + (1 if (k + int(t * 4)) % 2 else -1), gy - 6 - k * 2, (250, 250, 250))


def draw_fire(img, t):
    x, y = P(*FIRE, 0)
    glow = np.zeros((C, C), np.float32); cv2.ellipse(glow, (x, y), (40, 20), 0, 0, 360, 1, -1)
    m = glow > 0; img[m] = np.clip(img[m].astype(np.float32) * 1.0 + np.array([30, 14, 0]), 0, 255).astype(np.uint8)
    for k in range(8):
        a = k / 8 * 2 * math.pi; cv2.ellipse(img, (x + int(7 * math.cos(a)), y + int(3.5 * math.sin(a))), (2, 1), 0, 0, 360, (140, 136, 130), -1)
    cv2.line(img, (x - 5, y + 1), (x + 5, y - 1), BARK, 2); cv2.line(img, (x - 5, y - 1), (x + 5, y + 1), (90, 60, 36), 2)
    fl = int(t * 10)
    for j, (col, w, h) in enumerate([((238, 90, 30), 5, 12), ((250, 160, 40), 3, 9), ((255, 230, 110), 2, 5)]):
        hh = h + (1 if (fl + j) % 2 else -1)
        pts = np.array([(x - w, y), (x - w + 1, y - hh // 2), (x + (1 if fl % 2 else -1), y - hh), (x + w - 1, y - hh // 2), (x + w, y)], np.int32)
        cv2.fillPoly(img, [pts], col, cv2.LINE_8)
    for k in range(4):                                                                     # duman
        ph = (t * 0.5 + k * 0.25) % 1
        sx, sy = x + int(4 * math.sin(ph * 6 + k)), y - 16 - int(ph * 40)
        r = 2 + int(ph * 3); col = (int(200 - 40 * ph),) * 3
        cv2.circle(img, (sx, sy), r, col, -1, cv2.LINE_8)


def draw_life(img, t):
    for i, (bx, by) in enumerate([(70, 80), (30, 85), (88, 60)]):                          # kelebekler
        x, y = P(bx + 6 * math.sin(t * 1.3 + i), by + 5 * math.cos(t * 1.1 + i * 2), 8 + 3 * math.sin(t * 2 + i))
        col = [(250, 220, 90), (250, 150, 200), (160, 200, 250)][i]
        if int(t * 10 + i) % 2:
            img[y - 1:y + 1, x - 2:x] = col; img[y - 1:y + 1, x + 1:x + 3] = col
        else:
            img[y - 2:y, x - 1] = col; img[y - 2:y, x + 1] = col
        img[y - 1:y + 1, x] = (60, 40, 40)


def comp(L, img):
    m = L.a > 0; img[m] = L.img[m]


def shadow(img, x, y, rx=8, ry=3):
    m = np.zeros((C, C), np.uint8); cv2.ellipse(m, (x, y), (rx, ry), 0, 0, 360, 1, -1); m = m.astype(bool)
    img[m] = (img[m].astype(np.float32) * 0.78).astype(np.uint8)


def world(t, man=None, stake_disc=True, disc_pos=None, cooler_glass=True, stake_front=False, bob=0):
    """man = dict(x, y, pose, f, arm, talk, tea, face, sit_low)"""
    isl = Layer(); comp(BACK, isl.img); isl.a[:] = BACK.a
    draw_fire(isl.img, t)
    items = []
    items.append((STK[0] + STK[1], lambda L: draw_stake(L, disc=False)))
    if stake_disc:
        items.append((STK[0] + STK[1] + 0.1, lambda L: draw_disc(L, STK[0], STK[1], STK_H + 1.6)))
    if disc_pos is not None:
        dx, dy, dz, tl = disc_pos
        items.append((dx + dy, lambda L: draw_disc(L, dx, dy, dz, tl)))
    items.append((COOL[0] + COOL[1] + 8.5, lambda L: draw_cooler(L, t, cooler_glass)))
    hip_y = None
    if man is not None:
        spr, ax, ay = camper(man.get('pose', 'stand'), man.get('f', 0), man.get('arm', 'down'), man.get('talk', False),
                             man.get('tea', False), man.get('face', 'smug'), t)
        if man.get('flip'):
            spr = spr[:, ::-1].copy(); ax = spr.shape[1] - 1 - ax
        fx, fy = P(man['x'], man['y'], 0)
        oy = man.get('oy', 0)

        def draw_man(L, spr=spr, ax=ax, ay=ay, fx=fx, fy=fy, oy=oy):
            shadow(L.img, fx, fy, 9, 3)
            L.paste(spr, fx - ax, fy - ay - oy)
        items.append((man['x'] + man['y'] + 0.5, draw_man))
        hip_y = fy - 13 - oy
    for _, fn in sorted(items, key=lambda a: a[0]):
        fn(isl)
    if stake_front and hip_y is not None:
        draw_stake(isl, disc=False, clip_y=hip_y + 2)
    comp(FRONT, isl.img); isl.a |= FRONT.a
    draw_life(isl.img, t)
    img = sky_img(t)
    m = isl.a > 0
    if bob:
        m = np.roll(m, bob, 0); src = np.roll(isl.img, bob, 0)
    else:
        src = isl.img
    img[m] = src[m]
    return img


def crop(img, z, cx, cy):
    if z == 1:
        out = img
    else:
        s = C // z
        x0 = int(min(C - s, max(0, cx - s // 2))); y0 = int(min(C - s, max(0, cy - s // 2)))
        out = img[y0:y0 + s, x0:x0 + s]
    return cv2.resize(out, (1080, 1080), interpolation=cv2.INTER_NEAREST)


STAKE_SCR = P(*STK, 0)


def iso_scene(t, u):
    """Döner 1080x1080 pencere görüntüsü."""
    if u < SIT:                                                                            # "Kamp sandalyesi" tanıtım
        m = dict(x=STK[0] + 7, y=STK[1] - 6, pose='stand', arm='present' if u < 1.7 else 'talk', talk=True)
        img = world(t, m)
        return crop(img, 3, STAKE_SCR[0] + 6, STAKE_SCR[1] - 22)
    if u < RISE:                                                                           # oturakta
        v = u - SIT
        arm = 'point' if u >= 5.6 else ('talk' if v > 0.9 else 'down')
        m = dict(x=STK[0], y=STK[1], pose='sit', arm=arm, talk=v > 0.9, oy=0)
        if v < 1.1:
            img = world(t, m, bob=int(round(2 * math.sin(t * 2))))
            return crop(img, 1, 180, 180)
        img = world(t, m)
        return crop(img, 2, STAKE_SCR[0] + 10, STAKE_SCR[1] - 26)
    if u < R1:                                                                             # kalkar, disk düşer
        v = u - RISE
        pose = 'sit' if v < 0.3 else ('stand' if v < 0.5 else 'walk')
        mx = STK[0] + max(0.0, v - 0.5) * 9; my = STK[1] - max(0.0, v - 0.5) * 6
        m = dict(x=mx, y=my, pose=pose, f=int(v * 10))
        if v < 0.4:
            img = world(t, m)
        else:
            f = min(1.0, (v - 0.4) / 0.35)
            dp = (lerp(STK[0], DISC_FALL[0], f), lerp(STK[1], DISC_FALL[1], f), lerp(STK_H + 1.6, 1.6, f * f), math.sin(f * math.pi) * 1.2 if f < 1 else 0)
            img = world(t, m, stake_disc=False, disc_pos=dp)
        return crop(img, 2, STAKE_SCR[0] + 14, STAKE_SCR[1] - 26)
    if u < DRINK:                                                                          # çaya gider, eğilir
        v = u - BEND
        x0, y0 = STK[0] + 0.8 * 9, STK[1] - 0.8 * 6
        k = min(1.0, v / 0.4)
        mx, my = lerp(x0, TEA_STAND[0], k), lerp(y0, TEA_STAND[1], k)
        got = v >= 1.15
        if v < 0.4:
            m = dict(x=mx, y=my, pose='walk', f=int(v * 12))
        elif v < 1.3:
            m = dict(x=mx, y=my, pose='bend', tea=got)
        else:
            m = dict(x=mx, y=my, pose='stand', arm='hold', tea=True)
        img = world(t, m, stake_disc=False, disc_pos=(*DISC_FALL, 1.6, 0), cooler_glass=not got)
        return crop(img, 2, STAKE_SCR[0] + 34, STAKE_SCR[1] - 24)
    v = u - DRINK                                                                          # geri döner, çıplak kazığa oturur
    k = min(1.0, v / 0.5)
    mx, my = lerp(TEA_STAND[0], STK[0], k), lerp(TEA_STAND[1], STK[1], k)
    if v < 0.5:
        m = dict(x=mx, y=my, pose='walk', f=int(v * 12), arm='hold', tea=True, flip=True)
    elif v < 1.7:
        m = dict(x=mx, y=my, pose='stand', arm='drink' if 1.0 < v < 1.6 else 'hold', tea=True,
                 talk=0.6 < v < 1.0, face='happy' if 1.0 < v < 1.7 else 'smug')
    else:
        m = dict(x=mx, y=my, pose='sit' if v > 1.95 else 'stand', arm='hold', tea=True, face='happy',
                 oy=-min(4, int((v - 1.7) * 16)) if v <= 1.95 else 0)
    img = world(t, m, stake_disc=False, disc_pos=(*DISC_FALL, 1.6, 0), cooler_glass=False, stake_front=v > 1.7)
    if v < 1.6:
        return crop(img, 2, STAKE_SCR[0] + 22, STAKE_SCR[1] - 26)
    return crop(img, 3, STAKE_SCR[0] + 2, STAKE_SCR[1] - 20)


def frame_at(t):
    u = t - SH
    hd = t < SH or u < SHOW or (R1 <= u < BEND) or (R3 <= u < DRINK) or u >= R4 or (R1 <= u < DRINK and 0.7 <= u - BEND < 1.15)
    if hd:
        return H.frame_at(t)
    win = iso_scene(t, u)
    fr = np.zeros((1920, 1080, 3), np.uint8); fr[WY0:WY1] = win
    im = Image.fromarray(fr); d = ImageDraw.Draw(im)
    d.text((34, WY0 - 96), TOP, font=N.F_TOP, fill=(255, 255, 255))
    im.paste(N.SKULL, (34 + int(N.F_TOP.getlength(TOP)) + 14, WY0 - 92), N.SKULL)
    for a, b, txt in SUBS:
        if a <= t < b:
            w = N.F_SUB.getlength(txt)
            d.text((540 - w / 2, WY1 - 130), txt, font=N.F_SUB, fill=(255, 255, 255), stroke_width=4, stroke_fill=(0, 0, 0))
    return np.array(im)
