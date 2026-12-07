"""EŞİK – SAKIN PERDEYİ AÇMA · Bölüm 1 (pinscreen / iğneli ekran tarzı, kullanıcının sesi).
Her sahne 540x960 gri tonlu çizilir (0 = koyu, 1 = açık), pin_test.pinscreen() ile iğne tahtasına çevrilir.
Zamanlar kullanıcının kesilmiş kaydına (ses.wav, 45,3 sn) göre; sonuna 1,4 sn imza payı."""
import sys, math
sys.path.insert(0, '/home/user/esik-araclar/pinscreen')
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
from pin_test import noise, G, fill, morph, pinscreen, scene_house, scene_curtain, scene_face, SW, SH_, yy, xx

DUR, FPS = 46.7, 30
W, H = 1080, 1920
FD = '/home/user/esik-araclar/fontlar/node_modules/@expo-google-fonts/'
LORA = FD + 'lora/400Regular/Lora_400Regular.ttf'
POP = FD + 'poppins/500Medium/Poppins_500Medium.ttf'
F_SUB = ImageFont.truetype(LORA, 64)
F_TOP = ImageFont.truetype(FD + 'cinzel/700Bold/Cinzel_700Bold.ttf', 64)
F_TOP2 = ImageFont.truetype(POP, 34)
F_T1 = ImageFont.truetype(LORA, 118)
F_T2 = ImageFont.truetype(LORA, 86)
F_EP = ImageFont.truetype(POP, 34)
F_OPT = ImageFont.truetype(POP, 44)
F_SIG = ImageFont.truetype(LORA, 92)

# ---------------------------------------------------------------- altyazı (kelime zamanlarından)
SUBS = [(0.0, 1.82, "Gece 3'te camın tıklarsa…"), (1.84, 3.95, "…sakın perdeyi açma."),
        (4.10, 5.18, "Çünkü senin odan…"), (5.20, 6.85, "…3. katta."),
        (6.92, 8.30, "Karadeniz'de bir köyde"), (8.32, 9.36, "anlatılır ki…"),
        (9.38, 11.06, "bu ses hep aynı saatte"), (11.08, 12.40, "gelirmiş."),
        (12.50, 13.66, "Bir çocuk sesi duyar"), (13.68, 15.50, "ama perdeyi açmaz."),
        (15.64, 16.40, "Sabah camda"), (16.42, 17.60, "küçük bir el izi vardır…"),
        (17.62, 19.50, "…camın İÇ tarafında."),
        (19.60, 20.46, "O gece çocuk"), (20.48, 21.40, "tek başına uyuyordu."), (21.42, 23.15, "Kapısı kilitliydi."),
        (23.30, 24.38, "Köylüler o geceyi"), (24.40, 25.40, "hiç konuşmaz."),
        (25.44, 26.38, "Sadece bir kural"), (26.40, 27.36, "bırakırlar:"),
        (27.40, 28.74, "Tıklama gelirse"), (28.76, 30.20, "cevap verme."), (30.24, 31.50, "Işığı yakma."),
        (31.52, 32.90, "Perdeyi açma."),
        (32.94, 33.88, "Çünkü cama vuran…"), (33.90, 34.98, "…dışarı çıkmak"), (35.00, 36.20, "isteyen olabilir."),
        (36.30, 37.64, "Bu gece saat 3."), (37.66, 38.74, "Ve az önce…"), (38.76, 39.90, "…senin camın tıkladı."),
        (39.94, 41.10, "Sen açar mıydın?"), (41.14, 42.20, "Evet mi, hayır mı?")]
KNOCKS = [1.30, 1.52, 1.74, 6.40, 6.62, 6.84, 13.10, 13.34, 13.58, 27.45, 27.70, 27.95, 39.30, 39.55, 39.80]
FLASHES = [(18.46, 0.55), (34.62, 0.6), (0.0, 0.0)]
END = 42.2


def ss(e):
    e = min(1.0, max(0.0, e)); return e * e * (3 - 2 * e)


def knock_amt(t):
    return max([max(0.0, 1 - abs(t - k) / 0.12) for k in KNOCKS])


def zoom(img, cx, cy, z, dx=0.0, dy=0.0, rot=0.0):
    M = cv2.getRotationMatrix2D((cx, cy), rot, z); M[0, 2] += dx; M[1, 2] += dy
    return cv2.warpAffine(img, M, (SW, SH_), borderMode=cv2.BORDER_REFLECT)


