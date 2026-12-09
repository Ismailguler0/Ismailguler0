"""EŞİK – Tarihin En Aura Anları #7 (YENİ). 8-bit, seslendirmesiz (Aura Farming 1:14.5, kullanıcı Instagram'dan ekler).
Eski B7 (Abdülhamid/Sezar/Leonidas/Bayezid) yayınlanmadan iptal edildi; Instagram kopya saymasın diye bambaşka dörtlü:
Napolyon (Laffrey 1815, açılış) / Diogenes ve İskender / Tarık bin Ziyad (711) / Ertuğrul Gazi (final, "anlatılır ki").
B1 formülü: ilk karede büyük insan + 1. sn'de ölümcül tehlike (tüfekler); her yan karakter yakın plan büst."""
import math, sys, importlib.util
import numpy as np, cv2
sys.path.insert(0, '/home/user/Ismailguler0/.claude/skills/sekiz-bit-aksam-video/scripts')
_sp = importlib.util.spec_from_file_location('aura7m', '/home/user/esik-araclar/aura/aura7.py')
Q = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(Q)
from pix8 import signature, captions
from ymotor import CW, CH, pal8, glow, press_text, vgrad, flash, shake

M, A = Q.M, Q.A
head, eyes, mouth, big_ship, stamp, lightning = Q.head, Q.eyes, Q.mouth, Q.big_ship, Q.stamp, Q.lightning
zoom, rays, name_tag, blink_in, horse = Q.zoom, Q.rays, Q.name_tag, Q.blink_in, Q.horse
new, stars = Q.new, Q.stars
SK1, SK2, SK3, SK4 = Q.SK1, Q.SK2, Q.SK3, Q.SK4
TW, TM, TS, BLK, GOLD, GOLDD, CREAM, OUT, NIGHT = Q.TW, Q.TM, Q.TS, Q.BLK, Q.GOLD, Q.GOLDD, Q.CREAM, Q.OUT, Q.NIGHT
RED, RD, RDD = Q.RED, Q.RD, Q.RDD
GREY, GREYD, GREYL = Q.GREY, Q.GREYD, Q.GREYL
BROWN, BROWND = Q.BROWN, Q.BROWND
NAVY, NAVYD = (30, 78, 118), (18, 50, 84)
FIRE, FIRE2 = (255, 120, 40), (255, 214, 60)

DUR, FPS, SIG_T = 41.8, 30, 39.6
MUSIC = dict(style='yok')
CY1, CY2 = A.CY1, A.CY2
SHOT, DROP, CATCH, PARDON = 1.0, 3.99, 6.18, 8.35
CAES, RANSOM, LAUGH, THREAT, KEPT = 10.53, 12.7, 14.88, 15.95, 17.06
ARMY, DEMAND, FEW, REPLY, WALL, L_ST = 19.23, 21.41, 22.4, 25.0, 27.4, 28.5
HORSE, WIFE, LAND, NO, CHARGE, END = 30.12, 32.3, 34.47, 35.56, 36.65, 38.8

CAPS = [(0.0, END, "Tarihin En [Aura] Anları #7", 230),
        (0.0, SHOT, "[1815]. Sürgünden kaçan imparator...", CY1),
        (SHOT, DROP, "...karşısında [TÜFEKLER]!", CY1),
        (DROP, CATCH, "Subay bağırıyor: \"[ATEŞ!]\"", CY1),
        (CATCH, PARDON, "\"Vuracak varsa, [işte buradayım!]\"", CY1),
        (PARDON, CAES, "Askerler silahı atıp ona [katılıyor]!", CY1),
        (CAES, RANSOM, "Dünyanın en güçlü adamı: [İskender]", CY1),
        (RANSOM, LAUGH, "Filozofa: \"Ne istersen [dile]!\"", CY1),
        (LAUGH, THREAT, "Diogenes [başını bile] kaldırmıyor", CY1),
        (THREAT, KEPT, "\"[Gölge etme], güneşimi kesiyorsun!\"", CY1),
        (KEPT, ARMY, "İskender: \"Ben olmasam [o] olurdum!\"", CY1),
        (ARMY, DEMAND, "[711]. Tarık İspanya'ya çıkıyor", CY1),
        (DEMAND, FEW, "Karşıda [dev bir ordu]...", CY1),
        (FEW, REPLY, "Askerler [geri dönmek] istiyor...", CY1),
        (REPLY, WALL, "Anlatılır ki gemileri [YAKIYOR]!", CY1),
        (WALL, L_ST, "\"Arkanız deniz, önünüz [düşman]!\"", CY1),
        (L_ST, HORSE, "O dağın adı bugün: [CEBELİTARIK]!", CY1),
        (HORSE, WIFE, "Anlatılır ki [Ertuğrul] ve 400 atlısı...", CY1),
        (WIFE, LAND, "İki ordu savaşıyor, biri [kaybediyor]", CY1),
        (LAND, NO, "Herkes kazananı seçer... o [kaybedeni]!", CY1),
        (NO, CHARGE, "Savaşı [tersine çeviriyor]!", CY1),
        (CHARGE, END, "O topraklarda bir devlet doğdu: [OSMANLI]!", CY1),
        (END + 0.2, DUR, "Bence en [AURA] [4]... ama sence?", 1312),
        (END + 0.5, DUR, "Bölüm 8: [gümüş kollu] Türk", 1398)]
