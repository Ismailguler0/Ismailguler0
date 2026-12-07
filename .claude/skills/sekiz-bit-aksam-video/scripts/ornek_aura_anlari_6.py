"""EŞİK – Tarihin En Aura Anları #6. 8-bit, seslendirmesiz (Aura Farming 1:14.5, kullanıcı Instagram'dan ekler).
Dörtlü: Selahaddin Eyyubi (açılış, Kerak 1183) / IV. Baldwin (16. sn kancası, Montgisard 1177) / IV. Murad (1623-1638) / Adrian Carton de Wiart ("öldürülemeyen asker").
Merdiven: kale dövülüyor → tek kuleye dokunmuyor → kulede düşmanın düğünü → gelinin annesi yemek yolluyor → "O kuleyi vurmayın!" (+1000)."""
import math, sys, importlib.util
import numpy as np, cv2
sys.path.insert(0, '/home/user/Ismailguler0/.claude/skills/sekiz-bit-aksam-video/scripts')
_sp = importlib.util.spec_from_file_location('aura2m', '/home/user/esik-araclar/aura/aura2.py')
B = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(B)
A = B.A
from pix8 import signature, captions
from ymotor import CW, CH, BAY, set_palette, pal8, glow, press_text, vgrad, flash, shake
new, stars, figure, ss = A.new, A.stars, A.figure, A.ss
A_PAL = [
    (10, 8, 20), (20, 16, 40), (36, 28, 66), (60, 42, 96), (100, 60, 120), (160, 80, 130), (220, 110, 120), (250, 150, 110),
    (255, 200, 130), (255, 236, 190), (12, 30, 54), (18, 50, 84), (30, 78, 118), (60, 120, 160), (120, 180, 210), (230, 246, 250),
    (236, 188, 150), (200, 140, 104), (150, 96, 70), (110, 70, 50), (70, 46, 34), (40, 28, 24),
    (60, 64, 76), (100, 106, 118), (150, 156, 168), (210, 214, 222), (246, 242, 232),
    (226, 52, 44), (150, 26, 30), (90, 16, 26), (255, 120, 40), (255, 214, 60), (120, 130, 70), (80, 88, 50), (44, 40, 60)]
set_palette(A_PAL + [(46, 118, 74), (30, 84, 54), (84, 156, 100), (222, 214, 198), (176, 166, 150), (220, 164, 124), (190, 130, 40)])
flagpole = B.flagpole
import os as _os


def stamp(*a, **k):
    if not _os.environ.get('KAPAK'):                     # kapakta sahne içi "AURA +1000" yazısı çizilmez
        B.stamp(*a, **k)

DUR, FPS, SIG_T = 41.8, 30, 39.6
TWIST, DROP, FEAST, ORDER = 1.0, 3.99, 6.18, 8.35
BAL, KING, SECRET, REVEAL, CHARGE = 10.53, 12.7, 14.88, 15.95, 17.06
NENE, BRO, CRADLE, VOW, RUN, N_ST = 19.23, 21.41, 22.4, 25.0, 27.4, 28.5
PIL, CAUGHT, INSIDE, ESCAPE, END = 30.12, 32.3, 34.47, 36.65, 38.8
MUSIC = dict(style='yok')
CY1, CY2 = A.CY1, A.CY2
CAPS = [(0.0, END, "Tarihin En [Aura] Anları #6", 230),
        (0.0, TWIST, "[1183]. Selahaddin kaleyi [taşa] tutuyor...", CY1),
        (TWIST, DROP, "...ama [TEK bir kuleye] dokunmuyor!", CY1),
        (DROP, FEAST, "Çünkü o kulede [düğün] var!", CY1),
        (DROP + 0.6, FEAST, "Hem de [düşmanının] düğünü", CY2),
        (FEAST, ORDER, "Damadın annesi ona [yemek] yolluyor", CY1),
        (ORDER, BAL, "Selahaddin: \"O kuleyi [vurmayın]!\"", CY1),
        (BAL, KING, "[1177]. Dev bir ordu [Kudüs]'e yürüyor", CY1),
        (KING, SECRET, "Karşısında [16 yaşında] bir kral...", CY1),
        (SECRET, REVEAL, "...ve kralın bir [sırrı] var", CY1),
        (REVEAL, CHARGE, "[Cüzzam]! Ellerini bile [hissetmiyor]", CY1),
        (CHARGE, NENE, "Yine de [en önde] saldırıyor ve [kazanıyor]!", CY1),
        (NENE, BRO, "Anlatılır ki [dev bir İranlı] meydan okudu", CY1),
        (BRO, CRADLE, "\"En [cesurunuz] çıksın!\"", CY1),
        (CRADLE, VOW, "Saflardan biri [çıktı]... ama asker [değildi]", CY1),
        (VOW, RUN, "Bu [PADİŞAH]'tı! [IV. Murad]!", CY1),
        (RUN, N_ST, "[Tek] kılıç darbesiyle...", CY1),
        (N_ST, PIL, "...devi yıktı, [Bağdat]'ı aldı!", CY1),
        (PIL, CAUGHT, "Yüzünden vuruldu, [gözünü] kaybetti...", CY1),
        (CAUGHT, INSIDE, "Doktor kesmedi... parmaklarını [kendi kopardı]!", CY1),
        (INSIDE, ESCAPE, "Uçağı denize düştü, [yüzerek] kıyıya çıktı", CY1),
        (ESCAPE, END, "[62 yaşında] esir kampından [kaçtı]!", CY1),
        (END + 0.1, DUR, "Bunu tarih seven [arkadaşına] gönder", 150),
        (END + 0.3, DUR, "Bence en [AURA] [2] sence [hangisi]?", 1312),
        (END + 0.6, DUR, "Bölüm 7 için [takip et]", 1398)]
SFX = [(0.0, 'whoosh'), (0.15, 'crash'), (0.7, 'crash'), (TWIST, 'boom'), (TWIST + 0.05, 'glare'), (2.2, 'crash'),
       (DROP, 'boom'), (DROP + 0.05, 'sparkle'), (FEAST, 'whoosh'), (FEAST + 0.4, 'chime'),
       (ORDER, 'boom'), (ORDER + 0.05, 'sparkle'),
       (BAL, 'farboom'), (BAL + 0.2, 'rumble'), (KING, 'whoosh'), (KING + 0.1, 'wind'), (SECRET, 'rumble'),
       (REVEAL, 'boom'), (REVEAL + 0.05, 'glare'), (CHARGE, 'boom'), (CHARGE + 0.1, 'crash'), (CHARGE + 0.35, 'sparkle'),
       (NENE, 'farboom'), (NENE + 0.3, 'rumble'), (BRO, 'boom'), (BRO + 0.05, 'crash'), (CRADLE, 'wind'),
       (VOW, 'boom'), (VOW + 0.05, 'glare'), (RUN, 'whoosh'), (RUN + 0.3, 'boom'), (RUN + 0.32, 'glare'), (N_ST, 'boom'), (N_ST + 0.05, 'sparkle'),
       (PIL, 'boom'), (PIL + 0.05, 'glare'), (CAUGHT, 'whoosh'), (CAUGHT + 0.9, 'boom'), (CAUGHT + 0.95, 'glare'),
       (INSIDE, 'crash'), (INSIDE + 0.3, 'wind'), (ESCAPE, 'boom'), (ESCAPE + 0.05, 'sparkle'),
       (END, 'whoosh'), (SIG_T + 0.05, 'chime')]

SKIN, GOLD, CREAM, RED, OUT = A.SKIN, A.GOLD, A.CREAM, A.RED, A.OUT
NIGHT = A.NIGHT
WHITE = (246, 242, 232)
STONE, STONED, STONEL = (176, 128, 100), (120, 80, 72), (226, 170, 120)


