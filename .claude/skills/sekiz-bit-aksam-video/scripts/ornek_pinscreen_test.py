"""EŞİK – Pinscreen (iğneli ekran) test: "Gece 3'te camın tıklarsa… sakın perdeyi açma." 15 sn, seslendirmesiz.
Sahne yumuşak gri tonlu çizilir -> her piksel bir iğne: koyu yer = dışarı itilmiş iğne = uzun gölge (yandan ışık).
Sonra hafif bulanıklık + gren + titreme = eski iğneli ekran filmi görünümü. Sahneler birbirine "erir" (dönüşüm)."""
import math
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

DUR, FPS = 15.0, 30
W, H = 1080, 1920
GW, GH = 270, 480                       # iğne ızgarası (her iğne 4 px)
SW, SH_ = 540, 960                      # sahne çizim çözünürlüğü
FONT = ImageFont.truetype('/home/user/esik-araclar/fontlar/node_modules/@expo-google-fonts/lora/400Regular/Lora_400Regular.ttf', 66)
FONTB = ImageFont.truetype('/home/user/esik-araclar/fontlar/node_modules/@expo-google-fonts/cinzel/700Bold/Cinzel_700Bold.ttf', 70) \
    if __import__('os').path.exists('/home/user/esik-araclar/fontlar/node_modules/@expo-google-fonts/cinzel/700Bold/Cinzel_700Bold.ttf') else FONT
TEXTS = [(0.15, 2.3, "Gece 3'te camın tıklarsa…"), (2.3, 4.5, "…sakın perdeyi açma."),
         (4.7, 6.7, "Köyde anlatılır ki…"), (6.7, 8.5, "…o el, bu dünyaya ait değil."),
         (8.9, 10.7, "Perdeyi açan…"), (10.7, 12.5, "…sabahı hiç görmedi."),
         (12.8, 15.0, "Sen açar mıydın?")]
CUTS = [(0, 4.5), (4.5, 8.5), (8.5, 12.5), (12.5, 15.0)]
KNOCKS = [0.35, 0.62, 0.89, 5.1, 5.35, 5.6, 7.6, 7.85]

rng0 = np.random.default_rng(3)
_NOISE = [rng0.random((n, n)).astype(np.float32) for n in (6, 12, 24, 48)]
yy, xx = np.mgrid[0:SH_, 0:SW].astype(np.float32)


def noise(t, sx=0.0, sy=0.0, scale=1.0):
    """Hareketli çok katmanlı duman gürültüsü (0..1)."""
    out = np.zeros((SH_, SW), np.float32); amp = 1.0; tot = 0
    for i, g in enumerate(_NOISE):
        n = g.shape[0]
        sz = int(SH_ * 2 * scale)
        big = cv2.resize(np.tile(g, (2, 2)), (sz, sz), interpolation=cv2.INTER_CUBIC)
        while big.shape[0] < SH_ + 40 or big.shape[1] < SW + 40:
            big = np.tile(big, (2, 2))
        ox = int((sx * t * (1 + i * 0.4) * 60) % (big.shape[1] - SW)); oy = int((sy * t * (1 + i * 0.3) * 60 + i * 37) % (big.shape[0] - SH_))
        out += amp * big[oy:oy + SH_, ox:ox + SW]; tot += amp; amp *= 0.55
    return np.clip(out / tot, 0, 1)


def G(cx, cy, sx, sy, ang=0.0):
    ca, sa = math.cos(ang), math.sin(ang)
    X = (xx - cx) * ca + (yy - cy) * sa; Y = -(xx - cx) * sa + (yy - cy) * ca
    return np.exp(-(X / sx) ** 2 - (Y / sy) ** 2)


def fill(img, pts, v):
    cv2.fillPoly(img, [np.array(pts, np.int32)], float(v), cv2.LINE_AA)


