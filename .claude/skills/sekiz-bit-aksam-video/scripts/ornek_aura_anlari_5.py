"""EŞİK – Tarihin En Aura Anları #5. 8-bit, seslendirmesiz (Aura Farming 1:14.5, kullanıcı Instagram'dan ekler).
Dörtlü: Naim Süleymanoğlu (açılış, tanınan Türk kahraman) / Alparslan (16. sn kancası) / Desmond Doss / Simo Häyhä.
Bölüm 1 kuralları: yıl + kurulum cümlesi → ters köşe (1. sn) → sonuç; kısa yazılar; son kart "Sence en aura hangisi? / 1-2-3-4 yorumlara yaz"."""


import math, sys, importlib.util
import numpy as np, cv2
sys.path.insert(0, '/home/user/Ismailguler0/.claude/skills/sekiz-bit-aksam-video/scripts')
_sp = importlib.util.spec_from_file_location('aura2m', '/home/user/esik-araclar/aura/aura2.py')
B = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(B)
A = B.A
from pix8 import signature, captions
from ymotor import CW, CH, BAY, pal8, glow, press_text, vgrad, flash, shake
new, stars, figure = A.new, A.stars, A.figure
stamp, flagpole = B.stamp, B.flagpole

DUR, FPS, SIG_T = 41.5, 30, 39.3
import os as _os
STIL = _os.environ.get('STIL', 'bolum1')                                             # 'bolum1' (ilk videonun kuralları) / 'kanca' (kanca kütüphanesi)
LIFT, DROP, MEDAL, LEGEND = (1.0 if STIL == 'bolum1' else 1.8), 3.99, 6.18, 8.35
ALP, TENT, ASK, ANS, FORGIVE = 10.53, 12.7, 14.88, 15.95, 17.06
DOSS, ALONE, ROPE, ONE, ALL, D_ST = 19.23, 21.41, 22.4, 25.0, 27.4, 28.5
SIMO, ARMY, GHOST, S_ST, END = 30.12, 32.3, 34.47, 36.65, 38.8
MUSIC = dict(style='yok')
CY1, CY2 = A.CY1, A.CY2
CAPS = [(0.0, END, "Tarihin En [Aura] Anları #5", 230),          # Bölüm 1 kuralları: yıl + kurulum → ters köşe → sonuç, kısa yazılar
        (0.0, LIFT, "[1988]. Boyu 1.47 bir adam...", CY1),
        (LIFT, DROP, "...[190 kilo] kaldırıyor!", CY1),
        (DROP, MEDAL, "Kendi ağırlığının [3 katı]", CY1),
        (DROP + 0.5, MEDAL, "\"[Dünya rekoru!]\"", CY2),
        (MEDAL, LEGEND, "Dünya ona [Cep Herkülü] diyor", CY1),
        (LEGEND, ALP, "Ve tam [3 olimpiyat] altını", CY1),
        (ALP, TENT, "[1071]. Malazgirt. Bizans ordusu [dev]", CY1),
        (TENT, ASK, "Ama imparator [esir] düşüyor!", CY1),
        (ASK, ANS, "Alparslan soruyor: \"Ben [esirin] olsam?\"", CY1),
        (ANS, FORGIVE, "\"Seni [öldürürdüm]!\"", CY1),
        (FORGIVE, DOSS, "\"Ben seni [affediyorum]. Git.\"", CY1),
        (DOSS, ALONE, "[1945]. Okinawa. Bir asker [silahsız]...", CY1),
        (ALONE, ROPE, "Herkes [kaçıyor]...", CY1),
        (ROPE, ONE, "Ama o...", CY1),
        (ONE, ALL, "...yaralıları [tek tek] indiriyor", CY1),
        (ALL, SIMO, "[75 kişi] kurtuluyor", CY1),
        (SIMO, ARMY, "[1939]. Eksi [40] derece...", CY1),
        (ARMY, GHOST, "Dev bir ordu [geliyor]!", CY1),
        (GHOST, S_ST, "Karşılarında: \"[Beyaz Ölüm]\"", CY1),
        (S_ST, END, "Vuruldu ama [96 yaşına] kadar yaşadı", CY1),
        (END + 0.3, DUR, "Sence en [aura] hangisi?", 1312),
        (END + 0.7, DUR, "[1-2-3-4] yorumlara yaz", 1398)]
if STIL == 'kanca':
    CAPS = [(-0.2, END, "Tarihin En [Aura] Anları #5", 230),
            (-0.2, LIFT, "Boyu [1.47]... kaldırdığı [190 kilo]!", CY1),
            (LIFT, DROP, "Kendi ağırlığının [3 katı]!", CY1),
            (DROP, MEDAL, "[1988] Seul. [Dünya rekoru]!", CY1),
            (2.6, MEDAL, "[4.]'yü görmeden kaydırma!", 318),
            (MEDAL, LEGEND, "Dünya ona [Cep Herkülü] dedi", CY1),
            (LEGEND, ALP, "[Naim Süleymanoğlu]", CY1),
            (ALP, TENT, "[1071]. Malazgirt. Karşıda [dev] ordu", CY1),
            (TENT, ASK, "Bizans İmparatoru [esir] düştü!", CY1),
            (ASK, ANS, "Sultan sordu: \"Esirin olsam [ne yapardın]?\"", CY1),
            (ANS, FORGIVE, "\"Seni [öldürürdüm]!\"", CY1),
            (FORGIVE, DOSS, "Alparslan: \"Seni [affediyorum]. Git.\"", CY1),
            (DOSS, ALONE, "[1945]. Okinawa. Silah almayı [reddetti]", CY1),
            (ALONE, ROPE, "Herkes çekildi... [o kaldı]", CY1),
            (ROPE, ONE, "Yaralıları uçurumdan [tek tek] indirdi", CY1),
            (ONE, ALL, "\"Tanrım... [bir tane daha]\"", CY1),
            (ALL, SIMO, "Tek başına [75 kişiyi] kurtardı!", CY1),
            (SIMO, ARMY, "[1939]. Eksi [40] derece...", CY1),
            (ARMY, GHOST, "Karşısında [dev bir ordu]", CY1),
            (GHOST, S_ST, "Ona \"[Beyaz Ölüm]\" dediler", CY1),
            (S_ST, END, "Çenesinden vuruldu... [96 yaşına] kadar yaşadı!", CY1),
            (END + 0.5, DUR, "Bence en [AURA] [4] sence [hangisi]?", 1312),
            (END + 0.8, DUR, "Bölüm 6 için [takip et]", 1398)]
