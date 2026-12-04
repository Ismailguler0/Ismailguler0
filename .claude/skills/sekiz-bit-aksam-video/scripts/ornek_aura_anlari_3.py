"""EŞİK – Tarihin En Aura Anları #3 (yeni dörtlü): Vesna Vulović, Atatürk'ün saati, Hiroo Onoda, Roy Sullivan.
8-bit, seslendirmesiz (Aura Farming 1:14.5, kullanıcı Instagram'dan ekler). İlk karede aksiyon + ters köşe; flaşla açma."""
import math, sys, importlib.util
import numpy as np, cv2
sys.path.insert(0, '/home/user/Ismailguler0/.claude/skills/sekiz-bit-aksam-video/scripts')
_sp = importlib.util.spec_from_file_location('aura2m', '/home/user/esik-araclar/aura/aura2.py')
B = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(B)
A = B.A
from pix8 import signature, captions
from ymotor import CW, CH, BAY, pal8, glow, press_text, vgrad, flash, shake

DUR, FPS, SIG_T = 41.5, 30, 39.3
LIVED, IMPACT, FOUND, RECORD = 1.8, 3.99, 6.18, 8.35
KEMAL, FRONT, HIT, WATCH = 10.53, 12.7, 14.88, 17.06
ONODA, NOIDEA, JUNGLE, YEARS, SURR, O_ST = 19.23, 21.41, 22.4, 25.0, 27.4, 28.5
ROY, AGAIN, SEVEN, R_ST, END = 30.12, 32.3, 34.47, 36.65, 38.8
STRIKES = (30.12, 32.3, 32.84, 33.39, 33.93, 34.47, 35.56)
MUSIC = dict(style='yok')
CY1, CY2 = A.CY1, A.CY2
CAPS = [(-0.2, END, "Tarihin En [Aura] Anları #3", 230),
        (-0.2, LIVED, "[10 km] yüksekten düştü...", CY1),
        (LIVED, IMPACT, "...paraşütsüz. Ve [YAŞADI]!", CY1),
        (IMPACT, FOUND, "[1972]. Uçağı havada [patladı]", CY1),
        (FOUND, RECORD, "Karlı ağaçlara düştü, [kurtuldu]", CY1),
        (RECORD, KEMAL, "Vesna Vulović: [Guinness rekoru]", CY1),
        (KEMAL, FRONT, "[1915]. Çanakkale. Conkbayırı", CY1),
        (FRONT, HIT, "Mustafa Kemal [en önde]...", CY1),
        (HIT, WATCH, "Göğsüne [şarapnel] isabet etti!", CY1),
        (WATCH, ONODA, "Cebindeki [saat] durdurdu!", CY1),
        (ONODA, NOIDEA, "[1945]. Savaş bitti...", CY1),
        (NOIDEA, JUNGLE, "Ama Onoda'nın [haberi yok]", CY1),
        (JUNGLE, YEARS, "Ormanda savaşmaya [devam] ediyor...", CY1),
        (YEARS, SURR, "Tam [29 yıl]!", CY1),
        (SURR, ROY, "Komutanı gelince [teslim oldu]", CY1),
        (ROY, AGAIN, "Roy Sullivan'a [yıldırım] çarptı...", CY1),
        (AGAIN, SEVEN, "Bir daha... [bir daha]...", CY1),
        (SEVEN, R_ST, "Tam [7 kez]!", CY1),
        (R_ST, END, "[7'sinde de] yaşadı", CY1),
        (END, DUR, "Bence en aura [2]'dir.", 1150),
        (END + 0.2, DUR, "Peki sence [hangisi]?", 1240),
        (END + 0.5, DUR, "Bölüm 4 için [takip et]", 1330)]