def hand_shadow(hx, hy, s=1.0):
    hm = G(hx, hy + 34 * s, 50 * s, 62 * s)
    for dx, ln, a in [(-36, 74, -0.18), (-12, 96, -0.06), (12, 104, 0.04), (35, 88, 0.14)]:
        cx, cy = hx + (dx + math.sin(a) * ln * 0.45) * s, hy + (-6 - math.cos(a) * ln * 0.45) * s
        hm = np.maximum(hm, G(cx, cy, 12 * s, ln * 0.62 * s, a))
    return np.maximum(hm, G(hx - 62 * s, hy + 30 * s, 13 * s, 40 * s, -0.8))


# ---------------------------------------------------------------- 2) üçüncü kat: duvar boyunca yukarı
def _tall_plate():
    Hc = 1900
    Y, X = np.mgrid[0:Hc, 0:SW].astype(np.float32)
    img = 0.20 + 0.14 * (1 - Y / Hc)
    img += 0.45 * np.exp(-((X - 440) / 40) ** 2 - ((Y - 150) / 40) ** 2)                 # ay
    def rect(x0, y0, x1, y1, v):
        cv2.rectangle(img, (x0, y0), (x1, y1), float(v), -1)
    rect(150, 300, 390, 1720, 0.21)
    for y in range(310, 1720, 26):
        cv2.line(img, (150, y), (390, y), 0.15, 3)                                       # ahşap tahtalar
    cv2.fillPoly(img, [np.array([(125, 310), (270, 170), (415, 310)], np.int32)], 0.07, cv2.LINE_AA)
    for y in (770, 1240):
        rect(140, y, 400, y + 14, 0.09)                                                  # kat çizgileri
    for y0 in (1400, 930):                                                               # alt katların pencereleri karanlık
        rect(222, y0, 318, y0 + 150, 0.05); rect(214, y0 + 150, 326, y0 + 164, 0.13)
    rect(222, 460, 318, 610, 0.88)                                                       # 3. kat: yanan pencere
    for x in range(226, 316, 10):
        cv2.line(img, (x, 462), (x, 608), 0.74, 3)                                       # perde kıvrımları
    cv2.line(img, (270, 460), (270, 610), 0.22, 6); cv2.line(img, (222, 535), (318, 535), 0.22, 6)
    rect(214, 610, 326, 624, 0.13)
    img += 0.35 * np.exp(-((X - 270) / 90) ** 2 - ((Y - 535) / 90) ** 2) * ((X < 150) | (X > 390) | (Y < 300))
    rect(0, 1720, SW, Hc, 0.09)
    for (x0, y0, x1, y1, w) in [(60, 1725, 70, 1280, 14), (68, 1450, 20, 1330, 6), (66, 1380, 120, 1300, 6),
                                (480, 1725, 470, 1200, 14), (472, 1400, 530, 1290, 6), (474, 1500, 420, 1380, 6)]:
        cv2.line(img, (x0, y0), (x1, y1), 0.05, w, cv2.LINE_AA)
    return np.clip(img, 0, 1)


_TALL = None


def scene_tall(t, u):
    global _TALL
    if _TALL is None:
        _TALL = _tall_plate()
    y0 = 940 - 860 * ss(u / 2.1)
    crop = _TALL[int(y0):int(y0) + SH_].copy()
    crop += 0.16 * noise(t, 0.10, 0.0) * np.clip((yy + y0 - 1400) / 300, 0, 1)
    crop[(yy + y0 > 460) & (yy + y0 < 610) & (xx > 222) & (xx < 318)] *= 1 - 0.06 * math.sin(t * 9)
    k = knock_amt(t)
    return np.clip(zoom(crop, 270, 535, 1.0 + 0.04 * max(0, u - 2.1), dx=k * 5 * math.sin(t * 70)), 0, 1)