# ---------------------------------------------------------------- sahneler (0 = siyah/koyu, 1 = açık)
def scene_house(t, zoom=1.0):
    img = 0.22 + 0.16 * (yy / SH_)                                                       # gece göğü
    img += 0.55 * G(400, 170, 50, 50)                                                    # ay
    img = np.maximum(img, 0.92 * (G(400, 170, 38, 38) > 0.5))
    fog = noise(t, 0.08, -0.02)
    img += 0.18 * fog * (yy > 300)
    hill = np.zeros_like(img); fill(hill, [(0, 700), (140, 640), (300, 610), (540, 660), (540, 960), (0, 960)], 1)
    img = np.where(hill > 0.5, 0.12 + 0.06 * fog, img)
    house = np.zeros_like(img)
    fill(house, [(170, 640), (370, 640), (370, 470), (170, 470)], 1)                      # duvar
    img = np.where(house > 0.5, 0.18, img)
    roof = np.zeros_like(img); fill(roof, [(150, 478), (270, 380), (390, 478)], 1)
    img = np.where(roof > 0.5, 0.08, img)
    fill(img, [(320, 420), (342, 420), (342, 370), (320, 370)], 0.08)                    # baca
    win = 0.95 - 0.05 * math.sin(t * 7)
    fill(img, [(235, 520), (305, 520), (305, 590), (235, 590)], win)                     # yanan pencere
    cv2.line(img, (270, 520), (270, 590), 0.25, 5); cv2.line(img, (235, 555), (305, 555), 0.25, 5)
    img += 0.35 * G(270, 555, 70, 60) * (house < 0.5)                                    # pencere ışığı (sis)
    # pencerede siluet (biri bakıyor)
    sil = G(258, 548, 9, 11) + 0.9 * G(258, 575, 14, 14)
    img = img - 0.75 * np.clip(sil, 0, 1) * ((xx > 235) & (xx < 305) & (yy > 520) & (yy < 590))
    for (x0, y0, x1, y1, w) in [(80, 690, 95, 470, 12), (92, 520, 40, 450, 6), (93, 560, 150, 480, 6), (60, 600, 20, 540, 5)]:
        cv2.line(img, (x0, y0), (x1, y1), 0.05, w, cv2.LINE_AA)                          # çıplak ağaç
    img += 0.22 * noise(t, 0.15, 0.0, 1.3) * np.clip((yy - 560) / 200, 0, 1)             # yer sisi
    if zoom != 1.0:
        M = cv2.getRotationMatrix2D((270, 555), 0, zoom); img = cv2.warpAffine(img, M, (SW, SH_), borderMode=cv2.BORDER_REFLECT)
    return np.clip(img, 0, 1)


def scene_curtain(t, hand=0.0, shake=0.0):
    img = np.full((SH_, SW), 0.10, np.float32)
    x0, x1, y0, y1 = 90, 450, 180, 760
    folds = 0.48 + 0.12 * np.sin((xx - x0) / 22 + 0.3 * np.sin(yy / 90 + t)) + 0.05 * np.sin((xx - x0) / 7)
    glow = 0.25 * G(270, 420, 220, 300)                                                  # arkadan ay ışığı
    m = (xx > x0) & (xx < x1) & (yy > y0) & (yy < y1)
    sh = shake * math.sin(t * 60) * 4
    img = np.where(m, folds + glow, img)
    img[:, :] = np.roll(img, int(sh), 1)
    cv2.rectangle(img, (x0 - 18, y0 - 30), (x1 + 18, y0), 0.05, -1)                      # korniş
    cv2.rectangle(img, (x0 - 30, y1), (x1 + 30, y1 + 40), 0.16, -1)                      # pervaz
    if hand > 0:                                                                         # perdeye dayanan el gölgesi
        hx, hy = 300, 430
        hm = G(hx, hy + 34, 50, 62)
        for k, (dx, ln, a) in enumerate([(-36, 74, -0.18), (-12, 96, -0.06), (12, 104, 0.04), (35, 88, 0.14)]):
            cx, cy = hx + dx + math.sin(a) * ln * 0.45, hy - 6 - math.cos(a) * ln * 0.45   # uzun, ince parmaklar
            hm = np.maximum(hm, G(cx, cy, 12, ln * 0.62, a))
        hm = np.maximum(hm, G(hx - 62, hy + 30, 13, 40, -0.8))                               # başparmak
        img = img - 0.55 * hand * np.clip(hm * 1.5, 0, 1) * m
    img += 0.05 * noise(t, 0.02, 0.01)
    return np.clip(img, 0, 1)


def face_map(t, k=1.0):
    """Dumandan yüz: uzun solgun yüz, derin kara göz çukurları içinde iki parlak nokta, açık kara ağız."""
    f = 0.80 * G(270, 440, 165, 285)
    for sx in (-1, 1):
        f -= 0.95 * G(270 + sx * 70, 395, 42, 34)                                        # derin göz çukurları
        f += 0.55 * G(270 + sx * 66, 398, 5, 5)                                          # gözbebeği parıltısı
        f -= 0.25 * G(270 + sx * 72, 345, 60, 12, -sx * 0.18)                            # düz, sert kaşlar
        f -= 0.22 * G(270 + sx * 120, 520, 34, 90)                                       # çökük yanaklar
    f -= 0.30 * G(280, 490, 12, 44, 0.12)                                                # burun gölgesi
    f -= 0.85 * G(270, 610, 34, 52)                                                      # açık ağız
    f -= 0.20 * G(270, 740, 110, 50)
    tail = G(300 + 30 * math.sin(t * 0.8), 820, 70, 220)
    return np.clip(f + 0.35 * tail, -0.5, 1) * k


def scene_face(t, appear):
    base = 0.12 + 0.10 * (yy / SH_)
    smoke = noise(t, 0.05, -0.12, 1.1)
    img = base + 0.30 * smoke * G(270, 520, 260, 420)
    fm = face_map(t)
    a = np.clip(appear * 1.6 - (1 - smoke) * 0.9, 0, 1)                                  # yüz dumanın içinden belirir
    img = img + a * (fm * (0.75 + 0.35 * smoke))
    fill(img, [(0, 860), (540, 860), (540, 960), (0, 960)], 0.06)
    cv2.rectangle(img, (0, 0), (SW, SH_), 0.04, 26)                                      # pencere çerçevesi
    cv2.line(img, (270, 0), (270, SH_), 0.06, 10); cv2.line(img, (0, 470), (SW, 470), 0.06, 10)
    return np.clip(img, 0, 1)