def zoom(img, cx, cy, z):
    cw, ch = int(CW / z), int(CH / z)
    x0 = int(min(max(0, cx - cw // 2), CW - cw)); y0 = int(min(max(0, cy - ch // 2), CH - ch))
    return cv2.resize(img[y0:y0 + ch, x0:x0 + cw], (CW, CH), interpolation=cv2.INTER_NEAREST)


def rays(img, x, y, t, n=16, r0=30, r1=44, col=GOLD, w=1):
    for j in range(n):
        a = j / n * 6.28 + t * 0.8; rr = r1 + 6 * math.sin(t * 6 + j)
        cv2.line(img, (int(x + math.cos(a) * r0), int(y + math.sin(a) * r0)), (int(x + math.cos(a) * rr), int(y + math.sin(a) * rr)), col, w)


def lit(c, k):
    return tuple(int(min(255, max(0, v * k))) for v in c)


def name_tag(img, txt, y=212, col=GOLD):
    press_text(img, txt, 90, y, 8 if len(txt) > 14 else 10, col)


def blink_in(img, t, t0, col=CREAM, a=0.4, d=0.14):
    u = t - t0
    if 0 <= u < d:
        flash(img, col, a * (1 - u / d))


# ================================================================= 1) SELAHADDİN – KERAK (1183)
TOWERS = [(62, 112, 14), (92, 108, 14), (122, 114, 12)]          # (x, tepe y, genişlik) – dövülen kuleler
WED = (154, 88, 18)                                              # düğün kulesi


def desert_dusk(img, t):
    vgrad(img, [(40, 22, 60), (90, 40, 80), (170, 70, 90), (236, 120, 90), (252, 176, 110)], 0, 170)
    cv2.circle(img, (30, 150), 16, (255, 222, 150), -1); glow(img, 30, 150, 60, (255, 190, 120), 0.35)
    stars(img, t, 50)
    cv2.fillPoly(img, [np.array([(0, 168), (40, 156), (80, 164), (120, 150), (CW, 160), (CW, 200), (0, 200)])], (130, 66, 80))   # uzak tepeler
    img[198:] = (110, 70, 60)
    rng = np.random.default_rng(5)
    for _ in range(90):
        img[int(rng.uniform(200, CH)), int(rng.uniform(0, CW))] = (140, 92, 70)


def tower(img, x, top, w, base, col=STONE, window=None, t=0.0):
    cv2.rectangle(img, (x - w // 2, top), (x + w // 2, base), col, -1)
    cv2.rectangle(img, (x + w // 6, top), (x + w // 2, base), lit(col, 0.72), -1)        # gölge yüzü (ışık soldan)
    cv2.line(img, (x - w // 2, top), (x - w // 2, base), STONEL, 1)
    for k in range(-w // 2, w // 2 + 1, 4):                                              # mazgallar
        cv2.rectangle(img, (x + k, top - 3), (x + k + 1, top), col, -1)
    for yy in range(top + 6, base, 6):
        cv2.line(img, (x - w // 2, yy), (x + w // 2, yy), lit(col, 0.85), 1)
    if window:
        wy = top + 10
        cv2.rectangle(img, (x - 3, wy), (x + 2, wy + 7), window, -1)
        glow(img, x, wy + 3, 26, window, 0.35 + 0.08 * math.sin(t * 9))


def lights_string(img, x0, y0, x1, y1, t, sag=8):
    cols = [(255, 90, 90), (255, 220, 90), (120, 220, 255), (150, 255, 140)]
    for i in range(13):
        u = i / 12; x = int(x0 + (x1 - x0) * u); y = int(y0 + (y1 - y0) * u + sag * math.sin(math.pi * u))
        c = cols[(i + int(t * 4)) % 4]
        img[y, x] = c
        if i % 2 == 0:
            glow(img, x, y, 5, c, 0.4)


def trebuchet(img, x, yb, t, ph=0.0, s=1.0):
    W, WD = (130, 84, 50), (90, 56, 34)
    k = s
    cv2.line(img, (int(x - 12 * k), yb), (int(x), int(yb - 22 * k)), W, 2); cv2.line(img, (int(x + 12 * k), yb), (int(x), int(yb - 22 * k)), W, 2)
    cv2.line(img, (int(x - 14 * k), yb), (int(x + 14 * k), yb), WD, 2)
    cyc = ((t + ph) % 0.55) / 0.55
    ang = -0.6 + 2.4 * ss(min(1.0, cyc / 0.35)) if cyc < 0.35 else 1.8 - 2.4 * ss((cyc - 0.35) / 0.65)
    px, py = x, int(yb - 22 * k)
    ex, ey = px + math.cos(math.pi + ang) * 24 * k, py + math.sin(math.pi + ang) * 24 * k     # uzun kol
    cx, cy = px - math.cos(math.pi + ang) * 8 * k, py - math.sin(math.pi + ang) * 8 * k     # karşı ağırlık
    cv2.line(img, (int(cx), int(cy)), (int(ex), int(ey)), (160, 110, 64), 2)
    cv2.rectangle(img, (int(cx - 4 * k), int(cy)), (int(cx + 4 * k), int(cy + 7 * k)), WD, -1)
    cv2.line(img, (int(ex), int(ey)), (int(ex - 3), int(ey + 6)), (200, 180, 140), 1)


def stones(img, t, z_target=None):
    """Mancınık taşları: her 0.55 sn bir taş, dövülen kulelerden birine; düğün kulesine asla."""
    lx, ly = 28, 170
    for n in range(-3, int(t / 0.55) + 2):
        t0 = n * 0.55; u = (t - t0) / 0.9
        tx, ty, _ = TOWERS[n % 3]; ty += 14
        if 0 <= u < 1:
            x = lx + (tx - lx) * u; y = ly + (ty - ly) * u - 70 * math.sin(math.pi * u)
            cv2.circle(img, (int(x), int(y)), 2, (60, 44, 40), -1); img[int(y) - 1, int(x) - 1] = (150, 120, 100)
            for k in range(1, 4):
                px = lx + (tx - lx) * (u - k * 0.03); py = ly + (ty - ly) * (u - k * 0.03) - 70 * math.sin(math.pi * (u - k * 0.03))
                img[int(py), int(px)] = (220, 170, 120)
        elif 1 <= u < 1.45:                                                             # çarpma: toz + taş parçası
            v = (u - 1) / 0.45
            r = int(3 + 10 * v)
            cv2.circle(img, (tx, ty), r, lit((200, 150, 110), 1 - 0.4 * v), -1)
            cv2.circle(img, (tx - 2, ty - 2), max(1, r - 4), (255, 200, 130), -1)
            rng = np.random.default_rng(n + 7)
            for _ in range(8):
                a = rng.uniform(0, 6.28); d = rng.uniform(6, 16) * v
                px, py = int(tx + math.cos(a) * d), int(ty + math.sin(a) * d + 20 * v * v)
                if 0 <= px < CW and 0 <= py < CH:
                    img[py, px] = (90, 60, 50)


def castle(img, t):
    cv2.fillPoly(img, [np.array([(36, 200), (50, 160), (60, 150), (176, 146), (CW, 150), (CW, 200)])], (150, 92, 76))   # tepe
    cv2.line(img, (50, 160), (60, 150), (210, 140, 100), 1)
    cv2.rectangle(img, (50, 128), (CW, 152), STONE, -1)                                  # sur
    cv2.rectangle(img, (50, 128), (CW, 131), STONEL, -1)
    for x in range(50, CW, 5):
        cv2.rectangle(img, (x, 124), (x + 2, 128), STONE, -1)
    for yy in range(134, 152, 5):
        cv2.line(img, (50, yy), (CW, yy), lit(STONE, 0.86), 1)
    for (x, top, w) in TOWERS:
        tower(img, x, top, w, 150)
        for (dx, dy) in ((-3, 12), (2, 20), (-1, 28)):                                   # hasar izleri
            img[top + dy, x + dx] = STONED; img[top + dy, x + dx + 1] = STONED
    tower(img, WED[0], WED[1], WED[2], 150, (196, 150, 116), (255, 214, 120), t)
    lights_string(img, WED[0] - 9, WED[1] + 4, 128, 126, t)
    lights_string(img, WED[0] + 9, WED[1] + 4, CW - 1, 124, t, 5)
    cv2.line(img, (WED[0], WED[1] - 3), (WED[0], WED[1] - 14), (110, 70, 50), 1)          # bayrak direği + kurdele
    for i in range(4):
        img[WED[1] - 13 + i, WED[0] + 1:WED[0] + 6 + int(2 * math.sin(t * 7 + i))] = (255, 120, 140)


def camp_tents(img, t):
    for (x, y, c) in ((14, 206, (60, 120, 80)), (44, 212, WHITE), (6, 222, WHITE), (70, 224, (60, 120, 80))):
        cv2.fillPoly(img, [np.array([(x - 10, y), (x, y - 12), (x + 10, y)])], c)
        cv2.fillPoly(img, [np.array([(x, y), (x, y - 12), (x + 10, y)])], lit(c, 0.75))
        cv2.line(img, (x, y - 12), (x, y - 16), (90, 60, 40), 1)
        img[y - 17, x:x + 4] = (240, 200, 60)                                             # sarı Eyyubi sancağı


def saladin_full(img, x, yb, h=56):
    """Ayakta Selahaddin (büstle aynı tasarım): katlı beyaz sarık + yeşil kavuk + altın sorguç, şekilli sakal,
    işlemeli yeşil kaftan, beyaz iç entari, altın kemer, belde kılıç. Işık soldan."""
    k = h / 56
    def P(dx, dy):
        return (int(x + dx * k), int(yb - h + dy * k))
    # kaftan (aşağı genişleyen), gölge sağda
    cv2.fillPoly(img, [np.array([P(-9, 15), P(9, 15), P(15, 56), P(-15, 56)])], SG)
    cv2.fillPoly(img, [np.array([P(3, 15), P(9, 15), P(15, 56), P(5, 56)])], SGD)
    cv2.line(img, P(-9, 16), P(-15, 55), SGL, 1)
    cv2.fillPoly(img, [np.array([P(-3, 15), P(3, 15), P(2, 56), P(-2, 56)])], TW)              # iç entari
    cv2.line(img, P(-3, 15), P(-2, 56), GOLD, 1); cv2.line(img, P(3, 15), P(2, 56), GOLD, 1)
    cv2.rectangle(img, P(-9, 30), P(9, 32), GOLD, -1)                                          # altın kemer
    cv2.line(img, P(-8, 32), P(-17, 50), (200, 204, 212), max(1, int(k)))                      # kılıç
    cv2.line(img, P(-9, 33), P(-6, 31), GOLD, 1)
    for sx in (-1, 1):                                                                         # kollar
        cv2.line(img, P(sx * 9, 17), P(sx * 12, 33), SG if sx < 0 else SGD, max(2, int(4 * k)))
        cv2.circle(img, P(sx * 12, 34), max(1, int(2 * k)), SK3, -1)
    # baş
    cv2.ellipse(img, P(0, 8), (int(5 * k), int(6 * k)), 0, 0, 360, SK2, -1)
    cv2.ellipse(img, P(2, 9), (int(3 * k), int(5 * k)), 0, -70, 90, SK3, -1)
    cv2.fillPoly(img, [np.array([P(-5, 8), P(-4, 13), P(0, 17), P(4, 13), P(5, 8), P(2, 11), P(-2, 11)])], BD2)   # sakal
    cv2.fillPoly(img, [np.array([P(0, 17), P(4, 13), P(5, 8), P(2, 11)])], BD1)
    img[P(0, 10)[1], P(-2, 0)[0]:P(3, 0)[0]] = BD1                                             # bıyık
    img[P(0, 6)[1], P(-2, 0)[0]] = BD1; img[P(0, 6)[1], P(2, 0)[0]] = BD1                      # gözler
    cv2.line(img, P(-3, 4), P(-1, 4), BD1, 1); cv2.line(img, P(1, 4), P(3, 4), BD1, 1)          # kaşlar
    # sarık
    cv2.ellipse(img, P(0, -1), (int(9 * k), int(6 * k)), 0, 0, 360, TM, -1)
    cv2.ellipse(img, P(-2, -2), (int(6 * k), int(4 * k)), 0, 0, 360, TW, -1)
    cv2.ellipse(img, P(0, 2), (int(9 * k), int(2 * k)), 0, 0, 180, TS, -1)
    cv2.line(img, P(-7, 0), P(6, -3), TS, 1)
    cv2.ellipse(img, P(0, -6), (int(4 * k), int(3 * k)), 0, 180, 360, SG, -1)                 # kavuk
    cv2.circle(img, P(0, -1), max(1, int(1.5 * k)), GOLD, -1); img[P(0, -1)[1], P(0, -1)[0]] = (226, 52, 44)
    cv2.line(img, P(1, -3), P(3, -9), TW, 1)                                                   # sorguç tüyü


SG, SGD, SGL = (46, 118, 74), (30, 84, 54), (84, 156, 100)            # kaftan yeşilleri
TW, TM, TS = (246, 242, 232), (222, 214, 198), (176, 166, 150)        # sarık: ışık / orta / gölge
SK1, SK2, SK3, SK4 = (236, 188, 150), (220, 164, 124), (200, 140, 104), (150, 96, 70)
BD1, BD2, BD3 = (40, 28, 24), (70, 46, 34), (110, 70, 50)              # sakal
GOLDD = (190, 130, 40)


def saladin_bust(img, x, y, t):
    """Yakın plan Selahaddin (saygılı, sakin, keskin bakış). Işık soldan.
    Büyük katlı beyaz sarık + yeşil kavuk + kırmızı taşlı altın sorguç, şekilli dolgun sakal, işlemeli yeşil kaftan, kılıç kayışı."""
    # --- kaftan ---
    cv2.ellipse(img, (x, y + 52), (60, 24), 0, 180, 360, SG, -1); cv2.rectangle(img, (x - 60, y + 52), (x + 60, CH), SG, -1)
    cv2.ellipse(img, (x + 22, y + 56), (40, 22), 0, 180, 360, SGD, -1); cv2.rectangle(img, (x + 14, y + 54), (x + 60, CH), SGD, -1)
    cv2.ellipse(img, (x - 34, y + 46), (18, 6), -18, 180, 360, SGL, -1)                 # sol omuz ışığı
    cv2.line(img, (x - 59, y + 60), (x - 58, CH), SGL, 1)
    for yy in range(y + 66, CH, 9):                                                    # işleme deseni
        for xx in range(x - 52, x - 18, 8):
            img[yy, xx + (yy // 9) % 2 * 4] = SGL
    cv2.fillPoly(img, [np.array([(x - 15, y + 34), (x + 15, y + 34), (x + 7, CH), (x - 7, CH)])], TW)          # beyaz iç entari
    cv2.fillPoly(img, [np.array([(x + 3, y + 34), (x + 15, y + 34), (x + 7, CH), (x + 2, CH)])], TM)
    for sx in (-1, 1):                                                                 # altın yaka şeritleri (noktalı işleme)
        cv2.line(img, (x + sx * 16, y + 34), (x + sx * 8, CH), GOLD, 3)
        for k in range(0, CH - y - 34, 5):
            u = k / max(1, CH - y - 34)
            img[int(y + 34 + k), int(x + sx * (16 - 8 * u))] = GOLDD
    cv2.line(img, (x - 46, y + 40), (x + 30, CH), (90, 56, 34), 5)                      # kılıç kayışı (deri)
    cv2.line(img, (x - 46, y + 39), (x + 30, CH - 1), (130, 84, 50), 1)
    cv2.rectangle(img, (x - 22, y + 72), (x - 14, y + 80), GOLD, -1); cv2.rectangle(img, (x - 20, y + 74), (x - 16, y + 78), GOLDD, -1)
    # --- boyun ---
    cv2.rectangle(img, (x - 9, y + 16), (x + 9, y + 36), SK3, -1); cv2.rectangle(img, (x + 3, y + 16), (x + 9, y + 36), SK4, -1)
    # --- yüz ---
    cv2.ellipse(img, (x, y + 2), (19, 25), 0, 0, 360, SK2, -1)
    cv2.ellipse(img, (x + 8, y + 4), (12, 22), 0, -70, 90, SK3, -1)                    # sağ yanak gölgesi
    cv2.ellipse(img, (x - 10, y - 2), (5, 8), 0, 0, 360, SK1, -1)                       # sol elmacık ışığı
    cv2.ellipse(img, (x - 20, y + 3), (3, 6), 0, 0, 360, SK3, -1); cv2.ellipse(img, (x + 20, y + 3), (3, 6), 0, 0, 360, SK4, -1)   # kulaklar
    cv2.rectangle(img, (x - 16, y - 14), (x + 16, y - 11), SK3, -1)                     # sarığın alına düşen gölgesi
    # kaşlar: kalın, düz, sakin
    cv2.fillPoly(img, [np.array([(x - 15, y - 4), (x - 4, y - 3), (x - 4, y - 1), (x - 15, y - 2)])], BD1)
    cv2.fillPoly(img, [np.array([(x + 4, y - 3), (x + 15, y - 4), (x + 15, y - 2), (x + 4, y - 1)])], BD1)
    # gözler: badem, koyu kahve iris, parlama pikseli
    for sx in (-1, 1):
        ex = x + sx * 9
        cv2.ellipse(img, (ex, y + 2), (5, 2), 0, 0, 360, TW, -1)
        cv2.circle(img, (ex + sx * 0, y + 2), 2, (60, 36, 24), -1)
        img[y + 2, ex] = BD1; img[y + 1, ex - 1] = TW
        cv2.line(img, (ex - 5, y), (ex + 5, y), BD1, 1)                                 # üst kapak
        img[y + 4, ex - 3:ex + 4] = SK3                                                  # alt kapak gölgesi
    # burun: düz sırt, sağda gölge, uçta ışık
    cv2.line(img, (x + 1, y + 1), (x + 3, y + 11), SK4, 1)
    cv2.line(img, (x - 1, y + 1), (x - 1, y + 9), SK1, 1)
    img[y + 12, x - 2] = SK4; img[y + 12, x + 3] = SK4; img[y + 11, x] = SK1
    # sakal: yanaklardan başlayıp altta yuvarlak-sivri biten dolgun sakal
    beard = np.array([(x - 19, y + 2), (x - 17, y + 16), (x - 12, y + 30), (x - 4, y + 38), (x, y + 40), (x + 4, y + 38),
                      (x + 12, y + 30), (x + 17, y + 16), (x + 19, y + 2), (x + 15, y + 8), (x + 10, y + 13),
                      (x + 5, y + 19), (x - 5, y + 19), (x - 10, y + 13), (x - 15, y + 8)])
    cv2.fillPoly(img, [beard], BD2)
    cv2.fillPoly(img, [np.array([(x + 4, y + 19), (x + 10, y + 13), (x + 15, y + 8), (x + 19, y + 2), (x + 17, y + 16), (x + 12, y + 30), (x + 4, y + 38)])], BD1)
    for k in range(7):                                                                  # kıl dokusu (ışık tarafında)
        xx = x - 15 + k * 3
        cv2.line(img, (xx, y + 10 + abs(k - 3)), (xx + 1, y + 26 + k), BD3, 1)
    cv2.ellipse(img, (x, y + 15), (8, 3), 0, 180, 360, BD1, -1)                        # bıyık
    cv2.line(img, (x - 8, y + 15), (x - 10, y + 19), BD1, 2); cv2.line(img, (x + 8, y + 15), (x + 10, y + 19), BD1, 2)
    cv2.line(img, (x - 4, y + 18), (x + 4, y + 18), (150, 70, 60), 1)                   # dudak (sakin, kapalı)
    img[y + 19, x - 3:x + 4] = SK4
    # --- sarık (ayrı katmanda çizilir, katlar sarığın dışına taşmaz) ---
    ty = y - 27
    L = np.zeros((CH, CW, 3), np.uint8)
    cv2.ellipse(L, (x, ty), (32, 19), 0, 0, 360, TM, -1)
    cv2.ellipse(L, (x - 8, ty - 4), (22, 13), 0, 0, 360, TW, -1)                      # ışık alan sol üst
    cv2.ellipse(L, (x + 10, ty + 6), (22, 10), 0, -20, 120, TS, -1)                   # sağ alt gölge
    for k in range(5):                                                                 # çapraz sarma katları
        yy = ty + 14 - k * 6
        cv2.ellipse(L, (x - 4, yy + 8), (30 - k * 2, 8), -14, 200, 340, TS, 1)
        cv2.ellipse(L, (x - 4, yy + 7), (30 - k * 2, 8), -14, 210, 320, TW, 1)
    m = np.zeros((CH, CW), np.uint8); cv2.ellipse(m, (x, ty), (32, 19), 0, 0, 360, 1, -1)
    img[m > 0] = L[m > 0]
    cv2.ellipse(img, (x, ty + 14), (31, 6), 0, 0, 180, TS, -1)                       # alt kenar kalın sargı
    cv2.ellipse(img, (x, ty + 13), (31, 5), 0, 180, 360, TM, -1)
    cv2.line(img, (x - 28, ty + 12), (x + 4, ty + 10), TW, 1)
    cv2.ellipse(img, (x, ty), (32, 19), 0, 0, 360, (150, 140, 128), 1)                # dış çizgi
    cv2.ellipse(img, (x, ty - 16), (13, 9), 0, 180, 360, SG, -1)                      # yeşil kavuk
    cv2.ellipse(img, (x - 4, ty - 19), (5, 4), 0, 180, 360, SGL, -1)
    cv2.line(img, (x + 6, ty - 24), (x + 9, ty - 17), SGD, 1)
    for k in range(6):                                                                 # sorguç tüyü (sağa kıvrık)
        px, py = x + 2 + k * 2, ty - 6 - k * 4
        cv2.line(img, (px, py), (px + 3, py - 3), TW, 2); img[py, px + 2] = TS
    cv2.ellipse(img, (x, ty), (5, 6), 0, 0, 360, GOLD, -1)                            # altın sorguç
    cv2.ellipse(img, (x, ty), (5, 6), 0, 0, 360, GOLDD, 1)
    cv2.circle(img, (x, ty), 2, (226, 52, 44), -1); img[ty - 1, x - 1] = (255, 200, 190)


def yellow_banner(img, x, t, y0=80):
    cv2.line(img, (x, CH), (x, y0), (100, 66, 44), 2)
    for i in range(7):
        cv2.line(img, (x, y0 + 2 + i * 4), (x + 20, y0 + 4 + i * 4 + int(2 * math.sin(t * 8 - i))), (236, 196, 50), 4)
    img[y0 - 2:y0, x - 1:x + 2] = GOLD


def wedding_room(img, t):
    vgrad(img, [(70, 30, 30), (130, 64, 40), (170, 96, 56)], 0, 200)
    for yy in range(8, 200, 12):                                                         # taş duvar
        off = 0 if (yy // 12) % 2 else 10
        for x in range(-off, CW, 20):
            cv2.rectangle(img, (x, yy), (x + 19, yy + 11), (150, 80, 50), 1)
    cv2.ellipse(img, (90, 70), (26, 30), 0, 180, 360, (24, 18, 50), -1); cv2.rectangle(img, (64, 70), (116, 110), (24, 18, 50), -1)   # kemerli pencere
    stars(img, t, 0)
    for n in range(int(t / 0.55) - 2, int(t / 0.55) + 1):                               # dışarıda düşen taşlar ve çarpmalar
        u = (t - n * 0.55) / 0.55
        if 0 <= u < 1:
            x = 70 + (n * 13) % 40; y = 50 + u * 50
            cv2.line(img, (int(x), int(y)), (int(x - 3), int(y - 5)), (230, 170, 110), 1)
            if u > 0.7:
                cv2.circle(img, (int(x), 104), int((u - 0.7) * 20), (255, 170, 90), -1)
    cv2.rectangle(img, (62, 108), (118, 112), (190, 120, 80), -1)
    lights_string(img, 0, 30, CW - 1, 30, t, 14)
    lights_string(img, 0, 50, CW - 1, 48, t, 10)
    img[200:] = (90, 40, 30)
    for x in range(0, CW, 10):
        cv2.rectangle(img, (x, 204), (x + 5, 208), (200, 150, 60), -1)
    cv2.rectangle(img, (6, 178), (44, 186), (120, 70, 40), -1)                           # sofra
    for (fx, c) in ((12, (230, 190, 120)), (22, (200, 60, 50)), (34, (240, 220, 160))):
        cv2.ellipse(img, (fx, 176), (4, 3), 0, 0, 360, c, -1)
    for tx in (150, 170):                                                                # mumlar
        cv2.rectangle(img, (tx, 168), (tx + 2, 182), WHITE, -1)
        fl = 2 + int(math.sin(t * 15 + tx))
        cv2.circle(img, (tx + 1, 166), fl, (255, 200, 90), -1); glow(img, tx + 1, 166, 22, (255, 190, 100), 0.35)


def couple(img, x, yb, t, sway=0.0):
    dx = int(2 * sway)
    # damat (mavi kaftan)
    figure(img, x - 10 + dx, yb, 44, (50, 70, 140), None, arms='none', legs=(40, 40, 60))
    cv2.ellipse(img, (x - 10 + dx, yb - 41), (5, 3), 0, 180, 360, (60, 40, 30), -1)
    cv2.line(img, (x - 4 + dx, yb - 30), (x + 2, yb - 26), (50, 70, 140), 3)
    # gelin (beyaz elbise + duvak)
    cv2.fillPoly(img, [np.array([(x + 6 - dx, yb - 32), (x + 14 - dx, yb - 32), (x + 20 - dx, yb), (x, yb)])], WHITE)
    cv2.fillPoly(img, [np.array([(x + 11 - dx, yb - 32), (x + 14 - dx, yb - 32), (x + 20 - dx, yb), (x + 12 - dx, yb)])], (210, 206, 200))
    cv2.circle(img, (x + 10 - dx, yb - 37), 5, SKIN, -1)
    cv2.fillPoly(img, [np.array([(x + 4 - dx, yb - 40), (x + 16 - dx, yb - 42), (x + 22 - dx, yb - 14), (x + 15 - dx, yb - 14)])], (250, 240, 246))
    cv2.ellipse(img, (x + 10 - dx, yb - 41), (6, 3), 0, 180, 360, (255, 214, 90), -1)     # taç
    cv2.line(img, (x + 6 - dx, yb - 28), (x + 2, yb - 26), SKIN, 2)
    for k in range(3):                                                                   # müzik notaları
        nx = int(x - 30 + k * 30 + 4 * math.sin(t * 3 + k)); ny = int(yb - 60 - ((t * 20 + k * 15) % 30))
        cv2.line(img, (nx, ny), (nx, ny - 6), CREAM, 1); cv2.circle(img, (nx - 1, ny), 2, CREAM, -1)


def mother_tray(img, x, yb, t):
    """Damadın annesi (Stephanie): açık mavi uzun elbise, beyaz duvak, altın kemer, elinde yemek tepsisi.
    Arka plandan ayrılsın diye ayrı katmanda çizilip 1 px koyu dış çizgiyle yapıştırılır."""
    L = np.zeros_like(img)
    BL, BLD, VL = (110, 160, 230), (70, 110, 180), (246, 244, 240)
    sw = int(1.5 * math.sin(t * 10))
    cv2.fillPoly(L, [np.array([(x - 6, yb - 30), (x + 6, yb - 30), (x + 11 + sw, yb), (x - 11 - sw, yb)])], BL)     # elbise
    cv2.fillPoly(L, [np.array([(x + 1, yb - 30), (x + 6, yb - 30), (x + 11 + sw, yb), (x + 2, yb)])], BLD)
    cv2.rectangle(L, (x - 6, yb - 22), (x + 6, yb - 20), GOLD, -1)                      # altın kemer
    cv2.line(L, (x - 4, yb - 28), (x - 6, yb - 18), BL, 3)                              # arka kol
    cv2.line(L, (x + 4, yb - 28), (x + 12, yb - 30), BL, 3)                             # tepsiyi tutan kol
    cv2.circle(L, (x, yb - 36), 5, SKIN, -1)
    cv2.fillPoly(L, [np.array([(x - 6, yb - 40), (x + 5, yb - 42), (x + 3, yb - 34), (x - 8, yb - 22)])], VL)      # beyaz duvak
    cv2.ellipse(L, (x, yb - 41), (6, 3), 0, 180, 360, VL, -1)
    cv2.line(L, (x - 4, yb - 43), (x + 4, yb - 43), GOLD, 1)                            # ince taç
    L[yb - 36, x + 2] = (40, 30, 30)
    cv2.rectangle(L, (x + 8, yb - 33), (x + 30, yb - 31), (230, 190, 70), -1)           # tepsi
    cv2.ellipse(L, (x + 19, yb - 33), (7, 6), 0, 180, 360, (214, 218, 226), -1)          # kapaklı tabak
    L[yb - 40, x + 19] = (250, 250, 255)
    cv2.ellipse(L, (x + 11, yb - 34), (3, 2), 0, 0, 360, (220, 160, 80), -1)             # ekmek
    cv2.ellipse(L, (x + 27, yb - 34), (3, 2), 0, 0, 360, (210, 50, 60), -1)              # nar
    m = L.sum(-1) > 0
    edge = cv2.dilate(m.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
    glow(img, x + 8, yb - 24, 26, (255, 230, 170), 0.3)
    img[edge & ~m] = OUT
    img[m] = L[m]
    for k in range(3):                                                                   # yemeğin buharı
        sy = int(yb - 46 - ((t * 18 + k * 6) % 16)); sx = x + 16 + k * 3 + int(math.sin(t * 5 + k) * 2)
        img[sy, sx] = (240, 240, 250)


def s_kerak(t):
    img = np.zeros((CH, CW, 3), np.uint8)
    if t < DROP:
        desert_dusk(img, t)
        castle(img, t)
        stones(img, t)
        camp_tents(img, t)
        trebuchet(img, 28, 196, t, 0.0, 1.1)
        trebuchet(img, 8, 210, t, 0.27, 0.8)
        if t < TWIST:
            return zoom(img, 104, 160, 1.25)
        u = t - TWIST
        z = 1.25 + 0.85 * ss(u / 0.5)
        img = zoom(img, 138, 118, z)
        blink_in(img, t, TWIST, CREAM, 0.45)
        if u > 0.5:                                                                     # düğün kulesine parıltı halkası
            r = int(16 + 4 * math.sin(t * 6))
            cv2.circle(img, (int(90 + (154 - 138) * z), int(160 + (100 - 118) * z)), r * 2, GOLD, 1)
        return img
    if t < FEAST:
        wedding_room(img, t)
        bt = A.beat(t)
        couple(img, 90, 196, t, math.sin(t * 3.2))
        if bt > 0.6:                                                                    # dışarıdaki çarpmalarla tavandan toz
            rng = np.random.default_rng(int(t * 30))
            for _ in range(12):
                img[int(rng.uniform(0, 120)), int(rng.uniform(0, CW))] = (200, 160, 120)
        img = zoom(img, 90, 160, 1.45)
        blink_in(img, t, DROP, CREAM, 0.5)
        return np.roll(img, shake(t, DROP, 0.3, 3), 1)
    if t < ORDER:
        desert_dusk(img, t)
        cv2.rectangle(img, (110, 120), (CW, 200), (150, 26, 30), -1)                     # Selahaddin'in çadırı (kırmızı-krem)
        cv2.fillPoly(img, [np.array([(100, 124), (145, 70), (CW + 10, 124)])], (150, 26, 30))
        cv2.fillPoly(img, [np.array([(145, 70), (CW + 10, 124), (150, 124)])], (90, 16, 26))
        cv2.line(img, (100, 124), (145, 70), (226, 52, 44), 1)
        for x in range(112, CW, 12):
            cv2.rectangle(img, (x, 124), (x + 5, 200), TM, -1)
        cv2.rectangle(img, (110, 122), (CW, 125), GOLD, -1)
        cv2.fillPoly(img, [np.array([(130, 200), (145, 140), (160, 200)])], (30, 20, 26))
        glow(img, 145, 180, 30, (255, 190, 110), 0.35)
        yellow_banner(img, 104, t, 60)
        Ls = np.zeros_like(img); saladin_full(Ls, 146, 204, 62)                          # dış çizgili Selahaddin
        ms = Ls.sum(-1) > 0; es = cv2.dilate(ms.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
        img[es & ~ms] = OUT; img[ms] = Ls[ms]
        u = t - FEAST
        mother_tray(img, int(36 + min(1.0, u / 1.6) * 54), 206, t)
        img = zoom(img, 104, 172, 1.3)
        blink_in(img, t, FEAST, CREAM, 0.3)
        return img
    vgrad(img, [(40, 22, 60), (100, 50, 70), (190, 100, 70), (240, 160, 90)], 0, CH)       # yakın plan + aura
    rays(img, 90, 120, t, 22, 70, 96, GOLD, 2)
    glow(img, 90, 120, 90, GOLD, 0.25)
    yellow_banner(img, 156, t, 86)
    saladin_bust(img, 90, 144, t)
    blink_in(img, t, ORDER, CREAM, 0.5, 0.15)
    stamp(img, t, ORDER + 0.3)
    name_tag(img, "SELAHADDİN EYYUBİ")
    return img


# ================================================================= 2) IV. BALDWIN – MONTGISARD (1177)
def day_desert(img, t, dusty=0.0):
    vgrad(img, [(90, 120, 190), (150, 170, 210), (230, 210, 170), (250, 220, 160)], 0, 176)
    cv2.circle(img, (150, 40), 12, (255, 246, 210), -1); glow(img, 150, 40, 50, (255, 236, 180), 0.3)
    cv2.fillPoly(img, [np.array([(0, 176), (60, 166), (120, 172), (CW, 162), (CW, 200), (0, 200)])], (200, 160, 110))
    img[196:] = (210, 170, 110)
    rng = np.random.default_rng(9)
    for _ in range(100):
        img[int(rng.uniform(198, CH)), int(rng.uniform(0, CW))] = (230, 194, 130)


def jerusalem_far(img):
    c = (226, 206, 180)
    cv2.rectangle(img, (0, 154), (40, 170), c, -1)
    for x in (4, 18, 32):
        cv2.rectangle(img, (x, 146), (x + 6, 170), c, -1)
    for x in range(0, 40, 3):
        img[152, x] = lit(c, 0.8)
    cv2.line(img, (0, 154), (40, 154), (246, 232, 210), 1)


def ayyubid(img, x, y, t, ph, flag=False):
    figure(img, x, y, 16, (200, 170, 70), None, legs=(120, 90, 50), arms='none', ph=t * 8 + ph)
    cv2.rectangle(img, (x - 2, y - 17), (x + 2, y - 15), WHITE, -1)
    cv2.line(img, (x + 3, y - 10), (x + 4, y - 20), (200, 204, 212), 1)
    if flag:
        cv2.line(img, (x - 3, y - 8), (x - 3, y - 30), (100, 66, 44), 1)
        cv2.rectangle(img, (x - 2, y - 30), (x + 5, y - 25), (236, 196, 50), -1)


def horse(img, x, y, col, t, ph=0.0, gallop=1.0, s=1.0):
    k = s; cd = lit(col, 0.75)
    cv2.ellipse(img, (x, y), (int(11 * k), int(6 * k)), 0, 0, 360, col, -1)
    cv2.ellipse(img, (x, y + int(2 * k)), (int(10 * k), int(3 * k)), 0, 0, 180, cd, -1)
    cv2.line(img, (x + int(8 * k), y - int(2 * k)), (x + int(13 * k), y - int(10 * k)), col, max(2, int(4 * k)))
    cv2.ellipse(img, (x + int(15 * k), y - int(11 * k)), (int(4 * k), int(2 * k)), 20, 0, 360, col, -1)
    cv2.line(img, (x - int(11 * k), y - int(2 * k)), (x - int(15 * k), y + int(5 * k)), cd, max(1, int(2 * k)))   # kuyruk
    cv2.line(img, (x + int(12 * k), y - int(13 * k)), (x + int(11 * k), y - int(16 * k)), col, 1)          # kulak
    cv2.line(img, (x + int(9 * k), y - int(6 * k)), (x + int(13 * k), y - int(12 * k)), lit(col, 0.6), 1)  # yele
    for i, lx in enumerate((-8, -5, 5, 8)):
        sw = gallop * math.sin(t * 18 + ph + i * 1.6)
        kx, ky = x + int((lx + 2 * sw) * k), y + int(10 * k)
        cv2.line(img, (x + int(lx * k), y + int(3 * k)), (kx, ky), cd, max(1, int(1.4 * k)))
        cv2.line(img, (kx, ky), (kx + int(sw * k), y + int(16 * k)), cd, max(1, int(k)))
        img[min(CH - 1, y + int(16 * k)), max(0, min(CW - 1, kx + int(sw * k)))] = (40, 30, 30)


def knight(img, x, y, t, ph=0.0, s=1.0, king=False, sword=False, gallop=1.0):
    k = s
    horse(img, x, y, WHITE if king else (150, 110, 80), t, ph, gallop, s)
    cv2.rectangle(img, (x - int(3 * k), y - int(14 * k)), (x + int(3 * k), y - int(4 * k)), WHITE, -1)          # beyaz cübbe
    cv2.line(img, (x, y - int(13 * k)), (x, y - int(6 * k)), GOLD if king else RED, 1)
    cv2.line(img, (x - int(2 * k), y - int(10 * k)), (x + int(2 * k), y - int(10 * k)), GOLD if king else RED, 1)
    cv2.rectangle(img, (x - int(2 * k), y - int(19 * k)), (x + int(2 * k), y - int(14 * k)), (170, 176, 186), -1)  # miğfer
    if king:
        cv2.rectangle(img, (x - int(2 * k), y - int(17 * k)), (x + int(2 * k), y - int(14 * k)), (226, 232, 240), -1)   # gümüş maske
        img[y - int(16 * k), x - int(1 * k)] = (20, 18, 30); img[y - int(16 * k), x + int(1 * k)] = (20, 18, 30)
        for dx in (-2, 0, 2):
            img[y - int(20 * k) - 1, x + int(dx * k)] = GOLD
        cv2.line(img, (x - int(2 * k), y - int(20 * k)), (x + int(2 * k), y - int(20 * k)), GOLD, 1)
    if sword:
        cv2.line(img, (x + int(3 * k), y - int(12 * k)), (x + int(9 * k), y - int(24 * k)), (230, 234, 240), max(1, int(k)))
    else:
        cv2.line(img, (x + int(3 * k), y - int(8 * k)), (x + int(16 * k), y - int(14 * k)), (200, 180, 140), 1)      # mızrak


def jer_banner(img, x, y, t):
    cv2.line(img, (x, y), (x, y - 34), (100, 66, 44), 1)
    for i in range(5):
        cv2.line(img, (x + 1, y - 33 + i * 2), (x + 12, y - 33 + i * 2 + int(math.sin(t * 8 - i))), WHITE, 2)
    cv2.line(img, (x + 6, y - 32), (x + 6, y - 25), GOLD, 1); cv2.line(img, (x + 3, y - 29), (x + 9, y - 29), GOLD, 1)


def baldwin_bust(img, x, y, t, reveal=False):
    """Yakın plan genç kral: zincir başlık + altın taç, beyaz cübbe altın haç. reveal: yüzde sargı, eldiven çıkmış sargılı el."""
    SK, SKD = (226, 196, 170), (190, 156, 132)
    MAIL, MAILD = (150, 156, 170), (110, 114, 128)
    cv2.ellipse(img, (x, y + 48), (58, 22), 0, 180, 360, WHITE, -1); cv2.rectangle(img, (x - 58, y + 48), (x + 58, CH), WHITE, -1)
    cv2.rectangle(img, (x + 14, y + 48), (x + 58, CH), (206, 200, 196), -1)
    cv2.rectangle(img, (x - 3, y + 56), (x + 3, y + 110), GOLD, -1); cv2.rectangle(img, (x - 16, y + 70), (x + 16, y + 76), GOLD, -1)   # haç
    cv2.ellipse(img, (x, y + 4), (27, 34), 0, 0, 360, MAIL, -1)                           # zincir başlık
    for yy in range(y - 28, y + 38, 3):
        for xx in range(x - 26, x + 27, 3):
            if (xx - x) ** 2 / 27 ** 2 + (yy - y - 4) ** 2 / 34 ** 2 < 1:
                img[yy, xx] = MAILD
    # gümüş maske (filmlerdeki cüzzamlı kral maskesinden esinli): yüzün tamamını kapatan, ifadesiz, ince oymalı
    MS, MSD, MSL, MSE = (204, 210, 220), (150, 156, 172), (240, 244, 250), (120, 126, 146)
    cv2.ellipse(img, (x, y + 4), (17, 21), 0, 0, 360, MS, -1)
    cv2.ellipse(img, (x + 7, y + 5), (10, 19), 0, -70, 90, MSD, -1)                    # sağ yanak gölgesi
    cv2.ellipse(img, (x - 9, y - 2), (4, 9), 10, 0, 360, MSL, -1)                      # alın / sol yanak parlaması
    cv2.ellipse(img, (x, y + 4), (17, 21), 0, 0, 360, MSE, 1)                          # kenar
    cv2.line(img, (x, y - 14), (x, y + 10), MSL, 1); cv2.line(img, (x + 1, y - 2), (x + 2, y + 11), MSD, 1)   # burun sırtı
    for sx in (-1, 1):                                                                 # badem göz delikleri + mavi gözler
        cv2.ellipse(img, (x + sx * 7, y + 2), (5, 2), 0, 0, 360, (20, 18, 30), -1)
        cv2.circle(img, (x + sx * 7, y + 2), 1, (90, 140, 210), -1)
        cv2.line(img, (x + sx * 3, y - 3), (x + sx * 12, y - 2), MSE, 1)                # oyma kaş çizgisi
    cv2.line(img, (x - 4, y + 15), (x + 4, y + 15), (40, 40, 56), 1)                    # ince ağız yarığı
    for k in range(9):                                                                 # alında oyma süs
        a = math.pi * (1.1 + k * 0.1)
        img[int(y - 6 + math.sin(a) * 9), int(x + math.cos(a) * 9)] = MSE
    img[y - 9, x] = GOLD
    cv2.line(img, (x - 16, y + 2), (x - 24, y), (90, 70, 50), 1); cv2.line(img, (x + 16, y + 2), (x + 24, y), (90, 70, 50), 1)   # kayışlar
    cv2.rectangle(img, (x - 22, y - 32), (x + 22, y - 24), GOLD, -1)                      # taç
    for dx in (-18, -6, 6, 18):
        cv2.fillPoly(img, [np.array([(x + dx - 4, y - 32), (x + dx + 4, y - 32), (x + dx, y - 40)])], GOLD)
    for dx in (-12, 0, 12):
        cv2.circle(img, (x + dx, y - 28), 2, RED, -1)
    hx, hy = x - 30, y + 30
    if not reveal:                                                                       # deri eldivenli el
        cv2.ellipse(img, (hx, hy), (9, 11), 0, 0, 360, (110, 70, 44), -1)
        for k in range(4):
            cv2.rectangle(img, (hx - 7 + k * 4, hy - 18), (hx - 5 + k * 4, hy - 8), (110, 70, 44), -1)
        cv2.line(img, (hx + 8, hy - 2), (hx + 13, hy - 9), (110, 70, 44), 3)
        cv2.rectangle(img, (hx - 9, hy + 8), (hx + 9, hy + 16), (90, 56, 34), -1)
    else:                                                                                # sargılı el + yüzde sargı
        BW, BWD, STAIN = (230, 222, 200), (190, 180, 160), (170, 120, 90)
        cv2.ellipse(img, (hx, hy), (9, 11), 0, 0, 360, BW, -1)
        for k in range(4):
            cv2.rectangle(img, (hx - 7 + k * 4, hy - 18), (hx - 5 + k * 4, hy - 8), BW, -1)
        for yy in range(hy - 16, hy + 10, 3):
            cv2.line(img, (hx - 8, yy), (hx + 8, yy + 1), BWD, 1)
        img[hy - 2, hx - 2] = STAIN; img[hy + 3, hx + 3] = STAIN; img[hy - 12, hx - 4] = STAIN
        cv2.rectangle(img, (hx - 9, hy + 8), (hx + 9, hy + 16), BWD, -1)


def s_baldwin(t):
    img = np.zeros((CH, CW, 3), np.uint8)
    if t < KING:
        day_desert(img, t)
        jerusalem_far(img)
        u = t - BAL
        for k in range(48):                                                              # dev ordu sağdan sola
            row = k % 4; x = int(70 + (k // 4) * 10 + row * 4 - u * 8); y = 186 + row * 8
            if -4 < x < CW + 4:
                ayyubid(img, x, y, t, k, flag=(k % 7 == 0))
        for k in range(10):                                                              # toz
            dx = int(70 + k * 12 - u * 8); cv2.circle(img, (dx, 216 + (k % 2) * 4), 6, (226, 196, 140), -1)
        blink_in(img, t, BAL, CREAM, 0.4)
        return img
    if t < SECRET:
        day_desert(img, t)
        u = t - KING
        for k in range(30):
            row = k % 3; x = 150 + (k // 3) * 6 + row * 3; y = 190 + row * 8
            if x < CW + 4:
                ayyubid(img, x, y, t, k, flag=(k % 6 == 0))
        for (kx, ky, ph) in ((30, 196, 1.0), (16, 210, 2.0), (44, 214, 3.0), (10, 192, 4.0)):
            knight(img, kx, ky, t, ph, 0.9, gallop=0.2)
        jer_banner(img, 50, 188, t)
        knight(img, 76, 206, t, 0, 1.7, king=True, gallop=0.2)
        glow(img, 76, 172, 30, (255, 240, 200), 0.2)
        img = zoom(img, 70, 184, 1.4)
        blink_in(img, t, KING, CREAM, 0.35)
        return img
    if t < CHARGE:
        rev = t >= REVEAL
        vgrad(img, [(14, 10, 30), (40, 24, 60), (70, 40, 80)] if not rev else [(10, 30, 20), (30, 70, 50), (70, 110, 80)], 0, CH)
        glow(img, 90, 140, 80, (160, 120, 200) if not rev else (160, 255, 170), 0.2)
        baldwin_bust(img, 90, 140, t, reveal=rev)
        if not rev:
            z = 1.0 + 0.12 * (t - SECRET)
            return zoom(img, 90, 150, z)
        u = t - REVEAL
        if u < 0.2:
            flash(img, (190, 255, 190), 0.55 * (1 - u / 0.2))
        return np.roll(img, shake(t, REVEAL, 0.4, 5), 1)
    day_desert(img, t)
    u = t - CHARGE
    for k in range(24):                                                                  # ordu dağılıyor
        row = k % 3; x = int(120 + (k // 3) * 8 + row * 3 + u * (14 + k % 5 * 3)); y = 188 + row * 9 + int(4 * math.sin(k))
        if x < CW + 4:
            ayyubid(img, x, y, t * 1.6, k)
    for (kx, ky, ph) in ((40, 196, 1.0), (22, 210, 2.0), (52, 216, 3.0), (10, 200, 4.0), (30, 222, 5.0)):
        knight(img, int(kx + u * 18), ky, t, ph, 0.9)
    knight(img, int(84 + u * 18), 206, t, 0, 1.7, king=True, sword=True)
    rng = np.random.default_rng(int(t * 10))
    for _ in range(20):
        img[int(rng.uniform(210, 230)), int(rng.uniform(0, 120))] = (240, 214, 160)
    img = np.roll(img, shake(t, CHARGE, 0.35, 4), 1)
    stamp(img, t, CHARGE + 0.3)
    name_tag(img, "IV. BALDWIN")
    return img


# ================================================================= 3) IV. MURAD (1623-1638)
KZ, KZD, KZL = (150, 26, 30), (90, 16, 26), (226, 52, 44)                 # padişah kaftanı (kırmızı)
FUR, FURD = (150, 96, 70), (110, 70, 50)                                  # kürk yaka
BLK = (40, 28, 24)


def palace_bg(img, t):
    vgrad(img, [(60, 16, 26), (110, 30, 36), (150, 60, 50)], 0, 200)
    for x in (14, 166):                                                                 # sütunlar
        cv2.rectangle(img, (x - 7, 30), (x + 7, 200), TM, -1); cv2.rectangle(img, (x + 2, 30), (x + 7, 200), TS, -1)
        cv2.rectangle(img, (x - 9, 26), (x + 9, 32), GOLD, -1); cv2.rectangle(img, (x - 9, 194), (x + 9, 200), GOLD, -1)
    cv2.ellipse(img, (90, 60), (60, 50), 0, 180, 360, (90, 16, 26), -1)                 # kemer
    for k in range(9):
        a = math.pi + k / 8 * math.pi
        cv2.circle(img, (int(90 + math.cos(a) * 56), int(60 + math.sin(a) * 46)), 2, GOLD, -1)
    img[200:] = (150, 26, 30)
    for x in range(0, CW, 12):                                                          # halı deseni
        cv2.rectangle(img, (x, 206), (x + 6, 210), GOLD, -1); cv2.rectangle(img, (x + 6, 218), (x + 12, 222), (30, 78, 118), -1)


def throne(img, x, yb):
    cv2.rectangle(img, (x - 30, yb - 70), (x + 30, yb), GOLD, -1)                        # arkalık
    cv2.rectangle(img, (x + 10, yb - 70), (x + 30, yb), GOLDD, -1)
    cv2.ellipse(img, (x, yb - 70), (30, 16), 0, 180, 360, GOLD, -1)
    cv2.rectangle(img, (x - 24, yb - 60), (x + 24, yb - 24), KZ, -1)                     # kırmızı minder
    cv2.rectangle(img, (x - 36, yb - 26), (x + 36, yb), GOLD, -1); cv2.rectangle(img, (x + 14, yb - 26), (x + 36, yb), GOLDD, -1)
    for k in range(-30, 31, 10):
        cv2.circle(img, (x + k, yb - 13), 2, (226, 52, 44), -1)


def sultan_kavuk(img, x, y, s=1.0):
    """Padişah kavuğu: uzun beyaz sarık, altın sorguç ve siyah-beyaz tüy (merkez x, alt kenar y)."""
    k = s
    cv2.ellipse(img, (x, int(y - 9 * k)), (int(10 * k), int(12 * k)), 0, 0, 360, TM, -1)
    cv2.ellipse(img, (int(x - 3 * k), int(y - 11 * k)), (int(6 * k), int(9 * k)), 0, 0, 360, TW, -1)
    for j in range(3):
        cv2.line(img, (int(x - 9 * k), int(y - (4 + j * 5) * k)), (int(x + 9 * k), int(y - (7 + j * 5) * k)), TS, 1)
    cv2.circle(img, (x, int(y - 9 * k)), max(1, int(2 * k)), GOLD, -1)
    cv2.line(img, (x, int(y - 10 * k)), (int(x + 3 * k), int(y - 26 * k)), BLK, max(1, int(1.5 * k)))
    cv2.line(img, (int(x - 1 * k), int(y - 10 * k)), (int(x - 2 * k), int(y - 24 * k)), TW, max(1, int(k)))


def child_sultan(img, x, yb):
    cv2.fillPoly(img, [np.array([(x - 7, yb - 22), (x + 7, yb - 22), (x + 9, yb), (x - 9, yb)])], KZL)
    cv2.rectangle(img, (x - 7, yb - 22), (x - 5, yb), FUR, -1); cv2.rectangle(img, (x + 5, yb - 22), (x + 7, yb), FUR, -1)
    cv2.circle(img, (x, yb - 28), 6, SK2, -1)
    img[yb - 28, x - 2] = BLK; img[yb - 28, x + 2] = BLK
    cv2.line(img, (x - 1, yb - 25), (x + 1, yb - 25), SK4, 1)
    sultan_kavuk(img, x, yb - 32, 1.0)


def vizier(img, x, yb, h=40, bow=0):
    figure(img, x, yb, h, (30, 78, 118), None, arms='none', legs=(18, 50, 84))
    k = h / 40; hy = int(yb - h + 5 * k)
    cv2.ellipse(img, (x, hy - int(4 * k)), (int(5 * k), int(6 * k)), 0, 180, 360, TW, -1)
    cv2.rectangle(img, (x - int(3 * k), hy + int(2 * k)), (x + int(3 * k), hy + int(6 * k)), (210, 214, 222), -1)   # ak sakal


def janissary(img, x, yb, t, ph=0.0, torch=False, h=30):
    figure(img, x, yb, h, (30, 78, 118), None, arms='none', ph=t * 12 + ph, legs=(18, 50, 84))
    k = h / 40; hy = int(yb - h + 5 * k)
    cv2.fillPoly(img, [np.array([(x - int(4 * k), hy - int(3 * k)), (x + int(4 * k), hy - int(3 * k)), (x + int(2 * k), hy - int(14 * k)), (x - int(2 * k), hy - int(14 * k))])], TW)   # börk
    cv2.line(img, (x + int(2 * k), hy - int(13 * k)), (x + int(9 * k), hy + int(2 * k)), TM, max(1, int(2 * k)))   # arkaya düşen yatırtma
    if torch:
        tx, ty = x + int(8 * k), hy - int(6 * k) + int(2 * math.sin(t * 9 + ph))
        cv2.line(img, (x + int(5 * k), hy + int(8 * k)), (tx, ty), (110, 70, 50), 1)
        fl = 2 + int(math.sin(t * 15 + ph))
        cv2.circle(img, (tx, ty - 2), fl, (255, 160, 60), -1); glow(img, tx, ty - 2, 14, (255, 160, 80), 0.35)


def ist_night(img, t, scroll=0.0):
    vgrad(img, [(10, 8, 20), (20, 16, 40), (36, 28, 66), (60, 42, 96)], 0, 200)
    stars(img, t, 90)
    cv2.circle(img, (140, 40), 10, (230, 236, 250), -1); cv2.circle(img, (144, 37), 9, (20, 16, 40), -1)   # hilal
    glow(img, 140, 40, 30, (200, 210, 255), 0.25)
    cv2.ellipse(img, (60, 120), (22, 18), 0, 180, 360, (36, 28, 66), -1)                # uzak cami
    cv2.rectangle(img, (34, 120), (86, 140), (36, 28, 66), -1)
    for mx in (30, 90):
        cv2.rectangle(img, (mx - 2, 70), (mx + 2, 140), (36, 28, 66), -1)
        cv2.fillPoly(img, [np.array([(mx - 3, 70), (mx, 60), (mx + 3, 70)])], (36, 28, 66))
    off = int(scroll) % 60
    for i in range(-1, 5):                                                              # ahşap cumbalı evler
        x = i * 60 - off
        cv2.rectangle(img, (x + 2, 130), (x + 56, 200), (110, 70, 50), -1)
        cv2.rectangle(img, (x + 8, 140), (x + 50, 166), (150, 96, 70), -1)               # cumba
        cv2.fillPoly(img, [np.array([(x, 132), (x + 29, 116), (x + 58, 132)])], (70, 46, 34))
        for wx in (x + 14, x + 32):
            lit_on = (i * 7 + wx) % 3 != 0
            cv2.rectangle(img, (wx, 146), (wx + 6, 156), (255, 200, 110) if lit_on else (40, 28, 24), -1)
        cv2.rectangle(img, (x + 22, 178), (x + 32, 200), (40, 28, 24), -1)
    img[200:] = (60, 64, 76)
    for x in range(0, CW, 8):
        img[204 + (x // 8) % 2 * 6, x:x + 5] = (100, 106, 118)                          # arnavut kaldırımı


def cloaked(img, x, yb, t, lantern=True):
    sw = int(1.5 * math.sin(t * 8))
    cv2.fillPoly(img, [np.array([(x - 6, yb - 34), (x + 6, yb - 34), (x + 11 + sw, yb), (x - 11 - sw, yb)])], (44, 40, 60))
    cv2.fillPoly(img, [np.array([(x + 1, yb - 34), (x + 6, yb - 34), (x + 11 + sw, yb), (x + 2, yb)])], (20, 16, 40))
    cv2.ellipse(img, (x, yb - 38), (7, 8), 0, 0, 360, (44, 40, 60), -1)                 # kukuleta
    cv2.ellipse(img, (x + 2, yb - 37), (4, 5), 0, 0, 360, (20, 16, 40), -1)
    img[yb - 37, x + 3] = (255, 230, 170)                                                # gölgede parlayan göz
    if lantern:
        lx, ly = x + 12, yb - 20 + int(math.sin(t * 6))
        cv2.line(img, (x + 6, yb - 26), (lx, ly - 4), (44, 40, 60), 2)
        cv2.rectangle(img, (lx - 2, ly - 3), (lx + 2, ly + 3), (255, 200, 110), -1)
        glow(img, lx, ly, 30, (255, 190, 100), 0.4)


def murad_bust(img, x, y, t):
    """Yakın plan IV. Murad (saygılı, sert ve kararlı bakış): uzun padişah kavuğu + sorguç, siyah sakal, kırmızı kürklü kaftan."""
    cv2.ellipse(img, (x, y + 52), (60, 24), 0, 180, 360, KZ, -1); cv2.rectangle(img, (x - 60, y + 52), (x + 60, CH), KZ, -1)
    cv2.ellipse(img, (x + 22, y + 56), (40, 22), 0, 180, 360, KZD, -1); cv2.rectangle(img, (x + 14, y + 54), (x + 60, CH), KZD, -1)
    for yy in range(y + 64, CH, 10):                                                    # altın işleme
        for xx in range(x - 52, x - 16, 9):
            cv2.circle(img, (xx + (yy // 10) % 2 * 4, yy), 1, GOLD, -1)
    cv2.fillPoly(img, [np.array([(x - 12, y + 32), (x + 12, y + 32), (x + 6, CH), (x - 6, CH)])], TW)
    for sx in (-1, 1):                                                                  # kürk yaka
        cv2.fillPoly(img, [np.array([(x + sx * 12, y + 32), (x + sx * 24, y + 36), (x + sx * 16, CH), (x + sx * 6, CH)])], FUR)
        for k in range(0, 80, 4):
            img[min(CH - 1, y + 36 + k), x + sx * (20 - k // 10)] = FURD
    cv2.rectangle(img, (x - 9, y + 16), (x + 9, y + 34), SK3, -1); cv2.rectangle(img, (x + 3, y + 16), (x + 9, y + 34), SK4, -1)
    cv2.ellipse(img, (x, y + 2), (18, 24), 0, 0, 360, SK2, -1)
    cv2.ellipse(img, (x + 8, y + 4), (11, 21), 0, -70, 90, SK3, -1)
    cv2.ellipse(img, (x - 9, y - 2), (5, 7), 0, 0, 360, SK1, -1)
    cv2.ellipse(img, (x - 19, y + 3), (3, 6), 0, 0, 360, SK3, -1); cv2.ellipse(img, (x + 19, y + 3), (3, 6), 0, 0, 360, SK4, -1)
    cv2.rectangle(img, (x - 16, y - 14), (x + 16, y - 11), SK3, -1)
    cv2.fillPoly(img, [np.array([(x - 15, y - 6), (x - 4, y - 2), (x - 4, y), (x - 15, y - 4)])], BLK)    # çatık, sert kaşlar
    cv2.fillPoly(img, [np.array([(x + 4, y - 2), (x + 15, y - 6), (x + 15, y - 4), (x + 4, y)])], BLK)
    for sx in (-1, 1):
        ex = x + sx * 9
        cv2.ellipse(img, (ex, y + 3), (5, 2), 0, 0, 360, TW, -1)
        cv2.circle(img, (ex, y + 3), 2, (40, 28, 24), -1); img[y + 2, ex - 1] = TW
        cv2.line(img, (ex - 5, y + 1), (ex + 5, y + 1), BLK, 1)
    cv2.line(img, (x + 1, y + 2), (x + 3, y + 12), SK4, 1); cv2.line(img, (x - 1, y + 2), (x - 1, y + 10), SK1, 1)
    img[y + 13, x - 2] = SK4; img[y + 13, x + 3] = SK4
    beard = np.array([(x - 18, y + 4), (x - 15, y + 20), (x - 8, y + 32), (x, y + 36), (x + 8, y + 32), (x + 15, y + 20), (x + 18, y + 4),
                      (x + 12, y + 12), (x + 5, y + 19), (x - 5, y + 19), (x - 12, y + 12)])
    cv2.fillPoly(img, [beard], BLK)
    for k in range(6):
        cv2.line(img, (x - 13 + k * 3, y + 12 + abs(k - 2)), (x - 12 + k * 3, y + 26 + k), (70, 46, 34), 1)
    cv2.ellipse(img, (x, y + 15), (9, 3), 0, 180, 360, BLK, -1)
    cv2.line(img, (x - 9, y + 15), (x - 12, y + 12), BLK, 2); cv2.line(img, (x + 9, y + 15), (x + 12, y + 12), BLK, 2)   # kalkık bıyık uçları
    cv2.line(img, (x - 4, y + 18), (x + 4, y + 18), (150, 70, 60), 1)
    # uzun padişah kavuğu
    cv2.ellipse(img, (x, y - 34), (24, 30), 0, 0, 360, TM, -1)
    cv2.ellipse(img, (x - 6, y - 38), (15, 24), 0, 0, 360, TW, -1)
    cv2.ellipse(img, (x + 9, y - 28), (14, 20), 0, -60, 90, TS, -1)
    for j in range(6):
        yy = y - 12 - j * 8
        cv2.line(img, (x - 22 + j, yy), (x + 22 - j, yy - 5), TS, 1)
    cv2.ellipse(img, (x, y - 34), (24, 30), 0, 0, 360, (150, 140, 128), 1)
    cv2.ellipse(img, (x, y - 10), (25, 5), 0, 0, 180, TS, -1)
    cv2.ellipse(img, (x - 2, y - 36), (5, 7), 0, 0, 360, GOLD, -1)                      # altın sorguç
    cv2.circle(img, (x - 2, y - 36), 2, (30, 120, 70), -1); img[y - 38, x - 3] = TW
    for k in range(7):                                                                  # siyah balıkçıl tüyü
        cv2.line(img, (x - 1 + k, y - 42 - k * 4), (x + 2 + k, y - 46 - k * 4), BLK, 2)
    img[y - 70, x + 7] = TW


def smoker(img, x, yb, t, drop=0.0):
    cv2.rectangle(img, (x - 14, yb - 8), (x + 16, yb), (110, 70, 50), -1)               # minder
    figure(img, x, yb - 6, 26, (120, 130, 70), None, arms='none', legs=(80, 88, 50))
    cv2.ellipse(img, (x, yb - 30), (5, 3), 0, 180, 360, (150, 26, 30), -1)              # fes benzeri başlık
    if drop <= 0:
        cv2.line(img, (x + 3, yb - 26), (x + 20, yb - 18), (110, 70, 50), 1)             # uzun çubuk
        cv2.rectangle(img, (x + 19, yb - 20), (x + 22, yb - 17), (150, 96, 70), -1)
        for k in range(4):
            sy = int(yb - 26 - ((t * 14 + k * 5) % 22)); sx = x + 21 + int(math.sin(t * 2 + k) * 3)
            cv2.circle(img, (sx, sy), 1 + k % 2, (176, 166, 150), -1)
    else:
        py = int(yb - 18 + drop * 18)
        cv2.line(img, (x + 6, py - 6), (x + 20, py), (110, 70, 50), 1)
        img[yb - 32 - int(3 * min(1, drop * 3)), x - 1:x + 2] = (255, 236, 190)          # irkilme


def tavern_bg(img, t):
    vgrad(img, [(30, 18, 20), (70, 40, 34), (110, 70, 50)], 0, 200)
    for x in range(0, CW, 16):
        cv2.line(img, (x, 0), (x, 200), (60, 36, 30), 1)
    for (lx, ly) in ((30, 50), (150, 50)):
        cv2.line(img, (lx, 0), (lx, ly - 6), (40, 28, 24), 1)
        cv2.rectangle(img, (lx - 3, ly - 6), (lx + 3, ly + 2), (255, 200, 110), -1); glow(img, lx, ly, 30, (255, 180, 100), 0.35)
    img[200:] = (70, 46, 34)
    for k in range(10):                                                                 # havada tütün dumanı
        sx = int((k * 37 + t * 6) % CW); sy = int(60 + (k * 23) % 100)
        cv2.circle(img, (sx, sy), 4 + k % 3, (150, 140, 128), -1) if k % 3 == 0 else None


def s_murad_intikam(t):                                                                 # eski sürüm (kullanılmıyor)
    img = np.zeros((CH, CW, 3), np.uint8)
    if t < BRO:                                                                         # 11 yaşında tahtta
        palace_bg(img, t)
        throne(img, 90, 200)
        child_sultan(img, 90, 176)
        for (vx, b) in ((34, 0), (146, 0), (56, 0), (124, 0)):
            vizier(img, vx, 214, 40 if vx in (34, 146) else 36)
        glow(img, 90, 150, 50, GOLD, 0.2)
        img = zoom(img, 90, 172, 1.45)
        blink_in(img, t, NENE, CREAM, 0.35)
        return img
    if t < CRADLE:                                                                      # zorbalar sarayı basıyor
        vgrad(img, [(20, 10, 16), (60, 20, 26), (110, 40, 36)], 0, 200)
        cv2.rectangle(img, (40, 60), (140, 200), (150, 140, 128), -1)                    # saray kapısı (Bab-üs Selam)
        cv2.rectangle(img, (40, 60), (140, 66), TW, -1)
        for x in (40, 140):
            cv2.rectangle(img, (x - 10, 40), (x + 10, 200), TM, -1)
            cv2.fillPoly(img, [np.array([(x - 12, 40), (x, 18), (x + 12, 40)])], (30, 78, 118))
        cv2.ellipse(img, (90, 200), (26, 50), 0, 180, 360, (20, 16, 40), -1)
        glow(img, 90, 180, 70, (255, 140, 60), 0.3)
        img[200:] = (60, 64, 76)
        for k in range(14):
            janissary(img, 8 + k * 12 + (k % 2) * 4, 220 + (k % 3) * 5, t, k, torch=(k % 2 == 0), h=32)
        img = np.roll(img, shake(t, BRO, 0.4, 4), 1)
        blink_in(img, t, BRO, (255, 160, 80), 0.4)
        return img
    if t < VOW:                                                                         # veziri gözünün önünde öldürüyorlar
        u = t - CRADLE
        vgrad(img, [(14, 8, 14), (50, 16, 24), (96, 34, 34)], 0, 200)                    # gece, saray avlusu
        cv2.rectangle(img, (0, 70), (CW, 200), (110, 70, 50), -1)
        for x in range(10, CW, 30):                                                     # revak kemerleri
            cv2.ellipse(img, (x + 10, 120), (11, 16), 0, 180, 360, (40, 30, 34), -1); cv2.rectangle(img, (x - 1, 120), (x + 21, 170), (40, 30, 34), -1)
        cv2.rectangle(img, (0, 66), (CW, 72), TS, -1)
        img[200:] = (60, 64, 76)
        for x in range(0, CW, 10):
            img[206 + (x // 10) % 2 * 8, x:x + 6] = (80, 84, 96)
        mob = [(118 + k * 12 + (k % 2) * 3, 214 + (k % 3) * 6) for k in range(6)]
        for k, (jx, jy) in enumerate(mob):                                              # isyancılar, meşaleler
            janissary(img, jx, jy, t, k, torch=(k % 2 == 0), h=34)
        glow(img, 150, 170, 70, (255, 140, 60), 0.3)
        fall = u > 1.3
        vx = int(64 + min(u, 1.3) * 26)                                                  # vezir (beyaz kaftan) isyancılara yürüyor
        if not fall:
            figure(img, vx, 222, 40, TW, None, arms='none', legs=TS)
            cv2.ellipse(img, (vx, 186), (6, 7), 0, 180, 360, TW, -1)
            cv2.rectangle(img, (vx - 3, 192), (vx + 3, 196), (210, 214, 222), -1)
        else:
            cv2.ellipse(img, (vx + 8, 220), (16, 4), 0, 0, 360, TW, -1)                  # yere düşmüş
            cv2.ellipse(img, (vx - 8, 218), (5, 4), 0, 0, 360, TW, -1)
        L = np.zeros_like(img)                                                          # genç padişah (önde, solda) bakıyor
        figure(L, 36, 250, 70, KZL, None, arms='none', legs=KZD)
        cv2.rectangle(L, (26, 200), (30, 250), FUR, -1); cv2.rectangle(L, (42, 200), (46, 250), FUR, -1)
        sultan_kavuk(L, 36, 186, 1.3)
        m = L.sum(-1) > 0; e = cv2.dilate(m.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
        img[e & ~m] = OUT; img[m] = L[m]
        if fall and u < 1.5:
            flash(img, (200, 30, 30), 0.55 * (1 - (u - 1.3) / 0.2))
        img = zoom(img, 96, 186, 1.12)
        return np.roll(img, shake(t, CRADLE + 1.3, 0.4, 5), 1)
    if t < RUN:                                                                         # intikam yemini
        u = t - VOW
        vgrad(img, [(20, 6, 10), (70, 14, 20), (130, 30, 30)], 0, CH)
        rays(img, 90, 120, t, 20, 60, 90, (226, 52, 44), 2)
        glow(img, 90, 130, 90, (226, 52, 44), 0.3)
        murad_bust(img, 90, 144, t)
        if u < 0.18:
            flash(img, (255, 236, 190), 0.5 * (1 - u / 0.18))
        img = zoom(img, 90, 140, 1.0 + min(u, 2.4) * 0.06)
        return np.roll(img, shake(t, VOW, 0.4, 4), 1)
    if t < N_ST:                                                                        # elebaşlarını tek tek cezalandırıyor
        u = t - RUN
        palace_bg(img, t)
        L = np.zeros_like(img)                                                          # padişah sağda, kılıcı uzatmış
        figure(L, 146, 216, 76, KZL, None, arms='none', legs=KZD)
        cv2.rectangle(L, (135, 162), (139, 216), FUR, -1); cv2.rectangle(L, (153, 162), (157, 216), FUR, -1)
        sultan_kavuk(L, 146, 146, 1.4)
        cv2.line(L, (136, 172), (110, 162), KZL, 3); cv2.line(L, (110, 162), (84, 152), (230, 234, 240), 2)
        m = L.sum(-1) > 0; e = cv2.dilate(m.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
        img[e & ~m] = OUT; img[m] = L[m]
        for k in range(4):
            jx = 16 + k * 26; ht = RUN + k * 0.27
            if t < ht:
                janissary(img, jx, 212, t, k, torch=(k % 2 == 0), h=50)
            else:
                v = t - ht
                cv2.ellipse(img, (jx, 210), (14, 5), 0, 0, 360, (30, 78, 118), -1)        # yere düştü
                cv2.fillPoly(img, [np.array([(jx + 10, 212), (jx + 20, 212), (jx + 17, 196), (jx + 13, 196)])], TW)
                if v < 0.12:
                    glow(img, jx, 190, 40, (255, 236, 190), 0.8 * (1 - v / 0.12))
        k = min(3, int(max(0, u) / 0.27))
        return np.roll(img, shake(t, RUN + k * 0.27, 0.2, 4), 1)
    u = t - N_ST                                                                        # Bağdat
    vgrad(img, [(60, 30, 50), (180, 90, 80), (250, 170, 110), (255, 210, 140)], 0, 186)
    cv2.circle(img, (40, 160), 16, (255, 220, 150), -1); glow(img, 40, 160, 60, (255, 200, 130), 0.35)
    img[186:] = (190, 140, 90)
    rng = np.random.default_rng(4)
    for _ in range(90):
        img[int(rng.uniform(188, CH)), int(rng.uniform(0, CW))] = (220, 170, 110)
    for (px, ph) in ((16, 0), (164, 1)):                                                 # Bağdat: hurmalar, kubbe, surlar
        cv2.line(img, (px, 186), (px + 3, 140), (110, 70, 50), 2)
        for a in range(6):
            ang = a / 6 * 6.28 + 0.3 * math.sin(t * 2 + ph)
            cv2.line(img, (px + 3, 140), (int(px + 3 + math.cos(ang) * 14), int(140 + math.sin(ang) * 6 + 4)), (80, 88, 50), 2)
    cv2.rectangle(img, (30, 120), (150, 186), (200, 140, 104), -1)
    cv2.rectangle(img, (100, 120), (150, 186), (150, 96, 70), -1)
    for x in range(30, 151, 7):
        cv2.rectangle(img, (x, 114), (x + 4, 120), (200, 140, 104) if x < 100 else (150, 96, 70), -1)
    for x in (30, 90, 150):
        cv2.rectangle(img, (x - 8, 100), (x + 8, 186), (220, 164, 124), -1)
    cv2.ellipse(img, (70, 100), (14, 14), 0, 180, 360, (60, 120, 160), -1)               # turkuaz kubbe
    cv2.ellipse(img, (66, 96), (5, 6), 0, 180, 360, (120, 180, 210), -1)
    flagpole(img, 90, 102, t, 1.0)
    horse(img, 70, 214, (60, 46, 40), t, 0, 0.2, 1.6)
    cv2.fillPoly(img, [np.array([(65, 194), (75, 194), (77, 206), (63, 206)])], KZL)
    cv2.line(img, (75, 196), (86, 176), (230, 234, 240), 2)                              # kaldırılmış kılıç
    cv2.circle(img, (70, 190), 4, SK2, -1); cv2.ellipse(img, (70, 193), (4, 3), 0, 0, 180, BLK, -1)
    sultan_kavuk(img, 70, 187, 0.6)
    glow(img, 90, 90, 60, GOLD, 0.25)
    stamp(img, t, N_ST + 0.3, y=58)
    name_tag(img, "IV. MURAD")
    return img


PER, PERD, MAIL, MAILD = (70, 46, 34), (40, 28, 24), (150, 156, 168), (100, 106, 118)   # İranlı dev: deri + zırh


def baghdad_bg(img, t):
    vgrad(img, [(60, 30, 50), (180, 90, 80), (250, 170, 110), (255, 210, 140)], 0, 186)
    cv2.circle(img, (40, 160), 16, (255, 220, 150), -1); glow(img, 40, 160, 60, (255, 200, 130), 0.35)
    img[186:] = (190, 140, 90)
    rng = np.random.default_rng(4)
    for _ in range(90):
        img[int(rng.uniform(188, CH)), int(rng.uniform(0, CW))] = (220, 170, 110)
    for (px, ph) in ((16, 0), (164, 1)):                                                 # hurmalar
        cv2.line(img, (px, 186), (px + 3, 140), (110, 70, 50), 2)
        for a in range(6):
            ang = a / 6 * 6.28 + 0.3 * math.sin(t * 2 + ph)
            cv2.line(img, (px + 3, 140), (int(px + 3 + math.cos(ang) * 14), int(140 + math.sin(ang) * 6 + 4)), (80, 88, 50), 2)
    cv2.rectangle(img, (30, 120), (150, 186), (200, 140, 104), -1)                        # surlar
    cv2.rectangle(img, (100, 120), (150, 186), (150, 96, 70), -1)
    for x in range(30, 151, 7):
        cv2.rectangle(img, (x, 114), (x + 4, 120), (200, 140, 104) if x < 100 else (150, 96, 70), -1)
    for x in (30, 90, 150):
        cv2.rectangle(img, (x - 8, 100), (x + 8, 186), (220, 164, 124), -1)
    cv2.ellipse(img, (70, 100), (14, 14), 0, 180, 360, (60, 120, 160), -1)               # turkuaz kubbe
    cv2.ellipse(img, (66, 96), (5, 6), 0, 180, 360, (120, 180, 210), -1)


def taj(img, x, y, k=1.0):
    """Kızılbaş tacı: beyaz sarık + uzun kırmızı külah (alt kenar y)."""
    cv2.ellipse(img, (x, int(y - 4 * k)), (int(9 * k), int(6 * k)), 0, 0, 360, TW, -1)
    cv2.line(img, (int(x - 8 * k), int(y - 5 * k)), (int(x + 8 * k), int(y - 3 * k)), TS, 1)
    cv2.fillPoly(img, [np.array([(int(x - 4 * k), int(y - 8 * k)), (int(x + 4 * k), int(y - 8 * k)), (int(x + 2 * k), int(y - 26 * k)), (int(x - 2 * k), int(y - 26 * k))])], (226, 52, 44))
    cv2.line(img, (int(x + 2 * k), int(y - 8 * k)), (int(x + 1 * k), int(y - 26 * k)), (150, 26, 30), max(1, int(k)))


def outline_paste(img, L, col=None):
    m = L.sum(-1) > 0; e = cv2.dilate(m.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
    img[e & ~m] = OUT if col is None else col; img[m] = L[m]


def giant(img, x, yb, t, h=110, sword_up=True, roar=False):
    """Dev İranlı savaşçı (önden): zırhlı gövde, kızılbaş tacı, kocaman bıyık, iri kılıç."""
    L = np.zeros_like(img)
    figure(L, x, yb, h, MAIL, None, arms='none', legs=PERD)
    k = h / 40; hy = int(yb - h + 5 * k)
    cv2.rectangle(L, (x - int(7 * k), int(hy + 9 * k)), (x + int(7 * k), int(hy + 11 * k)), PER, -1)    # kemer
    cv2.rectangle(L, (x - int(2 * k), int(hy + 4 * k)), (x + int(2 * k), int(hy + 14 * k)), MAILD, -1)
    for sx in (-1, 1):                                                                  # çatık kaş + göz
        cv2.line(L, (x + sx * int(1 * k), int(hy - 1 * k)), (x + sx * int(4 * k), int(hy - 2 * k)), BLK, max(1, int(k)))
        L[int(hy), x + sx * int(2 * k)] = BLK
    cv2.line(L, (x - int(4 * k), int(hy + 2 * k)), (x + int(4 * k), int(hy + 2 * k)), BLK, max(1, int(k)))  # bıyık
    if roar:
        cv2.ellipse(L, (x, int(hy + 3.2 * k)), (int(1.6 * k), int(1.2 * k)), 0, 0, 360, (90, 16, 26), -1)
    taj(L, x, int(hy - 3.5 * k), k * 0.7)
    ax, ay = x + int(8 * k), int(hy + 4 * k)
    sw = 2 * math.sin(t * 5)
    if sword_up:
        cv2.line(L, (x + int(5 * k), int(hy + 6 * k)), (ax, ay - int(4 * k)), MAIL, max(2, int(2 * k)))
        cv2.line(L, (ax, ay - int(4 * k)), (int(ax + 6 * k + sw), int(ay - 22 * k)), (230, 234, 240), max(2, int(1.2 * k)))
        cv2.line(L, (ax - int(2 * k), ay - int(5 * k)), (ax + int(3 * k), ay - int(3 * k)), GOLD, max(1, int(k)))
    outline_paste(img, L)


def giant_bust(img, x, y, t):
    """Yakın plan: bağıran dev. Ağız açık, kalın kaşlar, zırh."""
    cv2.ellipse(img, (x, y + 56), (70, 28), 0, 180, 360, MAIL, -1); cv2.rectangle(img, (x - 70, y + 56), (x + 70, CH), MAIL, -1)
    for yy in range(y + 60, CH, 6):                                                      # zincir zırh deseni
        for xx in range(x - 66, x + 63, 6):
            img[yy, xx + (yy // 6) % 2 * 3] = MAILD
    cv2.rectangle(img, (x - 12, y + 18), (x + 12, y + 40), SK3, -1)
    cv2.ellipse(img, (x, y + 2), (22, 26), 0, 0, 360, SK2, -1)
    cv2.ellipse(img, (x + 9, y + 4), (13, 22), 0, -70, 90, SK3, -1)
    cv2.fillPoly(img, [np.array([(x - 18, y - 8), (x - 4, y - 1), (x - 4, y + 2), (x - 18, y - 5)])], BLK)
    cv2.fillPoly(img, [np.array([(x + 4, y - 1), (x + 18, y - 8), (x + 18, y - 5), (x + 4, y + 2)])], BLK)
    for sx in (-1, 1):
        cv2.ellipse(img, (x + sx * 10, y + 4), (5, 3), 0, 0, 360, TW, -1); cv2.circle(img, (x + sx * 10 - sx, y + 4), 2, BLK, -1)
    cv2.ellipse(img, (x, y + 20), (9, 8), 0, 0, 360, (90, 16, 26), -1)                    # bağıran ağız
    cv2.rectangle(img, (x - 6, y + 13), (x + 6, y + 15), TW, -1)
    cv2.fillPoly(img, [np.array([(x - 22, y + 18), (x - 6, y + 10), (x + 6, y + 10), (x + 22, y + 18), (x + 8, y + 13), (x - 8, y + 13)])], BLK)   # dev bıyık
    taj(img, x, y - 16, 2.4)


def s_murad(t):
    """IV. Murad: dev İranlı meydan okur, saflardan padişah çıkar, tek darbe, Bağdat (düello efsanedir)."""
    img = np.zeros((CH, CW, 3), np.uint8)
    if t < BRO:                                                                         # dev meydan okuyor
        u = t - NENE
        baghdad_bg(img, t)
        giant(img, 112, 236, t, 88, True, roar=(u % 0.6) < 0.3)
        for k in range(7):                                                              # Osmanlı safları
            janissary(img, 4 + k * 10, 250 + (k % 2) * 6, t, k, h=40)
        img = zoom(img, 96, 186, 1.15)
        blink_in(img, t, NENE, CREAM, 0.35)
        return np.roll(img, shake(t, NENE, 0.3, 3), 1)
    if t < CRADLE:                                                                      # "En cesurunuz çıksın!"
        u = t - BRO
        vgrad(img, [(60, 30, 50), (180, 90, 80), (250, 170, 110)], 0, CH)
        rays(img, 90, 120, t, 18, 60, 90, (226, 52, 44), 2)
        giant_bust(img, 90, 140, t)
        img = zoom(img, 90, 150, 1.0 + u * 0.12)
        return np.roll(img, shake(t, BRO, 0.6, 6), 1)
    if t < VOW:                                                                         # saflardan biri çıkıyor (siluet)
        u = t - CRADLE
        baghdad_bg(img, t)
        for k in range(9):
            jx = 6 + k * 20
            if abs(jx - 90) > 12:
                janissary(img, jx, 214 + (k % 2) * 4, 0.0, k, h=40)
        L = np.zeros_like(img)                                                          # karşı ışıkta kim olduğu belli değil
        yb = int(232 - min(u, 2.0) * 10)
        glow(img, 90, yb - 40, 50, GOLD, 0.25)
        figure(L, 90, yb, 64, (20, 16, 40), None, arms='none', ph=t * 8, legs=(20, 16, 40))
        L[L.sum(-1) > 0] = (20, 16, 40)
        cv2.ellipse(L, (90, yb - 64), (10, 13), 0, 0, 360, (20, 16, 40), -1)
        outline_paste(img, L, (255, 214, 60))
        cv2.line(img, (100, yb - 34), (118, yb - 54), (230, 234, 240), 2)               # kılıcı parlıyor
        return zoom(img, 90, 180, 1.2 + u * 0.06)
    if t < RUN:                                                                         # "Bu PADİŞAH'tı!"
        u = t - VOW
        vgrad(img, [(60, 30, 50), (180, 90, 80), (250, 170, 110), (255, 210, 140)], 0, CH)
        rays(img, 90, 120, t, 20, 60, 90, GOLD, 2)
        glow(img, 90, 130, 90, GOLD, 0.3)
        murad_bust(img, 90, 144, t)
        if u < 0.2:
            flash(img, (255, 236, 190), 0.7 * (1 - u / 0.2))
        img = zoom(img, 90, 140, 1.0 + min(u, 2.4) * 0.05)
        return np.roll(img, shake(t, VOW, 0.4, 5), 1)
    if t < N_ST:                                                                        # tek kılıç darbesi
        u = t - RUN
        baghdad_bg(img, t)
        hit = u > 0.3
        if not hit:
            giant(img, 124, 236, t, 88, True)
        else:                                                                           # dev sırtüstü yere seriliyor
            L = np.zeros_like(img)
            cv2.rectangle(L, (100, 226), (148, 238), MAIL, -1); cv2.rectangle(L, (120, 226), (124, 238), PER, -1)
            cv2.rectangle(L, (82, 228), (100, 232), PERD, -1); cv2.rectangle(L, (82, 233), (100, 237), PERD, -1)   # bacaklar
            cv2.circle(L, (156, 231), 8, SK2, -1)
            cv2.line(L, (152, 234), (160, 234), BLK, 2)
            cv2.ellipse(L, (166, 231), (5, 8), 0, 0, 360, TW, -1)                        # düşmüş taç
            cv2.line(L, (118, 244), (150, 246), (230, 234, 240), 2)                      # elinden düşen kılıç
            outline_paste(img, L)
        L = np.zeros_like(img)                                                          # padişah, kılıç savurmuş
        mx = int(46 + min(u, 0.3) * 60)
        figure(L, mx, 240, 72, KZL, None, arms='none', legs=KZD)
        cv2.rectangle(L, (mx - 10, 184), (mx - 6, 240), FUR, -1); cv2.rectangle(L, (mx + 6, 184), (mx + 10, 240), FUR, -1)
        sultan_kavuk(L, mx, 168, 1.3)
        if not hit:
            cv2.line(L, (mx + 8, 190), (mx + 12, 170), KZL, 3); cv2.line(L, (mx + 12, 170), (mx + 6, 140), (230, 234, 240), 2)
        else:
            cv2.line(L, (mx + 8, 190), (mx + 22, 200), KZL, 3); cv2.line(L, (mx + 22, 200), (mx + 50, 214), (230, 234, 240), 2)
        outline_paste(img, L)
        if 0.3 < u < 0.5:                                                               # kılıç izi
            cv2.ellipse(img, (mx + 20, 190), (60, 44), 0, -80, 40, (255, 236, 190), 3)
            flash(img, (255, 236, 190), 0.6 * (1 - (u - 0.3) / 0.2))
        img = zoom(img, 92, 196, 1.15)
        return np.roll(img, shake(t, RUN + 0.3, 0.4, 6), 1)
    baghdad_bg(img, t)                                                                  # Bağdat alındı
    flagpole(img, 90, 102, t, 1.0)
    horse(img, 70, 214, (60, 46, 40), t, 0, 0.2, 1.6)
    cv2.fillPoly(img, [np.array([(65, 194), (75, 194), (77, 206), (63, 206)])], KZL)
    cv2.line(img, (75, 196), (86, 176), (230, 234, 240), 2)                              # kaldırılmış kılıç
    cv2.circle(img, (70, 190), 4, SK2, -1); cv2.ellipse(img, (70, 193), (4, 3), 0, 0, 180, BLK, -1)
    sultan_kavuk(img, 70, 187, 0.6)
    glow(img, 90, 90, 60, GOLD, 0.25)
    stamp(img, t, N_ST + 0.3, y=58)
    name_tag(img, "IV. MURAD")
    return img


# ================================================================= 4) ADRIAN CARTON DE WIART ("öldürülemeyen asker")
KH, KHD, KHL = (120, 130, 70), (80, 88, 50), (176, 166, 150)               # haki üniforma


def carton_bust(img, x, y, t):
    """Yakın plan: haki general üniforması, kırmızı yaka işaretleri, siper kasketi, bıyık, siyah göz bandı."""
    cv2.ellipse(img, (x, y + 52), (58, 24), 0, 180, 360, KH, -1); cv2.rectangle(img, (x - 58, y + 52), (x + 58, CH), KH, -1)
    cv2.ellipse(img, (x + 22, y + 56), (38, 22), 0, 180, 360, KHD, -1); cv2.rectangle(img, (x + 14, y + 54), (x + 58, CH), KHD, -1)
    cv2.fillPoly(img, [np.array([(x - 14, y + 32), (x + 14, y + 32), (x, y + 62)])], KHL)                       # gömlek
    cv2.fillPoly(img, [np.array([(x - 3, y + 34), (x + 3, y + 34), (x + 2, y + 66), (x - 2, y + 66)])], KHD)    # kravat
    for sx in (-1, 1):
        cv2.rectangle(img, (x + sx * 24 - 5, y + 44), (x + sx * 24 + 5, y + 50), (226, 52, 44), -1)             # kırmızı yaka işareti
    for k, c in enumerate(((226, 52, 44), (30, 78, 118), GOLD, (226, 52, 44))):                                # madalya şeritleri
        cv2.rectangle(img, (x - 44 + k * 6, y + 66), (x - 40 + k * 6, y + 70), c, -1)
    cv2.circle(img, (x - 38, y + 76), 3, (150, 96, 70), -1)                                                     # Viktorya Haçı
    cv2.rectangle(img, (x - 9, y + 16), (x + 9, y + 34), SK3, -1)
    cv2.ellipse(img, (x, y + 2), (17, 23), 0, 0, 360, SK2, -1)
    cv2.ellipse(img, (x + 7, y + 4), (10, 20), 0, -70, 90, SK3, -1)
    cv2.ellipse(img, (x - 18, y + 3), (3, 6), 0, 0, 360, SK3, -1)
    cv2.ellipse(img, (x + 18, y + 4), (3, 5), 0, 0, 360, SK4, -1)                       # yarım kulak
    cv2.line(img, (x - 14, y - 4), (x - 4, y - 3), (110, 70, 50), 2); cv2.line(img, (x + 4, y - 3), (x + 14, y - 4), (110, 70, 50), 2)
    cv2.ellipse(img, (x - 8, y + 2), (4, 2), 0, 0, 360, TW, -1); cv2.circle(img, (x - 8, y + 2), 1, (30, 78, 118), -1)
    cv2.ellipse(img, (x + 8, y + 2), (6, 5), 0, 0, 360, BLK, -1)                         # siyah göz bandı
    cv2.line(img, (x - 17, y - 6), (x + 17, y + 6), BLK, 1)
    cv2.line(img, (x + 1, y + 2), (x + 2, y + 11), SK4, 1)
    cv2.fillPoly(img, [np.array([(x - 10, y + 14), (x - 2, y + 12), (x + 2, y + 12), (x + 10, y + 14), (x + 6, y + 16), (x - 6, y + 16)])], (110, 70, 50))   # bıyık
    cv2.line(img, (x - 4, y + 19), (x + 4, y + 19), (150, 70, 60), 1)
    cv2.ellipse(img, (x, y - 14), (22, 9), 0, 0, 360, KH, -1)                            # siper kasket
    cv2.rectangle(img, (x - 18, y - 22), (x + 18, y - 12), KH, -1)
    cv2.rectangle(img, (x - 18, y - 14), (x + 18, y - 11), (226, 52, 44), -1)            # kırmızı general bandı
    cv2.ellipse(img, (x, y - 10), (20, 4), 0, 0, 180, (40, 28, 24), -1)                  # siper
    cv2.circle(img, (x, y - 18), 2, GOLD, -1)


def s_carton(t):
    img = np.zeros((CH, CW, 3), np.uint8)
    if t < CAUGHT:                                                                      # vuruldu, gözünü kaybetti
        vgrad(img, [(90, 120, 190), (180, 170, 160), (240, 200, 150)], 0, CH)
        cv2.fillPoly(img, [np.array([(0, 230), (60, 200), (120, 214), (CW, 196), (CW, CH), (0, CH)])], (200, 140, 104))
        u = t - PIL
        glow(img, 90, 130, 80, (255, 236, 190), 0.2)
        carton_bust(img, 90, 140, t)
        if u < 0.2:
            flash(img, (255, 236, 190), 0.7 * (1 - u / 0.2))
        return np.roll(img, shake(t, PIL, 0.4, 6), 1)
    if t < INSIDE:                                                                      # sahra hastanesi
        u = t - CAUGHT
        vgrad(img, [(150, 140, 100), (200, 180, 140), (226, 206, 170)], 0, 200)
        cv2.fillPoly(img, [np.array([(0, 0), (90, 30), (CW, 0)])], (176, 166, 150))
        img[200:] = (110, 90, 70)
        cv2.rectangle(img, (110, 190), (176, 196), (100, 106, 118), -1)                  # sedye
        jump = int(6 * math.sin(min(1.0, max(0.0, (u - 0.9) / 0.3)) * math.pi)) if u > 0.9 else 0
        figure(img, 46, 214 - jump, 44, (246, 242, 232), None, arms='none', legs=(100, 106, 118))   # doktor
        img[176 - jump, 44] = BLK; img[176 - jump, 48] = BLK
        cv2.line(img, (40, 170 - jump), (52, 170 - jump), (210, 214, 222), 1)           # doktor alın aynası bandı
        figure(img, 120, 214, 46, KH, None, arms='none', legs=KHD)                       # Carton
        cv2.rectangle(img, (115, 168), (125, 172), KH, -1); cv2.rectangle(img, (115, 171), (125, 172), (226, 52, 44), -1)
        img[176, 122] = BLK; img[176, 121] = BLK
        cv2.line(img, (114, 186), (104, 170), KH, 3)                                     # kaldırılmış sargılı el
        cv2.circle(img, (103, 168), 3, TW, -1)
        if u > 0.9:
            press_text(img, "!", 46, 150 - jump, 16, (226, 52, 44))
            v = u - 0.9
            if v < 0.15:
                flash(img, (255, 236, 190), 0.6 * (1 - v / 0.15))
            img = np.roll(img, shake(t, CAUGHT + 0.9, 0.4, 5), 1)
        return zoom(img, 84, 190, 1.75)
    if t < ESCAPE:                                                                      # uçak denize düştü, yüzüyor
        u = t - INSIDE
        vgrad(img, [(10, 8, 20), (20, 16, 40), (36, 28, 66)], 0, 150)
        stars(img, t, 100)
        cv2.circle(img, (40, 40), 9, (230, 236, 250), -1); glow(img, 40, 40, 34, (200, 210, 255), 0.3)
        A.sea(img, 150, t)
        sink = min(1.0, u / 2.0)
        py = int(150 + sink * 26)
        cv2.fillPoly(img, [np.array([(30, py), (60, py - 30), (70, py - 30), (52, py)])], (100, 106, 118))   # batan uçağın kuyruğu
        cv2.line(img, (60, py - 30), (70, py - 30), (150, 156, 168), 1)
        cv2.circle(img, (46, py - 6), 4 + int(math.sin(t * 20)), (255, 160, 60), -1); glow(img, 46, py - 6, 26, (255, 140, 60), 0.4)
        cv2.fillPoly(img, [np.array([(140, 150), (CW, 140), (CW, 170), (150, 162)])], (200, 170, 120))         # kıyı
        sx = int(70 + u * 26); sy = 162 + int(math.sin(t * 6) * 1.5)
        cv2.circle(img, (sx, sy), 4, SK2, -1); img[sy - 1, sx + 1:sx + 3] = BLK                                 # yüzen kafa + bant
        for k in (-1, 1):
            cv2.line(img, (sx + k * 4, sy + 2), (sx + k * 9, sy + int(2 * math.sin(t * 8 + k))), SK3, 2)
        return zoom(img, 100, 158, 1.4)
    u = t - ESCAPE                                                                      # 62 yaşında esir kampından kaçış
    vgrad(img, [(10, 8, 20), (20, 16, 40), (36, 28, 66), (60, 42, 96)], 0, 200)
    stars(img, t, 90)
    cv2.circle(img, (150, 36), 10, (230, 236, 250), -1); glow(img, 150, 36, 36, (200, 210, 255), 0.3)
    cv2.fillPoly(img, [np.array([(0, 200), (40, 150), (140, 150), (CW, 190), (CW, 200)])], (36, 50, 40))
    cv2.rectangle(img, (40, 96), (130, 152), (100, 106, 118), -1)                        # İtalyan şatosu
    cv2.rectangle(img, (100, 70), (124, 152), (100, 106, 118), -1)
    cv2.rectangle(img, (112, 70), (124, 152), (60, 64, 76), -1)
    for x in range(40, 131, 6):
        cv2.rectangle(img, (x, 91), (x + 3, 96), (100, 106, 118), -1)
    cv2.rectangle(img, (106, 82), (110, 88), (255, 200, 110), -1)
    img[200:] = (24, 30, 26)
    cv2.ellipse(img, (40, 204), (10, 5), 0, 0, 360, (12, 10, 16), -1)                    # tünel ağzı
    x = int(44 + u * 34); yb = 214
    figure(img, x, yb, 38, (110, 70, 50), None, arms='none', ph=t * 14, legs=(70, 46, 34))   # köylü kılığında
    cv2.ellipse(img, (x, yb - 35), (6, 3), 0, 180, 360, (70, 46, 34), -1)
    img[yb - 33, x + 1:x + 3] = BLK
    stamp(img, t, ESCAPE + 0.3)
    name_tag(img, "CARTON DE WIART")
    return img


# ================================================================= SON KART
_THUMBS = {}


def _thumbs():
    if not _THUMBS:
        spec = [(s_kerak, 9.4, (20, 88, 160, 263)), (s_baldwin, 16.4, (20, 60, 160, 235)),
                (s_murad, 26.0, (34, 50, 174, 225)), (s_carton, 31.5, (20, 80, 160, 255))]
        for k, (fn, tt, (x0, y0, x1, y1)) in enumerate(spec):
            _THUMBS[k] = cv2.resize(fn(tt)[y0:y1, x0:x1], (64, 80), interpolation=cv2.INTER_AREA)
    return _THUMBS


def s_end(t):
    img = new(NIGHT + [(100, 60, 120), (220, 110, 120)], 230); stars(img, t, 200)
    img[230:] = (20, 16, 40)
    th = _thumbs()
    rng = np.random.default_rng(int(t * 8))
    for i, (dx, dy) in enumerate([(20, 36), (96, 36), (20, 124), (96, 124)]):
        if t - END - i * 0.1 > 0:
            glow(img, dx + 32, dy + 40, 50, GOLD, 0.25 + 0.12 * math.sin(t * 5 + i))
            cv2.rectangle(img, (dx - 3, dy - 3), (dx + 66, dy + 82), (120, 70, 20), -1)
            cv2.rectangle(img, (dx - 2, dy - 2), (dx + 65, dy + 81), GOLD, -1)
            img[dy:dy + 80, dx:dx + 64] = th[i]
            if i == 1:                                                                    # "bence en aura" seçimi
                cv2.rectangle(img, (dx - 4, dy - 4), (dx + 67, dy + 83), (255, 250, 200), 1)
            cv2.rectangle(img, (dx + 2, dy + 2), (dx + 13, dy + 13), (20, 16, 40), -1)
            cv2.rectangle(img, (dx + 2, dy + 2), (dx + 13, dy + 13), GOLD, 1)
            press_text(img, str(i + 1), dx + 8, dy + 8, 8, GOLD)
    for _ in range(14):
        x, y = int(rng.uniform(4, 176)), int(rng.uniform(14, 216))
        img[y, x] = (255, 240, 170)
    return img


def frame_at(t):
    if t < BAL:
        img = s_kerak(t)
    elif t < NENE:
        img = s_baldwin(t)
    elif t < PIL:
        img = s_murad(t)
    elif t < END:
        img = s_carton(t)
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
