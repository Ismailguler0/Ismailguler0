"""EŞİK – Tarihin En Aura Anları #2. 8-bit, seslendirmesiz (Aura Farming 1:14.5–1:56, uygulamada eklenir).
Bölüm 1 verisine göre: ilk olay 0.3 sn'de, son kart 2.7 sn, sonda 'takip et' çağrısı, tartışmalı soru."""
import math, sys, importlib.util
import numpy as np, cv2
sys.path.insert(0, '/home/user/Ismailguler0/.claude/skills/sekiz-bit-aksam-video/scripts')
_sp = importlib.util.spec_from_file_location('aura1', '/home/user/esik-araclar/aura/aura.py')
A = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(A)
from pix8 import signature, captions
from ymotor import CW, CH, BAY, pal8, glow, press_text, vgrad, flash, shake

DUR, FPS, SIG_T = 41.5, 30, 39.3
BOMB1, ALIVE, DROP, BOMB2, OLD = 0.3, 1.8, 3.99, 6.18, 8.35
JACK, GUNS, SWORD, J_ST = 10.53, 12.7, 14.88, 17.06
WALL, ARROWS, CLIMB, FLAG, LAST, H_ST = 19.23, 21.41, 22.4, 25.0, 27.4, 28.5
PREV, FLEET, ATTACK, B_ST, END = 30.12, 32.3, 34.47, 36.65, 38.8
MUSIC = dict(style='yok')
CY1, CY2 = A.CY1, A.CY2
CAPS = [(0.0, END, "Tarihin En [Aura] Anları #2", 230),
        (0.0, ALIVE, "[1945]. Hiroşima. [ATOM BOMBASI]!", CY1),
        (ALIVE, DROP, "Yamaguchi 3 km ötede... [sağ kalıyor]", CY1),
        (DROP, BOMB2, "Yaralı halde [evine] dönüyor...", CY1),
        (BOMB2, OLD, "Evi... [NAGASAKİ]!", CY1),
        (BOMB2 + 0.6, OLD, "İkinci bomba [3 gün sonra]", CY2),
        (OLD, JACK, "Yine kurtuluyor. [93 yaşına] kadar yaşıyor", CY1),
        (JACK, GUNS, "[2. Dünya Savaşı]. Jack Churchill", CY1),
        (GUNS, SWORD, "Herkesin elinde [tüfek]...", CY1),
        (SWORD, J_ST, "O ise [KILIÇ], ok-yay ve [GAYDA] ile!", CY1),
        (J_ST, WALL, "Kılıcıyla [42 esir] alıyor", CY1),
        (WALL, ARROWS, "[1453]. İstanbul surları", CY1),
        (ARROWS, CLIMB, "Oklar [yağıyor]...", CY1),
        (CLIMB, FLAG, "Ulubatlı Hasan [sancağı] kapıyor", CY1),
        (FLAG, LAST, "...ve surlara [dikiyor]", CY1),
        (LAST, PREV, "[Son nefesine] kadar", CY1),
        (PREV, FLEET, "[1538]. Preveze. [122] gemi...", CY1),
        (FLEET, ATTACK, "Karşısında [300] gemi!", CY1),
        (ATTACK, B_ST, "Barbaros [SALDIRIYOR]!", CY1),
        (B_ST, END, "Ve [kazanıyor]. Akdeniz artık Osmanlı'nın", CY1),
        (END, DUR, "Bence en aura [3]'tür.", 1150),
        (END + 0.2, DUR, "Peki sence [hangisi]?", 1240),
        (END + 0.5, DUR, "Bölüm 3 için [takip et]", 1330)]
SFX = [(0.0, 'whoosh'), (BOMB1, 'boom'), (BOMB1, 'rumble'), (DROP, 'glare'), (BOMB2, 'boom'), (BOMB2 + 0.05, 'rumble'), (OLD, 'boom'), (OLD + 0.05, 'sparkle'),
       (JACK, 'whoosh'), (JACK + 0.2, 'wind'), (GUNS, 'crash'), (SWORD, 'boom'), (SWORD + 0.1, 'glare'), (J_ST, 'boom'), (J_ST + 0.05, 'sparkle'),
       (WALL, 'whoosh'), (ARROWS, 'whoosh'), (CLIMB, 'bell'), (FLAG, 'chime'), (H_ST, 'chime'), (PREV, 'boom'), (PREV, 'crash'),
       (FLEET, 'rumble'), (ATTACK, 'boom'), (ATTACK + 0.4, 'farboom'), (B_ST, 'boom'), (B_ST + 0.05, 'sparkle'), (END, 'whoosh'), (SIG_T + 0.05, 'chime')]