# ---------------------------------------------------------------- 3) Karadeniz köyü + saat
def scene_village(t, u):
    img = 0.36 + 0.18 * (1 - yy / SH_)
    fill(img, [(0, 380), (90, 300), (200, 350), (330, 250), (460, 330), (540, 300), (540, 960), (0, 960)], 0.42)
    fill(img, [(0, 520), (120, 450), (260, 500), (400, 420), (540, 470), (540, 960), (0, 960)], 0.28)
    fog = noise(t, 0.10, 0.0)
    img += 0.20 * fog * np.clip((yy - 300) / 200, 0, 1)
    fill(img, [(0, 600), (540, 760), (540, 960), (0, 960)], 0.12)                        # dik yamaç
    for (hx, hy, s, lit) in [(90, 640, 1.0, 1), (240, 690, 0.9, 0), (380, 740, 1.1, 1), (160, 800, 1.2, 0), (450, 860, 1.0, 1)]:
        w, h = 60 * s, 46 * s
        fill(img, [(hx - w, hy), (hx + w, hy), (hx + w, hy - h), (hx - w, hy - h)], 0.22)
        fill(img, [(hx - w - 10 * s, hy - h + 4), (hx, hy - h - 34 * s), (hx + w + 10 * s, hy - h + 4)], 0.07)
        cv2.rectangle(img, (int(hx - 14 * s), int(hy - h + 12 * s)), (int(hx + 6 * s), int(hy - 10 * s)), 0.85 if lit else 0.08, -1)
        if lit:
            img += 0.18 * G(hx - 4 * s, hy - 25 * s, 50 * s, 40 * s)
    for (px, py, s) in [(30, 700, 1.3), (300, 640, 1.0), (500, 690, 1.4), (330, 900, 1.6), (40, 920, 1.5)]:
        for k in range(4):
            w = (46 - k * 9) * s; y = py - k * 34 * s
            fill(img, [(px - w, y), (px, y - 70 * s), (px + w, y)], 0.05)                # çam
    img += 0.22 * noise(t, 0.18, 0.0, 1.3) * np.clip((yy - 600) / 250, 0, 1)
    return np.clip(zoom(img, 270, 600, 1.05 + 0.02 * u, dx=18 - 12 * u), 0, 1)


def scene_clock(t, u):
    img = 0.12 + 0.05 * noise(0.0, 0.0, 0.0, 0.6)
    c = (270, 430); R = 190
    cv2.circle(img, c, R + 26, 0.10, -1, cv2.LINE_AA)
    cv2.circle(img, c, R, 0.80, -1, cv2.LINE_AA)
    img += 0.12 * G(230, 380, 120, 120) * (np.hypot(xx - c[0], yy - c[1]) < R)
    for i in range(12):
        a = i / 12 * 2 * math.pi
        r0 = R - (34 if i % 3 == 0 else 20)
        cv2.line(img, (int(c[0] + math.sin(a) * r0), int(c[1] - math.cos(a) * r0)),
                 (int(c[0] + math.sin(a) * (R - 8)), int(c[1] - math.cos(a) * (R - 8))), 0.10, 10 if i % 3 == 0 else 5, cv2.LINE_AA)
    cv2.line(img, c, (c[0] + 105, c[1]), 0.05, 16, cv2.LINE_AA)                          # akrep: 3
    cv2.line(img, c, (c[0], c[1] - 160), 0.05, 10, cv2.LINE_AA)                          # yelkovan: 12
    sa = (math.floor(t) + min(1, (t % 1) * 8)) / 60 * 2 * math.pi
    cv2.line(img, c, (int(c[0] + math.sin(sa) * 170), int(c[1] - math.cos(sa) * 170)), 0.30, 3, cv2.LINE_AA)
    cv2.circle(img, c, 14, 0.05, -1, cv2.LINE_AA)
    cv2.rectangle(img, (200, 650), (340, 920), 0.08, -1)                                 # sarkaç kutusu
    pa = 0.35 * math.sin(t * math.pi)
    px, py = 270 + math.sin(pa) * 200, 660 + math.cos(pa) * 200
    cv2.line(img, (270, 660), (int(px), int(py)), 0.45, 4, cv2.LINE_AA)
    cv2.circle(img, (int(px), int(py)), 26, 0.55, -1, cv2.LINE_AA)
    return np.clip(zoom(img, 270, 430, 1.0 + 0.07 * u), 0, 1)


