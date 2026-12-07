"""EŞİK – Tarihin En Aura Anları #7. 8-bit, seslendirmesiz (Aura Farming 1:14.5, kullanıcı Instagram'dan ekler).
B1 formülü: tek duygu = "vay be, helal olsun" (tek adamın ölümcül anda soğukkanlı meydan okuması).
Dörtlü: II. Abdülhamid (açılış, Yıldız suikastı 1905) / Jül Sezar (korsanlar) / Leonidas ("Gel de al!") / Yıldırım Bayezid (Niğbolu 1396).
Açılış kuralı: ilk karede büyük insan + 1. sn'de ölümcül tehlike (bomba)."""
import math, sys, importlib.util
import numpy as np, cv2
sys.path.insert(0, '/home/user/Ismailguler0/.claude/skills/sekiz-bit-aksam-video/scripts')
_sp = importlib.util.spec_from_file_location('aura6m', '/home/user/esik-araclar/aura/aura6.py')
M = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(M)
A, B = M.A, M.B
from pix8 import signature, captions
from ymotor import CW, CH, BAY, pal8, glow, press_text, vgrad, flash, shake
import os as _os

new, stars, figure = A.new, A.stars, A.figure
zoom, rays, name_tag, blink_in, outline_paste, horse, lit = M.zoom, M.rays, M.name_tag, M.blink_in, M.outline_paste, M.horse, M.lit
SK1, SK2, SK3, SK4 = M.SK1, M.SK2, M.SK3, M.SK4
TW, TM, TS, BLK, GOLD, GOLDD, CREAM, OUT, NIGHT = M.TW, M.TM, M.TS, M.BLK, M.GOLD, M.GOLDD, M.CREAM, M.OUT, M.NIGHT
RED, RD, RDD = (226, 52, 44), (150, 26, 30), (90, 16, 26)
COAT, COATD = (44, 40, 60), (20, 16, 40)
GREY, GREYD, GREYL = (150, 156, 168), (100, 106, 118), (210, 214, 222)
BRONZE, BRONZED, BRONZEL = (190, 130, 40), (150, 96, 70), (255, 214, 60)
BROWN, BROWND = (110, 70, 50), (70, 46, 34)


def stamp(*a, **k):
    if not _os.environ.get('KAPAK'):
        B.stamp(*a, **k)


DUR, FPS, SIG_T = 41.8, 30, 39.6
SHOT, DROP, CATCH, PARDON = 1.0, 3.99, 6.18, 8.35
CAES, RANSOM, LAUGH, THREAT, KEPT = 10.53, 12.7, 14.88, 15.95, 17.06
ARMY, DEMAND, FEW, REPLY, WALL, L_ST = 19.23, 21.41, 22.4, 25.0, 27.4, 28.5
HORSE, WIFE, LAND, NO, CHARGE, END = 30.12, 32.3, 34.47, 35.56, 36.65, 38.8
MUSIC = dict(style='yok')
CY1, CY2 = A.CY1, A.CY2
CAPS = [(0.0, END, "Tarihin En [Aura] Anları #7", 230),
        (0.0, SHOT, "[1905]. Padişah camiden çıkıyor...", CY1),
        (SHOT, DROP, "...yanında [BOMBA PATLIYOR]!", CY1),
        (DROP, CATCH, "[26] kişi ölüyor...", CY1),
        (DROP + 0.6, CATCH, "Padişah [kılını bile] kıpırdatmıyor", CY2),
        (CATCH, PARDON, "Suikastçıyı [yakalıyorlar]...", CY1),
        (PARDON, CAES, "[Affediyor]... ve kendi [AJANI] yapıyor!", CY1),
        (CAES, RANSOM, "Korsanlar genç [Sezar]'ı kaçırıyor", CY1),
        (RANSOM, LAUGH, "[20 talent] fidye istiyorlar", CY1),
        (LAUGH, THREAT, "Sezar gülüyor: \"Ben [50] ederim!\"", CY1),
        (THREAT, KEPT, "\"Çıkınca [hepinizi yakalayacağım]!\"", CY1),
        (KEPT, ARMY, "Çıktı... ve [hepsini yakaladı]!", CY1),
        (ARMY, DEMAND, "Dev [Pers ordusu] geliyor...", CY1),
        (DEMAND, FEW, "\"[Silahlarınızı] bırakın!\"", CY1),
        (FEW, REPLY, "Karşılarında sadece [300] Spartalı", CY1),
        (REPLY, WALL, "Cevabı: \"[GEL DE AL!]\"", CY1),
        (WALL, L_ST, "Dar geçitte [duvar] gibi duruyorlar", CY1),
        (L_ST, HORSE, "Günlerce [geçit vermiyorlar]!", CY1),
        (HORSE, WIFE, "[1396]. Dev [Haçlı ordusu] geliyor", CY1),
        (WIFE, LAND, "\"Gök düşse [mızraklarımızla] tutarız!\"", CY1),
        (LAND, NO, "Ama biri [şimşek gibi] geliyor...", CY1),
        (NO, CHARGE, "[YILDIRIM] BAYEZİD!", CY1),
        (CHARGE, END, "Haçlıları [bir günde] dağıtıyor!", CY1),
        (END + 0.2, DUR, "Bence en [AURA] [4]... ama sence?", 1312),
        (END + 0.5, DUR, "Bölüm 8: [gümüş kollu] Türk", 1398)]
SFX = [(0.0, 'whoosh'), (SHOT, 'boom'), (SHOT, 'crash'), (SHOT + 0.05, 'glare'), (SHOT + 0.3, 'rumble'),
       (DROP, 'farboom'), (DROP + 0.6, 'chime'), (CATCH, 'whoosh'), (CATCH + 0.1, 'crash'), (PARDON, 'boom'), (PARDON + 0.05, 'sparkle'),
       (CAES, 'whoosh'), (CAES + 0.1, 'wind'), (RANSOM, 'tick'), (RANSOM + 0.3, 'tick'), (LAUGH, 'boom'), (LAUGH + 0.05, 'chime'),
       (THREAT, 'boom'), (THREAT + 0.05, 'glare'), (KEPT, 'crash'), (KEPT + 0.3, 'boom'), (KEPT + 0.35, 'sparkle'),
       (ARMY, 'farboom'), (ARMY + 0.2, 'rumble'), (DEMAND, 'boom'), (FEW, 'wind'), (REPLY, 'boom'), (REPLY + 0.05, 'glare'),
       (WALL, 'crash'), (WALL + 0.4, 'crash'), (L_ST, 'boom'), (L_ST + 0.05, 'sparkle'),
       (HORSE, 'whoosh'), (HORSE + 0.1, 'rumble'), (WIFE, 'boom'), (WIFE + 0.05, 'chime'), (LAND, 'wind'), (LAND + 0.4, 'crash'),
       (NO, 'boom'), (NO + 0.05, 'glare'), (NO + 0.25, 'sparkle'), (CHARGE, 'rumble'), (CHARGE + 0.25, 'boom'), (CHARGE + 0.3, 'chime'),
       (END, 'whoosh'), (SIG_T + 0.05, 'chime')]


def eyes(img, x, y, sp=9, col=(40, 28, 24), brow='calm', bcol=BLK):
    for sx in (-1, 1):
        ex = x + sx * sp
        cv2.ellipse(img, (ex, y), (5, 2), 0, 0, 360, TW, -1)
        cv2.circle(img, (ex, y), 2, col, -1); img[y - 1, ex - 1] = TW
        cv2.line(img, (ex - 5, y - 2), (ex + 5, y - 2), BLK, 1)
        if brow == 'calm':
            cv2.line(img, (ex - 6, y - 6), (ex + 5, y - 6 + (1 if sx < 0 else -1) * 0), bcol, 2)
        elif brow == 'angry':
            cv2.line(img, (x + sx * 3, y - 4), (x + sx * 15, y - 8), bcol, 2)
        elif brow == 'up':
            cv2.line(img, (ex - 5, y - 8), (ex + 5, y - 8), bcol, 2)


def head(img, x, y, rx=17, ry=23, skin=(SK2, SK3, SK1)):
    s2, s3, s1 = skin
    cv2.rectangle(img, (x - 9, y + 16), (x + 9, y + 36), s3, -1)
    cv2.ellipse(img, (x, y), (rx, ry), 0, 0, 360, s2, -1)
    cv2.ellipse(img, (x + 7, y + 2), (rx - 7, ry - 3), 0, -70, 90, s3, -1)
    cv2.ellipse(img, (x - 8, y - 4), (5, 7), 0, 0, 360, s1, -1)
    cv2.ellipse(img, (x - rx, y + 2), (3, 6), 0, 0, 360, s3, -1); cv2.ellipse(img, (x + rx, y + 2), (3, 6), 0, 0, 360, SK4, -1)
    cv2.line(img, (x + 1, y + 2), (x + 3, y + 11), SK4, 1)


def mouth(img, x, y, kind='calm'):
    if kind == 'calm':
        cv2.line(img, (x - 4, y), (x + 4, y), (150, 70, 60), 1)
    elif kind == 'laugh':
        cv2.ellipse(img, (x, y), (7, 5), 0, 0, 180, RDD, -1); cv2.line(img, (x - 6, y), (x + 6, y), TW, 2)
    elif kind == 'shout':
        cv2.ellipse(img, (x, y + 1), (6, 6), 0, 0, 360, RDD, -1); cv2.line(img, (x - 4, y - 3), (x + 4, y - 3), TW, 1)