SFX = ([(0.0, 'wind'), (0.0, 'whoosh'), (LIVED, 'glare'), (IMPACT, 'boom'), (IMPACT, 'crash'), (FOUND, 'chime'), (RECORD, 'boom'), (RECORD + 0.05, 'sparkle'),
        (KEMAL, 'farboom'), (FRONT, 'farboom'), (HIT, 'boom'), (HIT, 'crash'), (WATCH, 'tick'), (WATCH + 0.3, 'tick'), (WATCH + 0.05, 'sparkle'), (WATCH, 'boom'),
        (ONODA, 'whoosh'), (ONODA + 0.3, 'flutter'), (JUNGLE, 'wind'), (YEARS, 'chime'), (O_ST, 'chime')] +
       [(s, 'boom') for s in STRIKES] + [(s, 'crash') for s in STRIKES] + [(R_ST, 'sparkle'), (END, 'whoosh'), (SIG_T + 0.05, 'chime')])

SKIN, SKIN_D, OUT, GOLD, CREAM, RED = A.SKIN, A.SKIN_D, A.OUT, A.GOLD, A.CREAM, A.RED
DUSK, NIGHT = A.DUSK, A.NIGHT
ss, new, stars, figure = A.ss, A.new, A.stars, A.figure
stamp = B.stamp
SNOW, PINE = (230, 246, 250), (30, 100, 60)


def bolt(img, x0, x1, y1, seed, col=(255, 236, 190)):
    rng = np.random.default_rng(seed); pts = [(x0, 0)]
    n = 9
    for k in range(1, n + 1):
        y = int(y1 * k / n); x = int(x0 + (x1 - x0) * k / n + rng.uniform(-10, 10) * (k < n))
        pts.append((x, y))
    cv2.polylines(img, [np.array(pts)], False, col, 2)
    cv2.polylines(img, [np.array(pts)], False, (255, 255, 255), 1)


def pine(img, x, y, s=1.0):
    for k in range(3):
        w = int((10 - k * 3) * s); yy = int(y - k * 7 * s)
        cv2.fillPoly(img, [np.array([(x - w, yy), (x + w, yy), (x, yy - int(10 * s))])], PINE)
    cv2.rectangle(img, (x - 1, y), (x + 1, y + int(4 * s)), (70, 46, 34), -1)


# ================================================================= 1) VESNA VULOVIĆ
def fuselage(img, x, y, ang, s=1.0, t=0.0, smoke=True):
    """Yolcu uçağı (DC-9 tipi, yandan): gövde, kanat, kuyruk, arka motor; arkası kırık, dumanlı."""
    c, sn = math.cos(ang), math.sin(ang)
    def R(px, py): return (int(x + (px * c - py * sn) * s), int(y + (px * sn + py * c) * s))
    def P(pts): return np.array([R(a, b) for a, b in pts])
    WH, BL, GR = (246, 242, 232), (60, 120, 160), (150, 156, 168)
    if smoke:                                                                             # kırık arkadan duman + ateş
        for k in range(7):
            px, py = R(-40 - k * 8, -2 - k * 3)
            cv2.circle(img, (px, py), int((2 + k * 1.4) * s), (100, 106, 118) if k > 1 else (255, 120, 40), -1)
    far = P([(4, 2), (-14, 2), (-26, 16), (-18, 16)])                                     # uzak kanat
    cv2.fillPoly(img, [far], GR); cv2.polylines(img, [far], True, OUT, 1)
    body = P([(-36, -8), (24, -8), (34, -5), (40, 0), (34, 5), (24, 7), (-36, 7), (-38, 3), (-34, 0), (-39, -3)])
    cv2.fillPoly(img, [body], WH); cv2.polylines(img, [body], True, OUT, 1)
    cv2.line(img, R(-34, 2), R(36, 2), BL, max(1, int(2 * s)))                            # şerit
    nose = P([(30, -6), (36, -4), (34, -2), (29, -3)])                                    # kokpit camı
    cv2.fillPoly(img, [nose], (20, 16, 40))
    for k in range(9):
        p = R(-26 + k * 6, -3); cv2.rectangle(img, (p[0] - 1, p[1] - 1), (p[0], p[1]), BL, -1)
    p = R(-8, -3); cv2.circle(img, p, max(1, int(1.4 * s)), SKIN, -1)                     # pencerede Vesna
    fin = P([(-30, -8), (-36, -26), (-28, -26), (-20, -8)])                               # dikey kuyruk
    cv2.fillPoly(img, [fin], BL); cv2.polylines(img, [fin], True, OUT, 1)
    hst = P([(-34, -25), (-44, -28), (-24, -27)])                                          # T-kuyruk
    cv2.fillPoly(img, [hst], BL)
    eng = P([(-30, -11), (-16, -11), (-16, -6), (-30, -6)])                               # arka motor
    cv2.fillPoly(img, [eng], GR); cv2.polylines(img, [eng], True, OUT, 1)
    wing = P([(8, 4), (-6, 4), (-22, 20), (-12, 20)])                                     # yakın kanat
    cv2.fillPoly(img, [wing], (210, 214, 222)); cv2.polylines(img, [wing], True, OUT, 1)
    for k in range(4):                                                                    # kırık, yırtık arka uç
        cv2.line(img, R(-36, -6 + k * 4), R(-41 - (k % 2) * 3, -5 + k * 4), (60, 64, 76), 1)