SFX = [(0.0, 'whoosh'), (0.6, 'rumble'), (LIFT, 'boom'), (LIFT + 0.05, 'glare'),] + ([(2.6, 'whoosh')] if STIL == 'kanca' else []) + [ (DROP, 'boom'), (DROP + 0.05, 'sparkle'),
       (MEDAL, 'chime'), (LEGEND, 'boom'), (LEGEND + 0.05, 'sparkle'),
       (ALP, 'farboom'), (ALP + 0.2, 'rumble'), (TENT, 'whoosh'), (TENT + 0.1, 'crash'), (ASK, 'wind'), (ANS, 'boom'), (ANS + 0.05, 'glare'),
       (FORGIVE, 'boom'), (FORGIVE + 0.05, 'sparkle'),
       (DOSS, 'farboom'), (DOSS + 0.6, 'crash'), (ALONE, 'boom'), (ROPE, 'wind'), (ONE, 'chime'), (ALL, 'boom'), (ALL + 0.05, 'chime'), (D_ST, 'sparkle'),
       (SIMO, 'wind'), (ARMY, 'rumble'), (ARMY + 0.3, 'farboom'), (GHOST, 'boom'), (GHOST + 0.05, 'glare'), (S_ST, 'boom'), (S_ST + 0.05, 'sparkle'),
       (END, 'whoosh'), (SIG_T + 0.05, 'chime')]

SKIN, GOLD, CREAM, RED, OUT = A.SKIN, A.GOLD, A.CREAM, A.RED, A.OUT
NIGHT = A.NIGHT
WHITE = (246, 242, 232)