SFX = [(0.0, 'whoosh'), (SHOT, 'boom'), (SHOT + 0.05, 'crash'), (SHOT + 0.3, 'tick'),
       (DROP, 'farboom'), (DROP + 0.05, 'glare'), (CATCH, 'whoosh'), (CATCH + 0.4, 'chime'), (PARDON, 'boom'), (PARDON + 0.05, 'sparkle'),
       (CAES, 'whoosh'), (RANSOM, 'chime'), (LAUGH, 'wind'), (THREAT, 'boom'), (THREAT + 0.05, 'glare'), (KEPT, 'boom'), (KEPT + 0.05, 'sparkle'),
       (ARMY, 'crash'), (ARMY + 0.2, 'wind'), (DEMAND, 'farboom'), (DEMAND + 0.2, 'rumble'), (FEW, 'tick'), (REPLY, 'boom'), (REPLY + 0.05, 'glare'),
       (REPLY + 0.3, 'rumble'), (WALL, 'boom'), (L_ST, 'boom'), (L_ST + 0.05, 'sparkle'),
       (HORSE, 'whoosh'), (HORSE + 0.1, 'rumble'), (WIFE, 'crash'), (LAND, 'boom'), (LAND + 0.05, 'chime'), (NO, 'rumble'), (NO + 0.1, 'crash'),
       (CHARGE, 'boom'), (CHARGE + 0.05, 'glare'), (CHARGE + 0.25, 'sparkle'),
       (END, 'whoosh'), (SIG_T + 0.05, 'chime')]


# ================================================================= ortak
def torso(img, x, y, c, cd, w=58):
    cv2.ellipse(img, (x, y + 54), (w, 24), 0, 180, 360, c, -1); cv2.rectangle(img, (x - w, y + 54), (x + w, CH), c, -1)
    cv2.ellipse(img, (x + 22, y + 58), (w - 20, 22), 0, 180, 360, cd, -1); cv2.rectangle(img, (x + 14, y + 56), (x + w, CH), cd, -1)


def beard(img, x, y, col, long=False, w=17):
    b = np.array([(x - w, y + 4), (x - w + 3, y + 22), (x - 7, y + (40 if long else 32)), (x, y + (46 if long else 35)), (x + 7, y + (40 if long else 32)),
                  (x + w - 3, y + 22), (x + w, y + 4), (x + 11, y + 12), (x + 5, y + 16), (x - 5, y + 16), (x - 11, y + 12)])
    cv2.fillPoly(img, [b], col)


def sky(img, top, mid, bot, h=170):
    vgrad(img, [top, mid, bot], 0, h)


# ================================================================= 1) NAPOLYON – LAFFREY (1815)
def alps_bg(img, t, dusk=False):
    sky(img, (60, 120, 160), (120, 180, 210), (230, 246, 250)) if not dusk else sky(img, (90, 16, 26), (220, 110, 120), (250, 150, 110))
    cv2.fillPoly(img, [np.array([(0, 150), (30, 96), (60, 128), (100, 84), (140, 120), (CW, 92), (CW, 170), (0, 170)])], (100, 106, 118))
    cv2.fillPoly(img, [np.array([(30, 96), (40, 108), (22, 108)])], TW); cv2.fillPoly(img, [np.array([(100, 84), (112, 100), (90, 100)])], TW)
    img[170:] = (110, 120, 70)
    cv2.rectangle(img, (0, 168), (CW, 172), (150, 156, 168), -1)


def napoleon_bust(img, x, y, t, open_coat=False, arms=False):
    """Napolyon: iki köşeli siyah şapka + kokart, gri palto, mavi üniforma, beyaz yelek; sakin, kararlı."""
    COAT, COATD = (150, 156, 168), (100, 106, 118)
    if open_coat:                                                                     # palto iki yana açık, kollar yanlarda
        for sx in (-1, 1):
            cv2.fillPoly(img, [np.array([(x + sx * 14, y + 34), (x + sx * 78, y + 70), (x + sx * 90, CH), (x + sx * 20, CH)])], COAT if sx < 0 else COATD)
        cv2.fillPoly(img, [np.array([(x - 22, y + 36), (x + 22, y + 36), (x + 26, CH), (x - 26, CH)])], NAVY)
        cv2.fillPoly(img, [np.array([(x - 13, y + 38), (x + 13, y + 38), (x + 15, CH), (x - 15, CH)])], TW)
        for k in range(5):
            cv2.circle(img, (x, y + 52 + k * 12), 1, GOLD, -1)
        cv2.rectangle(img, (x - 15, y + 96), (x + 15, y + 102), TS, -1)
    else:
        torso(img, x, y, COAT, COATD, 60)
        cv2.fillPoly(img, [np.array([(x - 12, y + 34), (x + 12, y + 34), (x + 6, y + 80), (x - 6, y + 80)])], NAVY)
        cv2.fillPoly(img, [np.array([(x - 6, y + 36), (x + 6, y + 36), (x + 3, y + 70), (x - 3, y + 70)])], TW)
        for sx in (-1, 1):
            cv2.line(img, (x + sx * 13, y + 36), (x + sx * 9, CH), COATD, 2)
    head(img, x, y, rx=16, ry=22, skin=(SK1, SK2, (255, 220, 190)))
    eyes(img, x, y + 2, 9, brow='angry', col=(60, 80, 110))
    cv2.line(img, (x - 4, y + 15), (x + 4, y + 15), (150, 70, 60), 1)
    cv2.line(img, (x - 2, y - 14), (x - 6, y - 4), (60, 40, 30), 3)                      # alın perçemi
    cv2.ellipse(img, (x, y - 16), (17, 8), 0, 180, 360, (60, 40, 30), -1)
    top = [(int(x + 42 * math.cos(a)), int(y - 10 - 28 * math.sin(a) ** 0.8)) for a in np.linspace(0, math.pi, 14)]
    hat = np.array(top + [(x - 42, y - 10), (x - 20, y - 18), (x, y - 20), (x + 20, y - 18)], np.int32)   # iki köşeli şapka (yan duruş, sivri uçlar)
    cv2.fillPoly(img, [hat], (24, 20, 30))
    cv2.polylines(img, [np.array(top, np.int32)], False, (70, 64, 90), 1)
    cv2.line(img, (x - 34, y - 14), (x + 34, y - 14), (44, 40, 56), 1)
    for k, c in enumerate((NAVY, TW, RED)):                                              # kokart
        cv2.circle(img, (x + 24, y - 20), 5 - k * 2, c, -1)