def s_vesna(t):
    if t < IMPACT:
        img = new([(60, 120, 160), (120, 180, 210), (250, 150, 110), (255, 200, 130)], CH)
        for k in range(10):                                                                # yukarı kayan bulutlar = düşüş hissi
            y = int((k * 47 - t * 160) % (CH + 60)) - 30; x = (k * 61) % CW
            cv2.ellipse(img, (x, y), (26 + k % 3 * 8, 6), 0, 0, 360, (246, 242, 232), -1)
        for k in range(14):                                                                # hız çizgileri
            x = (k * 13 + 5) % CW; y = int((k * 37 - t * 400) % CH)
            cv2.line(img, (x, y), (x, y + 10), (230, 246, 250), 1)
        gy = int(CH + 40 - max(0.0, t - 2.6) / (IMPACT - 2.6) * 150) if t > 2.6 else CH + 40
        if gy < CH:                                                                        # yaklaşan karlı dağ
            cv2.fillPoly(img, [np.array([(0, gy + 30), (60, gy), (120, gy + 20), (CW, gy - 10), (CW, CH), (0, CH)])], SNOW)
            for k in range(9):
                pine(img, 10 + k * 20, gy + 30 + (k % 3) * 6, 1.2)
        fy = 140 + int(6 * math.sin(t * 3))
        fuselage(img, 92, fy, 0.25 * math.sin(t * 1.7) + 0.35 + t * 0.12, 1.6, t)
        h = max(0, int(10160 * (1 - t / IMPACT)))
        press_text(img, f"{h} M", 90, 70, 16, RED if h < 3000 else CREAM)
        return img
    img = new([(60, 120, 160), (150, 156, 168), (210, 214, 222)], 200)                     # çarpma sonrası
    img[200:] = SNOW
    cv2.fillPoly(img, [np.array([(0, 210), (70, 170), (130, 196), (CW, 160), (CW, 220), (0, 220)])], (210, 214, 222))
    for k in range(10):
        pine(img, 6 + k * 19, 214 + (k % 2) * 8, 1.4)
    u = t - IMPACT
    if t < RECORD:
        fuselage(img, 100, 222, 0.35, 1.2, t, smoke=False)
        if u < 0.8:
            for k in range(20):                                                            # kar patlaması
                a = k / 20 * 3.14; r = u * 70
                px, py = int(100 + math.cos(a) * r), int(222 - math.sin(a) * r * 0.8 + 30 * u * u)
                if 0 <= px < CW and 0 <= py < CH: cv2.circle(img, (px, py), 2, SNOW, -1)
        if u < 0.12:
            flash(img, SNOW, 0.6)
        if t >= FOUND:
            figure(img, 60, 236, 30, (150, 26, 30), 'cap', arms='down')                     # kurtarıcı
            glow(img, 100, 216, 24, (255, 200, 130), 0.3)
        img = np.roll(img, shake(t, IMPACT, 0.5, 6), 1)
        return img
    cv2.circle(img, (140, 120), 14, (255, 214, 140), -1); glow(img, 140, 120, 40, (255, 200, 130), 0.3)
    figure(img, 90, 240, 44, (60, 120, 160), None, arms='down', legs=(44, 40, 60))         # Vesna ayakta
    cv2.ellipse(img, (90, 204), (7, 6), 0, 180, 360, (110, 70, 50), -1)
    cv2.rectangle(img, (83, 204), (86, 214), (110, 70, 50), -1); cv2.rectangle(img, (94, 204), (97, 214), (110, 70, 50), -1)
    press_text(img, "10160 M", 90, 150, 12, CREAM)
    stamp(img, t, RECORD)
    return img