# ---------------------------------------------------------------- 4) yatakta çocuk, perdede gölge
def scene_bed(t, u):
    img = np.full((SH_, SW), 0.07, np.float32)
    x0, x1, y0, y1 = 320, 510, 150, 580                                                  # pencere + perde
    folds = 0.46 + 0.10 * np.sin((xx - x0) / 16 + 0.3 * np.sin(yy / 80 + t))
    m = (xx > x0) & (xx < x1) & (yy > y0) & (yy < y1)
    img = np.where(m, folds + 0.22 * G(415, 360, 130, 200), img)
    cv2.rectangle(img, (x0 - 14, y0 - 22), (x1 + 14, y0), 0.04, -1)
    img += 0.10 * G(415, 360, 240, 320) * (~m)
    hand = ss((u - 0.3) / 1.2)
    img -= 0.5 * hand * np.clip(hand_shadow(420, 360, 0.75) * 1.5, 0, 1) * m
    fill(img, [(20, 520), (300, 520), (300, 610), (20, 610)], 0.15)                       # başlık tahtası
    cv2.ellipse(img, (110, 640), (80, 34), 0, 0, 360, 0.42, -1, cv2.LINE_AA)            # yastık
    fill(img, [(0, 700), (40, 650), (200, 640), (330, 690), (360, 960), (0, 960)], 0.30)  # yorgan
    for k in range(5):
        cv2.line(img, (40 + k * 60, 700), (20 + k * 70, 960), 0.22, 4, cv2.LINE_AA)
    cv2.ellipse(img, (130, 650), (58, 44), 0, 180, 360, 0.05, -1, cv2.LINE_AA)           # saç (yorganın üstünde)
    look = 6 * ss((u - 0.8) / 0.6)                                                       # gözler perdeye kayar
    for sx in (-1, 1):
        cv2.ellipse(img, (130 + sx * 22, 640), (13, 9), 0, 0, 360, 0.92, -1, cv2.LINE_AA)
        cv2.circle(img, (int(130 + sx * 22 + look), 641), 5, 0.04, -1, cv2.LINE_AA)
    fill(img, [(30, 652), (230, 648), (250, 690), (20, 690)], 0.30)                       # yorgan kenarı (burnu örter)
    k = knock_amt(t)
    return np.clip(zoom(img, 300, 500, 1.0 + 0.04 * u, dx=k * 4 * math.sin(t * 70)), 0, 1)


# ---------------------------------------------------------------- 5) sabah: el izi -> camın İÇ tarafında
def scene_print(t, u, inside):
    img = 0.72 + 0.10 * G(200, 300, 300, 300) + 0.06 * noise(0.0, 0.0, 0.0, 0.5)
    hp = hand_shadow(290, 500, 0.62)
    hp = np.clip(hp * 1.4, 0, 1)
    if not inside:
        img -= 0.42 * hp
        cv2.rectangle(img, (0, 0), (SW, SH_), 0.10, 36)
        cv2.line(img, (270, 0), (270, SH_), 0.12, 14); cv2.line(img, (0, 470), (SW, 470), 0.12, 14)
        return np.clip(zoom(img, 290, 480, 1.0 + 0.05 * u), 0, 1)
    img = img * 0.80
    drag = np.zeros_like(img)
    for dx in (-22, -7, 8, 22):                                                         # aşağı sürüklenmiş parmak izleri
        cv2.line(drag, (290 + dx, 470), (290 + dx + 3, 470 + 160), 1.0, 7, cv2.LINE_AA)
    drag = cv2.GaussianBlur(drag, (0, 0), 3) * np.clip(1 - (yy - 470) / 180, 0, 1)
    img -= 0.70 * np.maximum(hp, 0.6 * drag)
    cv2.line(img, (270, 0), (270, SH_), 0.10, 14); cv2.line(img, (0, 470), (SW, 470), 0.10, 14)
    cur = 0.10 + 0.06 * np.sin(xx / 14)                                                  # önde perde kenarları (odanın içindeyiz)
    img = np.where((xx < 80 + 10 * np.sin(yy / 60)) | (xx > 460 + 10 * np.sin(yy / 50)), cur, img)
    return np.clip(zoom(img, 290, 520, 1.32 + 0.10 * u), 0, 1)