def shako_soldier(img, x, y, t, face=1, cheer=False, aim=False):
    """Fransız piyadesi: siyah şako + kırmızı püskül, mavi ceket, beyaz çapraz kayış, bıyık."""
    torso(img, x, y, NAVY, NAVYD, 52)
    cv2.line(img, (x - 40, y + 50), (x + 30, CH), TW, 5); cv2.line(img, (x + 40, y + 50), (x - 30, CH), TW, 5)
    cv2.rectangle(img, (x - 12, y + 34), (x + 12, y + 44), RED, -1)
    head(img, x, y, skin=(SK2, SK3, SK1))
    eyes(img, x + face * 2, y + 2, 9, brow='up' if cheer else 'angry')
    cv2.fillPoly(img, [np.array([(x - 12, y + 13), (x, y + 10), (x + 12, y + 13), (x + 9, y + 16), (x, y + 13), (x - 9, y + 16)])], BROWND)
    mouth(img, x, y + 19, 'shout' if cheer else 'calm')
    if cheer:                                                                          # tüfeğini havaya kaldırıyor
        bx = x + face * 34
        cv2.line(img, (bx, y + 90), (bx + face * 6, y - 40), BROWN, 4); cv2.line(img, (bx + face * 6, y - 40), (bx + face * 7, y - 60), GREYL, 2)
        cv2.circle(img, (bx + face * 2, y + 30), 6, SK2, -1)
    cv2.rectangle(img, (x - 15, y - 44), (x + 15, y - 14), (24, 20, 30), -1)
    cv2.rectangle(img, (x - 15, y - 18), (x + 15, y - 14), GOLD, -1)
    cv2.circle(img, (x, y - 30), 3, GOLD, -1)
    cv2.ellipse(img, (x, y - 48), (5, 7), 0, 0, 360, RED, -1)
    if aim:
        cv2.line(img, (x - face * 30, y + 70), (x + face * 60, y + 10), BROWN, 5)
        cv2.line(img, (x + face * 60, y + 10), (x + face * 80, y), GREYL, 2)


def officer_bust(img, x, y, t):
    torso(img, x, y, NAVY, NAVYD, 58)
    for sx in (-1, 1):
        cv2.rectangle(img, (x + sx * 30 - 8, y + 40), (x + sx * 30 + 8, y + 46), GOLD, -1)   # apolet
    for k in range(5):
        cv2.circle(img, (x, y + 46 + k * 11), 2, GOLD, -1)
    cv2.line(img, (x + 44, y + 70), (x + 70, y - 60), GREYL, 3); cv2.line(img, (x + 38, y + 66), (x + 52, y + 64), GOLD, 3)   # kılıç havada
    cv2.circle(img, (x + 46, y + 70), 6, SK2, -1)
    head(img, x, y, skin=(SK3, SK4, SK2))
    eyes(img, x, y + 2, 9, brow='angry')
    cv2.fillPoly(img, [np.array([(x - 15, y + 12), (x, y + 9), (x + 15, y + 12), (x + 12, y + 17), (x, y + 13), (x - 12, y + 17)])], BLK)
    mouth(img, x, y + 21, 'shout')
    cv2.rectangle(img, (x - 15, y - 46), (x + 15, y - 14), (24, 20, 30), -1)
    cv2.rectangle(img, (x - 15, y - 20), (x + 15, y - 14), GOLD, -1); cv2.rectangle(img, (x - 15, y - 46), (x + 15, y - 42), GOLD, -1)
    cv2.line(img, (x, y - 46), (x, y - 62), TW, 3)


def muskets(img, t, n=6, lift=0.0):
    """Ön planda Napolyon'a doğrultulmuş tüfek namluları + süngüler."""
    for k in range(n):
        bx = -10 + k * (CW + 20) // (n - 1)
        tx, ty = int(90 + (bx - 90) * 0.6), int(222 - lift * 120)
        cv2.line(img, (bx, CH), (tx, ty), BROWND, 6)
        cv2.line(img, (bx, CH), (tx, ty), BROWN, 3)
        dx, dy = tx - bx, ty - CH; L = math.hypot(dx, dy)
        ex, ey = int(tx + dx / L * 22), int(ty + dy / L * 22)
        cv2.line(img, (tx, ty), (ex, ey), GREYL, 2)
        if int(t * 10 + k) % 7 == 0:
            img[ey, ex] = TW


def s_napoleon(t):
    img = np.zeros((CH, CW, 3), np.uint8)
    if t < SHOT:                                                                        # sürgünden kaçan imparator
        alps_bg(img, t)
        napoleon_bust(img, 90, 140, t)
        return zoom(img, 90, 160, 1.0 + 0.04 * t)
    if t < DROP:                                                                        # karşısında tüfekler
        u = t - SHOT
        alps_bg(img, t)
        for k in range(7):                                                              # karşıda şakolu saf
            sx = 10 + k * 27
            cv2.rectangle(img, (sx - 6, 132), (sx + 6, 150), NAVY, -1); cv2.circle(img, (sx, 126), 5, SK2, -1)
            cv2.rectangle(img, (sx - 5, 112), (sx + 5, 122), (24, 20, 30), -1); img[111, sx] = RED
        napoleon_bust(img, 90, 150, t)
        muskets(img, t)
        if u < 0.15:
            flash(img, (255, 236, 190), 0.6 * (1 - u / 0.15))
        img = zoom(img, 90, 160, 1.0 + 0.03 * u)
        return np.roll(img, shake(t, SHOT, 0.5, 6), 1)
    if t < CATCH:                                                                       # ATEŞ!
        u = t - DROP
        vgrad(img, [(90, 16, 26), (150, 26, 30), (226, 52, 44)], 0, CH)
        rays(img, 90, 120, t, 20, 58, 92, (255, 236, 190), 2)
        officer_bust(img, 84, 150, t)
        if u < 0.18:
            flash(img, (255, 236, 190), 0.7 * (1 - u / 0.18))
        img = zoom(img, 90, 150, 1.0 + 0.06 * u)
        return np.roll(img, shake(t, DROP, 0.5, 7), 1)
    if t < PARDON:                                                                      # paltosunu açıyor
        u = t - CATCH
        alps_bg(img, t, dusk=True)
        glow(img, 90, 150, 90, CREAM, 0.25)
        napoleon_bust(img, 90, 140, t, open_coat=u > 0.25, arms=u > 0.25)
        muskets(img, t, 6)
        return zoom(img, 90, 160, 1.0 + 0.05 * u)
    u = t - PARDON                                                                      # askerler ona katılıyor
    vgrad(img, [(150, 96, 70), (190, 130, 40), (255, 214, 60)], 0, CH)
    rays(img, 90, 120, t, 20, 56, 90, GOLD, 2)
    shako_soldier(img, 22, 160, t, 1, cheer=True); shako_soldier(img, 158, 160, t, -1, cheer=True)
    napoleon_bust(img, 90, 138, t)
    stamp(img, t, PARDON + 0.2, y=58)
    name_tag(img, "NAPOLYON", 214)
    blink_in(img, t, PARDON, CREAM, 0.4)
    return img