def scene_eyes(t, z):
    img = scene_face(t, 1.0)
    M = cv2.getRotationMatrix2D((270, 400), 0, z); img = cv2.warpAffine(img, M, (SW, SH_), borderMode=cv2.BORDER_REFLECT)
    return img


def morph(a, b, k, t):
    """İğneli ekran dönüşümü: dumanlı eşikle bir görüntü diğerine erir."""
    n = noise(t, 0.1, 0.05, 0.8)
    m = np.clip((k * 1.6 - n * 0.6 - 0.3) * 3, 0, 1)
    return a * (1 - m) + b * m


def scene(t):
    if t < 4.5:
        img = scene_house(t, 1.0 + 0.05 * t)
        if t > 4.0:
            img = morph(img, scene_curtain(t), (t - 4.0) / 0.5, t)
        return img
    if t < 8.5:
        u = t - 4.5
        hand = np.clip((u - 0.4) / 1.5, 0, 1)
        sk = max([max(0, 1 - abs(t - k) / 0.12) for k in KNOCKS])
        img = scene_curtain(t, hand, sk)
        if t > 8.0:
            img = morph(img, scene_face(t, 0.0), (t - 8.0) / 0.5, t)
        return img
    if t < 12.5:
        u = t - 8.5
        img = scene_face(t, np.clip(u / 1.6, 0, 1))
        if t > 12.0:
            img = morph(img, scene_eyes(t, 1.0 + (t - 12.0) * 0.6), (t - 12.0) / 0.5, t)
        return img
    u = t - 12.5
    img = scene_eyes(t, 1.3 + u * 0.25)
    if t > 14.4:                                                                         # döngü: eve geri erir
        img = morph(img, scene_house(0.0, 1.0), (t - 14.4) / 0.6, t)
    return img


# ---------------------------------------------------------------- iğneli ekran görüntüleyici
PIN = np.zeros((H, W), np.float32)
_SHADOW_DIR = (0.82, 0.57)
LMAX = 11
_board = (0.90 + 0.03 * np.random.default_rng(1).standard_normal((H, W))).astype(np.float32)
_board = cv2.GaussianBlur(_board, (0, 0), 1.2)
VY, VX = np.mgrid[0:H, 0:W].astype(np.float32)
VIG = 1 - 0.55 * np.clip(((VX - W / 2) / (W * 0.75)) ** 2 + ((VY - H / 2) / (H * 0.62)) ** 2, 0, 1)


def pinscreen(gray, t):
    g = cv2.resize(gray, (GW, GH), interpolation=cv2.INTER_AREA)
    h = np.clip(1.0 - g, 0, 1) ** 1.15                                                   # koyu = uzun iğne
    Hh = np.zeros((H, W), np.float32); Hh[2::4, 2::4] = h
    Hh = cv2.dilate(Hh, np.ones((2, 2), np.uint8))
    S = np.zeros((H, W), np.float32)
    dx, dy = _SHADOW_DIR
    for k in range(1, LMAX + 1):
        M = np.float32([[1, 0, k * dx], [0, 1, k * dy]])
        sh = cv2.warpAffine(Hh, M, (W, H), flags=cv2.INTER_LINEAR, borderValue=0)
        S = np.maximum(S, np.clip(sh * LMAX - k + 1, 0, 1) * (1 - 0.03 * k))
    img = _board * (1 - 0.86 * S)
    img *= 1 - 0.35 * (Hh > 0.05) * Hh                                                    # iğne başları
    img = cv2.GaussianBlur(img, (0, 0), 1.1)
    img *= VIG * (1 + 0.025 * math.sin(t * 23) + 0.015 * math.sin(t * 61))                # eski film titremesi
    img += np.random.default_rng(int(t * FPS)).normal(0, 0.035, (H, W)).astype(np.float32)
    img = np.clip(img, 0, 1)
    rgb = np.stack([img * 1.0, img * 0.96, img * 0.89], 2)                                # hafif sepya
    return (rgb * 255).astype(np.uint8)


def frame_at(t):
    fr = pinscreen(scene(t), t)
    im = Image.fromarray(fr); d = ImageDraw.Draw(im)
    for a, b, txt in TEXTS:
        if a <= t < b:
            al = min(1.0, (t - a) / 0.25, (b - t) / 0.2)
            col = (int(255 * al + 20 * (1 - al)),) * 3
            w = FONT.getlength(txt)
            d.text((540 - w / 2, 1460), txt, font=FONT, fill=col, stroke_width=5, stroke_fill=(10, 8, 8))
    if t < 4.5:                                                                          # üst başlık (emir)
        al = min(1.0, t / 0.3)
        txt = "SAKIN PERDEYİ AÇMA"
        w = FONTB.getlength(txt)
        d.text((540 - w / 2, 230), txt, font=FONTB, fill=(int(235 * al),) * 3, stroke_width=5, stroke_fill=(10, 8, 8))
    return np.array(im)