# ---------------------------------------------------------------- 6) kilitli kapı
def scene_door(t, u):
    img = np.full((SH_, SW), 0.06, np.float32)
    cv2.rectangle(img, (110, 110), (430, 890), 0.12, -1)
    cv2.rectangle(img, (130, 130), (410, 880), 0.24, -1)
    for (a, b, c, d) in [(160, 160, 380, 470), (160, 520, 380, 850)]:
        cv2.rectangle(img, (a, b), (c, d), 0.17, -1); cv2.rectangle(img, (a + 10, b + 10), (c - 10, d - 10), 0.27, -1)
    strip = np.clip(1 - np.abs(yy - 886) / 6, 0, 1) * ((xx > 130) & (xx < 410))
    feet = 1.0
    if u > 2.4:                                                                          # kapının ardında iki ayak gölgesi
        feet = 1 - 0.95 * ss((u - 2.4) / 0.3) * (np.exp(-((xx - 235) / 22) ** 2) + np.exp(-((xx - 305) / 22) ** 2))
    img += 0.95 * strip * feet
    img += 0.35 * G(270, 900, 200, 26) * (yy > 886) * feet
    cv2.circle(img, (370, 520), 15, 0.55, -1, cv2.LINE_AA)                               # kapı kolu
    cv2.rectangle(img, (358, 560), (382, 610), 0.42, -1)                                 # kilit plakası
    cv2.line(img, (370, 585), (370, 640), 0.70, 7, cv2.LINE_AA)                         # anahtar
    cv2.circle(img, (370, 660), 24, 0.75, -1, cv2.LINE_AA); cv2.circle(img, (370, 660), 9, 0.15, -1, cv2.LINE_AA)
    img += 0.10 * G(370, 620, 90, 90)
    return np.clip(zoom(img, 370, 620, 1.0 + 0.22 * ss(u / 3.5)), 0, 1)


# ---------------------------------------------------------------- 7) konuşmayan köylüler
def scene_villagers(t, u):
    img = 0.50 + 0.10 * (1 - yy / SH_) + 0.18 * noise(t, 0.06, 0.0) - 0.1
    fill(img, [(0, 720), (540, 700), (540, 960), (0, 960)], 0.30)
    for i, (cx, s, kind) in enumerate([(70, 0.85, 'scarf'), (170, 1.0, 'cap'), (270, 1.12, 'scarf'), (372, 1.0, 'cap'), (470, 0.88, 'cane')]):
        base = 760; hh = 300 * s
        top = base - hh
        fill(img, [(cx - 52 * s, base), (cx + 52 * s, base), (cx + 40 * s, top + 70 * s), (cx - 40 * s, top + 70 * s)], 0.07)
        hx, hy = cx + 6 * s, top + 52 * s                                                # başlar öne eğik
        if kind == 'scarf':
            fill(img, [(hx - 34 * s, hy + 34 * s), (hx, hy - 36 * s), (hx + 34 * s, hy + 34 * s), (hx + 44 * s, hy + 70 * s), (hx - 44 * s, hy + 70 * s)], 0.06)
        else:
            cv2.circle(img, (int(hx), int(hy)), int(28 * s), 0.07, -1, cv2.LINE_AA)
            cv2.ellipse(img, (int(hx + 4 * s), int(hy - 16 * s)), (int(38 * s), int(12 * s)), 0, 180, 360, 0.05, -1, cv2.LINE_AA)
        if kind == 'cane':
            cv2.line(img, (int(cx + 50 * s), int(top + 140 * s)), (int(cx + 64 * s), base + 6), 0.05, 6, cv2.LINE_AA)
    img += 0.25 * noise(t, 0.14, 0.0, 1.2) * np.clip((yy - 620) / 200, 0, 1)
    return np.clip(zoom(img, 270, 600, 1.0 + 0.03 * u), 0, 1)


# ---------------------------------------------------------------- 8) kurallar: mum söner, perde kapanır
def scene_candle(t, u, out_at):
    img = np.full((SH_, SW), 0.05, np.float32)
    lit = 1 - ss((t - out_at) / 0.18)
    img += 0.30 * lit * G(270, 470, 230, 300)
    fill(img, [(0, 780), (540, 780), (540, 960), (0, 960)], 0.10 + 0.12 * lit)
    cv2.rectangle(img, (240, 520), (300, 790), 0.30 + 0.35 * lit, -1)
    cv2.ellipse(img, (270, 520), (30, 9), 0, 0, 360, 0.45 + 0.4 * lit, -1, cv2.LINE_AA)
    cv2.line(img, (270, 520), (270, 498), 0.05, 4)
    fl = G(270 + 3 * math.sin(t * 13), 466, 11, 28) * lit
    img = np.maximum(img, np.clip(fl * 1.6, 0, 1))
    if t > out_at:                                                                       # duman
        e = t - out_at
        sm = noise(t, 0.03, -0.25, 0.6) * G(270 + 20 * math.sin(yy.mean() * 0 + e), 470 - 120 * e, 30 + 30 * e, 140)
        img += 0.45 * sm * np.clip(1.4 - e, 0, 1)
    return np.clip(zoom(img, 270, 520, 1.0 + 0.05 * u), 0, 1)