# ================================================================= 2) DİOGENES VE İSKENDER
def corinth_bg(img, t):
    sky(img, (60, 120, 160), (120, 180, 210), (250, 230, 190))
    for k in range(6):                                                                  # sütunlar
        cx = 6 + k * 34
        cv2.rectangle(img, (cx, 90), (cx + 10, 170), (230, 220, 200), -1); cv2.rectangle(img, (cx + 6, 90), (cx + 10, 170), (200, 186, 160), -1)
        cv2.rectangle(img, (cx - 3, 86), (cx + 13, 90), (230, 220, 200), -1)
    cv2.rectangle(img, (0, 78), (CW, 86), (230, 220, 200), -1)
    img[170:] = (200, 170, 120)


def alexander_bust(img, x, y, t, smile=False):
    """Büyük İskender: altın-kahve dalgalı saç, sakalsız genç yüz, altın zırh, kırmızı pelerin."""
    torso(img, x, y, RD, RDD, 60)
    cv2.fillPoly(img, [np.array([(x - 34, y + 40), (x + 34, y + 40), (x + 30, CH), (x - 30, CH)])], (220, 170, 60))   # zırh
    cv2.fillPoly(img, [np.array([(x + 6, y + 40), (x + 34, y + 40), (x + 30, CH), (x + 6, CH)])], GOLDD)
    cv2.ellipse(img, (x, y + 70), (10, 10), 0, 0, 360, (255, 230, 120), 1)              # göğüste güneş
    for k in range(5):
        cv2.line(img, (x - 26 + k * 13, y + 100), (x - 26 + k * 13, CH), GOLDD, 1)
    head(img, x, y, rx=16, ry=22, skin=(SK1, SK2, (255, 220, 190)))
    for k in range(8):                                                                  # dalgalı saç
        cv2.circle(img, (x - 16 + k * 4.5 if False else x - 16 + int(k * 4.5), y - 16 + (k % 2) * 3), 6, (170, 110, 50), -1)
    cv2.circle(img, (x - 18, y - 4), 6, (170, 110, 50), -1); cv2.circle(img, (x + 18, y - 4), 6, (130, 80, 40), -1)
    eyes(img, x, y + 2, 9, brow='calm', bcol=(130, 80, 40), col=(60, 90, 120))
    mouth(img, x, y + 15, 'laugh' if smile else 'calm')


def diogenes_bust(img, x, y, t, eyes_open=True, point=False):
    """Diogenes: kel, uzun beyaz sakal, eski kahverengi örtü; büyük toprak küpün (pithos) içinde."""
    torso(img, x, y, (150, 110, 70), BROWN, 50)
    cv2.line(img, (x - 40, y + 50), (x + 20, CH), BROWND, 2)
    if point:
        cv2.line(img, (x + 34, y + 70), (x + 78, y + 40), (150, 110, 70), 10)
        cv2.circle(img, (x + 82, y + 38), 6, SK3, -1); cv2.line(img, (x + 86, y + 36), (x + 96, y + 30), SK3, 3)
    head(img, x, y, rx=17, ry=23, skin=(SK3, SK4, SK2))
    cv2.ellipse(img, (x - 6, y - 14), (6, 4), 0, 0, 360, SK1, -1)                       # kel parlaması
    for sx in (-1, 1):
        cv2.ellipse(img, (x + sx * 16, y - 4), (4, 8), 0, 0, 360, TM, -1)                # yan saç
    if eyes_open:
        eyes(img, x, y + 2, 9, brow='angry', bcol=TM)
    else:
        for sx in (-1, 1):
            cv2.line(img, (x + sx * 9 - 4, y + 3), (x + sx * 9 + 4, y + 3), BLK, 2)
            cv2.line(img, (x + sx * 9 - 5, y - 4), (x + sx * 9 + 5, y - 4), TM, 2)
    beard(img, x, y + 4, TW, long=True, w=17)
    for k in range(4):
        cv2.line(img, (x - 8 + k * 5, y + 26), (x - 7 + k * 5, y + 40), TS, 1)
    cv2.ellipse(img, (x, y + 15), (8, 3), 0, 180, 360, TM, -1)


def pithos(img, x, y):
    cv2.ellipse(img, (x, y + 96), (60, 56), 0, 0, 360, (200, 110, 60), -1)
    cv2.ellipse(img, (x + 20, y + 100), (34, 46), 0, -60, 80, (150, 80, 50), -1)
    cv2.ellipse(img, (x, y + 46), (40, 7), 0, 0, 360, (120, 60, 40), -1)
    cv2.ellipse(img, (x, y + 44), (40, 7), 0, 180, 360, (230, 150, 90), 2)
    for k in range(3):
        cv2.ellipse(img, (x, y + 66 + k * 20), (57, 6), 0, 0, 180, (120, 60, 40), 1)