# ================================================================= 2) ATATÜRK'ÜN SAATİ
def kemal(img, x, yb, t, hurt=False, H=66):
    figure(img, x, yb, H, (120, 130, 70), None, must=True, arms='none', legs=(80, 88, 50))
    k = H / 40; hy = int(yb - H + 5 * k); q = k / 1.25
    cv2.rectangle(img, (int(x - 7 * q), int(hy - 17 * q)), (int(x + 7 * q), int(hy - 4 * q)), (150, 146, 140), -1)   # kalpak
    for j in range(5):
        img[int(hy - 16 * q) + j * 3, int(x - 6 * q):int(x + 7 * q):2] = (110, 106, 100)
    cv2.line(img, (int(x + 9 * q), int(hy + 11 * q)), (int(x + 10 * q), int(hy + 22 * q)), (120, 130, 70), 4)  # dürbün elinde
    cv2.rectangle(img, (int(x + 7 * q), int(hy + 22 * q)), (int(x + 13 * q), int(hy + 26 * q)), (40, 28, 24), -1)
    cv2.line(img, (int(x - 9 * q), int(hy + 11 * q)), (int(x - 11 * q), int(hy + 27 * q)), (120, 130, 70), 4)
    if hurt:
        cv2.circle(img, (int(x - 4 * q), int(hy + 18 * q)), 3, GOLD, -1)


def front_bg(img, t):
    vgrad(img, [(40, 28, 24), (110, 70, 50), (200, 140, 104), (250, 150, 110)], 0, 200)
    for k in range(6):                                                                     # duman (noktalı, yarı saydam)
        x = (k * 37 + int(t * 6)) % (CW + 40) - 20; y = 130 + (k % 3) * 18
        m = np.zeros((CH, CW), np.uint8); cv2.ellipse(m, (x, y), (22 + k % 3 * 6, 9 + k % 2 * 3), 0, 0, 360, 1, -1)
        m = (m > 0) & (BAY < 0.45)
        img[m] = (img[m] * 0.5 + np.array((150, 140, 130)) * 0.5).astype(np.uint8)
    cv2.fillPoly(img, [np.array([(0, 200), (CW, 180), (CW, CH), (0, CH)])], (110, 74, 52))
    for k in range(4):                                                                     # siper
        y = 214 + k * 22
        cv2.line(img, (0, y), (CW, y - 8), (70, 46, 34), 3)
    for k in range(5):
        figure(img, 14 + k * 16, 246, 22, (120, 130, 70), 'kabalak', legs=(80, 88, 50))