def scene_close_curtain(t, u):
    img = 0.14 + 0.25 * G(270, 330, 140, 140)
    img = np.maximum(img, 0.85 * (G(300, 300, 30, 30) > 0.5))                            # karanlık pencerede ay
    cv2.rectangle(img, (60, 120), (480, 800), 0.06, 26)
    cl = ss(u / 1.0)
    l_edge = 70 + (270 - 70) * cl; r_edge = 470 - (470 - 270) * cl
    folds = 0.36 + 0.10 * np.sin(xx / 13) + 0.04 * np.sin(yy / 70 + t)
    m = (xx < l_edge) | (xx > r_edge)
    img = np.where(m & (yy > 90) & (yy < 880), folds, img)
    cv2.rectangle(img, (30, 70), (510, 95), 0.04, -1)
    return np.clip(zoom(img, 270, 470, 1.0 + 0.04 * u), 0, 1)


# ---------------------------------------------------------------- 10) bu gece: senin odan, telefonda 03:00
_PHONE = None


def scene_pov(t, u):
    global _PHONE
    img = np.full((SH_, SW), 0.07, np.float32)
    x0, x1, y0, y1 = 120, 420, 150, 620
    folds = 0.40 + 0.10 * np.sin((xx - x0) / 18 + 0.3 * np.sin(yy / 90 + t))
    m = (xx > x0) & (xx < x1) & (yy > y0) & (yy < y1)
    img = np.where(m, folds + 0.2 * G(270, 380, 180, 240), img)
    cv2.rectangle(img, (x0 - 16, y0 - 24), (x1 + 16, y0), 0.04, -1)
    k = knock_amt(t)
    hand = ss((t - 39.30) / 0.4)
    img -= 0.5 * hand * np.clip(hand_shadow(290, 380, 0.85) * 1.5, 0, 1) * m
    fill(img, [(0, 660), (320, 640), (340, 960), (0, 960)], 0.13)                         # komodin
    if _PHONE is None:
        ph = np.full((150, 230), 235, np.uint8)
        cv2.putText(ph, '03:00', (14, 100), cv2.FONT_HERSHEY_DUPLEX, 2.1, 20, 5, cv2.LINE_AA)
        _PHONE = ph.astype(np.float32) / 255
    img[690:840, 60:290] = _PHONE
    img += 0.25 * G(175, 765, 150, 90)
    return np.clip(zoom(img, 270, 420, 1.0 + 0.06 * u, dx=k * 5 * math.sin(t * 70)), 0, 1)


# ---------------------------------------------------------------- kurgu
def shot1(t, u):
    return scene_house(t, 1.0 + 0.045 * t)


def shot_face(t, u):
    img = scene_face(t, np.clip((t - 33.7) / 0.92, 0, 1))
    if t >= 34.62:
        img = zoom(img, 270, 430, 1.16 + 0.05 * (t - 34.62))
    return img


def shot_curtain_end(t, u):
    return zoom(scene_curtain(t, 1.0, knock_amt(t)), 300, 430, 1.05 + 0.05 * u)


SHOTS = [  # (başlangıç, fonksiyon, sert kesme mi)
    (0.00, shot1, False),
    (4.00, scene_tall, False),
    (6.90, scene_village, False),
    (10.00, scene_clock, False),
    (12.40, scene_bed, False),
    (15.55, lambda t, u: scene_print(t, u, False), True),
    (18.46, lambda t, u: scene_print(t, u, True), True),
    (19.55, scene_door, False),
    (23.20, scene_villagers, False),
    (27.30, shot_curtain_end, False),
    (30.20, lambda t, u: scene_candle(t, u, 30.75), False),
    (31.50, scene_close_curtain, False),
    (32.90, shot_face, False),
    (36.25, scene_pov, False),
    (39.92, shot_curtain_end, False),
    (END, lambda t, u: zoom(scene_house(t, 1.0), 270, 520, 0.92), False),
]
MORPH = 0.35