SKIN, SKIN_D, OUT, GOLD, CREAM, RED = A.SKIN, A.SKIN_D, A.OUT, A.GOLD, A.CREAM, A.RED
DUSK, NIGHT = A.DUSK, A.NIGHT
ss, new, stars, sea, figure, galley = A.ss, A.new, A.stars, A.sea, A.figure, A.galley
BEAT0, BEAT = 3.99, 0.5442


def beat(t):
    if t < BEAT0 or 22.4 <= t < 30.12 or t >= END:
        return 0.0
    return math.exp(-(((t - BEAT0) % BEAT) / BEAT) * 6)


def stamp(img, t, t0, txt="AURA +1000", y=72, col=GOLD):
    u = t - t0
    if u < 0:
        return
    bt = beat(t)
    y = int(y - 3 * bt - (24 * (1 - u / 0.18) ** 2 if u < 0.18 else 0))
    glow(img, 90, y, 70 + int(14 * bt), GOLD, 0.22 + 0.18 * bt)
    rng = np.random.default_rng(int(t * 10))
    for _ in range(14):
        a = rng.uniform(0, 6.28); r = rng.uniform(30, 80)
        px, py = int(90 + math.cos(a) * r), int(y + math.sin(a) * r * 0.5)
        if 0 <= px < CW and 0 <= py < CH:
            img[py, px] = CREAM
    if u < 0.12:
        flash(img, CREAM, 0.35 * (1 - u / 0.12))
    press_text(img, txt, 90 + shake(t, t0, 0.3, 3), y, 16, col)


def man_up(img, x, yb, h, coat, hat=None, must=False, skin=SKIN, legs=None):
    """Kolları havada (teslim) adam."""
    figure(img, x, yb, h, coat, hat, must, arms='none', skin=skin, legs=legs)
    k = h / 40; hy = int(yb - h + 5 * k)
    for sx in (-1, 1):
        cv2.line(img, (int(x + sx * 6 * k), hy + int(6 * k)), (int(x + sx * 9 * k), hy - int(5 * k)), coat, max(1, int(2 * k)))
        cv2.circle(img, (int(x + sx * 9 * k), hy - int(6 * k)), max(1, int(1.2 * k)), skin, -1)


def mushroom(img, cx, base, u, s=1.0):
    """Mantar bulutu, u: 0..1 büyüme."""
    e = ss(u)
    h = int(110 * s * e); r = int(10 + 34 * s * e)
    cv2.rectangle(img, (cx - int(8 * s * e) - 2, base - h), (cx + int(8 * s * e) + 2, base), (150, 156, 168), -1)
    cv2.ellipse(img, (cx, base - h), (r, int(r * 0.6)), 0, 0, 360, (255, 120, 40), -1)
    cv2.ellipse(img, (cx, base - h - 4), (int(r * 0.8), int(r * 0.45)), 0, 0, 360, (250, 150, 110), -1)
    cv2.ellipse(img, (cx, base - h - 8), (int(r * 0.5), int(r * 0.28)), 0, 0, 360, (255, 200, 130), -1)
    cv2.ellipse(img, (cx, base), (int(r * 1.2), 8), 0, 0, 360, (150, 156, 168), -1)