def watch_closeup(img, t):
    img[:] = 0; vgrad(img, [(40, 28, 24), (110, 70, 50)], 0, CH)
    cx, cy = 90, 140
    glow(img, cx, cy, 80, GOLD, 0.25)
    cv2.circle(img, (cx, cy), 44, (200, 160, 80), -1); cv2.circle(img, (cx, cy), 44, OUT, 1)
    cv2.circle(img, (cx, cy), 36, (246, 242, 232), -1)
    cv2.rectangle(img, (cx - 4, cy - 54), (cx + 4, cy - 44), (200, 160, 80), -1)
    for k in range(12):
        a = k / 12 * 6.28
        cv2.line(img, (int(cx + math.cos(a) * 30), int(cy + math.sin(a) * 30)), (int(cx + math.cos(a) * 34), int(cy + math.sin(a) * 34)), OUT, 1)
    cv2.line(img, (cx, cy), (cx + 14, cy - 18), OUT, 2); cv2.line(img, (cx, cy), (cx - 22, cy + 6), OUT, 1)   # durmuş akrep/yelkovan
    for a in range(0, 360, 40):                                                            # çatlak
        r = math.radians(a + 15); cv2.line(img, (cx + 12, cy + 10), (int(cx + 12 + math.cos(r) * 18), int(cy + 10 + math.sin(r) * 18)), (100, 106, 118), 1)
    cv2.fillPoly(img, [np.array([(cx + 8, cy + 6), (cx + 18, cy + 4), (cx + 16, cy + 16), (cx + 9, cy + 15)])], (60, 64, 76))   # şarapnel
    press_text(img, "10.08.1915", 90, 220, 8, CREAM)


def s_kemal(t):
    img = np.zeros((CH, CW, 3), np.uint8)
    if t >= WATCH:
        watch_closeup(img, t)
        if t - WATCH < 0.12:
            flash(img, CREAM, 0.4)
        stamp(img, t, WATCH)
        return img
    front_bg(img, t)
    kemal(img, 112, 222, t, hurt=t >= HIT)
    for k in range(3):                                                                     # uzak patlamalar
        if (t * 1.2 + k * 0.6) % 2.0 < 0.12:
            cv2.circle(img, (30 + k * 50, 176), 6, (255, 120, 40), -1)
    if t >= HIT:
        u = t - HIT
        if u < 0.6:
            r = int(6 + u * 50); cv2.circle(img, (160, 116), r, (255, 120, 40), -1); cv2.circle(img, (160, 116), max(1, r - 8), CREAM, -1)
        if u < 0.15:
            flash(img, CREAM, 0.55 * (1 - u / 0.15))
        img = np.roll(img, shake(t, HIT, 0.5, 6), 1)
    return img


# ================================================================= 3) HIROO ONODA
def jungle(img, t):
    vgrad(img, [(20, 50, 40), (30, 100, 60), (60, 150, 80), (120, 160, 90)], 0, 220)
    for k in range(7):                                                                     # palmiyeler
        x = k * 30 + 6; h = 80 + (k % 3) * 20
        cv2.line(img, (x, 240), (x + 6, 240 - h), (70, 46, 34), 3)
        for j in range(5):
            a = -2.6 + j * 0.55 + 0.1 * math.sin(t + k)
            cv2.line(img, (x + 6, 240 - h), (int(x + 6 + math.cos(a) * 22), int(240 - h + math.sin(a) * 12 + 8)), (30, 100, 60), 3)
    img[236:] = (40, 46, 34)
    for k in range(12):
        x = (k * 17) % CW; cv2.ellipse(img, (x, 238), (12, 6), 0, 180, 360, (30, 80, 50), -1)


def onoda(img, x, yb, t, salute=False):
    figure(img, x, yb, 44, (90, 96, 60), 'cap', must=False, arms='none', legs=(70, 74, 50), ph=t * 4)
    k = 44 / 40; hy = int(yb - 44 + 5 * k)
    if salute:
        cv2.line(img, (x + 7, hy + 8), (x + 6, hy - 2), (90, 96, 60), 3)
    else:
        cv2.line(img, (x - 10, hy + 22), (x + 12, hy + 2), (40, 28, 24), 2)                # tüfek
        cv2.line(img, (x - 7, hy + 9), (x - 6, hy + 18), (90, 96, 60), 3)
    for j in range(3):                                                                     # yırtık üniforma
        img[hy + 12 + j * 4, x - 4 + j * 3] = (60, 64, 40)


