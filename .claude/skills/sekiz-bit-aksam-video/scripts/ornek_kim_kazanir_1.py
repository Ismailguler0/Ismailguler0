"""EŞİK – Sence Kim Kazanır? #1: Fatih Sultan Mehmet vs Büyük İskender. 8-bit ring, seslendirmesiz (Aura Farming 1:14.5, kullanıcı ekler).
Sonuç verilmez: 4 round, her round'da iki tarafın gerçek bir başarısı; son round berabere, karar izleyicinin (yorum yemi).
Fatih tasviri saygılı: sakin, dimdik, beyaz kavuk, sakal."""
import math, sys, importlib.util
import numpy as np, cv2
sys.path.insert(0, '/home/user/Ismailguler0/.claude/skills/sekiz-bit-aksam-video/scripts')
_sp = importlib.util.spec_from_file_location('aura2m', '/home/user/esik-araclar/aura/aura2.py')
B = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(B)
A = B.A
from pix8 import signature, captions
from ymotor import CW, CH, BAY, pal8, glow, press_text, vgrad, flash, shake
new, stars, beat = A.new, A.stars, A.beat

DUR, FPS, SIG_T = 41.5, 30, 39.3
INTRO2, R1, R1B = 1.0, 3.99, 6.18
R2, R2A, R2B, R2C = 10.53, 12.7, 14.88, 17.06
R3, R3A, R3B, R3C = 19.23, 22.4, 25.0, 27.4
R4, R4A, R4B, END = 30.12, 32.3, 34.47, 38.8
MUSIC = dict(style='yok')
CY1, CY2 = A.CY1, A.CY2
CAPS = [(0.0, END, "Sence [Kim Kazanır]? #1", 230),
        (0.0, INTRO2, "[Fatih] mi, [İskender] mi?", CY1),
        (INTRO2, R1, "İkisi de [genç yaşta] dünyayı değiştirdi", CY1),
        (R1, R1B, "Round 1: [İlk büyük fetih]", CY1),
        (R1B, R2, "Fatih [21] yaşında: [İstanbul]", CY1),
        (R1B + 0.6, R2, "İskender [25] yaşında: [Babil]", CY2),
        (R2, R2A, "Round 2: [Efsane hamle]", CY1),
        (R2A, R2B, "Fatih gemileri [karadan] yürüttü", CY1),
        (R2B, R2C, "Anlatılır ki İskender düğümü [kılıçla] kesti", CY1),
        (R2C, R3, "[Berabere!]", CY1),
        (R3, R3A, "Round 3: [Tarihe etkisi]", CY1),
        (R3A, R3B, "İskender [Hindistan]'a kadar ulaştı", CY1),
        (R3B, R3C, "Fatih bir [çağı] kapattı", CY1),
        (R3C, R4, "Skor yine [eşit]...", CY1),
        (R4, R4A, "Son round: [AURA]", CY1),
        (R4A, R4B, "İkisi de [+1000]...", CY1),
        (R4B, END, "Karar [senin]!", CY1),
        (END + 0.3, DUR, "Sence [kim kazanır]?", 1312),
        (END + 0.7, DUR, "[FATİH] mi [İSKENDER] mi? Yaz", 1398)]
SFX = [(0.0, 'whoosh'), (0.0, 'bell'), (INTRO2, 'boom'), (INTRO2 + 0.05, 'glare'), (R1, 'bell'), (R1 + 0.05, 'boom'), (R1B, 'crash'), (R1B + 0.6, 'crash'),
       (R2, 'bell'), (R2 + 0.05, 'boom'), (R2A, 'rumble'), (R2B, 'crash'), (R2C, 'boom'), (R2C + 0.05, 'sparkle'),
       (R3, 'bell'), (R3 + 0.05, 'boom'), (R3A, 'whoosh'), (R3B, 'chime'), (R3C, 'boom'),
       (R4, 'bell'), (R4 + 0.05, 'boom'), (R4A, 'rumble'), (R4B, 'farboom'), (R4B + 0.05, 'sparkle'),
       (END, 'whoosh'), (SIG_T + 0.05, 'chime')]