def scene_gray(t):
    i = max(k for k in range(len(SHOTS)) if SHOTS[k][0] <= t)
    t0, fn, _ = SHOTS[i]
    img = fn(t, t - t0)
    if i + 1 < len(SHOTS):
        t1, fn2, hard = SHOTS[i + 1]
        if not hard and t > t1 - MORPH:
            img = morph(img, fn2(t, 0.0), (t - (t1 - MORPH)) / MORPH, t)
    if t >= END:
        img = img * 0.62
    return img


def spaced(d, cx, y, txt, font, sp, fill, stroke=4):
    ws = [font.getlength(c) for c in txt]; tot = sum(ws) + sp * (len(txt) - 1); x = cx - tot / 2
    for c, w in zip(txt, ws):
        d.text((x, y), c, font=font, fill=fill, stroke_width=stroke, stroke_fill=(8, 6, 6)); x += w + sp


def ctext(d, y, txt, font, fill, stroke=4):
    w = font.getlength(txt); d.text((540 - w / 2, y), txt, font=font, fill=fill, stroke_width=stroke, stroke_fill=(8, 6, 6))


def frame_at(t):
    fr = pinscreen(scene_gray(t), t).astype(np.float32)
    for ft, amp in FLASHES:
        if amp and 0 <= t - ft < 0.35:
            f = amp * (1 - (t - ft) / 0.35) ** 2
            fr = fr + (255 - fr) * f
    if t >= END:                                                                         # son kart: yazı arkası koyu
        e = ss((t - END) / 0.4)
        sh = np.clip(1 - 0.55 * e * np.exp(-((VYc - 640) / 520) ** 2), 0, 1)
        fr *= sh[..., None]
    if t < 0.25:
        fr *= t / 0.25
    im = Image.fromarray(np.clip(fr, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im)
    if t < END:
        for a, b, txt in SUBS:
            if a <= t < b:
                al = max(0.0, min(1.0, (t - a) / 0.08, (b - t) / 0.08))
                lay = im.copy(); ctext(ImageDraw.Draw(lay), 1440, txt, F_SUB, (250, 243, 230), 5)
                im = Image.blend(im, lay, al); d = ImageDraw.Draw(im)
    if t < 4.0:
        al = min(1.0, t / 0.3, (4.0 - t) / 0.2)
        ctext(d, 220, "SAKIN PERDEYİ AÇMA", F_TOP, (int(240 * al),) * 3, 5)
        ctext(d, 310, "BÖLÜM 1", F_TOP2, (int(232 * al), int(160 * al), int(80 * al)), 3)
    if t >= END:
        u = t - END
        def a(t0):
            return max(0.0, min(1.0, (u - t0) / 0.3))
        c1 = a(0.0)
        spaced(d, 540, 300, "SAKIN", F_T1, 34, (int(246 * c1), int(238 * c1), int(226 * c1)))
        spaced(d, 540, 440, "PERDEYİ AÇMA", F_T2, 22, (int(246 * c1), int(238 * c1), int(226 * c1)))
        ctext(d, 565, "GECE ÜÇ · BÖLÜM 1", F_EP, (int(232 * c1), int(160 * c1), int(80 * c1)), 3)
        c2 = a(0.3)
        ctext(d, 680, "Sen açar mıydın?", F_OPT, (int(246 * c2), int(240 * c2), int(230 * c2)))
        ctext(d, 760, "EVET mi, HAYIR mı?", F_OPT, (int(246 * c2), int(240 * c2), int(230 * c2)))
        c3 = a(0.8)
        ctext(d, 860, "YORUMLARA YAZ · Bölüm 2 için takip et", F_EP, (int(232 * c3), int(160 * c3), int(80 * c3)), 3)
        sig = max(0.0, min(1.0, (t - (DUR - 2.4)) / 0.6))
        if sig > 0:
            spaced(d, 540, 1440, "EŞİK", F_SIG, 34, (int(246 * sig), int(228 * sig), int(196 * sig)), 3)
            wl = int(164 * sig)
            d.rectangle([540 - wl // 2, 1572, 540 + wl // 2, 1577], fill=(int(232 * sig), int(160 * sig), int(80 * sig)))
    return np.array(im)


VYc = np.mgrid[0:H, 0:W][0].astype(np.float32)