def s_onoda(t):
    img = np.zeros((CH, CW, 3), np.uint8); jungle(img, t)
    if t < JUNGLE:
        for k in range(10):                                                                # bildiriler düşüyor
            x = int((k * 23 + 10 * math.sin(t * 2 + k)) % CW); y = int((k * 31 + (t - ONODA) * 50) % 240)
            cv2.rectangle(img, (x, y), (x + 6, y + 4), (246, 242, 232), -1)
        if t < NOIDEA:
            press_text(img, "SAVAŞ BİTTİ", 90, 70, 10, CREAM)
        onoda(img, 120, 240, t)
        if t >= NOIDEA:
            press_text(img, "?", 120, 170, 14, CREAM)
        return img
    if t < SURR:
        x = int(40 + ((t - JUNGLE) * 18) % 110)
        onoda(img, x, 240, t)
        year = 1945 + int(min(29, (t - JUNGLE) / (YEARS - JUNGLE) * 29))
        press_text(img, str(year), 90, 70, 16, GOLD if year >= 1974 else CREAM)
        if t >= YEARS:
            press_text(img, "29 YIL", 90, 100, 10, CREAM)
        return img
    onoda(img, 70, 240, t, salute=True)                                                    # teslim
    figure(img, 120, 240, 40, (60, 64, 76), 'cap', arms='down', legs=(44, 40, 60))
    press_text(img, "1974", 90, 70, 16, GOLD)
    if t >= O_ST:
        stamp(img, t, O_ST, col=CREAM, y=110)
    return img


# ================================================================= 4) ROY SULLIVAN
def s_roy(t):
    img = new([(10, 8, 20), (20, 16, 40), (36, 28, 66), (60, 64, 76)], 220)
    for k in range(5):
        cv2.ellipse(img, (int((k * 50 + t * 5) % 240) - 30, 40 + k * 14), (40, 8), 0, 0, 360, (44, 40, 60), -1)
    img[220:] = (40, 46, 34)
    for k in range(9):
        cv2.line(img, (k * 22, 236), (k * 22 + 4, 226), (60, 88, 50), 1)
    x, yb = 90, 240
    figure(img, x, yb, 46, (120, 130, 70), None, arms='down', legs=(80, 88, 50))
    k = 46 / 40; hy = int(yb - 46 + 5 * k)
    cv2.ellipse(img, (x, hy - 4), (12, 3), 0, 0, 360, (110, 70, 50), -1)                  # korucu şapkası
    cv2.rectangle(img, (x - 5, hy - 10), (x + 5, hy - 4), (110, 70, 50), -1)
    n = sum(1 for s in STRIKES if t >= s)
    for s in STRIKES:
        u = t - s
        if 0 <= u < 0.16:
            bolt(img, 70 + (int(s * 10) % 40), x, hy - 10, int(s * 100))
            flash(img, (230, 246, 250), 0.5 * (1 - u / 0.16))
    if n:
        for j in range(min(n, 4)):                                                         # şapkadan duman
            sy = int(hy - 14 - ((t * 20 + j * 6) % 24)); cv2.circle(img, (x + j * 2 - 3, sy), 2 + j % 2, (100, 106, 118), -1)
        press_text(img, str(n), 90, 80, 32, RED if n < 7 else GOLD)
    img = np.roll(img, sum(shake(t, s, 0.25, 4) for s in STRIKES), 1)
    if t >= R_ST:
        stamp(img, t, R_ST, y=130)
    return img


# ================================================================= SON
def s_end(t):
    img = new(NIGHT + [(100, 60, 120), (220, 110, 120)], 230); stars(img, t, 200)
    img[230:] = (20, 16, 40)
    press_text(img, "SENCE?", 90, 40, 12, GOLD)
    for i, (txt, col) in enumerate((("1 VESNA", CREAM), ("2 ATATÜRK", GOLD), ("3 ONODA", CREAM), ("4 SULLIVAN", CREAM))):
        if t - END > i * 0.12:
            press_text(img, txt, 90, 80 + i * 22, 9, col)
    return img


def frame_at(t):
    if t < KEMAL:
        img = s_vesna(t)
    elif t < ONODA:
        img = s_kemal(t)
    elif t < ROY:
        img = s_onoda(t)
    elif t < END:
        img = s_roy(t)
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