def s_diogenes(t):
    img = np.zeros((CH, CW, 3), np.uint8)
    if t < RANSOM:                                                                      # İskender
        u = t - CAES
        corinth_bg(img, t)
        for k in range(4):                                                              # muhafız mızrakları
            sx = 14 + k * 50
            cv2.line(img, (sx, 170), (sx, 100), BROWND, 2); cv2.fillPoly(img, [np.array([(sx - 3, 102), (sx, 92), (sx + 3, 102)])], GREYL)
        alexander_bust(img, 90, 140, t)
        blink_in(img, t, CAES, CREAM, 0.35)
        return zoom(img, 90, 160, 1.0 + 0.04 * u)
    if t < LAUGH:                                                                       # "Ne istersen dile!"
        corinth_bg(img, t)
        alexander_bust(img, 128, 130, t, smile=True)
        diogenes_bust(img, 46, 196, t, eyes_open=False)
        pithos(img, 46, 214)
        return img
    if t < THREAT:                                                                      # başını bile kaldırmıyor (güneşlenen yüz)
        u = t - LAUGH
        vgrad(img, [(190, 130, 40), (255, 214, 60), (255, 236, 190)], 0, CH)
        glow(img, 150, 40, 50, (255, 236, 190), 0.5); cv2.circle(img, (150, 40), 16, (255, 250, 220), -1)
        diogenes_bust(img, 90, 150, t, eyes_open=False)
        pithos(img, 90, 176)
        return zoom(img, 90, 160, 1.05 + 0.05 * u)
    if t < KEPT:                                                                        # "Gölge etme!" (16. sn kancası)
        u = t - THREAT
        vgrad(img, [(150, 96, 70), (190, 130, 40), (255, 214, 60)], 0, CH)
        glow(img, 150, 60, 60, (255, 236, 190), 0.6); cv2.circle(img, (150, 60), 18, (255, 250, 220), -1)
        L = np.zeros_like(img); alexander_bust(L, 148, 116, t); m = L.any(2)           # güneşin önündeki İskender (karşı ışık)
        img[m] = (40, 28, 24)
        e = cv2.dilate(m.astype(np.uint8), np.ones((3, 3), np.uint8)) - m.astype(np.uint8); img[e.astype(bool)] = (255, 236, 190)
        diogenes_bust(img, 56, 160, t, eyes_open=True, point=True)
        pithos(img, 56, 186)
        if u < 0.18:
            flash(img, (255, 236, 190), 0.75 * (1 - u / 0.18))
        return np.roll(img, shake(t, THREAT, 0.4, 6), 1)
    u = t - KEPT                                                                        # "İskender olmasam Diogenes olurdum"
    vgrad(img, [(150, 96, 70), (190, 130, 40), (255, 214, 60)], 0, CH)
    rays(img, 70, 130, t, 20, 54, 86, GOLD, 2)
    alexander_bust(img, 150, 140, t, smile=True)
    diogenes_bust(img, 64, 160, t, eyes_open=False)
    pithos(img, 64, 186)
    stamp(img, t, KEPT + 0.2, y=58)
    name_tag(img, "DİOGENES", 214)
    blink_in(img, t, KEPT, CREAM, 0.4)
    return img


# ================================================================= 3) TARIK BİN ZİYAD (711)
def shore_bg(img, t, dusk=False, rock=True):
    if dusk:
        sky(img, (90, 16, 26), (220, 110, 120), (250, 150, 110), 140)
    else:
        sky(img, (60, 120, 160), (120, 180, 210), (230, 246, 250), 140)
    if rock:                                                                            # Cebelitarık kayası
        cv2.fillPoly(img, [np.array([(96, 140), (120, 88), (150, 62), (164, 70), (CW, 100), (CW, 140)])], (100, 106, 118) if not dusk else (60, 42, 96))
        cv2.fillPoly(img, [np.array([(150, 62), (164, 70), (CW, 100), (CW, 140), (150, 140)])], (70, 76, 90) if not dusk else (44, 30, 70))
    A.sea(img, 140, t)
    img[178:] = (220, 190, 130)


def tarik_bust(img, x, y, t, shout=False, sword=False):
    """Tarık bin Ziyad: siyah sarık + yeşil şerit, kara sakal, zincir zırh üstüne beyaz cübbe."""
    torso(img, x, y, TW, TM, 60)
    cv2.fillPoly(img, [np.array([(x - 26, y + 40), (x + 26, y + 40), (x + 22, CH), (x - 22, CH)])], GREY)
    for r in range(8):
        for c in range(-20, 22, 5):
            img[y + 46 + r * 8, x + c + (r % 2) * 2] = GREYD
    cv2.line(img, (x - 50, y + 100), (x + 50, y + 100), (40, 120, 70), 4)
    if sword:
        cv2.line(img, (x + 44, y + 70), (x + 64, y - 50), GREYL, 4); cv2.line(img, (x + 38, y + 66), (x + 52, y + 64), GOLD, 3)
        cv2.circle(img, (x + 45, y + 70), 6, SK3, -1)
    head(img, x, y, skin=(SK3, SK4, SK2))
    eyes(img, x, y + 2, 9, brow='angry')
    beard(img, x, y + 2, (30, 22, 20))
    cv2.fillPoly(img, [np.array([(x - 10, y + 12), (x + 10, y + 12), (x + 6, y + 16), (x - 6, y + 16)])], BLK)
    mouth(img, x, y + 19, 'shout' if shout else 'calm')
    cv2.ellipse(img, (x, y - 14), (22, 16), 0, 180, 360, (30, 26, 34), -1)               # sarık
    cv2.ellipse(img, (x + 8, y - 16), (12, 12), 0, 180, 360, (50, 44, 60), -1)
    cv2.line(img, (x - 22, y - 12), (x + 22, y - 12), (40, 120, 70), 3)