SKIN, GOLD, CREAM, RED, OUT = A.SKIN, A.GOLD, A.CREAM, A.RED, A.OUT
NIGHT = A.NIGHT
WHITE = (246, 242, 232)
LCOL, RCOL = (200, 40, 50), (50, 90, 190)                                                 # kırmızı köşe (Fatih), mavi köşe (İskender)


def arena(img, t):
    vgrad(img, [(8, 8, 18), (16, 14, 34), (28, 22, 54), (40, 30, 66)], 0, 200)
    for sx, col in ((45, LCOL), (135, RCOL)):                                             # iki köşeye renkli spot
        mm = np.zeros((CH, CW), np.uint8)
        cv2.fillPoly(mm, [np.array([(sx - 5, 0), (sx + 5, 0), (sx + 40, 210), (sx - 40, 210)])], 1)
        mm = (mm > 0) & (BAY < 0.25)
        img[mm] = (img[mm] * 0.55 + np.array(col) * 0.45).astype(np.uint8)
    rng = np.random.default_rng(int(t * 8))
    for _ in range(10):                                                                   # seyirci flaşları
        fx, fy = int(rng.uniform(2, CW - 2)), int(rng.uniform(150, 196))
        img[fy, fx] = (255, 255, 255)
    img[200:] = (24, 20, 36)
    cv2.fillPoly(img, [np.array([(4, 214), (176, 214), (168, 196), (12, 196)])], (210, 200, 180))   # ring zemini
    cv2.fillPoly(img, [np.array([(4, 214), (176, 214), (176, 222), (4, 222)])], (40, 40, 60))
    for (px, col) in ((10, LCOL), (170, RCOL)):
        cv2.rectangle(img, (px - 2, 160), (px + 2, 214), col, -1)


def ropes(img):
    for y, c in ((176, (230, 230, 230)), (186, LCOL), (196, (230, 230, 230))):
        cv2.line(img, (10, y), (170, y), c, 1)


def fatih_bust(img, x, y, t, s=1.0):
    """Saygılı Fatih: büyük beyaz kavuk + kırmızı tepe, kısa kara sakal, sakin bakış, kırmızı-altın kaftan."""
    def P(v): return int(v * s)
    SK, SKD = (222, 170, 128), (186, 128, 92)
    bob = int(1 * math.sin(t * 3))
    y += bob
    cv2.ellipse(img, (x, y + P(40)), (P(34), P(16)), 0, 180, 360, (170, 30, 40), -1); cv2.rectangle(img, (x - P(34), y + P(40)), (x + P(34), y + P(70)), (170, 30, 40), -1)
    cv2.rectangle(img, (x + P(8), y + P(40)), (x + P(34), y + P(70)), (130, 20, 30), -1)
    cv2.fillPoly(img, [np.array([(x - P(8), y + P(26)), (x + P(8), y + P(26)), (x + P(3), y + P(70)), (x - P(3), y + P(70))])], GOLD)   # altın yaka
    cv2.rectangle(img, (x - P(6), y + P(14)), (x + P(6), y + P(28)), SKD, -1)
    cv2.ellipse(img, (x, y), (P(14), P(17)), 0, 0, 360, SK, -1)
    cv2.ellipse(img, (x + P(5), y + P(1)), (P(9), P(15)), 0, -60, 90, SKD, -1)
    cv2.ellipse(img, (x, y + P(10)), (P(12), P(10)), 0, 0, 180, (34, 24, 20), -1)          # kara sakal
    cv2.line(img, (x - P(5), y + P(8)), (x + P(5), y + P(8)), (34, 24, 20), max(1, P(2)))   # bıyık
    cv2.line(img, (x - P(3), y + P(12)), (x + P(3), y + P(12)), (150, 90, 70), 1)
    cv2.line(img, (x - P(9), y - P(3)), (x - P(3), y - P(3)), (34, 24, 20), max(1, P(2))); cv2.line(img, (x + P(3), y - P(3)), (x + P(9), y - P(3)), (34, 24, 20), max(1, P(2)))
    img[y + P(1), x - P(6)] = (20, 16, 30); img[y + P(1), x + P(6)] = (20, 16, 30)
    cv2.line(img, (x, y + P(1)), (x - P(1), y + P(6)), SKD, 1)
    cv2.ellipse(img, (x, y - P(16)), (P(22), P(14)), 0, 0, 360, WHITE, -1)                 # büyük kavuk
    for k in range(4):
        cv2.ellipse(img, (x, y - P(16)), (P(22) - k * P(3), P(14) - k * P(2)), 0, 200, 340, (210, 214, 222), 1)
    cv2.rectangle(img, (x - P(6), y - P(34)), (x + P(6), y - P(24)), (190, 30, 40), -1)   # kırmızı tepe
    cv2.circle(img, (x + P(10), y - P(18)), max(1, P(2)), GOLD, -1)