def zoom(img, cx, cy, z):
    cw, ch = int(CW / z), int(CH / z)
    x0 = int(min(max(0, cx - cw // 2), CW - cw)); y0 = int(min(max(0, cy - ch // 2), CH - ch))
    return cv2.resize(img[y0:y0 + ch, x0:x0 + cw], (CW, CH), interpolation=cv2.INTER_NEAREST)


def rays(img, x, y, t, n=16, r0=30, r1=44, col=GOLD, w=1):
    for j in range(n):
        a = j / n * 6.28 + t * 0.8; rr = r1 + 6 * math.sin(t * 6 + j)
        cv2.line(img, (int(x + math.cos(a) * r0), int(y + math.sin(a) * r0)), (int(x + math.cos(a) * rr), int(y + math.sin(a) * rr)), col, w)


# ================================================================= 1) NAİM SÜLEYMANOĞLU (Seul 1988)
def arena(img, t, cheer=0.0):
    """Olimpiyat salonu: koyu tavan, spot ışık konileri, tribünde kalabalık ve fotoğraf flaşları, ahşap halter platformu."""
    vgrad(img, [(8, 8, 20), (16, 14, 36), (30, 24, 60), (50, 34, 80)], 0, 200)
    for k, sx in enumerate((40, 90, 140)):                                                # spot ışıkları
        mm = np.zeros((CH, CW), np.uint8)
        cv2.fillPoly(mm, [np.array([(sx - 4, 0), (sx + 4, 0), (90 + (sx - 90) // 3 + 40, 214), (90 + (sx - 90) // 3 - 40, 214)])], 1)
        mm = (mm > 0) & (BAY < 0.22)
        img[mm] = (img[mm] * 0.5 + np.array((200, 200, 240)) * 0.5).astype(np.uint8)
        cv2.rectangle(img, (sx - 5, 0), (sx + 5, 4), (220, 220, 240), -1)
    rng = np.random.default_rng(int(t * 12))
    for row in range(4):                                                                  # tribün
        y = 134 + row * 14
        cv2.rectangle(img, (0, y + 4), (CW, y + 14), (24 + row * 4, 20 + row * 4, 44 + row * 4), -1)
        for i in range(19):
            hx = i * 10 + (row % 2) * 5; hy = y + 2 - int(cheer * 3 * abs(math.sin(t * 9 + i + row)))
            col = [(60, 50, 80), (90, 40, 50), (50, 70, 100), (100, 90, 60)][(i + row) % 4]
            cv2.circle(img, (hx, hy), 3, col, -1); cv2.rectangle(img, (hx - 3, hy + 3), (hx + 3, hy + 9), col, -1)
            if cheer > 0 and (i + row) % 3 == 0:
                cv2.line(img, (hx - 3, hy + 3), (hx - 5, hy - 4), col, 1); cv2.line(img, (hx + 3, hy + 3), (hx + 5, hy - 4), col, 1)
    for _ in range(4 + int(cheer * 14)):                                                  # fotoğraf flaşları
        fx, fy = int(rng.uniform(2, CW - 2)), int(rng.uniform(132, 190))
        img[fy, fx] = (255, 255, 255); img[fy - 1:fy + 2, fx] = (255, 250, 220); img[fy, fx - 1:fx + 2] = (255, 250, 220)
    img[192:] = (20, 16, 30)
    cv2.rectangle(img, (14, 206), (166, 222), (176, 120, 76), -1)                         # halter platformu
    cv2.rectangle(img, (40, 206), (140, 222), (206, 150, 96), -1)
    for x in range(44, 140, 12):
        cv2.line(img, (x, 206), (x, 222), (180, 126, 80), 1)
    cv2.line(img, (14, 206), (166, 206), (240, 200, 140), 1)
    cv2.rectangle(img, (14, 222), (166, 228), (90, 60, 40), -1)


def barbell(img, cx, y, bend=0):
    """Halter: ortada bar, uçlarda kırmızı/mavi/sarı plakalar (uçlar ağırlıktan eğilir)."""
    pts = np.array([(cx - 64, y + bend), (cx - 30, y + bend // 3), (cx, y), (cx + 30, y + bend // 3), (cx + 64, y + bend)])
    cv2.polylines(img, [pts], False, (200, 204, 212), 2)
    for s in (-1, 1):
        for k, (col, h) in enumerate((((200, 30, 40), 30), ((200, 30, 40), 30), ((40, 80, 180), 26), ((230, 190, 40), 22), ((60, 140, 70), 18))):
            px = cx + s * (40 + k * 4); py = y + int(bend * (0.55 + k * 0.08))
            cv2.rectangle(img, (px - 2, py - h // 2 - 8 + k * 2), (px + 2, py + h // 2 + 8 - k * 2), col, -1)
            cv2.line(img, (px - 2, py - h // 2 - 8 + k * 2), (px - 2, py + h // 2 + 8 - k * 2), tuple(min(255, c + 40) for c in col), 1)
        cv2.rectangle(img, (cx + s * 62 - 1, y + bend - 2), (cx + s * 62 + 1, y + bend + 2), (150, 150, 160), -1)


def naim(img, x, yb, pose, t, shake_x=0):
    """Halterci (saygılı): kısa boylu, geniş omuzlu, kırmızı mayo, ay-yıldızlı göğüs, siyah kemer.
    pose: 'clean' (halter omuzda, dizler bükük), 'over' (halter başın üstünde, makas duruş)."""
    x += shake_x
    RD, RDD, SKD = (200, 30, 40), (150, 20, 30), (196, 140, 100)
    hy = yb - 62
    if pose == 'clean':
        for s in (-1, 1):                                                                 # bükük bacaklar
            cv2.line(img, (x + s * 6, yb - 28), (x + s * 13, yb - 15), RD, 7)
            cv2.line(img, (x + s * 13, yb - 15), (x + s * 11, yb - 2), SKIN, 6)
            cv2.rectangle(img, (x + s * 11 - 4, yb - 3), (x + s * 11 + 4, yb), (240, 240, 240), -1)
        bar_y = hy + 6
    else:
        cv2.line(img, (x + 4, yb - 28), (x + 14, yb - 14), RD, 7); cv2.line(img, (x + 14, yb - 14), (x + 18, yb - 2), SKIN, 6)   # öndeki bacak
        cv2.line(img, (x - 4, yb - 28), (x - 16, yb - 2), RD, 7)                                                               # arkadaki bacak
        for fx in (18, -16):
            cv2.rectangle(img, (x + fx - 4, yb - 3), (x + fx + 4, yb), (240, 240, 240), -1)
        bar_y = hy - 30
    cv2.rectangle(img, (x - 11, hy + 8), (x + 11, yb - 26), RD, -1)                       # gövde (geniş omuz)
    cv2.rectangle(img, (x + 4, hy + 8), (x + 11, yb - 26), RDD, -1)
    cv2.rectangle(img, (x - 13, hy + 7), (x + 13, hy + 12), SKIN, -1)                     # omuzlar
    cv2.rectangle(img, (x - 11, yb - 32), (x + 11, yb - 27), (20, 16, 24), -1)            # kemer
    cv2.rectangle(img, (x - 2, yb - 32), (x + 2, yb - 27), (200, 200, 210), -1)
    cv2.circle(img, (x - 3, hy + 18), 3, WHITE, -1); cv2.circle(img, (x - 2, hy + 18), 2, RD, -1)   # ay
    img[hy + 18, x + 1] = WHITE
    if pose == 'clean':                                                                   # kollar: halter omuzda
        for s in (-1, 1):
            cv2.line(img, (x + s * 12, hy + 10), (x + s * 15, hy + 16), SKIN, 4)
            cv2.line(img, (x + s * 15, hy + 16), (x + s * 14, bar_y), SKIN, 4)
    else:                                                                                 # kollar: tam yukarıda, kilitli
        for s in (-1, 1):
            cv2.line(img, (x + s * 12, hy + 9), (x + s * 18, bar_y + 2), SKIN, 4)
            cv2.line(img, (x + s * 13, hy + 10), (x + s * 18, bar_y + 2), SKD, 1)
    cv2.rectangle(img, (x - 3, hy + 4), (x + 3, hy + 8), SKD, -1)                         # boyun
    cv2.circle(img, (x, hy), 7, SKIN, -1)                                                 # kafa
    cv2.ellipse(img, (x, hy - 3), (7, 5), 0, 180, 360, (24, 18, 18), -1)                  # kısa siyah saç
    cv2.line(img, (x - 4, hy - 2), (x - 1, hy - 1), (24, 18, 18), 1); cv2.line(img, (x + 1, hy - 1), (x + 4, hy - 2), (24, 18, 18), 1)   # kararlı kaşlar
    img[hy, x - 3] = (20, 16, 30); img[hy, x + 3] = (20, 16, 30)                          # gözler
    cv2.line(img, (x - 2, hy + 4), (x + 2, hy + 4), (150, 90, 70), 1)                     # sıkılmış dudak
    return bar_y


def s_naim(t):
    img = np.zeros((CH, CW, 3), np.uint8)
    cheer = 0.0 if t < DROP else 1.0
    arena(img, t, cheer)
    if t < LIFT:                                                                          # ilk kare: halter omuzda, titriyor
        sx = int(1.5 * math.sin(t * 40)) if t > 0.5 else 0
        bar_y = naim(img, 90, 216, 'clean', t, sx)
        barbell(img, 90 + sx, bar_y, bend=4 + int(2 * math.sin(t * 20)))
        press_text(img, "190 KG", 90, 70, 18, CREAM)
        return img
    if t < DROP:                                                                          # silkme: başın üstünde + yakın plan
        u = t - LIFT
        bar_y = naim(img, 90, 216, 'over', t)
        barbell(img, 90, bar_y, bend=7 + int(2 * math.sin(t * 14)))
        rays(img, 90, 150, t, 18, 40, 58)
        z = 1.0 + min(1.0, u / 0.15) * 0.9
        img = zoom(img, 90, 150, z)
        if u < 0.12:
            flash(img, CREAM, 0.5 * (1 - u / 0.12))
        press_text(img, "x3", 150, 64, 16, GOLD)
        return img
    if t < MEDAL:                                                                         # dünya rekoru: tribün ayakta
        bar_y = naim(img, 90, 216, 'over', t)
        barbell(img, 90, bar_y, bend=7)
        rays(img, 90, 150, t, 18, 46, 62)
        u = t - DROP
        rng = np.random.default_rng(int(t * 10))
        for _ in range(30):                                                               # konfeti
            cx_, cy_ = int(rng.uniform(0, CW)), int((rng.uniform(0, 200) + u * 60) % 200)
            img[cy_:cy_ + 2, cx_] = [(200, 30, 40), (230, 190, 40), WHITE, (40, 80, 180)][int(rng.uniform(0, 4))]
        press_text(img, "REKOR!", 90, 90, 16, GOLD)
        img = np.roll(img, shake(t, DROP, 0.4, 4), 1)
        return img
    # kürsü: altın madalya, Türk bayrağı yükseliyor
    vgrad(img, [(8, 8, 20), (16, 14, 36), (30, 24, 60), (50, 34, 80)], 0, 200)
    img[192:] = (20, 16, 30)
    u = t - MEDAL
    flagpole(img, 126, int(150 - min(1.0, u / 1.4) * 40), t, 1.4)
    cv2.line(img, (126, 190), (126, 110), (200, 200, 210), 1)
    glow(img, 90, 150, 70, GOLD, 0.25)
    for (px, h, col) in ((50, 22, (200, 204, 212)), (90, 34, GOLD), (130, 16, (205, 127, 50))):
        cv2.rectangle(img, (px - 20, 222 - h), (px + 20, 222), col, -1)
        cv2.line(img, (px - 20, 222 - h), (px + 20, 222 - h), tuple(min(255, c + 40) for c in col), 1)
    press_text(img, "1", 90, 205, 12, (120, 80, 20))
    figure(img, 50, 200, 30, (60, 64, 120), None, arms='down'); figure(img, 130, 206, 30, (120, 60, 60), None, arms='down')
    yb = 188
    cv2.rectangle(img, (82, yb - 30), (98, yb - 8), (200, 30, 40), -1)                    # Naim kürsüde, kollar yukarıda
    cv2.rectangle(img, (84, yb - 8), (96, yb), (200, 30, 40), -1)
    for s in (-1, 1):
        cv2.line(img, (90 + s * 8, yb - 28), (90 + s * 14, yb - 46), SKIN, 3)
    cv2.circle(img, (90, yb - 36), 6, SKIN, -1); cv2.ellipse(img, (90, yb - 39), (6, 4), 0, 180, 360, (24, 18, 18), -1)
    img[yb - 36, 87] = (20, 16, 30); img[yb - 36, 93] = (20, 16, 30)
    cv2.line(img, (87, yb - 32), (93, yb - 32), (150, 90, 70), 1)
    cv2.line(img, (86, yb - 30), (90, yb - 22), RED, 1); cv2.line(img, (94, yb - 30), (90, yb - 22), RED, 1)
    cv2.circle(img, (90, yb - 20), 3, GOLD, -1); glow(img, 90, yb - 20, 14, GOLD, 0.5)    # altın madalya
    rays(img, 90, yb - 36, t, 14, 16, 26)
    if t < LEGEND:
        press_text(img, "CEP HERKÜLÜ", 90, 70, 10, GOLD)
    else:
        stamp(img, t, LEGEND)
    return img


# ================================================================= 2) ALPARSLAN (Malazgirt 1071)
def plain_bg(img, t):
    vgrad(img, [(40, 20, 40), (120, 50, 60), (220, 110, 80), (250, 170, 110), (255, 210, 140)], 0, 190)
    cv2.circle(img, (140, 168), 20, (255, 220, 150), -1); glow(img, 140, 168, 60, (255, 200, 130), 0.35)
    cv2.fillPoly(img, [np.array([(0, 180), (40, 160), (90, 174), (140, 156), (CW, 170), (CW, 200), (0, 200)])], (130, 80, 70))
    img[196:] = (150, 120, 70)
    rng = np.random.default_rng(4)
    for _ in range(120):
        img[int(rng.uniform(198, CH)), int(rng.uniform(0, CW))] = (170, 140, 86)


def horse_archer(img, x, y, t, ph):
    cv2.ellipse(img, (x, y), (9, 5), 0, 0, 360, (90, 56, 40), -1)                         # at
    cv2.line(img, (x + 7, y - 2), (x + 12, y - 9), (90, 56, 40), 3); cv2.circle(img, (x + 13, y - 10), 2, (90, 56, 40), -1)
    for lx in (-6, -2, 4, 7):
        cv2.line(img, (x + lx, y + 3), (x + lx + int(2 * math.sin(t * 16 + ph + lx)), y + 10), (70, 44, 30), 1)
    cv2.rectangle(img, (x - 3, y - 12), (x + 2, y - 4), (40, 80, 140), -1)                # süvari
    cv2.circle(img, (x, y - 15), 2, SKIN, -1); cv2.rectangle(img, (x - 2, y - 19), (x + 2, y - 16), (120, 90, 50), -1)
    cv2.ellipse(img, (x + 5, y - 10), (2, 5), 0, -90, 90, (150, 100, 50), 1)              # yay


def byz_soldier(img, x, y):
    figure(img, x, y, 20, (130, 40, 60), None, legs=(80, 40, 40), arms='none')
    cv2.ellipse(img, (x - 4, y - 10), (3, 4), 0, 0, 360, (160, 30, 40), -1); img[y - 10, x - 4] = GOLD   # kalkan
    cv2.line(img, (x + 3, y - 20), (x + 4, y - 30), (200, 204, 212), 1)                   # mızrak
    cv2.rectangle(img, (x - 2, y - 22), (x + 2, y - 20), (180, 180, 190), -1)             # miğfer


def alparslan(img, x, yb, h=60):
    """Ayakta Alparslan: uzun kürk börk, mavi-altın kaftan, kemerde kılıç, uzun bıyık."""
    k = h / 60; hy = int(yb - h + 8 * k)
    KAF, KAFD = (40, 70, 140), (28, 50, 100)
    cv2.fillPoly(img, [np.array([(x - int(9 * k), hy + int(7 * k)), (x + int(9 * k), hy + int(7 * k)), (x + int(14 * k), yb), (x - int(14 * k), yb)])], KAF)
    cv2.fillPoly(img, [np.array([(x + int(2 * k), hy + int(7 * k)), (x + int(9 * k), hy + int(7 * k)), (x + int(14 * k), yb), (x + int(3 * k), yb)])], KAFD)
    cv2.line(img, (x, hy + int(8 * k)), (x, yb), GOLD, 1)
    cv2.rectangle(img, (x - int(10 * k), hy + int(24 * k)), (x + int(10 * k), hy + int(27 * k)), GOLD, -1)          # kemer
    cv2.line(img, (x + int(8 * k), hy + int(27 * k)), (x + int(16 * k), hy + int(44 * k)), (200, 204, 212), 2)      # kılıç
    for s in (-1, 1):
        cv2.line(img, (x + s * int(9 * k), hy + int(9 * k)), (x + s * int(12 * k), hy + int(26 * k)), KAF, max(2, int(4 * k)))
    cv2.circle(img, (x, hy), int(6 * k), SKIN, -1)
    cv2.rectangle(img, (x - int(7 * k), hy - int(6 * k)), (x + int(7 * k), hy - int(3 * k)), (120, 80, 50), -1)    # kürk kenar
    cv2.fillPoly(img, [np.array([(x - int(6 * k), hy - int(6 * k)), (x + int(6 * k), hy - int(6 * k)), (x + int(2 * k), hy - int(16 * k)), (x - int(2 * k), hy - int(16 * k))])], (170, 30, 40))
    cv2.line(img, (x - int(1 * k), hy + int(2 * k)), (x - int(9 * k), hy + int(5 * k)), (40, 28, 24), 1)            # uzun bıyık
    cv2.line(img, (x + int(1 * k), hy + int(2 * k)), (x + int(9 * k), hy + int(5 * k)), (40, 28, 24), 1)
    img[hy - 1, x - int(2 * k)] = (20, 16, 30); img[hy - 1, x + int(2 * k)] = (20, 16, 30)


def romanos(img, x, yb, s=1.0):
    """Diz çökmüş Bizans İmparatoru: mor pelerin, altın taç (s: büyütme)."""
    if s != 1.0:
        tmp = np.zeros((44, 30, 3), np.uint8); romanos(tmp, 15, 42)
        big = cv2.resize(tmp, (int(30 * s), int(44 * s)), interpolation=cv2.INTER_NEAREST)
        h, w = big.shape[:2]; x0, y0 = int(x - w / 2), int(yb - h + 2 * s)
        ys, xs = slice(max(0, y0), min(CH, y0 + h)), slice(max(0, x0), min(CW, x0 + w))
        sub = big[ys.start - y0:ys.stop - y0, xs.start - x0:xs.stop - x0]
        m = sub.sum(-1) > 0; img[ys, xs][m] = sub[m]
        return
    cv2.ellipse(img, (x, yb - 6), (12, 8), 0, 180, 360, (100, 40, 110), -1)
    cv2.rectangle(img, (x - 7, yb - 22), (x + 7, yb - 6), (100, 40, 110), -1)
    cv2.line(img, (x - 7, yb - 18), (x + 7, yb - 18), GOLD, 1)
    cv2.circle(img, (x - 2, yb - 27), 5, SKIN, -1)
    cv2.rectangle(img, (x - 6, yb - 34), (x + 2, yb - 31), GOLD, -1)
    for px in (-6, -3, 0):
        img[yb - 35, x + px + 1] = GOLD
    cv2.line(img, (x - 6, yb - 24), (x - 1, yb - 23), (110, 80, 60), 1)                   # sakal
    cv2.line(img, (x - 7, yb - 14), (x - 11, yb - 8), (100, 40, 110), 2)


def tent_bg(img, t):
    vgrad(img, [(60, 20, 20), (110, 40, 30), (150, 70, 40)], 0, 200)
    for k in range(9):                                                                    # çadır kumaşı çizgileri
        x = k * 22
        cv2.line(img, (90, 0), (x, 200), (90, 30, 26), 2)
    img[200:] = (120, 30, 36)                                                             # halı
    for x in range(0, CW, 12):
        cv2.rectangle(img, (x, 206), (x + 6, 212), GOLD, -1); cv2.rectangle(img, (x + 6, 220), (x + 12, 226), (40, 70, 140), -1)
    for tx in (20, 160):                                                                  # meşaleler
        cv2.line(img, (tx, 200), (tx, 140), (90, 56, 40), 2)
        fl = 4 + int(2 * math.sin(t * 14 + tx))
        cv2.circle(img, (tx, 136), fl, (255, 160, 60), -1); cv2.circle(img, (tx, 136), fl // 2, (255, 230, 150), -1)
        glow(img, tx, 136, 40, (255, 180, 100), 0.3)


def alp_bust(img, x, y, t):
    """Yakın plan Alparslan (saygılı, dimdik): uzun kürk börk, arkaya bağlı uzun bıyık, mavi-altın kaftan, yay."""
    SK, SKD, SKL = (222, 170, 128), (186, 128, 92), (240, 196, 156)
    KAF, KAFD = (40, 70, 140), (28, 50, 100)
    cv2.ellipse(img, (x, y + 46), (56, 22), 0, 180, 360, KAF, -1); cv2.rectangle(img, (x - 56, y + 46), (x + 56, CH), KAF, -1)
    cv2.rectangle(img, (x + 10, y + 46), (x + 56, CH), KAFD, -1)
    cv2.fillPoly(img, [np.array([(x - 14, y + 30), (x + 14, y + 30), (x + 4, CH), (x - 4, CH)])], GOLD)                    # altın yaka şeridi
    cv2.fillPoly(img, [np.array([(x - 10, y + 30), (x + 10, y + 30), (x, y + 70)])], (170, 30, 40))
    for yy in range(y + 60, CH, 12):
        cv2.line(img, (x - 50, yy), (x - 20, yy + 4), (60, 100, 170), 1)                  # kaftan deseni
    cv2.line(img, (x - 46, y + 50), (x - 30, CH), (150, 100, 50), 2)                      # omuzda yay
    cv2.rectangle(img, (x - 10, y + 18), (x + 10, y + 34), SKD, -1)                       # boyun
    cv2.ellipse(img, (x, y), (22, 27), 0, 0, 360, SK, -1)                                 # yüz
    cv2.ellipse(img, (x + 8, y + 2), (14, 24), 0, -60, 90, SKD, -1)                       # yan gölge
    cv2.ellipse(img, (x - 23, y + 2), (4, 7), 0, 0, 360, SKD, -1); cv2.ellipse(img, (x + 23, y + 2), (4, 7), 0, 0, 360, SKD, -1)
    cv2.rectangle(img, (x - 26, y - 26), (x + 26, y - 16), (130, 90, 56), -1)             # kürk kenar
    for k in range(10):
        img[y - 25 + (k % 3) * 3, x - 24 + k * 5] = (170, 126, 80)
    cv2.ellipse(img, (x, y - 26), (21, 36), 0, 180, 360, (170, 30, 40), -1)              # yuvarlak tepeli uzun börk
    cv2.ellipse(img, (x, y - 26), (21, 36), 0, 270, 360, (130, 20, 30), -1)
    cv2.line(img, (x, y - 60), (x, y - 27), GOLD, 1)
    cv2.circle(img, (x, y - 30), 3, GOLD, -1)
    cv2.line(img, (x - 15, y - 7), (x - 5, y - 6), (40, 28, 24), 2); cv2.line(img, (x + 5, y - 6), (x + 15, y - 7), (40, 28, 24), 2)   # düz, sakin kaşlar
    cv2.ellipse(img, (x - 9, y), (5, 3), 0, 0, 360, WHITE, -1); cv2.ellipse(img, (x + 9, y), (5, 3), 0, 0, 360, WHITE, -1)
    cv2.circle(img, (x - 9, y), 2, (40, 30, 24), -1); cv2.circle(img, (x + 9, y), 2, (40, 30, 24), -1)                  # sakin, keskin bakış
    cv2.line(img, (x, y + 2), (x - 2, y + 11), SKD, 2)                                    # burun
    cv2.fillPoly(img, [np.array([(x - 2, y + 14), (x - 24, y + 14), (x - 34, y + 6), (x - 24, y + 18), (x - 2, y + 17)])], (40, 28, 24))   # arkaya uzanan uzun bıyık
    cv2.fillPoly(img, [np.array([(x + 2, y + 14), (x + 24, y + 14), (x + 34, y + 6), (x + 24, y + 18), (x + 2, y + 17)])], (40, 28, 24))
    cv2.line(img, (x - 5, y + 21), (x + 5, y + 21), (150, 90, 70), 1)                     # kapalı, sakin ağız
    cv2.fillPoly(img, [np.array([(x - 6, y + 24), (x + 6, y + 24), (x, y + 32)])], (60, 40, 30))   # kısa sakal
    cv2.polylines(img, [np.array([(x - 22, y - 10), (x - 22, y + 10), (x - 14, y + 24)])], False, SKL, 1)


def s_alp(t):
    img = np.zeros((CH, CW, 3), np.uint8)
    if t < TENT:                                                                          # savaş meydanı
        plain_bg(img, t)
        u = t - ALP
        for k in range(36):                                                               # dev Bizans ordusu (sağ)
            row = k % 3; x = 100 + (k // 3) * 7 + row * 3; y = 206 + row * 9
            if x < CW + 4:
                byz_soldier(img, x, y)
        for k in range(3):
            bx = 110 + k * 24; cv2.line(img, (bx, 206), (bx, 170), (90, 56, 40), 1)
            cv2.rectangle(img, (bx, 170), (bx + 10, 178), (130, 40, 60), -1); cv2.rectangle(img, (bx + 3, 172), (bx + 7, 176), GOLD, -1)
        for k in range(6):                                                                # Selçuklu atlı okçular (sol), hücum
            x = int(-10 + u * 26 + (k % 3) * 14); y = 214 + (k // 3) * 12
            horse_archer(img, x, y, t, k)
        rng = np.random.default_rng(int(t * 6))
        for _ in range(8):                                                                # ok yağmuru
            ax = int(rng.uniform(30, 120)); ay = int(rng.uniform(120, 180))
            cv2.line(img, (ax, ay), (ax + 6, ay + 3), (40, 30, 24), 1)
        if u < 0.15:
            flash(img, CREAM, 0.4 * (1 - u / 0.15))
        return img
    tent_bg(img, t)
    if t < ASK:                                                                           # imparator esir
        alparslan(img, 58, 214, 64)
        romanos(img, 124, 216)
        for gx in (150, 168):
            figure(img, gx, 214, 36, (40, 70, 140), None, arms='none')
            cv2.line(img, (gx + 5, 182), (gx + 6, 160), (200, 204, 212), 1)
        u = t - TENT
        if u < 0.12:
            flash(img, CREAM, 0.4 * (1 - u / 0.12))
        return img
    if t < FORGIVE:                                                                       # diyalog: yakın iki çekim
        alparslan(img, 52, 228, 92)
        romanos(img, 128, 232, 2.0)
        if t >= ANS:                                                                      # "Seni öldürürdüm!" kırmızı flaş + sarsıntı
            u = t - ANS
            if u < 0.2:
                flash(img, RED, 0.45 * (1 - u / 0.2))
            img = np.roll(img, shake(t, ANS, 0.35, 5), 1)
        return img
    vgrad(img, [(60, 20, 20), (110, 40, 30), (150, 70, 40), (200, 120, 60)], 0, CH)       # 16. sn: yakın plan + aura
    rays(img, 90, 120, t, 22, 70, 96, GOLD, 2)
    glow(img, 90, 120, 90, GOLD, 0.25)
    cv2.line(img, (156, CH), (156, 90), (90, 56, 40), 2)                                  # sancak
    for i in range(6):
        cv2.line(img, (156, 92 + i * 4), (176, 94 + i * 4 + int(2 * math.sin(t * 8 - i))), (40, 70, 140), 4)
    alp_bust(img, 90, 140, t)
    u = t - FORGIVE
    if u < 0.15:
        flash(img, CREAM, 0.5 * (1 - u / 0.15))
    stamp(img, t, FORGIVE + 0.3)
    return img


# ================================================================= 3) DESMOND DOSS (Okinawa 1945)
def ridge_bg(img, t, smoke=0.0):
    vgrad(img, [(60, 60, 70), (110, 100, 100), (170, 140, 120), (200, 170, 140), (210, 180, 150)], 0, 232)
    cv2.fillPoly(img, [np.array([(70, 96), (100, 90), (140, 94), (CW, 88), (CW, CH), (60, CH)])], (70, 60, 56))      # uçurum
    cv2.fillPoly(img, [np.array([(70, 96), (100, 90), (140, 94), (CW, 88), (CW, 98), (66, 104)])], (90, 96, 60))     # sırt (üst)
    for k in range(12):
        y = 110 + k * 16
        cv2.line(img, (66 + (k % 3) * 2, y), (CW, y + 6), (56, 48, 44), 1)
    for k in range(7):                                                                    # tırmanma ağı
        cv2.line(img, (78 + k * 6, 100), (74 + k * 6, 230), (150, 130, 90), 1)
    for y in range(104, 230, 8):
        cv2.line(img, (78, y), (114, y), (150, 130, 90), 1)
    img[230:] = (60, 70, 50)
    cv2.fillPoly(img, [np.array([(0, 230), (70, 230), (66, 236), (0, 238)])], (80, 90, 60))
    if smoke > 0:
        for k in range(6):
            cx = int(100 + k * 14 + 4 * math.sin(t * 2 + k)); cy = int(80 - k % 2 * 8 - (t * 6) % 10)
            mm = np.zeros((CH, CW), np.uint8); cv2.circle(mm, (cx, cy), 12, 1, -1)
            mm = (mm > 0) & (BAY < 0.6 * smoke)
            img[mm] = (img[mm] * 0.3 + np.array((90, 86, 90)) * 0.7).astype(np.uint8)


def soldier(img, x, yb, rifle=True, medic=False, ph=0.0, h=26):
    figure(img, x, yb, h, (80, 96, 60), None, arms='none', legs=(70, 80, 50), ph=ph)
    k = h / 40; hy = int(yb - h + 5 * k)
    cv2.ellipse(img, (x, hy - 1), (int(6 * k) + 1, int(4 * k) + 1), 0, 180, 360, (70, 86, 50), -1)   # miğfer
    if rifle:
        cv2.line(img, (x + 3, yb - int(18 * k)), (x + 10, yb - int(30 * k)), (60, 40, 30), 2)
    if medic:
        cv2.rectangle(img, (x - int(7 * k), hy + int(8 * k)), (x - int(4 * k), hy + int(12 * k)), WHITE, -1)      # beyaz kol bandı
        cv2.rectangle(img, (x + int(4 * k), yb - int(20 * k)), (x + int(9 * k), yb - int(14 * k)), (150, 130, 90), -1)   # sıhhiye çantası


def s_doss(t):
    img = np.zeros((CH, CW, 3), np.uint8)
    if t < ALONE:                                                                         # silahsız sıhhiyeci
        ridge_bg(img, t)
        for k in range(6):
            soldier(img, 10 + k * 12 + int((t - DOSS) * 4), 232, True, ph=t * 10 + k)
        soldier(img, 50, 236, rifle=False, medic=True, h=40)
        rng = np.random.default_rng(int(t * 4))
        cx = int(rng.uniform(90, 170))
        if int(t * 4) % 3 == 0:
            cv2.circle(img, (cx, 84), 8, (255, 180, 80), -1); glow(img, cx, 84, 26, (255, 200, 130), 0.4)
        u = t - DOSS
        if 0.6 < u < 0.75:
            flash(img, CREAM, 0.3)
        return img
    count = 0
    if t < ROPE:                                                                          # herkes çekildi, o kaldı
        ridge_bg(img, t, 1.0)
        soldier(img, 120, 92, rifle=False, medic=True, h=26)
        for k in range(4):                                                                # aşağıya inen askerler
            soldier(img, 20 + k * 10 - int((t - ALONE) * 14), 232, True, ph=t * 12 + k, h=18)
        u = t - ALONE
        if u < 0.15:
            flash(img, (255, 200, 130), 0.45 * (1 - u / 0.15))
        img = np.roll(img, shake(t, ALONE, 0.4, 4), 1)
        return img
    ridge_bg(img, t, 0.5)                                                                 # ipe bağlayıp tek tek indirme
    u = t - ROPE
    soldier(img, 118, 92, rifle=False, medic=True, h=28)
    cv2.line(img, (112, 78), (104, 96), (150, 130, 90), 1)
    cyc = (u * 0.9) % 1.0
    ry = int(100 + cyc * 120)
    cv2.line(img, (110, 82), (104, ry), (220, 200, 150), 1)                               # ip
    cv2.rectangle(img, (98, ry), (110, ry + 5), (80, 96, 60), -1); cv2.circle(img, (96, ry + 2), 2, SKIN, -1)   # yaralı
    cv2.rectangle(img, (101, ry + 1), (104, ry + 4), WHITE, -1)
    count = min(75, int(1 + (u / (ALL - ROPE)) ** 1.6 * 74)) if t < ALL else 75
    for k in range(min(12, count)):                                                       # aşağıda kurtarılanlar
        soldier(img, 6 + k * 6, 232 - (k % 2) * 3, rifle=False, h=14)
    if t >= ALL:
        rays(img, 118, 76, t, 16, 14, 26)
        glow(img, 118, 80, 30, GOLD, 0.35)
    press_text(img, str(count), 40, 70 if t < D_ST else 110, 18, GOLD if count == 75 else CREAM)
    if t >= D_ST:
        stamp(img, t, D_ST)
    return img


# ================================================================= 4) SİMO HÄYHÄ (Kış Savaşı 1939-40)
def snow_bg(img, t, night=False):
    stops = [(14, 20, 40), (30, 44, 80), (70, 90, 130), (150, 170, 200)] if not night else [(8, 10, 24), (16, 22, 46), (30, 40, 70), (60, 74, 110)]
    vgrad(img, stops, 0, 210)
    for k in range(12):                                                                   # karlı çam ağaçları
        tx = 6 + k * 16 + (k % 2) * 4; ty = 150 + (k % 3) * 10
        for j in range(3):
            w = 12 - j * 3
            cv2.fillPoly(img, [np.array([(tx - w, ty + 24 - j * 10), (tx + w, ty + 24 - j * 10), (tx, ty + 8 - j * 10)])], (30, 60, 56))
            cv2.line(img, (tx - w + 2, ty + 22 - j * 10), (tx, ty + 10 - j * 10), (220, 230, 240), 1)
    img[200:] = (220, 228, 238)
    rng = np.random.default_rng(9)
    for _ in range(60):
        img[int(rng.uniform(202, CH)), int(rng.uniform(0, CW))] = (190, 200, 220)


def snowfall(img, t, n=70):
    rng = np.random.default_rng(2)
    for _ in range(n):
        x0, y0, sp = rng.uniform(0, CW), rng.uniform(0, CH), rng.uniform(14, 30)
        x = int((x0 + 6 * math.sin(t + y0)) % CW); y = int((y0 + t * sp) % CH)
        img[y, x] = (240, 244, 250)


def simo_bust(img, x, y, t):
    """Yakın plan: beyaz kamuflaj başlığı, atkı, sadece gözler görünüyor (soğuk, sakin)."""
    W1, W2, W3 = (236, 240, 246), (200, 208, 222), (160, 170, 190)
    cv2.ellipse(img, (x, y + 50), (60, 24), 0, 180, 360, W2, -1); cv2.rectangle(img, (x - 60, y + 50), (x + 60, CH), W2, -1)
    cv2.rectangle(img, (x + 14, y + 50), (x + 60, CH), W3, -1)
    cv2.ellipse(img, (x, y), (30, 36), 0, 0, 360, W1, -1)                                 # başlık
    cv2.ellipse(img, (x + 12, y + 2), (18, 32), 0, -70, 90, W2, -1)
    cv2.rectangle(img, (x - 20, y - 8), (x + 20, y + 8), (222, 170, 128), -1)             # göz bandı (ten)
    cv2.rectangle(img, (x - 26, y + 8), (x + 26, y + 30), W1, -1)                         # atkı
    cv2.rectangle(img, (x + 6, y + 8), (x + 26, y + 30), W2, -1)
    for k in range(4):
        cv2.line(img, (x - 24, y + 12 + k * 5), (x + 24, y + 12 + k * 5), W3, 1)
    cv2.line(img, (x - 15, y - 5), (x - 5, y - 4), (120, 100, 80), 2); cv2.line(img, (x + 5, y - 4), (x + 15, y - 5), (120, 100, 80), 2)
    for sx in (-10, 10):                                                                  # buz mavisi gözler
        cv2.ellipse(img, (x + sx, y + 1), (4, 2), 0, 0, 360, WHITE, -1)
        cv2.circle(img, (x + sx, y + 1), 2, (80, 150, 220), -1); img[y + 1, x + sx] = (10, 20, 40)
    for k in range(5):                                                                    # kirpiklerde kırağı
        img[y - 3, x - 14 + k * 7] = (250, 252, 255)
    cv2.line(img, (x + 34, y + 70), (x + 78, y + 30), (90, 70, 50), 4)                    # omuzda tüfek
    cv2.line(img, (x + 60, y + 46), (x + 86, y + 22), (60, 60, 70), 2)


def s_simo(t):
    img = np.zeros((CH, CW, 3), np.uint8)
    if t < ARMY:                                                                          # karda hayalet: sadece gözler
        snow_bg(img, t, night=True)
        cv2.ellipse(img, (90, 204), (26, 8), 0, 180, 360, (234, 238, 246), -1)           # kar yığını
        u = t - SIMO
        if u > 0.6:
            cv2.rectangle(img, (80, 195), (100, 201), (222, 170, 128), -1)
            for sx in (-5, 5):
                cv2.rectangle(img, (90 + sx - 2, 197), (90 + sx + 2, 199), (80, 150, 220), -1)
            glow(img, 90, 198, 20, (120, 180, 240), 0.4)
        cv2.line(img, (100, 202), (128, 198), (60, 60, 70), 1)
        snowfall(img, t)
        press_text(img, "-40°", 90, 70, 18, (200, 230, 255))
        return img
    if t < GHOST:                                                                         # dev ordu ve tanklar
        snow_bg(img, t)
        u = t - ARMY
        for k in range(30):
            row = k % 3; x = int(CW - u * 10 + (k // 3) * 12 - 120 + row * 4); y = 210 + row * 10
            if -6 < x < CW + 6:
                figure(img, x, y, 18, (70, 70, 80), 'cap', legs=(50, 50, 60), ph=t * 10 + k)
        for k in range(2):
            tx = int(CW - u * 8 + k * 50 - 80); ty = 194
            cv2.rectangle(img, (tx - 14, ty), (tx + 14, ty + 8), (60, 70, 60), -1); cv2.rectangle(img, (tx - 6, ty - 6), (tx + 6, ty), (60, 70, 60), -1)
            cv2.line(img, (tx - 6, ty - 4), (tx - 20, ty - 5), (50, 56, 50), 2)
            cv2.rectangle(img, (tx - 15, ty + 8), (tx + 15, ty + 11), (30, 30, 34), -1)
        cv2.ellipse(img, (40, 222), (16, 6), 0, 180, 360, (236, 240, 246), -1)            # önde gizli Simo
        cv2.line(img, (46, 220), (66, 214), (60, 60, 70), 1)
        snowfall(img, t)
        img = np.roll(img, shake(t, ARMY + 0.3, 0.4, 3), 1)
        return img
    vgrad(img, [(10, 16, 36), (24, 40, 76), (60, 90, 140), (120, 160, 210)], 0, CH)       # "Beyaz Ölüm" yakın plan
    rays(img, 90, 130, t, 20, 64, 90, (200, 230, 255), 2)
    glow(img, 90, 130, 90, (160, 210, 255), 0.25)
    simo_bust(img, 90, 140, t)
    snowfall(img, t, 90)
    u = t - GHOST
    if u < 0.15:
        flash(img, (230, 240, 255), 0.55 * (1 - u / 0.15))
    if t >= S_ST:
        stamp(img, t, S_ST)
    return img


# ================================================================= SON KART
_THUMBS = {}


def _thumbs():
    if not _THUMBS:
        spec = [(s_naim, 4.6, (0, 40, 180, 280)), (s_alp, 18.0, (10, 40, 170, 280)),
                (s_doss, 28.0, (60, 40, 180, 280)), (s_simo, 35.5, (10, 50, 170, 290))]
        for k, (fn, tt, (x0, y0, x1, y1)) in enumerate(spec):
            _THUMBS[k] = cv2.resize(fn(tt)[y0:y1, x0:x1], (76, 96), interpolation=cv2.INTER_AREA)
    return _THUMBS


def s_end(t):
    img = new(NIGHT + [(100, 60, 120), (220, 110, 120)], 230); stars(img, t, 200)
    img[230:] = (20, 16, 40)
    th = _thumbs()
    rng = np.random.default_rng(int(t * 8))
    for i, (dx, dy) in enumerate([(9, 8), (95, 8), (9, 110), (95, 110)]):
        if t - END - i * 0.12 > 0:
            glow(img, dx + 38, dy + 48, 60, GOLD, 0.25 + 0.12 * math.sin(t * 5 + i))
            cv2.rectangle(img, (dx - 3, dy - 3), (dx + 78, dy + 98), (120, 70, 20), -1)
            cv2.rectangle(img, (dx - 2, dy - 2), (dx + 77, dy + 97), GOLD, -1)
            cv2.line(img, (dx - 2, dy - 2), (dx + 77, dy - 2), (255, 250, 200), 1)
            img[dy:dy + 96, dx:dx + 76] = th[i]
            sh = int((t * 60 + i * 40) % 220) - 60
            for k in range(6):
                for y in range(dy, dy + 96):
                    xx = dx + sh + k + (y - dy) // 3
                    if dx <= xx < dx + 76:
                        img[y, xx] = np.minimum(255, img[y, xx].astype(int) + 40)
            for (cx, cy) in ((dx - 2, dy - 2), (dx + 77, dy - 2), (dx - 2, dy + 97), (dx + 77, dy + 97)):
                cv2.rectangle(img, (cx - 2, cy - 2), (cx + 2, cy + 2), (255, 250, 200), -1)
            cv2.rectangle(img, (dx + 2, dy + 2), (dx + 14, dy + 14), (20, 16, 40), -1)
            cv2.rectangle(img, (dx + 2, dy + 2), (dx + 14, dy + 14), GOLD, 1)
            press_text(img, str(i + 1), dx + 8, dy + 8, 8, GOLD)
    for _ in range(14):
        x, y = int(rng.uniform(4, 176)), int(rng.uniform(14, 246))
        img[y, x] = (255, 240, 170)
    return img


def frame_at(t):
    if t < ALP:
        img = s_naim(t)
    elif t < DOSS:
        img = s_alp(t)
    elif t < SIMO:
        img = s_doss(t)
    elif t < END:
        img = s_simo(t)
    else:
        img = s_end(t)
    img = pal8(img)
    fr = np.ascontiguousarray(cv2.resize(img, (1080, 1920), interpolation=cv2.INTER_NEAREST))
    if t > SIG_T - 0.3:
        k = min(1.0, (t - SIG_T + 0.3) / 0.6); yy = np.arange(1920)[:, None, None]
        fr[:] = (fr * (1 - 0.55 * k * np.clip((yy - 1250) / 300, 0, 1))).astype(np.uint8)
    captions(fr, t, CAPS)
    signature(fr, t, SIG_T)
    return fr