# ================================================================= 1) II. ABDÜLHAMİD – YILDIZ SUİKASTI (1905)
def yildiz_bg(img, t):
    vgrad(img, [(60, 120, 160), (120, 180, 210), (230, 246, 250)], 0, 200)
    cv2.rectangle(img, (104, 92), (176, 200), TM, -1); cv2.rectangle(img, (150, 92), (176, 200), TS, -1)   # Hamidiye Camii
    cv2.ellipse(img, (140, 92), (28, 26), 0, 180, 360, TW, -1); cv2.ellipse(img, (150, 92), (14, 24), 0, 270, 360, TS, -1)
    cv2.line(img, (140, 66), (140, 58), GOLD, 1)
    cv2.rectangle(img, (96, 30), (102, 200), TW, -1); cv2.fillPoly(img, [np.array([(95, 30), (99, 14), (103, 30)])], GREYD)
    cv2.rectangle(img, (94, 70), (104, 74), TS, -1)
    for x in range(112, 176, 14):
        cv2.ellipse(img, (x + 5, 130), (5, 8), 0, 180, 360, GREYD, -1); cv2.rectangle(img, (x, 130), (x + 10, 150), GREYD, -1)
    img[200:] = (176, 166, 150)
    for x in range(0, CW, 12):
        img[206 + (x // 12) % 2 * 8, x:x + 8] = (150, 140, 128)


def carriage(img, x, yb, col=COAT):
    cv2.rectangle(img, (x - 22, yb - 26), (x + 22, yb - 8), col, -1)
    cv2.rectangle(img, (x - 14, yb - 38), (x + 12, yb - 26), col, -1)
    cv2.rectangle(img, (x - 10, yb - 34), (x + 8, yb - 28), (120, 180, 210), -1)
    for wx in (x - 14, x + 14):
        cv2.circle(img, (wx, yb - 6), 7, BROWND, 2); cv2.circle(img, (wx, yb - 6), 1, BROWND, -1)
    cv2.line(img, (x - 22, yb - 18), (x + 22, yb - 18), GOLD, 1)


def hamid_bust(img, x, y, t):
    """II. Abdülhamid: kırmızı fes + siyah püskül, kır kısa sakal, kemerli burun, siyah istanbulin (saygılı, sakin)."""
    cv2.ellipse(img, (x, y + 54), (60, 26), 0, 180, 360, COAT, -1); cv2.rectangle(img, (x - 60, y + 54), (x + 60, CH), COAT, -1)
    cv2.ellipse(img, (x + 22, y + 58), (40, 22), 0, 180, 360, COATD, -1); cv2.rectangle(img, (x + 14, y + 56), (x + 60, CH), COATD, -1)
    cv2.fillPoly(img, [np.array([(x - 10, y + 34), (x + 10, y + 34), (x + 4, y + 70), (x - 4, y + 70)])], TW)
    for k in range(6):
        cv2.circle(img, (x + 12, y + 46 + k * 12), 1, GOLD, -1)
    cv2.line(img, (x - 30, y + 66), (x - 18, y + 66), GOLD, 1); cv2.circle(img, (x - 24, y + 72), 3, GOLD, -1)   # nişan
    head(img, x, y)
    eyes(img, x, y + 2, 9, brow='calm', bcol=(176, 166, 150))
    cv2.fillPoly(img, [np.array([(x - 1, y), (x + 5, y + 10), (x + 1, y + 13), (x - 3, y + 12)])], SK3)   # kemerli burun
    cv2.line(img, (x + 1, y), (x + 5, y + 10), SK4, 1)
    beard = np.array([(x - 17, y + 4), (x - 14, y + 20), (x - 7, y + 30), (x, y + 32), (x + 7, y + 30), (x + 14, y + 20), (x + 17, y + 4),
                      (x + 11, y + 12), (x + 5, y + 17), (x - 5, y + 17), (x - 11, y + 12)])
    cv2.fillPoly(img, [beard], GREY)
    for k in range(5):
        cv2.line(img, (x - 10 + k * 5, y + 18), (x - 9 + k * 5, y + 27), GREYD, 1)
    cv2.ellipse(img, (x, y + 15), (8, 3), 0, 180, 360, GREYL, -1)
    cv2.line(img, (x - 3, y + 18), (x + 3, y + 18), (150, 70, 60), 1)
    cv2.rectangle(img, (x - 15, y - 34), (x + 15, y - 12), RD, -1)                       # fes
    cv2.rectangle(img, (x + 5, y - 34), (x + 15, y - 12), RDD, -1)
    cv2.ellipse(img, (x, y - 34), (15, 3), 0, 0, 360, RED, -1)
    cv2.line(img, (x, y - 35), (x + 13, y - 30), BLK, 2); cv2.line(img, (x + 13, y - 30), (x + 15, y - 18), BLK, 3)   # püskül


def anarchist(img, x, yb, h=60, bow=0):
    L = np.zeros_like(img)
    figure(L, x, yb, h, BROWN, None, arms='none', legs=BROWND)
    k = h / 40; hy = int(yb - h + 5 * k) + bow
    cv2.circle(L, (x, hy), int(5 * k), SK2, -1)
    cv2.line(L, (x - int(3 * k), hy + int(2 * k)), (x + int(3 * k), hy + int(2 * k)), BLK, max(1, int(k)))   # bıyık
    cv2.ellipse(L, (x, hy - int(4 * k)), (int(5 * k), int(4 * k)), 0, 180, 360, COATD, -1)                   # melon şapka
    cv2.line(L, (x - int(7 * k), hy - int(4 * k)), (x + int(7 * k), hy - int(4 * k)), COATD, max(1, int(k)))
    L[hy, x - int(2 * k)] = BLK; L[hy, x + int(2 * k)] = BLK
    outline_paste(img, L)


def guard(img, x, yb, h=60):
    L = np.zeros_like(img)
    figure(L, x, yb, h, (30, 78, 118), 'fez', arms='none', legs=(18, 50, 84), must=True)
    outline_paste(img, L)


def anarchist_bust(img, x, y, t, scared=True):
    """Suikastçı (Belçikalı anarşist): melon şapka, pala bıyık, kahverengi ceket, beyaz yaka; korkmuş bakış."""
    cv2.ellipse(img, (x, y + 54), (56, 24), 0, 180, 360, BROWN, -1); cv2.rectangle(img, (x - 56, y + 54), (x + 56, CH), BROWN, -1)
    cv2.ellipse(img, (x + 22, y + 58), (36, 22), 0, 180, 360, BROWND, -1); cv2.rectangle(img, (x + 14, y + 56), (x + 56, CH), BROWND, -1)
    cv2.fillPoly(img, [np.array([(x - 10, y + 34), (x + 10, y + 34), (x + 3, y + 64), (x - 3, y + 64)])], TW)
    for sx in (-1, 1):                                                                  # ceket yakası
        cv2.line(img, (x + sx * 10, y + 34), (x + sx * 4, y + 66), BROWND if sx < 0 else (50, 32, 24), 2)
    cv2.fillPoly(img, [np.array([(x - 4, y + 36), (x + 4, y + 36), (x + 2, y + 54), (x - 2, y + 54)])], RDD)   # kravat
    head(img, x, y, skin=(SK2, SK3, SK1))
    eyes(img, x, y + 2, 9, brow='up' if scared else 'angry')
    if scared:
        for sx in (-1, 1):
            img[y + 1, x + sx * 9] = TW                                                  # küçülmüş göz bebeği
    cv2.fillPoly(img, [np.array([(x - 14, y + 13), (x - 2, y + 10), (x + 2, y + 10), (x + 14, y + 13), (x + 12, y + 17), (x, y + 13), (x - 12, y + 17)])], BROWND)   # pala bıyık
    cv2.ellipse(img, (x, y + 20), (3, 2), 0, 0, 360, RDD, -1)
    if scared:
        cv2.circle(img, (x + 19, y - 4), 2, (150, 200, 255), -1); cv2.line(img, (x + 19, y - 6), (x + 19, y - 9), (150, 200, 255), 1)   # ter damlası
    cv2.ellipse(img, (x, y - 14), (17, 14), 0, 180, 360, COATD, -1)                     # melon şapka
    cv2.ellipse(img, (x - 4, y - 20), (6, 4), 0, 180, 360, COAT, -1)
    cv2.rectangle(img, (x - 17, y - 17), (x + 17, y - 14), (90, 30, 30), -1)
    cv2.line(img, (x - 24, y - 13), (x + 24, y - 13), COATD, 3)


def guard_bust(img, x, y, t, face=1):
    """Osmanlı muhafızı: fes, lacivert üniforma, altın düğme ve apolet, kalın bıyık; suikastçının koluna uzanıyor."""
    NAVY, NAVYD = (30, 78, 118), (18, 50, 84)
    cv2.ellipse(img, (x, y + 54), (54, 24), 0, 180, 360, NAVY, -1); cv2.rectangle(img, (x - 54, y + 54), (x + 54, CH), NAVY, -1)
    cv2.ellipse(img, (x - face * 22, y + 58), (34, 22), 0, 180, 360, NAVYD, -1)
    cv2.rectangle(img, (min(x - face * 14, x - face * 54), y + 56), (max(x - face * 14, x - face * 54), CH), NAVYD, -1)
    for k in range(5):
        cv2.circle(img, (x, y + 44 + k * 11), 1, GOLD, -1)
    cv2.rectangle(img, (x + face * 30, y + 38), (x + face * 46, y + 42), GOLD, -1)       # apolet
    head(img, x, y, skin=(SK3, SK4, SK2))
    eyes(img, x + face * 2, y + 2, 9, brow='angry')
    cv2.fillPoly(img, [np.array([(x - 13, y + 14), (x, y + 10), (x + 13, y + 14), (x + 9, y + 16), (x, y + 13), (x - 9, y + 16)])], BLK)   # bıyık
    cv2.rectangle(img, (x - 15, y - 34), (x + 15, y - 12), RD, -1)                       # fes
    cv2.rectangle(img, (x + 5, y - 34), (x + 15, y - 12), RDD, -1)
    cv2.ellipse(img, (x, y - 34), (15, 3), 0, 0, 360, RED, -1)
    cv2.line(img, (x, y - 35), (x - 12, y - 28), BLK, 2)


def blast(img, x, y, u):
    """Bomba: genişleyen ateş topu + duman + savrulan parçalar."""
    r = int(14 + 70 * min(1, u / 0.5))
    for k, (rr, c) in enumerate(((r + 18, (100, 106, 118)), (r, (255, 120, 40)), (int(r * 0.7), (255, 214, 60)), (int(r * 0.35), (255, 236, 190)))):
        cv2.circle(img, (x, y), rr, c, -1)
    rng = np.random.default_rng(5)
    for _ in range(26):
        a = rng.uniform(-3.1, 0.2); v = rng.uniform(40, 120)
        px, py = int(x + math.cos(a) * v * u * 1.6), int(y + math.sin(a) * v * u * 1.6 + 60 * u * u)
        if 0 <= px < CW and 0 <= py < CH:
            cv2.rectangle(img, (px, py), (px + 2, py + 2), BROWND, -1)
    glow(img, x, y, r + 40, (255, 160, 80), 0.5)


def smoke(img, t, y0=40, dens=10, col=(100, 106, 118)):
    for k in range(dens):
        sx = int((k * 41 + t * 10) % (CW + 40)) - 20; sy = int(y0 + (k * 29) % 90 - (t * 6 + k * 7) % 30)
        cv2.circle(img, (sx, sy), 12 + k % 4 * 4, col, -1)


def s_hamid(t):
    img = np.zeros((CH, CW, 3), np.uint8)
    if t < DROP:                                                                        # camiden çıkıyor → yanında bomba
        yildiz_bg(img, t)
        u = t - SHOT
        if t < SHOT:
            carriage(img, 34, 206)
        else:
            blast(img, 34, 180, u)
            smoke(img, t, 40, 12)
        hamid_bust(img, 100, 128, t)
        if 0 <= u < 0.2:
            flash(img, (255, 236, 190), 0.8 * (1 - u / 0.2))
        img = zoom(img, 96, 170, 1.0 + 0.03 * min(t, 1.0))
        return np.roll(img, shake(t, SHOT, 0.6, 7), 1)
    if t < CATCH:                                                                       # kılını kıpırdatmıyor
        u = t - DROP
        vgrad(img, [(70, 46, 34), (150, 96, 70), (255, 120, 40)], 0, CH)
        smoke(img, t, 30, 14, (70, 46, 34))
        for k in range(16):                                                             # kıvılcımlar
            ex = int((k * 37 + t * 20) % CW); ey = int(200 - (t * 40 + k * 23) % 200)
            img[ey, ex] = GOLD
        glow(img, 90, 140, 80, GOLD, 0.25)
        hamid_bust(img, 90, 132, t)
        img = zoom(img, 90, 140, 1.15 + 0.04 * u)
        blink_in(img, t, DROP, CREAM, 0.4)
        return img
    if t < PARDON:                                                                      # suikastçı yakalandı
        vgrad(img, [(20, 16, 40), (36, 28, 66), (60, 42, 96)], 0, 220)
        for x in range(8, CW, 18):
            cv2.rectangle(img, (x, 0), (x + 4, 220), GREYD, -1)
        img[220:] = (40, 28, 24)
        glow(img, 90, 140, 80, CREAM, 0.25)
        u = t - CATCH
        guard_bust(img, 22, 150, t, face=1); guard_bust(img, 158, 150, t, face=-1)
        anarchist_bust(img, 90, 146 + int(4 * min(1, u / 0.25)), t)
        for sx in (-1, 1):                                                              # muhafızların elleri omuzlarında
            hx = 90 + sx * 44
            cv2.line(img, (90 + sx * 76, 214), (hx, 204), (18, 50, 84), 9)
            cv2.circle(img, (hx, 202), 6, SK3, -1); cv2.circle(img, (hx - sx * 2, 200), 6, SK2, -1)
        blink_in(img, t, CATCH, CREAM, 0.35)
        return np.roll(img, shake(t, CATCH, 0.3, 4), 1)
    u = t - PARDON                                                                      # affediyor, ajan yapıyor
    vgrad(img, [(90, 16, 26), (150, 26, 30), (190, 130, 40)], 0, CH)
    rays(img, 90, 120, t, 20, 56, 86, GOLD, 2)
    hamid_bust(img, 90, 130, t)
    stamp(img, t, PARDON + 0.2, y=58)
    name_tag(img, "II. ABDÜLHAMİD", 214)
    return img


# ================================================================= 2) JÜL SEZAR – KORSANLAR
def deck_bg(img, t):
    vgrad(img, [(60, 120, 160), (120, 180, 210), (230, 246, 250)], 0, 150)
    A.sea(img, 150, t)
    cv2.fillPoly(img, [np.array([(0, 176), (CW, 170), (CW, CH), (0, CH)])], BROWN)        # güverte
    for k in range(8):
        y = 180 + k * 18
        cv2.line(img, (0, y), (CW, y - 2), BROWND, 1)
    cv2.rectangle(img, (150, 0), (156, 176), BROWND, -1)                                  # direk + koyu yelken
    cv2.fillPoly(img, [np.array([(156, 10), (180, 20), (180, 120), (156, 110)])], (44, 40, 60))


def toga_bust(img, x, y, t, mood='calm'):
    """Genç Sezar: kısa koyu saç, sakalsız; beyaz toga, kırmızı şerit."""
    cv2.ellipse(img, (x, y + 54), (58, 24), 0, 180, 360, TW, -1); cv2.rectangle(img, (x - 58, y + 54), (x + 58, CH), TW, -1)
    cv2.ellipse(img, (x + 22, y + 58), (38, 22), 0, 180, 360, TM, -1); cv2.rectangle(img, (x + 14, y + 56), (x + 58, CH), TM, -1)
    cv2.line(img, (x - 50, y + 60), (x + 30, CH), RD, 5)                                  # kırmızı şerit
    for k in range(4):
        cv2.line(img, (x - 40 + k * 18, y + 70), (x - 30 + k * 18, CH), TS, 1)
    head(img, x, y)
    cv2.ellipse(img, (x, y - 10), (18, 14), 0, 180, 360, BROWND, -1)                      # kısa saç
    for k in range(6):
        cv2.line(img, (x - 15 + k * 6, y - 18), (x - 13 + k * 6, y - 10), BLK, 1)
    eyes(img, x, y + 2, 9, brow='angry' if mood == 'stern' else 'calm', bcol=BROWND)
    mouth(img, x, y + 15, 'laugh' if mood == 'laugh' else 'calm')
    if mood == 'calm':
        cv2.line(img, (x + 2, y + 15), (x + 6, y + 13), (150, 70, 60), 1)                # yan gülüş


def pirate(img, x, yb, t, h=70, ph=0.0, laugh=False, flip=1):
    L = np.zeros_like(img)
    figure(L, x, yb, h, (120, 130, 70), None, arms='none', legs=BROWND)
    k = h / 40; hy = int(yb - h + 5 * k)
    cv2.circle(L, (x, hy), int(5 * k), SK3, -1)
    cv2.ellipse(L, (x, hy - int(2 * k)), (int(5 * k), int(3 * k)), 0, 180, 360, RED, -1)  # bandana
    cv2.ellipse(L, (x, hy + int(3 * k)), (int(4 * k), int(3 * k)), 0, 0, 180, BLK, -1)    # sakal
    L[hy, x - int(2 * k)] = BLK; L[hy, x + int(2 * k)] = BLK
    if laugh:
        cv2.ellipse(L, (x, hy + int(2 * k)), (int(2 * k), int(1.5 * k)), 0, 0, 180, RDD, -1)
    sx = x + flip * int(8 * k)
    cv2.line(L, (x + flip * int(5 * k), hy + int(8 * k)), (sx, hy + int(4 * k)), (120, 130, 70), max(2, int(2 * k)))
    cv2.ellipse(L, (sx + flip * int(6 * k), hy - int(2 * k)), (int(8 * k), int(4 * k)), 20 * flip, 180, 300, GREYL, max(1, int(k)))   # pala
    outline_paste(img, L)


def pirate_bust(img, x, y, t, face=1, laugh=False, saber=True):
    """Kilikyalı korsan yakın plan: kırmızı bandana, kara sakal, yeşil yelek, altın küpe, havada pala."""
    VEST, VESTD = (120, 130, 70), (80, 88, 50)
    if saber:                                                                           # pala (arkada, havada)
        bx = x + face * 40
        cv2.line(img, (bx, y + 70), (bx + face * 6, y + 46), BROWND, 4)
        cv2.ellipse(img, (bx + face * 22, y + 46), (20, 40), 0, 180 if face > 0 else 270, 270 if face > 0 else 360, GREYL, 3)
        cv2.ellipse(img, (bx + face * 22, y + 46), (20, 40), 0, 180 if face > 0 else 270, 270 if face > 0 else 360, GREY, 1)
    cv2.ellipse(img, (x, y + 54), (54, 24), 0, 180, 360, (150, 120, 96), -1); cv2.rectangle(img, (x - 54, y + 54), (x + 54, CH), (150, 120, 96), -1)
    for sx in (-1, 1):                                                                  # yelek
        cv2.fillPoly(img, [np.array([(x + sx * 12, y + 34), (x + sx * 54, y + 50), (x + sx * 54, CH), (x + sx * 10, CH)])], VEST if sx == face else VESTD)
    cv2.line(img, (x - 50, y + 90), (x + 50, y + 90), RD, 4)                             # kuşak
    head(img, x, y, skin=(SK3, SK4, SK2))
    eyes(img, x + face * 2, y + 2, 9, brow='angry')
    beard = np.array([(x - 17, y + 6), (x - 13, y + 26), (x, y + 36), (x + 13, y + 26), (x + 17, y + 6), (x + 7, y + 15), (x - 7, y + 15)])
    cv2.fillPoly(img, [beard], BLK)
    mouth(img, x, y + 18, 'laugh' if laugh else 'calm')
    cv2.ellipse(img, (x, y - 12), (20, 12), 0, 180, 360, RED, -1); cv2.rectangle(img, (x - 20, y - 14), (x + 20, y - 10), RED, -1)
    cv2.ellipse(img, (x - 6, y - 16), (6, 4), 0, 180, 360, (255, 110, 90), -1)
    cv2.line(img, (x - face * 18, y - 12), (x - face * 26, y + 4), RD, 3)
    cv2.circle(img, (x + face * 18, y + 10), 2, GOLD, -1)


def captain_bust(img, x, y, t):
    cv2.ellipse(img, (x, y + 54), (58, 24), 0, 180, 360, (120, 130, 70), -1); cv2.rectangle(img, (x - 58, y + 54), (x + 58, CH), (120, 130, 70), -1)
    cv2.ellipse(img, (x + 22, y + 58), (38, 22), 0, 180, 360, (80, 88, 50), -1); cv2.rectangle(img, (x + 14, y + 56), (x + 58, CH), (80, 88, 50), -1)
    head(img, x, y, skin=(SK3, SK4, SK2))
    eyes(img, x, y + 2, 9, brow='angry')
    cv2.ellipse(img, (x + 9, y + 2), (6, 5), 0, 0, 360, BLK, -1); cv2.line(img, (x - 17, y - 8), (x + 17, y + 8), BLK, 1)   # göz bandı
    beard = np.array([(x - 17, y + 6), (x - 12, y + 26), (x, y + 34), (x + 12, y + 26), (x + 17, y + 6), (x + 6, y + 16), (x - 6, y + 16)])
    cv2.fillPoly(img, [beard], BLK)
    mouth(img, x, y + 18, 'laugh')
    cv2.ellipse(img, (x, y - 12), (20, 12), 0, 180, 360, RED, -1); cv2.rectangle(img, (x - 20, y - 14), (x + 20, y - 10), RED, -1)
    cv2.line(img, (x + 18, y - 12), (x + 26, y + 4), RD, 3)
    cv2.circle(img, (x - 19, y + 10), 2, GOLD, -1)                                        # küpe


def big_ship(img, x, y, s, t, sail=RED, stripe=GOLD, tilt=0.0, pirate=False):
    """Detaylı 8-bit kadırga: kavisli gövde (3 ton), mahmuz, pruvada göz, kalkan sırası, kürekler, çizgili kare yelken."""
    c, sn = math.cos(tilt), math.sin(tilt)
    def R(px, py):
        return (int(x + (px * c - py * sn) * s), int(y + (px * sn + py * c) * s))
    def P(pts):
        return np.array([R(a, b) for a, b in pts], np.int32)
    HUL, HULD, HULL = ((70, 46, 34), (44, 30, 24), (110, 70, 50)) if pirate else ((110, 70, 50), (70, 46, 34), (176, 120, 80))
    for k in range(9):                                                                  # kürekler
        ox = -32 + k * 8; a = 3 * math.sin(t * 6 + k * 0.5) if not pirate else 0
        cv2.line(img, R(ox, 4), R(ox - 6 + a, 18), (200, 160, 110), max(1, int(s)))
    cv2.fillPoly(img, [P([(-46, -6), (44, -6), (54, -2), (40, 8), (-36, 8), (-50, -14)])], HUL)          # gövde
    cv2.fillPoly(img, [P([(-36, 3), (40, 3), (40, 8), (-36, 8)])], HULD)
    cv2.fillPoly(img, [P([(44, 4), (62, 6), (44, 8)])], GREYD)                         # mahmuz
    cv2.line(img, R(-46, -6), R(44, -6), HULL, max(1, int(s)))
    cv2.fillPoly(img, [P([(-50, -14), (-56, -22), (-52, -24), (-44, -8)])], HUL)       # kıç kıvrımı
    cv2.circle(img, R(38, -1), max(1, int(2 * s)), TW, -1); cv2.circle(img, R(38, -1), max(1, int(s)), BLK, -1)   # pruva gözü
    for k in range(8):                                                                  # kalkanlar
        cv2.circle(img, R(-34 + k * 9, -8), max(2, int(3 * s)), (GREY if pirate else (stripe if k % 2 else RD)), -1)
    cv2.line(img, R(0, -6), R(0, -62), HULD, max(2, int(2 * s)))                       # direk
    cv2.line(img, R(-22, -56), R(22, -56), HULD, max(1, int(s)))
    sw = 3 * math.sin(t * 2)
    sail_p = P([(-22, -56), (22, -56), (24 + sw, -20), (-24 + sw, -20)])
    cv2.fillPoly(img, [sail_p], sail)
    cv2.fillPoly(img, [P([(4, -56), (22, -56), (24 + sw, -20), (6 + sw, -20)])], tuple(int(v * 0.72) for v in sail))
    for k in (-8, 8):
        cv2.line(img, R(k, -56), R(k + sw, -20), stripe, max(1, int(s)))
    if pirate:
        cv2.circle(img, R(0, -40), max(2, int(5 * s)), TW, -1); cv2.circle(img, R(-2, -41), max(1, int(s)), BLK, -1); cv2.circle(img, R(2, -41), max(1, int(s)), BLK, -1)
    else:
        cv2.circle(img, R(0, -40), max(2, int(6 * s)), GOLD, 1)                          # Roma kartalı yerine altın çember
    cv2.fillPoly(img, [P([(0, -62), (12, -60), (0, -57)])], stripe)
    cv2.polylines(img, [P([(-46, -6), (44, -6), (54, -2), (40, 8), (-36, 8), (-50, -14)])], True, OUT, 1)
    cv2.polylines(img, [sail_p], True, OUT, 1)


def s_caesar(t):
    img = np.zeros((CH, CW, 3), np.uint8)
    if t < RANSOM:                                                                      # korsanlar kaçırıyor
        deck_bg(img, t)
        u = t - CAES
        pirate_bust(img, 24, 140, t, face=1, saber=False); pirate_bust(img, 156, 140, t, face=-1, saber=False)
        toga_bust(img, 90, 150 + int(4 * min(1, u / 0.25)), t, 'calm')
        for k in (0, 1):                                                                # bağlı ip
            cv2.line(img, (34, 222 + k * 10), (146, 212 + k * 10), (176, 130, 70), 3)
            cv2.line(img, (34, 223 + k * 10), (146, 213 + k * 10), (120, 84, 44), 1)
        blink_in(img, t, CAES, CREAM, 0.35)
        return zoom(img, 90, 170, 1.0 + 0.03 * u)
    if t < LAUGH:                                                                       # 20 talent fidye
        vgrad(img, [(70, 46, 34), (110, 70, 50), (150, 96, 70)], 0, CH)
        captain_bust(img, 70, 140, t)
        u = t - RANSOM
        cv2.rectangle(img, (110, 70), (172, 110), (200, 140, 104), -1); cv2.rectangle(img, (110, 70), (172, 110), BROWND, 2)
        press_text(img, "20", 141, 90, 16, RDD)
        for k in range(min(6, int(u * 6) + 1)):                                         # altın yığını
            cv2.ellipse(img, (140 + (k % 3) * 8 - 8, 190 - (k // 3) * 5), (6, 3), 0, 0, 360, GOLD, -1)
        return img
    if t < KEPT:                                                                        # "Ben 50 ederim!" / "hepinizi yakalayacağım"
        threat = t >= THREAT
        u = t - (THREAT if threat else LAUGH)
        vgrad(img, [(90, 16, 26), (150, 26, 30), (226, 52, 44)] if threat else [(150, 96, 70), (190, 130, 40), (255, 214, 60)], 0, CH)
        rays(img, 90, 120, t, 20, 58, 90, (255, 236, 190) if threat else GOLD, 2)
        toga_bust(img, 90, 140, t, 'stern' if threat else 'laugh')
        if not threat:
            press_text(img, "50", 150, 60, 16, GOLD)
        else:
            press_text(img, "HA HA", 34, 80 + int(2 * math.sin(t * 20)), 10, CREAM); press_text(img, "HA HA", 146, 96 - int(2 * math.sin(t * 20)), 10, CREAM)
        if u < 0.18:
            flash(img, (255, 236, 190), 0.6 * (1 - u / 0.18))
        img = zoom(img, 90, 140, 1.0 + 0.05 * u)
        return np.roll(img, shake(t, THREAT if threat else LAUGH, 0.4, 5), 1)
    u = t - KEPT                                                                        # Roma gemileri, korsanlar yakalandı
    vgrad(img, [(60, 120, 160), (120, 180, 210), (230, 246, 250)], 0, 140)
    A.sea(img, 140, t)
    tl = 0.22 * min(1, max(0, u - 0.25) / 0.4)
    big_ship(img, 142, 152 + int(10 * tl), 0.8, t, sail=(60, 50, 70), stripe=BLK, tilt=tl, pirate=True)
    if u > 0.25:
        for k in range(5):                                                              # çarpışma kıvılcım + su sıçraması
            sx = 106 + k * 6; sy = int(150 - (u - 0.25) * 40 * (1 + k % 2))
            cv2.circle(img, (sx, sy), 2, TW, -1)
        glow(img, 110, 150, 26, (255, 236, 190), 0.4)
    big_ship(img, 54 + int(min(u, 0.3) * 40), 150, 0.95, t, sail=RED, stripe=GOLD)
    toga_bust(img, 46, 188, t, 'stern')
    stamp(img, t, KEPT + 0.3, y=58)
    name_tag(img, "JÜL SEZAR", 214)
    return img


# ================================================================= 3) LEONİDAS – THERMOPYLAİ
def pass_bg(img, t, sky=((90, 16, 26), (220, 110, 120), (250, 150, 110))):
    vgrad(img, list(sky), 0, 200)
    cv2.fillPoly(img, [np.array([(0, 40), (40, 70), (54, 200), (0, 200)])], BROWND)         # geçidin kayalıkları
    cv2.fillPoly(img, [np.array([(CW, 30), (140, 80), (126, 200), (CW, 200)])], BROWND)
    cv2.fillPoly(img, [np.array([(0, 60), (30, 84), (40, 200), (0, 200)])], (40, 28, 24))
    cv2.fillPoly(img, [np.array([(CW, 50), (150, 96), (140, 200), (CW, 200)])], (40, 28, 24))
    img[200:] = (110, 70, 50)


def army(img, t, y0=150, rows=6, dens=1.0):
    for r in range(rows):
        y = y0 + r * 8
        for k in range(int((30 + r * 6) * dens)):
            x = int((k * (180 / (30 + r * 6)) + r * 3 + t * 4) % CW)
            cv2.line(img, (x, y), (x, y - 6 - r), (40, 28, 24), 1)                           # mızrak
            cv2.circle(img, (x, y + 2), 1 + r // 2, (60, 42, 96) if r < 3 else (44, 40, 60), -1)


def persian_bust(img, x, y, t):
    cv2.ellipse(img, (x, y + 54), (58, 24), 0, 180, 360, (100, 60, 120), -1); cv2.rectangle(img, (x - 58, y + 54), (x + 58, CH), (100, 60, 120), -1)
    cv2.ellipse(img, (x + 22, y + 58), (38, 22), 0, 180, 360, (60, 42, 96), -1); cv2.rectangle(img, (x + 14, y + 56), (x + 58, CH), (60, 42, 96), -1)
    for k in range(5):
        cv2.circle(img, (x - 40 + k * 10, y + 70), 2, GOLD, -1)
    head(img, x, y, skin=(SK3, SK4, SK2))
    eyes(img, x, y + 2, 9, brow='angry')
    beard = np.array([(x - 17, y + 6), (x - 14, y + 30), (x, y + 40), (x + 14, y + 30), (x + 17, y + 6), (x + 6, y + 16), (x - 6, y + 16)])
    cv2.fillPoly(img, [beard], BLK)
    for k in range(4):
        cv2.line(img, (x - 10, y + 22 + k * 5), (x + 10, y + 22 + k * 5), (40, 28, 24), 1)   # kıvırcık sakal
    mouth(img, x, y + 16, 'shout')
    cv2.rectangle(img, (x - 16, y - 40), (x + 16, y - 12), (100, 60, 120), -1)               # uzun Pers başlığı
    cv2.rectangle(img, (x + 6, y - 40), (x + 16, y - 12), (60, 42, 96), -1)
    cv2.line(img, (x - 16, y - 16), (x + 16, y - 16), GOLD, 2)


def spartan(img, x, yb, t, h=100, spear_up=False):
    L = np.zeros_like(img)
    k = h / 40
    cv2.fillPoly(L, [np.array([(x - int(6 * k), int(yb - h + 10 * k)), (x + int(6 * k), int(yb - h + 10 * k)), (x + int(10 * k), yb - int(4 * k)), (x - int(10 * k), yb - int(4 * k))])], RD)   # pelerin
    figure(L, x, yb, h, BRONZE, None, arms='none', legs=SK3)
    hy = int(yb - h + 5 * k)
    cv2.circle(L, (x, hy), int(5 * k), BRONZE, -1)                                       # korint miğferi
    cv2.rectangle(L, (x - int(3 * k), hy - int(1 * k)), (x + int(3 * k), hy + int(1 * k)), BLK, -1)
    cv2.rectangle(L, (x - int(1 * k), hy), (x + int(1 * k), hy + int(4 * k)), BLK, -1)
    cv2.ellipse(L, (x, hy - int(5 * k)), (int(7 * k), int(3 * k)), 0, 180, 360, RED, -1)   # kırmızı sorguç
    sx = x - int(8 * k)
    cv2.circle(L, (sx, int(yb - 20 * k)), int(8 * k), BRONZE, -1)                         # kalkan + Λ
    cv2.circle(L, (sx, int(yb - 20 * k)), int(8 * k), BRONZED, max(1, int(k)))
    cv2.line(L, (sx - int(3 * k), int(yb - 17 * k)), (sx, int(yb - 24 * k)), RD, max(1, int(k)))
    cv2.line(L, (sx + int(3 * k), int(yb - 17 * k)), (sx, int(yb - 24 * k)), RD, max(1, int(k)))
    px = x + int(8 * k)
    if spear_up:
        cv2.line(L, (px, yb), (px + int(2 * k), int(yb - h - 12 * k)), BROWN, max(1, int(k)))
        cv2.fillPoly(L, [np.array([(px + int(2 * k), int(yb - h - 18 * k)), (px, int(yb - h - 12 * k)), (px + int(4 * k), int(yb - h - 12 * k))])], GREYL)
    else:
        cv2.line(L, (px, yb), (px, int(yb - h - 6 * k)), BROWN, max(1, int(k)))
        cv2.fillPoly(L, [np.array([(px, int(yb - h - 12 * k)), (px - int(2 * k), int(yb - h - 6 * k)), (px + int(2 * k), int(yb - h - 6 * k))])], GREYL)
    outline_paste(img, L)


def spartan_bust(img, x, y, t):
    cv2.ellipse(img, (x, y + 58), (64, 26), 0, 180, 360, RD, -1); cv2.rectangle(img, (x - 64, y + 58), (x + 64, CH), RD, -1)   # pelerin
    cv2.ellipse(img, (x, y + 66), (40, 20), 0, 180, 360, BRONZE, -1); cv2.rectangle(img, (x - 40, y + 66), (x + 40, CH), BRONZE, -1)  # zırh
    cv2.ellipse(img, (x + 16, y + 70), (24, 16), 0, 180, 360, BRONZED, -1); cv2.rectangle(img, (x + 8, y + 70), (x + 40, CH), BRONZED, -1)
    cv2.line(img, (x - 20, y + 90), (x, y + 100), BRONZEL, 1); cv2.line(img, (x + 20, y + 90), (x, y + 100), BRONZEL, 1)
    cv2.ellipse(img, (x, y + 4), (22, 30), 0, 0, 360, BRONZE, -1)                         # korint miğferi
    cv2.ellipse(img, (x + 9, y + 6), (12, 26), 0, -70, 90, BRONZED, -1)
    cv2.ellipse(img, (x - 9, y - 6), (5, 9), 0, 0, 360, BRONZEL, -1)
    cv2.rectangle(img, (x - 15, y - 2), (x + 15, y + 6), BLK, -1)                         # göz yarığı
    for sx in (-1, 1):
        cv2.circle(img, (x + sx * 8, y + 2), 2, TW, -1)
    cv2.fillPoly(img, [np.array([(x - 3, y + 6), (x + 3, y + 6), (x + 3, y + 22), (x - 3, y + 22)])], BRONZE)   # burun koruması
    cv2.rectangle(img, (x - 10, y + 10), (x - 4, y + 34), BLK, -1); cv2.rectangle(img, (x + 4, y + 10), (x + 10, y + 34), BLK, -1)
    cv2.fillPoly(img, [np.array([(x - 4, y + 26), (x + 4, y + 26), (x + 3, y + 38), (x - 3, y + 38)])], BROWND)   # sakal
    cv2.ellipse(img, (x, y - 26), (34, 14), 0, 180, 360, RED, -1)                         # sorguç
    cv2.rectangle(img, (x - 4, y - 30), (x + 4, y - 24), RD, -1)
    for k in range(9):
        cv2.line(img, (x - 30 + k * 7, y - 30), (x - 28 + k * 7, y - 36), RD, 1)


def arrows_rain(img, t, dens=24):
    rng = np.random.default_rng(int(t * 12))
    for _ in range(dens):
        x, y = rng.uniform(0, CW), rng.uniform(0, 200)
        cv2.line(img, (int(x), int(y)), (int(x + 4), int(y + 8)), (40, 28, 24), 1)


def immortal_bust(img, x, y, t, face=1):
    """Pers 'Ölümsüzler' askeri: sarık başlık, kıvırcık sakal, pul zırh, dik mızrak, örgü kalkan."""
    PUR, PURD = (100, 60, 120), (60, 42, 96)
    sx = x + face * 30
    cv2.line(img, (sx, y + 90), (sx, y - 60), BROWND, 3)                                 # mızrak
    cv2.fillPoly(img, [np.array([(sx - 4, y - 58), (sx, y - 72), (sx + 4, y - 58)])], GREYL)
    cv2.ellipse(img, (x, y + 54), (46, 22), 0, 180, 360, PUR, -1); cv2.rectangle(img, (x - 46, y + 54), (x + 46, CH), PUR, -1)
    for r in range(6):                                                                  # pul zırh
        for k in range(7):
            cv2.ellipse(img, (x - 24 + k * 8 + (r % 2) * 4, y + 44 + r * 7), (4, 3), 0, 0, 180, GOLDD, 1)
    head(img, x, y, rx=15, ry=21, skin=(SK3, SK4, SK2))
    eyes(img, x + face, y + 2, 8, brow='angry')
    beard = np.array([(x - 15, y + 6), (x - 12, y + 28), (x, y + 36), (x + 12, y + 28), (x + 15, y + 6), (x + 5, y + 15), (x - 5, y + 15)])
    cv2.fillPoly(img, [beard], BLK)
    for k in range(3):
        cv2.line(img, (x - 8, y + 21 + k * 5), (x + 8, y + 21 + k * 5), (40, 28, 24), 1)
    cv2.ellipse(img, (x, y - 10), (18, 14), 0, 180, 360, TW, -1)                        # sarık
    cv2.ellipse(img, (x + 6, y - 12), (10, 10), 0, 180, 360, TM, -1)
    cv2.line(img, (x - 18, y - 6), (x + 18, y - 6), TS, 2)
    cv2.fillPoly(img, [np.array([(x - 18, y - 6), (x - 20, y + 14), (x - 14, y + 14), (x - 14, y - 2)])], TW)
    kx = x - face * 30                                                                  # örgü kalkan (önde)
    cv2.ellipse(img, (kx, y + 80), (18, 34), 0, 0, 360, (176, 130, 70), -1)
    for k in range(-30, 31, 6):
        cv2.line(img, (kx - 16, y + 80 + k), (kx + 16, y + 80 + k), (120, 84, 44), 1)
    cv2.ellipse(img, (kx, y + 80), (18, 34), 0, 0, 360, OUT, 1)


def s_leon(t):
    img = np.zeros((CH, CW, 3), np.uint8)
    if t < DEMAND:                                                                      # dev Pers ordusu
        u = t - ARMY
        vgrad(img, [(90, 16, 26), (220, 110, 120), (250, 150, 110), (255, 200, 130)], 0, 150)
        cv2.fillPoly(img, [np.array([(0, 150), (40, 120), (80, 138), (130, 110), (CW, 140), (CW, 150)])], (100, 60, 120))
        img[150:] = (150, 96, 70)
        army(img, t, 132, 7, 1.0)
        for k in range(5):                                                              # sancaklar
            fx = 20 + k * 36
            cv2.line(img, (fx, 140), (fx, 110), BLK, 1); cv2.rectangle(img, (fx, 110), (fx + 10, 118), (100, 60, 120), -1)
            cv2.circle(img, (fx + 5, 114), 2, GOLD, -1)
        step = int(min(1, u / 0.4) * 10)                                                # öne yürüyen ön saf
        immortal_bust(img, 26, 176 + 10 - step, t, 1); immortal_bust(img, 154, 176 + 10 - step, t, -1)
        immortal_bust(img, 90, 166 + 10 - step, t, 1)
        blink_in(img, t, ARMY, CREAM, 0.35)
        return np.roll(zoom(img, 90, 170, 1.0 + 0.04 * u), int(2 * math.sin(t * 9)), 0)
    if t < FEW:                                                                         # "Silahlarınızı bırakın!"
        vgrad(img, [(60, 42, 96), (100, 60, 120), (160, 80, 130)], 0, CH)
        rays(img, 90, 120, t, 18, 58, 90, (100, 60, 120), 2)
        persian_bust(img, 90, 140, t)
        return np.roll(img, shake(t, DEMAND, 0.5, 6), 1)
    if t < REPLY:                                                                       # sadece 300 Spartalı
        u = t - FEW
        pass_bg(img, t)
        for k in range(7):
            spartan(img, 24 + k * 22, 196 + (k % 2) * 4, t, 34)
        spartan(img, 90, 250, t, 100)
        return zoom(img, 90, 180, 1.05 + 0.03 * u)
    if t < WALL:                                                                        # "GEL DE AL!"
        u = t - REPLY
        vgrad(img, [(90, 16, 26), (150, 26, 30), (226, 52, 44)], 0, CH)
        rays(img, 90, 120, t, 20, 60, 92, GOLD, 2)
        glow(img, 90, 130, 90, GOLD, 0.25)
        spartan_bust(img, 90, 140, t)
        if u < 0.2:
            flash(img, (255, 236, 190), 0.7 * (1 - u / 0.2))
        img = zoom(img, 90, 140, 1.0 + 0.05 * min(u, 2.4))
        return np.roll(img, shake(t, REPLY, 0.5, 6), 1)
    pass_bg(img, t)                                                                     # kalkan duvarı / günlerce
    arrows_rain(img, t, 30 if t < L_ST else 10)
    for k in range(6):
        spartan(img, 30 + k * 24, 236, t, 60, spear_up=(t >= L_ST))
    if t >= L_ST:
        stamp(img, t, L_ST + 0.2, y=58)
        name_tag(img, "LEONİDAS", 214)
        return img
    return np.roll(img, shake(t, WALL + 0.4, 0.3, 4) + shake(t, WALL, 0.3, 4), 1)


# ================================================================= 4) METE HAN – "TOPRAK VERİLMEZ!"
FURC, FURCD = (200, 140, 104), (150, 96, 70)
KAF, KAFD = (30, 78, 118), (18, 50, 84)


def steppe_bg(img, t, barren=False):
    vgrad(img, [(60, 120, 160), (120, 180, 210), (230, 246, 250)], 0, 170)
    cv2.fillPoly(img, [np.array([(0, 170), (50, 150), (100, 162), (150, 146), (CW, 160), (CW, 170)])], (100, 106, 118))
    img[170:] = (150, 96, 70) if barren else (120, 130, 70)
    rng = np.random.default_rng(2)
    for _ in range(70):
        x, y = int(rng.uniform(0, CW)), int(rng.uniform(172, CH))
        if barren:
            cv2.line(img, (x, y), (x + int(rng.uniform(-6, 6)), y + 3), BROWND, 1)
        else:
            img[y, x] = (80, 88, 50)


def yurt(img, x, yb, s=1.0):
    w, h = int(20 * s), int(14 * s)
    cv2.rectangle(img, (x - w, yb - h), (x + w, yb), TM, -1)
    cv2.ellipse(img, (x, yb - h), (w, int(10 * s)), 0, 180, 360, TW, -1)
    cv2.rectangle(img, (x - 4, yb - int(10 * s)), (x + 4, yb), RD, -1)
    cv2.line(img, (x - w, yb - h + 3), (x + w, yb - h + 3), RD, 1)


def mete_bust(img, x, y, t, angry=False):
    """Mete Han: kürk kenarlı sivri börk, sarkık uzun bıyık, kısa sakal, mavi kaftan + kürk yaka."""
    cv2.ellipse(img, (x, y + 54), (60, 26), 0, 180, 360, KAF, -1); cv2.rectangle(img, (x - 60, y + 54), (x + 60, CH), KAF, -1)
    cv2.ellipse(img, (x + 22, y + 58), (40, 22), 0, 180, 360, KAFD, -1); cv2.rectangle(img, (x + 14, y + 56), (x + 60, CH), KAFD, -1)
    cv2.fillPoly(img, [np.array([(x - 8, y + 34), (x + 8, y + 34), (x + 4, CH), (x - 4, CH)])], TW)
    for sx in (-1, 1):                                                                  # kürk yaka (omuzlarda)
        cv2.fillPoly(img, [np.array([(x + sx * 8, y + 32), (x + sx * 40, y + 42), (x + sx * 34, y + 56), (x + sx * 8, y + 70)])], BROWN)
        for k in range(8):
            img[y + 40 + k * 2, x + sx * (14 + k * 3)] = BROWND
    cv2.line(img, (x - 4, y + 70), (x + 4, CH), KAFD, 2)
    cv2.line(img, (x - 30, y + 96), (x + 30, y + 96), GOLD, 2)                           # kemer
    head(img, x, y)
    eyes(img, x, y + 2, 9, brow='angry' if angry else 'calm')
    cv2.fillPoly(img, [np.array([(x - 10, y + 12), (x + 10, y + 12), (x + 14, y + 30), (x + 10, y + 30), (x + 6, y + 15), (x - 6, y + 15), (x - 10, y + 30), (x - 14, y + 30)])], BLK)   # sarkık bıyık
    cv2.fillPoly(img, [np.array([(x - 4, y + 20), (x + 4, y + 20), (x, y + 30)])], BLK)
    mouth(img, x, y + 18, 'shout' if angry else 'calm')
    cv2.fillPoly(img, [np.array([(x - 16, y - 14), (x + 16, y - 14), (x + 4, y - 50), (x - 2, y - 50)])], KAF)   # sivri börk
    cv2.fillPoly(img, [np.array([(x + 4, y - 14), (x + 16, y - 14), (x + 4, y - 50)])], KAFD)
    cv2.rectangle(img, (x - 20, y - 20), (x + 20, y - 10), FURC, -1)                     # kürk kenar
    for k in range(10):
        img[y - 15 + (k % 2) * 3, x - 18 + k * 4] = FURCD
    cv2.circle(img, (x + 1, y - 50), 3, GOLD, -1)


def rider(img, x, yb, t, ph=0.0, s=1.4, bow=True):
    horse(img, x, yb, BROWND, t, ph, 1.0, s)
    k = s
    cv2.fillPoly(img, [np.array([(x - int(4 * k), yb - int(16 * k)), (x + int(4 * k), yb - int(16 * k)), (x + int(5 * k), yb - int(4 * k)), (x - int(5 * k), yb - int(4 * k))])], KAF)
    cv2.circle(img, (x, yb - int(19 * k)), int(3 * k), SK2, -1)
    cv2.fillPoly(img, [np.array([(x - int(3 * k), yb - int(21 * k)), (x + int(3 * k), yb - int(21 * k)), (x, yb - int(28 * k))])], KAF)
    if bow:
        cv2.ellipse(img, (x + int(8 * k), yb - int(14 * k)), (int(3 * k), int(7 * k)), 0, -90, 90, BROWN, max(1, int(k)))
        cv2.line(img, (x + int(8 * k), yb - int(21 * k)), (x + int(8 * k), yb - int(7 * k)), TS, 1)


def wife_bust(img, x, y, t):
    """Mete'nin eşi: kırmızı kaftan, altın süslü uzun başlık, beyaz örtü, uzun örgüler; başı dik, sakin."""
    cv2.ellipse(img, (x, y + 54), (50, 22), 0, 180, 360, RED, -1); cv2.rectangle(img, (x - 50, y + 54), (x + 50, CH), RED, -1)
    cv2.ellipse(img, (x + 20, y + 58), (30, 20), 0, 180, 360, RD, -1); cv2.rectangle(img, (x + 12, y + 56), (x + 50, CH), RD, -1)
    cv2.fillPoly(img, [np.array([(x - 12, y + 34), (x + 12, y + 34), (x, y + 60)])], GOLD)            # yaka süsü
    for k in range(4):
        cv2.circle(img, (x - 18 + k * 12, y + 76), 2, GOLD, -1)
    cv2.fillPoly(img, [np.array([(x - 22, y - 10), (x - 26, y + 50), (x - 12, y + 50), (x - 12, y)])], TW)   # örtü
    cv2.fillPoly(img, [np.array([(x + 22, y - 10), (x + 26, y + 50), (x + 12, y + 50), (x + 12, y)])], TM)
    for sx in (-1, 1):                                                                  # örgüler
        for k in range(6):
            cv2.circle(img, (x + sx * 15, y + 18 + k * 7), 3, BLK, -1)
    head(img, x, y, rx=15, ry=21, skin=(SK2, SK3, SK1))
    cv2.ellipse(img, (x, y - 8), (16, 12), 0, 180, 360, BLK, -1)
    for sx in (-1, 1):
        ex = x + sx * 8
        cv2.line(img, (ex - 4, y + 2), (ex + 4, y + 2), BLK, 2); img[y + 3, ex] = (40, 28, 24)
    cv2.line(img, (x - 3, y + 13), (x + 3, y + 13), RD, 2)
    cv2.circle(img, (x - 9, y + 9), 2, (240, 150, 140), -1); cv2.circle(img, (x + 9, y + 9), 2, (240, 150, 140), -1)
    cv2.fillPoly(img, [np.array([(x - 14, y - 16), (x + 14, y - 16), (x + 8, y - 46), (x - 8, y - 46)])], RD)   # uzun başlık
    cv2.rectangle(img, (x - 15, y - 20), (x + 15, y - 15), GOLD, -1)
    for k in range(3):
        cv2.circle(img, (x, y - 26 - k * 7), 2, GOLD, -1)


def envoy_bust(img, x, y, t, point=True):
    """Doğu Hu elçisi: mor kürklü kaftan, kürk börk, ince sarkık bıyık; bağırarak çorak araziyi gösteriyor."""
    PUR, PURD = (100, 60, 120), (60, 42, 96)
    cv2.ellipse(img, (x, y + 54), (52, 22), 0, 180, 360, PUR, -1); cv2.rectangle(img, (x - 52, y + 54), (x + 52, CH), PUR, -1)
    cv2.ellipse(img, (x - 20, y + 58), (32, 20), 0, 180, 360, PURD, -1); cv2.rectangle(img, (x - 52, y + 56), (x - 12, CH), PURD, -1)
    cv2.fillPoly(img, [np.array([(x - 14, y + 34), (x + 14, y + 34), (x + 4, y + 70), (x - 4, y + 70)])], BROWN)
    if point:
        cv2.line(img, (x + 40, y + 66), (x + 84, y + 40), PUR, 10)
        cv2.line(img, (x + 40, y + 72), (x + 84, y + 46), PURD, 3)
        cv2.circle(img, (x + 88, y + 39), 6, SK3, -1); cv2.line(img, (x + 92, y + 37), (x + 100, y + 34), SK3, 3)
    head(img, x, y, skin=(SK3, SK4, SK2))
    eyes(img, x + 2, y + 2, 9, brow='angry')
    cv2.line(img, (x - 4, y + 13), (x - 12, y + 26), BLK, 2); cv2.line(img, (x + 4, y + 13), (x + 12, y + 26), BLK, 2)   # sarkık bıyık
    cv2.line(img, (x - 4, y + 13), (x + 4, y + 13), BLK, 2)
    mouth(img, x, y + 18, 'shout')
    cv2.ellipse(img, (x, y - 14), (18, 14), 0, 180, 360, PURD, -1)                       # börk
    cv2.rectangle(img, (x - 21, y - 18), (x + 21, y - 10), BROWN, -1)
    for k in range(8):
        img[y - 14, x - 18 + k * 5] = BROWND


def s_mete(t):
    img = np.zeros((CH, CW, 3), np.uint8)
    if t < WIFE:                                                                        # en iyi atını ver → veriyor
        u = t - HORSE
        steppe_bg(img, t)
        yurt(img, 150, 172, 1.0)
        hx = int(60 - max(0, u - 0.9) * 40)
        horse(img, hx, 186, (246, 242, 232), t, 0, 0.6 if u > 0.9 else 0.0, 2.0)       # beyaz at götürülüyor
        mete_bust(img, 128, 172, t)
        blink_in(img, t, HORSE, CREAM, 0.35)
        return img
    if t < LAND:                                                                        # eşini ver → yine veriyor
        u = t - WIFE
        steppe_bg(img, t)
        yurt(img, 150, 172, 1.0)
        wife_bust(img, int(46 - max(0, u - 0.9) * 30), 150, t)
        mete_bust(img, 128, 172, t)
        return img
    if t < NO:                                                                          # çorak toprağı ver
        steppe_bg(img, t, barren=True)
        envoy_bust(img, 50, 150, t)
        glow(img, 150, 150, 30, (255, 214, 60), 0.2)
        cv2.circle(img, (150, 150), 18, GOLD, 1)
        return img
    if t < CHARGE:                                                                      # TOPRAK VERİLMEZ!
        u = t - NO
        vgrad(img, [(90, 16, 26), (150, 26, 30), (226, 52, 44)], 0, CH)
        rays(img, 90, 120, t, 22, 60, 94, GOLD, 2)
        glow(img, 90, 130, 90, GOLD, 0.3)
        mete_bust(img, 90, 146, t, angry=True)
        if u < 0.2:
            flash(img, (255, 236, 190), 0.75 * (1 - u / 0.2))
        img = zoom(img, 90, 140, 1.0 + 0.08 * u)
        stamp(img, t, NO + 0.2, y=58)
        return np.roll(img, shake(t, NO, 0.6, 7), 1)
    u = t - CHARGE                                                                      # akın: Mete en önde, kılıç havada
    steppe_bg(img, t)
    for k in range(10):
        x = int(-30 + (k % 5) * 44 + (k // 5) * 22 + u * 50) % (CW + 40) - 20
        rider(img, x, 150 + (k // 5) * 14, t, k, 0.9 + 0.2 * (k // 5))
    lift = int(16 * min(1, u / 0.25))
    hx, hy = 128, 150 - lift                                                            # kılıç tutan el
    cv2.line(img, (124, 204), (hx, hy + 6), KAF, 10); cv2.line(img, (130, 204), (hx + 4, hy + 8), KAFD, 4)
    cv2.line(img, (hx - 6, hy - 2), (hx + 8, hy - 2), GOLD, 3)                          # kabza
    cv2.line(img, (hx + 1, hy - 4), (hx + 22, hy - 64), GREYL, 4)                       # kılıç
    cv2.line(img, (hx + 3, hy - 4), (hx + 24, hy - 64), TW, 1)
    cv2.circle(img, (hx, hy), 6, SK3, -1)
    if u > 0.25:
        gx, gy = hx + 22, hy - 64
        cv2.line(img, (gx - 7, gy), (gx + 7, gy), TW, 1); cv2.line(img, (gx, gy - 7), (gx, gy + 7), TW, 1)
        glow(img, gx, gy, 16, (255, 236, 190), 0.6)
    glow(img, 84, 150, 60, GOLD, 0.2)
    mete_bust(img, 84, 164, t, angry=True)
    if u < 0.18:
        flash(img, (255, 236, 190), 0.6 * (1 - u / 0.18))
    stamp(img, t, NO + 0.2, y=58)
    name_tag(img, "METE HAN", 214)
    return np.roll(img, shake(t, CHARGE + 0.3, 0.3, 4), 1)


# ================================================================= 4) YILDIRIM BAYEZİD – NİĞBOLU (1396)
CAF, CAFD = (190, 36, 40), (120, 20, 30)


def nigbolu_bg(img, t, storm=False):
    if storm:
        vgrad(img, [(20, 16, 40), (44, 40, 60), (100, 106, 118)], 0, 170)
    else:
        vgrad(img, [(60, 120, 160), (120, 180, 210), (230, 246, 250)], 0, 170)
    cv2.fillPoly(img, [np.array([(110, 170), (130, 140), (CW, 136), (CW, 170)])], (100, 106, 118) if not storm else (44, 40, 60))   # tepe + kale
    for x in (136, 152, 168):
        cv2.rectangle(img, (x, 120), (x + 8, 140), (150, 156, 168) if not storm else (60, 42, 96), -1)
        for k in range(3):
            cv2.rectangle(img, (x + k * 3, 117), (x + k * 3 + 1, 120), (150, 156, 168) if not storm else (60, 42, 96), -1)
    img[170:] = (120, 130, 70) if not storm else (60, 70, 44)
    cv2.rectangle(img, (0, 174), (CW, 180), (60, 120, 160) if not storm else (44, 40, 60), -1)       # Tuna


def lightning(img, x0, t, seed, w=2):
    rng = np.random.default_rng(seed)
    pts = [(x0, 0)]
    for k in range(8):
        px, py = pts[-1]; pts.append((int(px + rng.uniform(-14, 14)), py + 22))
    for a, b in zip(pts, pts[1:]):
        cv2.line(img, a, b, (255, 236, 190), w + 2); cv2.line(img, a, b, TW, w)
    glow(img, x0, 60, 60, (190, 200, 255), 0.35)


def crusader_bust(img, x, y, t, laugh=False, lance=False):
    """Haçlı şövalyesi: zincir zırh başlık, beyaz üstlük + kırmızı haç, sarı bıyık."""
    MAIL, MAILD = (150, 156, 168), (100, 106, 118)
    if lance:
        cv2.line(img, (x + 40, y + 90), (x + 58, -10), BROWN, 4)
        cv2.fillPoly(img, [np.array([(x + 54, -2), (x + 60, -24), (x + 64, 0)])], GREYL)
        cv2.rectangle(img, (x + 56, 8), (x + 76, 22), TW, -1); cv2.line(img, (x + 66, 8), (x + 66, 22), RED, 3); cv2.line(img, (x + 56, 15), (x + 76, 15), RED, 3)
    cv2.ellipse(img, (x, y + 54), (52, 22), 0, 180, 360, MAIL, -1); cv2.rectangle(img, (x - 52, y + 54), (x + 52, CH), MAIL, -1)
    cv2.fillPoly(img, [np.array([(x - 34, y + 50), (x + 34, y + 50), (x + 34, CH), (x - 34, CH)])], TW)   # üstlük
    cv2.fillPoly(img, [np.array([(x + 8, y + 50), (x + 34, y + 50), (x + 34, CH), (x + 8, CH)])], TM)
    cv2.rectangle(img, (x - 5, y + 58), (x + 5, y + 120), RED, -1); cv2.rectangle(img, (x - 22, y + 72), (x + 22, y + 82), RED, -1)   # haç
    if lance:
        cv2.circle(img, (x + 42, y + 74), 7, SK2, -1)
    cv2.ellipse(img, (x, y + 2), (22, 28), 0, 0, 360, MAIL, -1)                         # zincir başlık
    for r in range(-24, 30, 4):
        for c in range(-20, 22, 4):
            if (r // 4 + c // 4) % 2 == 0:
                yy, xx = y + 2 + r, x + c
                if 0 <= yy < CH and 0 <= xx < CW and ((c / 22) ** 2 + (r / 28) ** 2) < 1:
                    img[yy, xx] = MAILD
    head(img, x, y + 4, rx=14, ry=19, skin=(SK1, SK2, (255, 220, 190)))
    eyes(img, x, y + 4, 8, brow='up' if laugh else 'angry', bcol=(200, 160, 80))
    cv2.fillPoly(img, [np.array([(x - 11, y + 14), (x, y + 11), (x + 11, y + 14), (x + 8, y + 17), (x, y + 14), (x - 8, y + 17)])], (220, 180, 90))
    mouth(img, x, y + 20, 'laugh' if laugh else 'calm')


def bayezid_bust(img, x, y, t, dark=False):
    """Yıldırım Bayezid: beyaz uzun sarık, gür kara sakal, keskin bakış, kırmızı kaftan + altın şerit + kürk yaka."""
    if dark:
        L = np.zeros_like(img); bayezid_bust(L, x, y, t); m = L.any(2)
        img[m] = (14, 10, 26)
        e = cv2.dilate(m.astype(np.uint8), np.ones((3, 3), np.uint8)) - m.astype(np.uint8)
        img[e.astype(bool)] = (190, 200, 255)
        return
    cv2.ellipse(img, (x, y + 54), (60, 26), 0, 180, 360, CAF, -1); cv2.rectangle(img, (x - 60, y + 54), (x + 60, CH), CAF, -1)
    cv2.ellipse(img, (x + 22, y + 58), (40, 22), 0, 180, 360, CAFD, -1); cv2.rectangle(img, (x + 14, y + 56), (x + 60, CH), CAFD, -1)
    for sx in (-1, 1):
        cv2.line(img, (x + sx * 12, y + 40), (x + sx * 8, CH), GOLD, 3)
        cv2.fillPoly(img, [np.array([(x + sx * 10, y + 32), (x + sx * 42, y + 44), (x + sx * 36, y + 58), (x + sx * 10, y + 64)])], BROWN)
    cv2.fillPoly(img, [np.array([(x - 8, y + 36), (x + 8, y + 36), (x + 6, CH), (x - 6, CH)])], GOLDD)
    head(img, x, y)
    eyes(img, x, y + 2, 9, brow='angry')
    beard = np.array([(x - 18, y + 2), (x - 16, y + 24), (x - 8, y + 38), (x, y + 42), (x + 8, y + 38), (x + 16, y + 24), (x + 18, y + 2),
                      (x + 12, y + 12), (x + 5, y + 16), (x - 5, y + 16), (x - 12, y + 12)])
    cv2.fillPoly(img, [beard], (30, 22, 20))
    for k in range(4):
        cv2.line(img, (x - 8 + k * 5, y + 22), (x - 7 + k * 5, y + 34), BLK, 1)
    cv2.fillPoly(img, [np.array([(x - 10, y + 12), (x + 10, y + 12), (x + 6, y + 16), (x - 6, y + 16)])], BLK)
    cv2.line(img, (x - 3, y + 18), (x + 3, y + 18), (150, 70, 60), 1)
    cv2.ellipse(img, (x, y - 18), (24, 14), 0, 0, 360, TW, -1)                         # sarık
    cv2.ellipse(img, (x + 8, y - 18), (14, 12), 0, -90, 90, TM, -1)
    for k in range(3):
        cv2.ellipse(img, (x, y - 18 + k * 4 - 4), (23, 4), 0, 180, 360, TS, 1)
    cv2.rectangle(img, (x - 9, y - 48), (x + 9, y - 28), CAF, -1)                        # sarığın tepesindeki kırmızı börk
    cv2.ellipse(img, (x, y - 48), (9, 3), 0, 0, 360, CAFD, -1)
    cv2.circle(img, (x, y - 30), 3, GOLD, -1); cv2.line(img, (x + 2, y - 32), (x + 8, y - 46), TW, 2)   # sorguç


def akinci(img, x, yb, t, ph=0.0, s=1.0):
    horse(img, x, yb, BROWND, t, ph, 1.0, s)
    k = s
    cv2.fillPoly(img, [np.array([(x - int(4 * k), yb - int(16 * k)), (x + int(4 * k), yb - int(16 * k)), (x + int(5 * k), yb - int(4 * k)), (x - int(5 * k), yb - int(4 * k))])], CAF)
    cv2.circle(img, (x, yb - int(19 * k)), int(3 * k), SK2, -1)
    cv2.ellipse(img, (x, yb - int(21 * k)), (int(4 * k), int(3 * k)), 0, 180, 360, TW, -1)
    cv2.line(img, (x + int(5 * k), yb - int(14 * k)), (x + int(12 * k), yb - int(26 * k)), GREYL, max(1, int(k)))


def s_bayezid(t):
    img = np.zeros((CH, CW, 3), np.uint8)
    if t < WIFE:                                                                        # dev Haçlı ordusu
        u = t - HORSE
        nigbolu_bg(img, t)
        for k in range(9):                                                              # sancaklar + mızrak ormanı
            fx = 8 + k * 21
            cv2.line(img, (fx, 176), (fx, 108), BROWND, 1)
            cv2.rectangle(img, (fx, 108), (fx + 9, 118), TW, -1); cv2.line(img, (fx + 4, 108), (fx + 4, 118), RED, 2); cv2.line(img, (fx, 113), (fx + 9, 113), RED, 2)
        for k in range(40):
            x = (k * 9 + 4) % CW
            cv2.line(img, (x, 178), (x, 150 - (k % 3) * 4), BROWND, 1); img[149 - (k % 3) * 4, x] = GREYL
        step = int(min(1, u / 0.4) * 10)
        crusader_bust(img, 28, 186 - step, t); crusader_bust(img, 152, 186 - step, t)
        crusader_bust(img, 90, 172 - step, t)
        blink_in(img, t, HORSE, CREAM, 0.35)
        return np.roll(img, int(2 * math.sin(t * 9)), 0)
    if t < LAND:                                                                        # "Gök düşse mızraklarımızla tutarız!"
        u = t - WIFE
        vgrad(img, [(60, 120, 160), (120, 180, 210), (230, 246, 250)], 0, CH)
        for k in range(4):
            cx = int((k * 60 + t * 8) % (CW + 60)) - 30
            cv2.ellipse(img, (cx, 40 + k * 24), (26, 8), 0, 0, 360, TW, -1)
        crusader_bust(img, 80, 150, t, laugh=True, lance=True)
        if u < 0.18:
            flash(img, (255, 236, 190), 0.5 * (1 - u / 0.18))
        img = zoom(img, 90, 150, 1.0 + 0.04 * u)
        return np.roll(img, shake(t, WIFE, 0.3, 4), 1)
    if t < NO:                                                                          # şimşek gibi biri geliyor
        u = t - LAND
        nigbolu_bg(img, t, storm=True)
        sz = min(1.0, u / 1.0)
        bayezid_bust(img, 90, int(210 - 60 * sz), t, dark=True)
        if 0.35 < u < 0.55 or 0.8 < u < 0.9:
            lightning(img, 40 + int(u * 60), t, int(u * 10))
            flash(img, (190, 200, 255), 0.25)
        return np.roll(img, shake(t, LAND + 0.4, 0.3, 4), 1)
    if t < CHARGE:                                                                      # YILDIRIM BAYEZİD!
        u = t - NO
        vgrad(img, [(90, 16, 26), (150, 26, 30), (226, 52, 44)], 0, CH)
        rays(img, 90, 120, t, 22, 60, 94, GOLD, 2)
        lightning(img, 24, t, 3); lightning(img, 160, t, 7)
        glow(img, 90, 130, 90, GOLD, 0.3)
        bayezid_bust(img, 90, 146, t)
        if u < 0.2:
            flash(img, (255, 236, 190), 0.8 * (1 - u / 0.2))
        img = zoom(img, 90, 140, 1.0 + 0.08 * u)
        stamp(img, t, NO + 0.2, y=58)
        return np.roll(img, shake(t, NO, 0.6, 7), 1)
    u = t - CHARGE                                                                      # Haçlıları dağıtıyor, en önde Bayezid
    nigbolu_bg(img, t)
    for k in range(10):
        x = int(-30 + (k % 5) * 44 + (k // 5) * 22 + u * 50) % (CW + 40) - 20
        akinci(img, x, 150 + (k // 5) * 14, t, k, 0.9 + 0.2 * (k // 5))
    for k in range(3):                                                                  # düşen Haçlı sancakları
        fx = 20 + k * 60; a = min(1.2, u * 1.5)
        ex, ey = int(fx + 30 * math.sin(a)), int(176 - 30 * math.cos(a))
        cv2.line(img, (fx, 176), (ex, ey), BROWND, 1)
        cv2.rectangle(img, (ex, ey), (ex + 8, ey + 8), TW, -1); cv2.line(img, (ex + 4, ey), (ex + 4, ey + 8), RED, 2)
    lift = int(16 * min(1, u / 0.25))
    hx, hy = 128, 150 - lift
    cv2.line(img, (124, 204), (hx, hy + 6), CAF, 10); cv2.line(img, (130, 204), (hx + 4, hy + 8), CAFD, 4)
    cv2.line(img, (hx - 6, hy - 2), (hx + 8, hy - 2), GOLD, 3)
    cv2.line(img, (hx + 1, hy - 4), (hx + 22, hy - 64), GREYL, 4)
    cv2.line(img, (hx + 3, hy - 4), (hx + 24, hy - 64), TW, 1)
    cv2.circle(img, (hx, hy), 6, SK3, -1)
    if u > 0.25:
        gx, gy = hx + 22, hy - 64
        cv2.line(img, (gx - 7, gy), (gx + 7, gy), TW, 1); cv2.line(img, (gx, gy - 7), (gx, gy + 7), TW, 1)
        glow(img, gx, gy, 16, (255, 236, 190), 0.6)
    glow(img, 84, 150, 60, GOLD, 0.2)
    bayezid_bust(img, 84, 164, t)
    if u < 0.18:
        flash(img, (255, 236, 190), 0.6 * (1 - u / 0.18))
    stamp(img, t, NO + 0.2, y=58)
    name_tag(img, "YILDIRIM BAYEZİD", 214)
    return np.roll(img, shake(t, CHARGE + 0.3, 0.3, 4), 1)


# ================================================================= SON KART
_THUMBS = {}


def _thumbs():
    if not _THUMBS:
        spec = [(s_hamid, 5.0, (20, 60, 160, 235)), (s_caesar, 15.2, (20, 60, 160, 235)),
                (s_leon, 25.6, (20, 60, 160, 235)), (s_bayezid, 35.9, (20, 60, 160, 235))]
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
            if i == 3:                                                                    # "bence en aura 4"
                cv2.rectangle(img, (dx - 4, dy - 4), (dx + 67, dy + 83), (255, 250, 200), 1)
            cv2.rectangle(img, (dx + 2, dy + 2), (dx + 13, dy + 13), (20, 16, 40), -1)
            cv2.rectangle(img, (dx + 2, dy + 2), (dx + 13, dy + 13), GOLD, 1)
            press_text(img, str(i + 1), dx + 8, dy + 8, 8, GOLD)
    for _ in range(14):
        x, y = int(rng.uniform(4, 176)), int(rng.uniform(14, 216))
        img[y, x] = (255, 240, 170)
    return img


def frame_at(t):
    if t < CAES:
        img = s_hamid(t)
    elif t < ARMY:
        img = s_caesar(t)
    elif t < HORSE:
        img = s_leon(t)
    elif t < END:
        img = s_bayezid(t)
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