def iskender_bust(img, x, y, t, s=1.0):
    """Büyük İskender: altın sırma kıvırcık saç, sakalsız genç yüz, tunç zırh, kırmızı pelerin, sorguçlu miğfer elinde değil başta."""
    def P(v): return int(v * s)
    SK, SKD = (230, 180, 140), (196, 140, 104)
    bob = int(1 * math.sin(t * 3 + 1))
    y += bob
    cv2.ellipse(img, (x, y + P(40)), (P(34), P(16)), 0, 180, 360, (40, 70, 160), -1); cv2.rectangle(img, (x - P(34), y + P(40)), (x + P(34), y + P(70)), (40, 70, 160), -1)   # mavi pelerin
    cv2.fillPoly(img, [np.array([(x - P(22), y + P(30)), (x + P(22), y + P(30)), (x + P(18), y + P(70)), (x - P(18), y + P(70))])], (190, 150, 70))   # tunç zırh
    cv2.ellipse(img, (x, y + P(44)), (P(10), P(6)), 0, 0, 360, (220, 180, 90), 1)
    cv2.circle(img, (x, y + P(44)), max(1, P(3)), (240, 210, 120), -1)                    # göğüste güneş
    cv2.rectangle(img, (x - P(6), y + P(14)), (x + P(6), y + P(30)), SKD, -1)
    cv2.ellipse(img, (x, y), (P(13), P(17)), 0, 0, 360, SK, -1)
    cv2.ellipse(img, (x - P(5), y + P(1)), (P(8), P(15)), 0, 90, 240, SKD, -1)
    for k in range(9):                                                                    # kıvırcık altın saç
        a = math.pi + k / 8 * math.pi
        cv2.circle(img, (int(x + math.cos(a) * P(14)), int(y - P(4) + math.sin(a) * P(14))), max(2, P(5)), (250, 200, 60), -1)
        cv2.circle(img, (int(x + math.cos(a) * P(14)) - 1, int(y - P(4) + math.sin(a) * P(14)) - 1), max(1, P(2)), (255, 236, 150), -1)
    cv2.line(img, (x - P(9), y - P(3)), (x - P(3), y - P(2)), (150, 100, 50), max(1, P(2))); cv2.line(img, (x + P(3), y - P(2)), (x + P(9), y - P(3)), (150, 100, 50), max(1, P(2)))
    img[y + P(1), x - P(6)] = (20, 16, 30); img[y + P(1), x + P(6)] = (20, 16, 30)
    cv2.line(img, (x, y + P(1)), (x + P(1), y + P(7)), SKD, 1)
    cv2.line(img, (x - P(4), y + P(11)), (x + P(4), y + P(11)), (170, 100, 80), 1)       # kendinden emin, kapalı ağız