def jp_city(img, base, t, burnt=0.0):
    rng = np.random.default_rng(4)
    x = -6
    while x < CW:
        w = int(rng.uniform(14, 26)); h = int(rng.uniform(10, 22))
        col = (44, 40, 60) if burnt < 0.5 else (40, 28, 24)
        cv2.rectangle(img, (x, base - h), (x + w, base), col, -1)
        cv2.fillPoly(img, [np.array([(x - 3, base - h), (x + w + 3, base - h), (x + w // 2, base - h - 7)])], (20, 16, 40))
        if burnt < 0.5 and rng.random() < 0.6:
            img[base - h // 2, x + w // 2] = (255, 200, 130)
        x += w + int(rng.uniform(1, 6))
    px = 140                                                                            # pagoda
    for k in range(3):
        w = 18 - k * 5; y = base - 18 - k * 12
        cv2.rectangle(img, (px - w // 2 + 3, y), (px + w // 2 - 3, y + 12), (44, 40, 60), -1)
        cv2.fillPoly(img, [np.array([(px - w // 2 - 4, y), (px + w // 2 + 4, y), (px, y - 6)])], (20, 16, 40))


# ================================================================= 1) YAMAGUCHI
def s_yama(t):
    if t < DROP:
        img = new(DUSK, 200); stars(img, t, 40)
        jp_city(img, 200, t, 1.0 if t > BOMB1 + 0.4 else 0)
        img[200:] = (40, 28, 24)
        if t >= BOMB1:
            u = (t - BOMB1) / 1.6
            mushroom(img, 70, 200, min(1.0, u))
        figure(img, 132, 236, 30 + (0 if t < ALIVE else 0), (60, 64, 76), 'cap', arms='down', ph=t * 6)
        if t >= ALIVE:                                                                  # sağ kalan: etrafında parıltı
            glow(img, 132, 220, 26, CREAM, 0.25)
        if BOMB1 <= t < BOMB1 + 0.25:
            flash(img, (246, 242, 232), 0.95 * (1 - (t - BOMB1) / 0.25))
        img = np.roll(img, shake(t, BOMB1, 0.6, 5), 1)
        return img
    if t < BOMB2:                                                                       # trenle eve dönüş
        img = new(DUSK, 210); stars(img, t, 30)
        for k in range(5):
            hx = int((k * 60 - (t - DROP) * 20) % 260) - 40
            cv2.ellipse(img, (hx, 210), (50, 26), 0, 180, 360, (60, 42, 96), -1)
        img[205:] = (40, 46, 34)
        cv2.line(img, (0, 236), (CW, 236), (100, 106, 118), 1)
        for x in range(-((int((t - DROP) * 120)) % 10), CW, 10):
            cv2.line(img, (x, 237), (x + 4, 237), (70, 46, 34), 1)
        tx = 20
        for c in range(3):
            x0 = tx + c * 46
            cv2.rectangle(img, (x0, 210), (x0 + 42, 232), (60, 30, 30) if c else (20, 16, 40), -1)
            cv2.rectangle(img, (x0, 210), (x0 + 42, 232), OUT, 1)
            for w in range(3):
                cv2.rectangle(img, (x0 + 5 + w * 12, 214), (x0 + 12 + w * 12, 220), (255, 200, 130), -1)
            for wx in (x0 + 8, x0 + 34):
                cv2.circle(img, (wx, 234), 3, (20, 16, 40), -1)
        cv2.rectangle(img, (tx + 2, 198), (tx + 8, 210), (20, 16, 40), -1)
        for k in range(5):
            sx = int(tx + 5 - k * 9 - ((t * 20) % 9)); sy = 192 - k * 5
            cv2.circle(img, (sx, sy), 3 + k, (150, 156, 168), -1)
        press_text(img, "NAGASAKİ", 90, 110, 10, CREAM)
        cv2.line(img, (40, 124), (140, 124), CREAM, 1)
        return img
    if t < OLD:                                                                         # ikinci bomba
        img = new(DUSK, 200)
        jp_city(img, 200, t, 1.0 if t > BOMB2 + 0.4 else 0)
        img[200:] = (40, 28, 24)
        u = (t - BOMB2) / 1.6
        mushroom(img, 110, 200, min(1.0, u), 1.1)
        figure(img, 40, 236, 30, (60, 64, 76), 'cap')
        if BOMB2 <= t < BOMB2 + 0.3:
            flash(img, (246, 242, 232), 0.95 * (1 - (t - BOMB2) / 0.3))
        img = np.roll(img, shake(t, BOMB2, 0.7, 6), 1)
        return img
    img = new(DUSK + [(250, 150, 110)], 200); stars(img, t, 30)                          # 93 yaş
    cv2.circle(img, (130, 170), 16, (255, 200, 130), -1); glow(img, 130, 170, 50, (255, 200, 130), 0.3)
    jp_city(img, 200, t)
    img[200:] = (60, 88, 50)
    figure(img, 90, 238, 40, (150, 26, 30), None, must=False, arms='down', skin=SKIN, legs=(44, 40, 60))
    cv2.line(img, (100, 222), (104, 238), (110, 70, 50), 2)                              # baston
    cv2.ellipse(img, (90, 201), (5, 2), 0, 180, 360, (210, 214, 222), -1)               # beyaz saç
    press_text(img, "93", 150, 120, 16, CREAM)
    stamp(img, t, OLD)
    return img


# ================================================================= 2) JACK CHURCHILL
def bagpipe(img, x, y):
    cv2.ellipse(img, (x, y), (5, 4), 20, 0, 360, (150, 26, 30), -1)
    for k in range(3):
        cv2.line(img, (x - 2 + k * 2, y - 2), (x - 6 + k * 4, y - 14), (40, 28, 24), 1)


def s_jack(t):
    img = new(DUSK, 170); stars(img, t, 30)
    cv2.circle(img, (40, 158), 12, (255, 200, 130), -1); glow(img, 40, 158, 40, (255, 200, 130), 0.3)
    sea(img, 170, t)
    cv2.fillPoly(img, [np.array([(0, 230), (CW, 214), (CW, CH), (0, CH)])], (200, 166, 106))    # kumsal
    if t < SWORD:
        bx = int(30 + (t - JACK) * 8)
        cv2.fillPoly(img, [np.array([(bx - 30, 196), (bx + 40, 196), (bx + 34, 210), (bx - 24, 210)])], (80, 84, 92))
        for k in range(5):                                                                 # askerler (tüfekli)
            x = int(bx - 18 + k * 12)
            figure(img, x, 198, 22, (120, 130, 70), 'cap', legs=(80, 88, 50))
            cv2.line(img, (x + 4, 186), (x + 9, 176), (40, 28, 24), 1)
        if t >= GUNS:
            for k in range(3):
                if (int(t * 8) + k) % 3 == 0:
                    img[176 - k, int(bx - 9 + k * 24)] = CREAM
        if t >= GUNS:
            x = int(bx + 50)                                                              # Jack öne çıkıyor
            figure(img, x, 214, 34, (120, 130, 70), 'cap', must=True, legs=(150, 26, 30))
            press_text(img, "?", x, 160, 12, CREAM)
        return img
    u = t - SWORD
    x = 90; yb = 236 - int(14 * math.sin(min(1.0, u / 0.5) * math.pi)) if u < 0.5 else 236
    if t < J_ST:
        figure(img, x, yb, 50, (120, 130, 70), 'cap', must=True, arms='none', legs=(150, 26, 30))
        k = 50 / 40; hy = int(yb - 50 + 5 * k)
        cv2.line(img, (x + 7, hy + 8), (x + 14, hy - 6), (120, 130, 70), 3)               # kılıçlı kol
        cv2.line(img, (x + 14, hy - 6), (x + 22, hy - 38), (230, 246, 250), 2)            # kılıç
        cv2.line(img, (x + 10, hy - 4), (x + 18, hy - 8), GOLD, 2)
        cv2.line(img, (x - 7, hy + 8), (x - 14, hy + 14), (120, 130, 70), 3)
        cv2.ellipse(img, (x - 18, hy + 12), (8, 2), -40, 0, 360, (110, 70, 50), -1)       # yay
        cv2.ellipse(img, (x - 20, hy + 6), (2, 14), 10, 270, 450, (110, 70, 50), 1)
        bagpipe(img, x - 4, hy + 20)
        for k in range(8):                                                                # kum sıçraması
            a = k * 0.8; r = u * 40
            if u < 0.6:
                px, py = int(x + math.cos(a) * r), int(yb - abs(math.sin(a)) * r * 0.5)
                if 0 <= px < CW and 0 <= py < CH: img[py, px] = (230, 200, 140)
        if u < 0.18:
            flash(img, CREAM, 0.6 * (1 - u / 0.18))
        img = np.roll(img, shake(t, SWORD, 0.4, 5), 1)
        return img
    figure(img, 34, 236, 44, (120, 130, 70), 'cap', must=True, legs=(150, 26, 30))        # esirler
    cv2.line(img, (42, 196), (50, 166), (230, 246, 250), 2)
    for k in range(7):
        x = 64 + k * 17; yb = 230 - k * 3
        man_up(img, x, yb, 30 - k, (100, 106, 118), 'cap', legs=(60, 64, 76))
    press_text(img, "42", 150, 120, 16, CREAM)
    stamp(img, t, J_ST)
    return img


# ================================================================= 3) ULUBATLI HASAN
def walls(img, t):
    img[:] = 0; vgrad(img, [(10, 8, 20), (36, 28, 66), (100, 60, 120), (220, 110, 120), (250, 150, 110)], 0, 260)
    stars(img, t, 80)
    cv2.rectangle(img, (60, 110), (CW, CH), (110, 106, 100), -1)                         # sur
    for y in range(110, CH, 8):
        off = 0 if (y // 8) % 2 else 6
        for x in range(60 + off, CW, 12):
            cv2.rectangle(img, (x, y), (x + 11, y + 7), (100, 106, 118), 1)
    for x in range(60, CW, 14):
        cv2.rectangle(img, (x, 100), (x + 8, 110), (110, 106, 100), -1)
    cv2.rectangle(img, (134, 84), (174, 110), (100, 106, 118), -1)                        # kule
    for x in range(134, 176, 10):
        cv2.rectangle(img, (x, 76), (x + 6, 84), (100, 106, 118), -1)
    img[250:, :60] = (40, 28, 24)


def arrows(img, t, n=10, dens=1.0):
    for k in range(n):
        p = (t * 1.6 + k * 0.37) % 1.0
        x0, y0 = 170 - p * 160, 40 + p * 200 + k * 7 % 30
        cv2.line(img, (int(x0), int(y0)), (int(x0 + 8), int(y0 - 6)), (230, 246, 250), 1)
        img[int(min(CH - 1, y0)), int(max(0, min(CW - 1, x0)))] = (40, 28, 24)


def flagpole(img, x, y, t, s=1.0):
    cv2.line(img, (x, y), (x, int(y - 40 * s)), (110, 70, 50), 2)
    pts = []
    for i in range(9):
        fx = x + i * 3 * s; fy = y - 40 * s + 2 * math.sin(t * 8 - i * 0.8)
        pts.append((int(fx), int(fy)))
    poly = pts + [(int(px), int(py + 16 * s)) for px, py in reversed(pts)]
    cv2.fillPoly(img, [np.array(poly)], RED)
    cx, cy = int(x + 10 * s), int(y - 32 * s + 2 * math.sin(t * 8 - 3))
    cv2.circle(img, (cx, cy), int(4 * s), (246, 242, 232), -1); cv2.circle(img, (cx + int(2 * s), cy), int(3 * s), RED, -1)


def s_hasan(t):
    img = np.zeros((CH, CW, 3), np.uint8); walls(img, t)
    cv2.line(img, (40, 262), (64, 102), (150, 96, 70), 2); cv2.line(img, (52, 264), (76, 104), (150, 96, 70), 2)  # merdiven
    for k in range(10):
        a = k / 10
        cv2.line(img, (int(40 + 24 * a), int(262 - 160 * a)), (int(52 + 24 * a), int(264 - 160 * a)), (150, 96, 70), 1)
    if t < CLIMB:
        for k in range(6):
            figure(img, 10 + k * 8, 280, 22, (150, 26, 30), 'fez')
        arrows(img, t, 6 if t < ARROWS else 14)
        return img
    if t < FLAG:
        e = ss((t - CLIMB) / (FLAG - CLIMB))
        x = int(46 + 24 * e); y = int(262 - 158 * e)
        arrows(img, t, 12)
        figure(img, x, y, 30, (150, 26, 30), 'fez', must=True, ph=t * 10)
        flagpole(img, x + 6, y - 20, t, 0.8)
        return img
    flagpole(img, 96, 102, t, 1.4)                                                        # sancak dikildi
    k = 0.5 + 0.5 * math.sin(t * 3)
    figure(img, 84, 102, 30, (150, 26, 30), 'fez', must=True)
    if t < LAST:
        glow(img, 105, 70, 50, GOLD, 0.2 + 0.1 * k)
        arrows(img, t, 8)
    else:
        glow(img, 105, 70, 60, CREAM, 0.25)
        for j in range(16):
            a = j / 16 * 6.28 + t * 0.4
            px, py = int(105 + math.cos(a) * 56), int(70 + math.sin(a) * 26)
            if 0 <= px < CW and 0 <= py < CH and (j + int(t * 6)) % 2: img[py, px] = CREAM
    if t >= H_ST:
        stamp(img, t, H_ST, col=CREAM, y=150)
    return img


# ================================================================= 4) BARBAROS
def s_prev(t):
    img = new([(60, 26, 50), (130, 44, 60), (220, 90, 70), (250, 150, 90)], 140)
    cv2.circle(img, (90, 132), 14, (255, 214, 140), -1); glow(img, 90, 132, 50, (255, 200, 130), 0.3)
    sea(img, 140, t, (60, 90, 120), (20, 30, 54), (255, 200, 130))
    u = t - PREV
    nE = 8 if t < FLEET else 16
    for k in range(nE):                                                                   # Haçlı donanması (sağ, kalabalık)
        row = k % 4; x = 110 + (k // 4) * 18 + row * 6; y = 160 + row * 22
        sunk = t >= B_ST and k % 3 == 0
        tilt = 0.4 if sunk else 0
        galley(img, x, y + (6 if sunk else 0), 0.35, (210, 214, 222), (60, 120, 160), t * 2 + k, tilt)
        if sunk:
            cv2.circle(img, (x, y - 8), 4 + int(2 * math.sin(t * 10 + k)), (255, 120, 40), -1)
            glow(img, x, y - 8, 12, (255, 200, 130), 0.4)
    for k in range(4 if t < ATTACK else 4):                                               # Osmanlı (sol, az)
        row = k % 4; x = 30 + row * 4 + (int((t - ATTACK) * 10) if t >= ATTACK else 0); y = 166 + row * 24
        galley(img, x, y, 0.45, (246, 242, 232), RED, t * 3 + k)
        if t >= ATTACK and (int(t * 6) + k) % 4 == 0:
            cv2.circle(img, (x + 16, y - 2), 3, CREAM, -1)
            for j in range(3):
                cv2.circle(img, (x + 22 + j * 5, y - 4 - j * 2), 2 + j, (150, 156, 168), -1)
    if t < FLEET:
        press_text(img, "122", 40, 120, 12, CREAM)
    else:
        press_text(img, "122", 40, 120, 12, CREAM); press_text(img, "300", 140, 120, 12, (226, 52, 44) if t < B_ST else (150, 156, 168))
    if t >= PREV and u < 0.15:
        flash(img, CREAM, 0.5 * (1 - u / 0.15))
    img = np.roll(img, shake(t, ATTACK, 0.4, 4), 1)
    if t >= B_ST:
        stamp(img, t, B_ST)
    return img


# ================================================================= SON (kısa)
def s_end(t):
    img = new(NIGHT + [(100, 60, 120), (220, 110, 120)], 230); stars(img, t, 200)
    img[230:] = (20, 16, 40)
    press_text(img, "SENCE?", 90, 40, 12, GOLD)
    for i, (txt, col) in enumerate((("1 YAMAGUCHİ", CREAM), ("2 JACK", CREAM), ("3 HASAN", GOLD), ("4 BARBAROS", CREAM))):
        if t - END > i * 0.12:
            press_text(img, txt, 90, 80 + i * 22, 9, col)
    return img


def frame_at(t):
    if t < JACK:
        img = s_yama(t)
    elif t < WALL:
        img = s_jack(t)
    elif t < PREV:
        img = s_hasan(t)
    elif t < END:
        img = s_prev(t)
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