def goth_bust(img, x, y, t, face=1):
    """Vizigot savaşçısı: sivri demir miğfer, sarı sakal, kırmızı pelerin, yuvarlak kalkan."""
    sx = x + face * 30
    cv2.line(img, (sx, y + 90), (sx, y - 60), BROWND, 3); cv2.fillPoly(img, [np.array([(sx - 4, y - 58), (sx, y - 72), (sx + 4, y - 58)])], GREYL)
    torso(img, x, y, RD, RDD, 46)
    head(img, x, y + 2, rx=15, ry=21, skin=(SK1, SK2, (255, 220, 190)))
    eyes(img, x + face, y + 4, 8, brow='angry', bcol=(200, 160, 80))
    beard(img, x, y + 6, (220, 180, 90), w=15)
    cv2.fillPoly(img, [np.array([(x - 17, y - 6), (x + 17, y - 6), (x, y - 34)])], GREY)
    cv2.fillPoly(img, [np.array([(x, y - 34), (x + 17, y - 6), (x + 4, y - 6)])], GREYD)
    cv2.line(img, (x, y - 6), (x, y + 10), GREY, 3)
    kx = x - face * 28
    cv2.circle(img, (kx, y + 82), 24, (176, 130, 70), -1); cv2.circle(img, (kx, y + 82), 24, OUT, 1)
    cv2.circle(img, (kx, y + 82), 6, GREY, -1)


def muslim_soldier(img, x, y, t, face=1):
    """Tarık'ın askeri: beyaz sarık, kara sakal, endişeli bakış (gemilere dönmek istiyor)."""
    torso(img, x, y, (176, 130, 70), (120, 84, 44), 50)
    head(img, x, y, skin=(SK3, SK4, SK2))
    eyes(img, x - face * 3, y + 2, 9, brow='up')
    beard(img, x, y + 2, (30, 22, 20), w=16)
    mouth(img, x, y + 19, 'calm')
    cv2.ellipse(img, (x, y - 12), (20, 14), 0, 180, 360, TW, -1); cv2.ellipse(img, (x + 6, y - 14), (10, 10), 0, 180, 360, TM, -1)
    cv2.circle(img, (x + 18, y - 2), 2, (150, 200, 255), -1)