def vs_bolt(img, t, t0):
    u = t - t0
    cx = 90
    pts = np.array([(cx + 6, 100), (cx - 4, 130), (cx + 4, 132), (cx - 6, 166), (cx + 8, 128), (cx, 126), (cx + 8, 100)])
    if u < 0.6 or int(t * 6) % 2 == 0:
        cv2.fillPoly(img, [pts], GOLD); glow(img, cx, 132, 30, GOLD, 0.35)
    press_text(img, "VS", cx, 92, 12, CREAM)


def round_card(img, t, t0, txt):
    u = t - t0
    if u < 0.9:
        y = int(60 - 30 * (1 - min(1.0, u / 0.15)) ** 2)
        press_text(img, txt, 90, y, 14, GOLD)


def bar(img, x, val, col, t):
    """Dikey güç çubuğu (0..1)."""
    cv2.rectangle(img, (x - 4, 104), (x + 4, 144), (30, 26, 40), -1)
    h = int(40 * max(0.0, min(1.0, val)))
    cv2.rectangle(img, (x - 3, 144 - h), (x + 3, 143), col, -1)
    cv2.rectangle(img, (x - 4, 104), (x + 4, 144), (200, 200, 210), 1)


def icon_ships(img, x, y, t):
    for k in range(3):                                                                    # kızaklar üstünde gemi, tepe yamacında
        gx = x - 14 + k * 12 + int((t * 4) % 6); gy = y - k * 4
        cv2.fillPoly(img, [np.array([(gx - 6, gy), (gx + 6, gy), (gx + 4, gy + 4), (gx - 4, gy + 4)])], (120, 76, 50))
        cv2.line(img, (gx, gy), (gx, gy - 9), (90, 60, 40), 1); cv2.fillPoly(img, [np.array([(gx, gy - 9), (gx + 5, gy - 3), (gx, gy - 3)])], WHITE)
    cv2.line(img, (x - 24, y + 6), (x + 22, y - 8), (110, 80, 50), 2)                     # yağlı kızak yolu


def icon_knot(img, x, y, t):
    for k in range(6):
        cv2.ellipse(img, (x - 4 + (k % 3) * 4, y + (k // 3) * 4), (5, 3), k * 30, 0, 360, (190, 150, 90), 1)
    a = min(1.0, (t % 2.0) / 0.4)
    sx = int(x + 18 - a * 36)
    cv2.line(img, (sx, y - 14), (sx - 10, y + 14), (220, 224, 230), 2); cv2.line(img, (sx - 2, y - 14), (sx + 4, y - 18), GOLD, 2)


def icon_walls(img, x, y):
    cv2.rectangle(img, (x - 18, y - 10), (x + 18, y + 6), (170, 150, 120), -1)
    for k in range(-16, 18, 6):
        cv2.rectangle(img, (x + k, y - 14), (x + k + 3, y - 10), (170, 150, 120), -1)
    cv2.ellipse(img, (x, y + 6), (5, 7), 0, 180, 360, (40, 30, 30), -1)
    cv2.circle(img, (x, y - 22), 5, (230, 230, 230), -1); cv2.circle(img, (x + 2, y - 22), 4, (28, 22, 54), -1)   # hilal


def icon_gate(img, x, y):
    cv2.rectangle(img, (x - 16, y - 14), (x + 16, y + 6), (50, 90, 170), -1)
    for k in range(-14, 16, 6):
        cv2.circle(img, (x + k, y - 6), 1, GOLD, -1)
    cv2.ellipse(img, (x, y + 6), (6, 9), 0, 180, 360, (30, 26, 40), -1)


def s_ring(t):
    img = np.zeros((CH, CW, 3), np.uint8); arena(img, t)
    LX, RX, BY = 44, 136, 150
    lv = rv = 0.0
    if t >= R1:
        lv = rv = 0.3
    if t >= R1B:
        lv = 0.6; rv = 0.55 if t < R1B + 0.6 else 0.6
    if t >= R2A: lv = 0.75
    if t >= R2B: rv = 0.75
    if t >= R3A: rv = 0.9
    if t >= R3B: lv = 0.9
    if t >= R4A:
        e = min(1.0, (t - R4A) / 1.5); lv = rv = 0.9 + 0.1 * e
    fatih_bust(img, LX, BY, t, 1.0)
    iskender_bust(img, RX, BY, t, 1.0)
    ropes(img)
    if t < R1 or (R2C <= t < R2C + 1.0) or t >= R4B:
        vs_bolt(img, t, 0.0 if t < R1 else (R2C if t < R4B else R4B))
    for tt, txt in ((R1, "ROUND 1"), (R2, "ROUND 2"), (R3, "ROUND 3"), (R4, "SON ROUND")):
        round_card(img, t, tt, txt)
    if t >= R1:
        bar(img, 8, lv, LCOL, t); bar(img, 172, rv, RCOL, t)
    if R1B <= t < R2:                                                                     # Round 1 ikonları
        icon_walls(img, LX, 84); press_text(img, "21", LX, 64, 12, CREAM)
        if t >= R1B + 0.6:
            icon_gate(img, RX, 84); press_text(img, "25", RX, 64, 12, CREAM)
    if R2A <= t < R2C:
        icon_ships(img, LX, 84, t)
        if t >= R2B:
            icon_knot(img, RX, 82, t)
    if R3A <= t < R3C:
        press_text(img, "HİNDİSTAN", RX, 74, 6, CREAM)
        cv2.arrowedLine(img, (RX - 20, 86), (RX + 20, 86), GOLD, 1, tipLength=0.25)
        if t >= R3B:
            press_text(img, "ÇAĞ", LX, 70, 10, CREAM); press_text(img, "KAPATTI", LX, 84, 6, CREAM)
    if R3C <= t < R4:
        press_text(img, "1 - 1", 90, 74, 14, GOLD)
    if t >= R4A:                                                                          # son round: iki aura
        for x in (LX, RX):
            for j in range(16):
                a = j / 16 * 6.28 + t; r0, r1 = 34, 46 + 6 * math.sin(t * 6 + j)
                cv2.line(img, (int(x + math.cos(a) * r0), int(BY + math.sin(a) * r0)), (int(x + math.cos(a) * r1), int(BY + math.sin(a) * r1)), GOLD, 1)
        press_text(img, "+1000", LX, 70, 10, GOLD); press_text(img, "+1000", RX, 70, 10, GOLD)
    if t >= R4B:
        press_text(img, "?", 90, 74, 20, GOLD)
    for tt in (INTRO2, R1, R2, R2C, R3, R3C, R4, R4B):                                    # vuruşlarda flaş ve sarsıntı
        u = t - tt
        if 0 <= u < 0.12:
            flash(img, CREAM, 0.35 * (1 - u / 0.12))
    sh = sum(shake(t, tt, 0.3, 3) for tt in (INTRO2, R1B, R1B + 0.6, R2C, R3C, R4B))
    return np.roll(img, sh, 1)


def s_end(t):
    img = np.zeros((CH, CW, 3), np.uint8); arena(img, t)
    fatih_bust(img, 42, 140, t, 1.15); iskender_bust(img, 138, 140, t, 1.15)
    ropes(img)
    vs_bolt(img, t, END)
    press_text(img, "SENCE?", 90, 60, 14, GOLD)
    return img


def frame_at(t):
    img = s_ring(t) if t < END else s_end(t)
    img = pal8(img)
    fr = np.ascontiguousarray(cv2.resize(img, (1080, 1920), interpolation=cv2.INTER_NEAREST))
    if t > SIG_T - 0.3:
        k = min(1.0, (t - SIG_T + 0.3) / 0.6); yy = np.arange(1920)[:, None, None]
        fr[:] = (fr * (1 - 0.55 * k * np.clip((yy - 1250) / 300, 0, 1))).astype(np.uint8)
    captions(fr, t, CAPS)
    signature(fr, t, SIG_T)
    return fr