def fire(img, x, y, w, h, t):
    for k in range(7):
        fx = x - w // 2 + k * w // 6; fh = int(h * (0.6 + 0.4 * math.sin(t * 14 + k * 1.7)))
        cv2.fillPoly(img, [np.array([(fx - 6, y), (fx, y - fh), (fx + 6, y)])], FIRE)
        cv2.fillPoly(img, [np.array([(fx - 3, y), (fx, y - fh // 2), (fx + 3, y)])], FIRE2)
    glow(img, x, y - h // 2, w, FIRE, 0.4)


def s_tarik(t):
    img = np.zeros((CH, CW, 3), np.uint8)
    if t < DEMAND:                                                                      # İspanya'ya çıkıyor
        u = t - ARMY
        shore_bg(img, t)
        big_ship(img, 40, 146, 0.8, t, sail=TW, stripe=(40, 120, 70)); big_ship(img, 140, 150, 0.7, t, sail=TW, stripe=(40, 120, 70))
        tarik_bust(img, 90, 160, t)
        blink_in(img, t, ARMY, CREAM, 0.35)
        return zoom(img, 90, 170, 1.0 + 0.04 * u)
    if t < FEW:                                                                         # dev Vizigot ordusu
        u = t - DEMAND
        sky(img, (90, 16, 26), (220, 110, 120), (250, 150, 110), 150)
        img[150:] = (150, 110, 70)
        for k in range(40):
            x = (k * 9 + 4) % CW
            cv2.line(img, (x, 156), (x, 120 - (k % 3) * 4), BROWND, 1); img[119 - (k % 3) * 4, x] = GREYL
            cv2.circle(img, (x, 156), 3, RDD, -1)
        step = int(min(1, u / 0.4) * 10)
        goth_bust(img, 26, 182 - step, t, 1); goth_bust(img, 154, 182 - step, t, -1); goth_bust(img, 90, 170 - step, t, 1)
        return np.roll(img, int(2 * math.sin(t * 9)), 0)
    if t < REPLY:                                                                       # askerler geri dönmek istiyor
        shore_bg(img, t, rock=False)
        big_ship(img, 90, 146, 1.0, t, sail=TW, stripe=(40, 120, 70))
        muslim_soldier(img, 30, 176, t, 1); muslim_soldier(img, 150, 176, t, -1)
        muslim_soldier(img, 90, 192, t, 1)
        return img
    if t < WALL:                                                                        # gemileri YAKIYOR
        u = t - REPLY
        shore_bg(img, t, dusk=True, rock=False)
        big_ship(img, 46, 146, 0.8, t, sail=(120, 60, 40), stripe=BLK); big_ship(img, 136, 150, 0.8, t, sail=(120, 60, 40), stripe=BLK)
        fire(img, 46, 140, 70, int(40 * min(1, u / 0.3) + 10), t); fire(img, 136, 144, 70, int(40 * min(1, u / 0.3) + 10), t)
        L = np.zeros_like(img); tarik_bust(L, 90, 196, t, sword=True); m = L.any(2)        # karşı ışıkta Tarık silueti
        img[m] = (20, 14, 26)
        e = cv2.dilate(m.astype(np.uint8), np.ones((3, 3), np.uint8)) - m.astype(np.uint8); img[e.astype(bool)] = FIRE2
        if u < 0.18:
            flash(img, (255, 214, 120), 0.7 * (1 - u / 0.18))
        return np.roll(img, shake(t, REPLY, 0.5, 6), 1)
    if t < L_ST:                                                                        # "Arkanız deniz, önünüz düşman!"
        u = t - WALL
        vgrad(img, [(90, 16, 26), (150, 26, 30), (255, 120, 40)], 0, CH)
        fire(img, 90, 200, 180, 70, t)
        rays(img, 90, 120, t, 20, 58, 92, FIRE2, 2)
        tarik_bust(img, 90, 146, t, shout=True, sword=True)
        img = zoom(img, 90, 150, 1.0 + 0.06 * u)
        return np.roll(img, shake(t, WALL, 0.4, 6), 1)
    u = t - L_ST                                                                        # CEBELİTARIK
    shore_bg(img, t, dusk=True)
    glow(img, 150, 80, 50, GOLD, 0.35)
    tarik_bust(img, 64, 170, t)
    stamp(img, t, L_ST + 0.2, y=58)
    name_tag(img, "TARIK BİN ZİYAD", 214)
    blink_in(img, t, L_ST, CREAM, 0.4)
    return img


# ================================================================= 4) ERTUĞRUL GAZİ (anlatılır ki)
KAY, KAYD = (120, 30, 34), (80, 20, 26)


def plain_bg(img, t, dusk=False):
    sky(img, (60, 120, 160), (120, 180, 210), (230, 246, 250)) if not dusk else sky(img, (90, 16, 26), (220, 110, 120), (250, 150, 110))
    cv2.fillPoly(img, [np.array([(0, 170), (40, 140), (90, 156), (140, 136), (CW, 150), (CW, 170)])], (100, 106, 118) if not dusk else (60, 42, 96))
    img[170:] = (120, 130, 70)


def ertugrul_bust(img, x, y, t, sword=False, shout=False):
    """Ertuğrul Gazi: beyaz keçe börk + kürk kenar, kır düşmeye başlamış sakal-bıyık, bordo kaftan + kürk yaka, kemer."""
    torso(img, x, y, KAY, KAYD, 60)
    for sx in (-1, 1):
        cv2.fillPoly(img, [np.array([(x + sx * 8, y + 32), (x + sx * 42, y + 44), (x + sx * 36, y + 58), (x + sx * 8, y + 72)])], BROWN)
        for k in range(8):
            px, py = x + sx * (14 + k * 3), y + 40 + k * 2
            if 0 <= px < CW and 0 <= py < CH:
                img[py, px] = BROWND
    cv2.fillPoly(img, [np.array([(x - 8, y + 34), (x + 8, y + 34), (x + 4, CH), (x - 4, CH)])], TW)
    cv2.line(img, (x - 34, y + 98), (x + 34, y + 98), GOLD, 3); cv2.circle(img, (x, y + 98), 4, GOLD, -1)
    if sword:
        cv2.line(img, (x + 44, y + 70), (x + 66, y - 50), GREYL, 4); cv2.line(img, (x + 46, y + 70), (x + 68, y - 50), TW, 1)
        cv2.line(img, (x + 38, y + 66), (x + 52, y + 64), GOLD, 3); cv2.circle(img, (x + 45, y + 70), 6, SK3, -1)
    head(img, x, y)
    eyes(img, x, y + 2, 9, brow='angry')
    beard(img, x, y + 2, (70, 56, 50))
    for k in range(4):
        cv2.line(img, (x - 8 + k * 5, y + 22), (x - 7 + k * 5, y + 32), (130, 120, 112), 1)
    cv2.fillPoly(img, [np.array([(x - 12, y + 12), (x + 12, y + 12), (x + 16, y + 22), (x + 6, y + 16), (x - 6, y + 16), (x - 16, y + 22)])], (50, 40, 36))
    mouth(img, x, y + 19, 'shout' if shout else 'calm')
    cv2.fillPoly(img, [np.array([(x - 16, y - 14), (x + 16, y - 14), (x + 12, y - 46), (x - 12, y - 46)])], (236, 230, 214))   # börk
    cv2.fillPoly(img, [np.array([(x + 4, y - 14), (x + 16, y - 14), (x + 12, y - 46), (x + 4, y - 46)])], (200, 192, 176))
    cv2.ellipse(img, (x, y - 46), (12, 4), 0, 0, 360, (200, 192, 176), -1)
    cv2.rectangle(img, (x - 21, y - 20), (x + 21, y - 10), (90, 60, 44), -1)
    for k in range(10):
        img[y - 15 + (k % 2) * 3, x - 18 + k * 4] = (60, 40, 30)


def kayi_rider(img, x, yb, t, ph=0.0, s=1.0):
    horse(img, x, yb, BROWND, t, ph, 1.0, s)
    k = s
    cv2.fillPoly(img, [np.array([(x - int(4 * k), yb - int(16 * k)), (x + int(4 * k), yb - int(16 * k)), (x + int(5 * k), yb - int(4 * k)), (x - int(5 * k), yb - int(4 * k))])], KAY)
    cv2.circle(img, (x, yb - int(19 * k)), int(3 * k), SK2, -1)
    cv2.rectangle(img, (x - int(3 * k), yb - int(26 * k)), (x + int(3 * k), yb - int(21 * k)), (236, 230, 214), -1)
    cv2.line(img, (x + int(5 * k), yb - int(14 * k)), (x + int(12 * k), yb - int(26 * k)), GREYL, max(1, int(k)))


def battle_far(img, t, y0=150, push=0.0):
    """Vadide iki ordu çarpışıyor: solda kalabalık koyu ordu bastırıyor, sağda az sayıda mavi ordu geri çekiliyor; oklar."""
    for r in range(4):                                                                  # bastıran büyük ordu
        for k in range(12 - r):
            x = int(2 + k * 7 + r * 4 + push * 14); y = y0 + r * 9
            cv2.line(img, (x + 3, y - 2), (x + 6, y - 14), BLK, 1)
            cv2.rectangle(img, (x - 3, y), (x + 3, y + 7), (44, 40, 60), -1); cv2.circle(img, (x, y - 2), 3, (90, 84, 100), -1)
    for r in range(3):                                                                  # geri çekilen küçük ordu
        for k in range(4 - r):
            x = int(96 + k * 9 + r * 5 + push * 10); y = y0 + r * 10
            cv2.line(img, (x - 3, y - 2), (x - 6, y - 14), BLK, 1)
            cv2.rectangle(img, (x - 3, y), (x + 3, y + 7), NAVY, -1); cv2.circle(img, (x, y - 2), 3, SK2, -1)
    for k in range(14):
        ax = int((k * 17 + t * 70) % 110) + 20; ay = y0 - 22 - (k % 4) * 4
        cv2.line(img, (ax, ay), (ax + 5, ay - 1), BLK, 1)


def s_ertugrul(t):
    img = np.zeros((CH, CW, 3), np.uint8)
    if t < WIFE:                                                                        # Ertuğrul ve 400 atlısı
        u = t - HORSE
        plain_bg(img, t)
        for k in range(8):
            kayi_rider(img, int((10 + k * 24 + u * 6) % (CW + 20)) - 10, 150 + (k % 2) * 6, t, k, 0.8)
        ertugrul_bust(img, 90, 166, t)
        blink_in(img, t, HORSE, CREAM, 0.35)
        return zoom(img, 90, 170, 1.0 + 0.04 * u)
    if t < LAND:                                                                        # iki ordu savaşıyor, biri kaybediyor
        u = t - WIFE
        plain_bg(img, t, dusk=True)
        battle_far(img, t, 160, push=u)
        ertugrul_bust(img, 156, 190, t)
        return np.roll(img, int(1.5 * math.sin(t * 12)), 0)
    if t < NO:                                                                          # o kaybedeni seçiyor
        u = t - LAND
        vgrad(img, [(90, 16, 26), (150, 26, 30), (226, 52, 44)], 0, CH)
        rays(img, 90, 120, t, 22, 60, 94, GOLD, 2)
        glow(img, 90, 130, 90, GOLD, 0.3)
        ertugrul_bust(img, 90, 146, t, sword=u > 0.3, shout=True)
        if u < 0.2:
            flash(img, (255, 236, 190), 0.75 * (1 - u / 0.2))
        img = zoom(img, 90, 140, 1.0 + 0.08 * u)
        return np.roll(img, shake(t, LAND, 0.5, 6), 1)
    if t < CHARGE:                                                                      # savaşı tersine çeviriyor
        u = t - NO
        plain_bg(img, t)
        for k in range(10):
            x = int(-30 + (k % 5) * 44 + (k // 5) * 22 + u * 60) % (CW + 40) - 20
            kayi_rider(img, x, 150 + (k // 5) * 14, t, k, 0.9 + 0.2 * (k // 5))
        lift = int(16 * min(1, u / 0.25))
        hx, hy = 128, 150 - lift
        cv2.line(img, (124, 204), (hx, hy + 6), KAY, 10); cv2.line(img, (130, 204), (hx + 4, hy + 8), KAYD, 4)
        cv2.line(img, (hx - 6, hy - 2), (hx + 8, hy - 2), GOLD, 3)
        cv2.line(img, (hx + 1, hy - 4), (hx + 22, hy - 64), GREYL, 4); cv2.line(img, (hx + 3, hy - 4), (hx + 24, hy - 64), TW, 1)
        cv2.circle(img, (hx, hy), 6, SK3, -1)
        ertugrul_bust(img, 84, 164, t, shout=True)
        return np.roll(img, shake(t, NO, 0.4, 5), 1)
    u = t - CHARGE                                                                      # OSMANLI doğuyor
    vgrad(img, [(90, 16, 26), (190, 80, 60), (255, 200, 130)], 0, 170)
    cv2.fillPoly(img, [np.array([(0, 170), (40, 140), (90, 156), (140, 136), (CW, 150), (CW, 170)])], (60, 42, 96))
    img[170:] = (110, 120, 70)
    rise = min(1, u / 0.5)
    fx = 140; fy = int(170 - 90 * rise)                                                 # yükselen bayrak
    cv2.line(img, (fx, 170), (fx, fy), BROWND, 2)
    wv = [(fx, fy), (fx + 30, fy + 2 + int(3 * math.sin(t * 6))), (fx + 30, fy + 22 + int(3 * math.sin(t * 6))), (fx, fy + 20)]
    cv2.fillPoly(img, [np.array(wv)], RED)
    glow(img, fx + 15, fy + 10, 30, GOLD, 0.35)
    rays(img, 70, 120, t, 18, 56, 86, GOLD, 2)
    ertugrul_bust(img, 70, 156, t)
    if u < 0.18:
        flash(img, (255, 236, 190), 0.7 * (1 - u / 0.18))
    stamp(img, t, CHARGE + 0.2, y=58)
    name_tag(img, "ERTUĞRUL GAZİ", 214)
    return img


# ================================================================= SON KART
_THUMBS = {}


def _thumbs():
    if not _THUMBS:
        spec = [(s_napoleon, 9.4), (s_diogenes, 15.4), (s_tarik, 27.9), (s_ertugrul, 34.9)]
        for k, (fn, tt) in enumerate(spec):
            _THUMBS[k] = cv2.resize(fn(tt)[60:235, 20:160], (64, 80), interpolation=cv2.INTER_AREA)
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
            if i == 3:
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
        img = s_napoleon(t)
    elif t < ARMY:
        img = s_diogenes(t)
    elif t < HORSE:
        img = s_tarik(t)
    elif t < END:
        img = s_ertugrul(t)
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


import os as _os
if _os.environ.get('TIKTOK'):                                                          # TikTok: yazılar güvenli alana (daha yukarı)
    _MAP = {CY1: 1170, CY2: 1258}
    CAPS[:] = [(a, b, txt, _MAP.get(y, y)) for a, b, txt, y in CAPS]
