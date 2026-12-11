"""EŞİK – Tarihin En Aura Anları #8. 8-bit, seslendirmesiz (Aura Farming 0:00'dan, kullanıcı uygulamada ekler).
Tek duygu: "GERİ ADIM ATMADI". Hasan Tahsin (İzmir 1919, açılış) / Leonidas ("Gel de al!", 16. sn kancası) / Tank Adamı (1989) / Mete Han (final).
Kontrol listesi: ilk karede büyük yüz + arkada çıkarma yapan düşman ordusu; sabit merak başlığı + sayaç 1/4→4/4; zoom yalnız AURA anlarında;
ekran yazılarında "anlatılır ki" yok (açıklamada var); paylaşım çağrısı yok; son kart ≤3 sn.
Leonidas ve Mete Han çizimleri aura7.py'den (Leonidas aynalanıp yeniden zamanlandı). Eski Oruç Reis sürümü: aura8_oruc_yedek.py."""
import math, sys, importlib.util
import os as _os
import numpy as np, cv2
sys.path.insert(0, '/home/user/Ismailguler0/.claude/skills/sekiz-bit-aksam-video/scripts')
_sp = importlib.util.spec_from_file_location('aura7nm', '/home/user/esik-araclar/aura/aura7n.py')
P = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(P)
from pix8 import signature, captions
from ymotor import CW, CH, pal8, glow, press_text, vgrad, flash, shake

Q, A = P.Q, P.A
head, eyes, mouth, big_ship = Q.head, Q.eyes, Q.mouth, Q.big_ship
B = Q.B
zoom, rays, name_tag, blink_in, horse = Q.zoom, Q.rays, Q.name_tag, Q.blink_in, Q.horse
torso, beard, sky = P.torso, P.beard, P.sky
new, stars = Q.new, Q.stars
SK1, SK2, SK3, SK4 = Q.SK1, Q.SK2, Q.SK3, Q.SK4
TW, TM, TS, BLK, GOLD, GOLDD, CREAM, OUT, NIGHT = Q.TW, Q.TM, Q.TS, Q.BLK, Q.GOLD, Q.GOLDD, Q.CREAM, Q.OUT, Q.NIGHT
RED, RD, RDD = Q.RED, Q.RD, Q.RDD
GREY, GREYD, GREYL = Q.GREY, Q.GREYD, Q.GREYL
BROWN, BROWND = Q.BROWN, Q.BROWND
NAVY, NAVYD = P.NAVY, P.NAVYD
FIRE, FIRE2 = P.FIRE, P.FIRE2
SILV, SILVD, SILVL = (190, 198, 214), (120, 128, 150), (246, 248, 255)
GING, GINGD = (200, 90, 40), (140, 56, 30)                         # Oruç Reis'in kızıl sakalı
KHAKI, KHAKID = (120, 120, 70), (80, 80, 50)
TANKC, TANKD, TANKL = (96, 110, 80), (60, 70, 52), (140, 156, 116)
SNOW = (226, 234, 246)

DUR, FPS, SIG_T = 41.8, 30, 39.6
MUSIC = dict(style='yok')
CY1, CY2 = A.CY1, A.CY2
SHOT, DROP, CATCH, PARDON = 1.0, 3.99, 6.18, 8.35
CAES, RANSOM, LAUGH, THREAT, KEPT = 10.53, 12.7, 14.88, 15.95, 17.06
ARMY, DEMAND, FEW, REPLY, WALL, L_ST = 19.23, 21.41, 22.4, 25.0, 27.4, 28.5
HORSE, WIFE, LAND, NO, CHARGE, END = 30.12, 32.3, 34.47, 35.56, 36.65, 38.8
HEAD_Y = 205                                                        # sabit merak başlığı + sayaç (güvenli bölge, 780 px içinde)

CAPS = [(-0.3, CAES, "4'Ü DE GERİ ADIM ATMADI… [1/4]", HEAD_Y),
        (CAES, ARMY, "4'Ü DE GERİ ADIM ATMADI… [2/4]", HEAD_Y),
        (ARMY, HORSE, "4'Ü DE GERİ ADIM ATMADI… [3/4]", HEAD_Y),
        (HORSE, END, "4'Ü DE GERİ ADIM ATMADI… [4/4]", HEAD_Y),
        (-0.3, SHOT, "Düşman ordusu [İzmir'e] çıkıyor!", CY1),
        (SHOT, DROP, "Herkes [başını eğiyor]...", CY1),
        (DROP, CATCH, "Bir gazeteci [kalabalığı yarıyor]...", CY1),
        (CATCH, PARDON, "Silahını çekiyor ve... [ATEŞ!]", CY1),
        (PARDON, CAES, "Kurtuluş'un [İLK KURŞUNU]!", CY1),
        (CAES, RANSOM, "[Dev] bir ordu geliyor...", CY1),
        (RANSOM, LAUGH, "\"Silahlarınızı [teslim edin]!\"", CY1),
        (LAUGH, THREAT, "Karşısında sadece [300] asker", CY1),
        (THREAT, KEPT, "Kral Leonidas: \"[GEL DE AL!]\"", CY1),
        (KEPT, ARMY, "Günlerce [geçit vermiyorlar]!", CY1),
        (ARMY, DEMAND, "[1989]. Tanklar caddeye giriyor", CY1),
        (DEMAND, FEW, "Herkes [kaçıyor]...", CY1),
        (FEW, REPLY, "Bir adam elinde [poşetlerle] duruyor", CY1),
        (REPLY, WALL, "İlk tank [duruyor]!", CY1),
        (WALL, L_ST, "Tank sağa dönüyor... [o da sağa]!", CY1),
        (L_ST, HORSE, "Adını hâlâ [kimse bilmiyor].", CY1),
        (HORSE, WIFE, "Düşman en iyi [atını] istiyor... veriyor", CY1),
        (WIFE, LAND, "Sonra [eşini] istiyor... onu da veriyor", CY1),
        (LAND, NO, "Sonra [çorak bir toprak]...", CY1),
        (NO, CHARGE, "\"Toprak devletin [TEMELİDİR!]\"", CY1),
        (CHARGE, END, "[METE HAN] düşmanı yerle bir ediyor!", CY1),
        (END + 0.2, DUR, "Bence en [AURA] [4]... ama sence?", 1312),
        (END + 0.5, DUR, "Bölüm 9 için [takip et]", 1398)]
SFX = [(0.0, 'whoosh'), (0.1, 'rumble'), (SHOT, 'farboom'), (SHOT + 0.1, 'wind'), (DROP, 'whoosh'), (DROP + 0.4, 'tick'),
       (CATCH, 'boom'), (CATCH + 0.9, 'crash'), (CATCH + 0.92, 'glare'), (PARDON, 'boom'), (PARDON + 0.05, 'sparkle'),
       (CAES, 'farboom'), (CAES + 0.2, 'rumble'), (RANSOM, 'boom'), (LAUGH, 'wind'),
       (THREAT, 'boom'), (THREAT + 0.05, 'glare'), (KEPT, 'crash'), (KEPT + 0.3, 'boom'), (KEPT + 0.35, 'sparkle'),
       (ARMY, 'farboom'), (ARMY + 0.2, 'rumble'), (DEMAND, 'crash'), (DEMAND + 0.2, 'wind'), (FEW, 'tick'),
       (REPLY, 'boom'), (REPLY + 0.05, 'glare'), (WALL, 'rumble'), (WALL + 0.6, 'boom'), (WALL + 0.65, 'sparkle'), (L_ST, 'chime'),
       (HORSE, 'whoosh'), (HORSE + 0.1, 'wind'), (WIFE, 'tick'), (LAND, 'rumble'),
       (NO, 'boom'), (NO + 0.05, 'glare'), (NO + 0.25, 'sparkle'), (CHARGE, 'rumble'), (CHARGE + 0.25, 'boom'), (CHARGE + 0.3, 'chime'),
       (END, 'whoosh'), (SIG_T + 0.05, 'chime')]


def stamp(img, t, t0, y=62):
    """Serinin "AURA +1000" damgası; 780 px kuralı için küçük punto (12 → ~720 px)."""
    if _os.environ.get('KAPAK'):
        return
    u = t - t0
    if u < 0:
        return
    bt = B.beat(t)
    y = int(y - 3 * bt - (24 * (1 - u / 0.18) ** 2 if u < 0.18 else 0))
    glow(img, 90, y, 70 + int(14 * bt), GOLD, 0.22 + 0.18 * bt)
    rng = np.random.default_rng(int(t * 10))
    for _ in range(14):
        a = rng.uniform(0, 6.28); r = rng.uniform(30, 70)
        px, py = int(90 + math.cos(a) * r), int(y + math.sin(a) * r * 0.5)
        if 0 <= px < CW and 0 <= py < CH:
            img[py, px] = CREAM
    if u < 0.12:
        flash(img, CREAM, 0.35 * (1 - u / 0.12))
    press_text(img, "AURA +1000", 90 + shake(t, t0, 0.3, 3), y, 12, GOLD)


Q.stamp = stamp                                                                        # aura7 sahneleri (Leonidas, Mete) de küçük damgayı kullansın
_nt = Q.M.name_tag
Q.name_tag = lambda img, txt, y=200, col=GOLD: _nt(img, txt, 200, col)                 # isim etiketi alt yazıyla çakışmasın
name_tag = Q.name_tag


def ok(img, x, y, c):
    if 0 <= x < CW and 0 <= y < CH:
        img[y, x] = c


def ease(u, d):
    return max(0.0, min(1.0, u / d))


# ================================================================= 1) HASAN TAHSİN – İZMİR, İLK KURŞUN (15 MAYIS 1919)
GREEKB, GREEKBD = (80, 96, 120), (50, 62, 84)


def izmir_bg(img, t, dark=False):
    if dark:
        sky(img, (40, 30, 60), (110, 80, 110), (200, 140, 130))
    else:
        sky(img, (70, 120, 170), (140, 186, 220), (226, 238, 246))
    img[150:200] = (30, 80, 130) if not dark else (60, 50, 90)                         # körfez
    for k in range(3):                                                                  # gri savaş gemileri
        x = 30 + k * 60
        cv2.fillPoly(img, [np.array([(x - 26, 150), (x + 26, 150), (x + 20, 160), (x - 22, 160)])], (90, 96, 110))
        cv2.rectangle(img, (x - 10, 136), (x + 8, 150), (110, 116, 130), -1)
        cv2.rectangle(img, (x - 4, 124), (x, 136), (70, 76, 90), -1)
        cv2.line(img, (x + 8, 142), (x + 22, 140), (60, 66, 80), 2)
        cv2.circle(img, (x - 2, int(118 - (t * 6 + k * 4) % 12)), 3, (170, 170, 176), -1)
    img[200:] = (170, 160, 140) if not dark else (90, 80, 90)                           # Kordon rıhtımı
    cv2.rectangle(img, (0, 198), (CW, 202), (120, 110, 100), -1)


def landing_soldiers(img, t, y=196, n=9, march=0.0):
    for k in range(n):
        x = int((6 + k * 20 + march * 18) % (CW + 20)) - 10
        cv2.rectangle(img, (x - 3, y - 14), (x + 3, y), GREEKB, -1)
        cv2.circle(img, (x, y - 17), 3, SK3, -1)
        cv2.rectangle(img, (x - 3, y - 22), (x + 3, y - 19), GREEKBD, -1)
        cv2.line(img, (x + 4, y - 4), (x + 5, y - 30), BROWND, 1); ok(img, x + 5, y - 31, GREYL)     # süngülü tüfek


def bowed_crowd(img, t, y=230, part=0.0):
    for k in range(10):
        x = 4 + k * 19
        if part > 0:                                                                    # ortadan iki yana açılıyor
            x += int((-1 if x < 90 else 1) * part * 30)
        cv2.ellipse(img, (x, y + 30), (10, 26), 0, 0, 360, (44, 38, 50), -1)
        cv2.rectangle(img, (x - 4, y - 2), (x + 4, y + 4), RD, -1)                       # fesler
        cv2.circle(img, (x + 2, y + 6), 6, (70, 60, 66), -1)


def hasan_bust(img, x, y, t, gun=False, fire=0.0, shout=False):
    """Hasan Tahsin: kırmızı fes, ince bıyık, koyu ceket, beyaz yaka + kravat; genç ve kararlı."""
    torso(img, x, y, (44, 40, 56), (24, 20, 34), 58)
    cv2.fillPoly(img, [np.array([(x - 12, y + 34), (x + 12, y + 34), (x + 4, y + 70), (x - 4, y + 70)])], TW)
    cv2.fillPoly(img, [np.array([(x - 3, y + 38), (x + 3, y + 38), (x + 4, y + 66), (x, y + 72), (x - 4, y + 66)])], RD)
    for sx in (-1, 1):
        cv2.line(img, (x + sx * 12, y + 36), (x + sx * 6, y + 80), (70, 64, 84), 2)
    if gun:
        gx, gy = x + 46, y + 4
        cv2.line(img, (x + 40, y + 80), (gx, gy + 10), (44, 40, 56), 11); cv2.circle(img, (gx, gy + 8), 6, SK2, -1)
        cv2.rectangle(img, (gx - 3, gy - 22), (gx + 3, gy + 4), (40, 40, 48), -1); cv2.rectangle(img, (gx - 4, gy - 2), (gx + 6, gy + 6), BROWND, -1)
        if fire > 0:
            r = int(4 + 12 * fire)
            cv2.circle(img, (gx, gy - 30), r, FIRE, -1); cv2.circle(img, (gx, gy - 30), r // 2, FIRE2, -1)
    head(img, x, y, rx=16, ry=22)
    eyes(img, x, y + 2, 9, brow='angry')
    cv2.fillPoly(img, [np.array([(x - 11, y + 12), (x, y + 10), (x + 11, y + 12), (x + 9, y + 15), (x, y + 13), (x - 9, y + 15)])], (40, 28, 24))
    mouth(img, x, y + 19, 'shout' if shout else 'calm')
    cv2.ellipse(img, (x, y - 14), (17, 8), 0, 180, 360, (40, 28, 24), -1)
    cv2.fillPoly(img, [np.array([(x - 15, y - 12), (x + 15, y - 12), (x + 12, y - 40), (x - 12, y - 40)])], RED)
    cv2.fillPoly(img, [np.array([(x + 4, y - 12), (x + 15, y - 12), (x + 12, y - 40), (x + 4, y - 40)])], RD)
    cv2.ellipse(img, (x, y - 40), (12, 3), 0, 0, 360, RD, -1)
    cv2.line(img, (x, y - 41), (x + 10, y - 28), BLK, 2)


def s_hasan(t):
    img = np.zeros((CH, CW, 3), np.uint8)
    if t < SHOT:                                                                       # düşman ordusu İzmir'e çıkıyor
        izmir_bg(img, t)
        landing_soldiers(img, t, 198, 9, t)
        hasan_bust(img, 90, 138, t)
        return img
    if t < DROP:                                                                       # herkes başını eğiyor
        u = t - SHOT
        izmir_bg(img, t, dark=True)
        landing_soldiers(img, t, 198, 10, t)
        hasan_bust(img, 90, 150, t)                                                    # herkes eğik, o başı dik
        bowed_crowd(img, t, 226)
        if u < 0.15:
            flash(img, (255, 236, 190), 0.5 * (1 - u / 0.15))
        return np.roll(img, shake(t, SHOT, 0.4, 5), 1)
    if t < CATCH:                                                                      # bir gazeteci kalabalığı yarıyor
        u = t - DROP
        izmir_bg(img, t, dark=True)
        landing_soldiers(img, t, 198, 10, t)
        bowed_crowd(img, t, 222, part=ease(u, 0.8))
        hasan_bust(img, 90, int(176 - 30 * ease(u, 0.8)), t)
        blink_in(img, t, DROP, CREAM, 0.35)
        return img
    if t < PARDON:                                                                     # silahını çekiyor... ATEŞ!
        u = t - CATCH
        vgrad(img, [(90, 16, 26), (150, 26, 30), (226, 52, 44)], 0, CH)
        rays(img, 90, 120, t, 20, 58, 92, (255, 236, 190), 2)
        hasan_bust(img, 84, 142, t, gun=u > 0.2, fire=max(0.0, 1 - abs(u - 1.0) / 0.25) if u > 0.75 else 0.0, shout=u > 0.9)
        if 0.9 < u < 1.08:
            flash(img, (255, 236, 190), 0.8 * (1 - (u - 0.9) / 0.18))
        return np.roll(img, shake(t, CATCH + 0.9, 0.5, 7), 1)
    u = t - PARDON                                                                     # AURA: ilk kurşun
    vgrad(img, [(150, 96, 70), (190, 130, 40), (255, 214, 60)], 0, CH)
    rays(img, 90, 120, t, 20, 56, 90, GOLD, 2)
    for k in range(7):                                                                  # ayağa kalkan halk
        x = 6 + k * 28; cv2.ellipse(img, (x, 214), (11, 30), 0, 0, 360, (120, 70, 40), -1)
        cv2.rectangle(img, (x - 4, 172), (x + 4, 178), RD, -1); cv2.circle(img, (x, 182), 6, (150, 96, 60), -1)
    hasan_bust(img, 90, 136, t, gun=True)
    stamp(img, t, PARDON + 0.2)
    name_tag(img, "HASAN TAHSİN", 200)
    blink_in(img, t, PARDON, CREAM, 0.45)
    return zoom(img, 90, 150, 1.0 + 0.05 * ease(u, 0.4))


# ================================================================= 2) LEONİDAS – "GEL DE AL!" (aura7 çizimleri, aynalı, 2. yuvaya yeniden zamanlı)
_L2 = [CAES, RANSOM, LAUGH, THREAT, KEPT, ARMY]
_L3 = [ARMY, DEMAND, FEW, REPLY, L_ST, HORSE]


def s_leon(t):
    tt = float(np.interp(t, _L2, _L3))
    img = Q.s_leon(tt)
    if tt < L_ST:                                                                       # yazısız sahneler aynalanır (eski B7'den farklı görünsün)
        img = np.ascontiguousarray(img[:, ::-1])
    return img


# ================================================================= 1-eski) ORUÇ REİS – GÜMÜŞ KOL (yedek, kullanılmıyor)
def sea_bg(img, t, dusk=False):
    if dusk:
        sky(img, (90, 16, 26), (220, 110, 120), (250, 150, 110))
    else:
        sky(img, (40, 90, 150), (110, 170, 214), (220, 240, 250))
    img[170:] = (24, 70, 120) if not dusk else (70, 40, 90)
    for k in range(18):
        x = int((k * 23 + t * 14) % (CW + 20)) - 10; y = 176 + (k * 7) % 40
        cv2.line(img, (x, y), (x + 6, y), (120, 180, 220) if not dusk else (220, 130, 120), 1)


def fortress(img, x, y, w=60, col=(176, 150, 120)):
    cv2.rectangle(img, (x, y), (x + w, 172), col, -1)
    cv2.rectangle(img, (x + w * 2 // 3, y), (x + w, 172), tuple(int(v * 0.75) for v in col), -1)
    for k in range(0, w, 8):
        cv2.rectangle(img, (x + k, y - 5), (x + k + 4, y), col, -1)
    for k in range(3):
        cv2.rectangle(img, (x + 8 + k * 16, y + 14), (x + 11 + k * 16, y + 20), (40, 30, 40), -1)


def forearm(img, ex, ey, ang, torn=False):
    """Ön kol (kırmızı yen) + el + kılıç; (ex, ey) dirsek, ang yön. torn=True: dirsek ucu yırtık kumaş + duman."""
    c, sn = math.cos(ang), math.sin(ang)
    def R(a, b):                                                                       # a: kol boyunca, b: yana
        return (int(ex + a * c - b * sn), int(ey + a * sn + b * c))
    cv2.fillPoly(img, [np.array([R(0, -6), R(30, -5), R(30, 5), R(0, 6)], np.int32)], RD)
    cv2.fillPoly(img, [np.array([R(0, -6), R(30, -5), R(30, -1), R(0, -1)], np.int32)], RED)
    cv2.circle(img, R(35, 0), 6, SK2, -1); cv2.circle(img, R(36, -2), 2, SK1, -1)
    cv2.line(img, R(35, -9), R(35, 9), GOLD, 3)                                       # kabza
    cv2.line(img, R(35, 0), R(92, 0), GREYL, 4); cv2.line(img, R(35, -1), R(92, -1), TW, 1)
    if torn:
        for k in range(4):
            cv2.fillPoly(img, [np.array([R(0, -6 + k * 3), R(0, -3 + k * 3), R(-6, -4 + k * 3)], np.int32)], RD)
        cv2.circle(img, R(-6, 0), 5, (200, 196, 190), -1); cv2.circle(img, R(-12, 3), 4, (170, 166, 160), -1)


def oruc_bust(img, x, y, t, arm='none', fear=False, shout=False):
    """Oruç Reis: beyaz sarık + kırmızı külah, gür kızıl sakal, kırmızı kaftan, altın kuşak.
    arm: 'none' (iki kol normal), 'lost' (sol yen boş, sargı), 'silver' (gümüş kol kılıç tutuyor havada)."""
    torso(img, x, y, RED, RD, 60)
    cv2.fillPoly(img, [np.array([(x - 10, y + 34), (x + 10, y + 34), (x + 5, CH), (x - 5, CH)])], (240, 220, 180))
    cv2.rectangle(img, (x - 40, y + 84), (x + 40, y + 88), RD, -1)
    if arm == 'intact':                                                                # sol kol havada, kılıç elinde
        sx, sy = x - 52, y + 70; ex, ey = x - 62, y + 18
        cv2.line(img, (sx, sy), (ex, ey), RD, 12)
        forearm(img, ex, ey, -math.pi / 2 - 0.12)
    if arm in ('lost', 'torn'):                                                        # boş, yırtık yen (kansız)
        cv2.fillPoly(img, [np.array([(x - 58, y + 60), (x - 44, y + 56), (x - 42, y + 86), (x - 58, y + 90)])], RD)
        for k in range(4):                                                             # yırtık kumaş ucu
            cv2.fillPoly(img, [np.array([(x - 58 + k * 4, y + 86), (x - 54 + k * 4, y + 86), (x - 56 + k * 4, y + 94)])], RD)
        if arm == 'lost':
            cv2.rectangle(img, (x - 58, y + 82), (x - 42, y + 90), (230, 222, 206), -1)
    if arm == 'silver':
        sx, sy = x - 52, y + 70                                                        # omuz → gümüş ön kol yukarı
        ex, ey = x - 62, y + 10
        cv2.line(img, (sx, sy), (ex, ey), RD, 12)
        cv2.line(img, (ex, ey), (ex - 4, ey - 34), SILVD, 10)
        cv2.line(img, (ex, ey), (ex - 4, ey - 34), SILV, 7)
        cv2.line(img, (ex - 2, ey - 2), (ex - 5, ey - 30), SILVL, 2)
        for k in range(3):
            cv2.line(img, (ex - 5, ey - 8 - k * 9), (ex + 3, ey - 8 - k * 9), SILVD, 1)
        cv2.circle(img, (ex - 4, ey - 38), 6, SILV, -1); cv2.circle(img, (ex - 6, ey - 40), 2, SILVL, -1)
        cv2.line(img, (ex - 4, ey - 38), (ex + 14, ey - 96), GREYL, 4); cv2.line(img, (ex - 2, ey - 38), (ex + 16, ey - 96), TW, 1)
        cv2.line(img, (ex - 12, ey - 40), (ex + 4, ey - 36), GOLD, 3)
        if int(t * 8) % 3 == 0:
            ok(img, ex + 14, ey - 94, TW); ok(img, ex - 6, ey - 28, TW)
    head(img, x, y, rx=17, ry=23)
    eyes(img, x, y + 2, 9, brow='up' if fear else 'angry', col=(50, 70, 60))
    beard(img, x, y + 2, GING, long=True, w=18)
    for k in range(5):
        cv2.line(img, (x - 10 + k * 5, y + 22), (x - 9 + k * 5, y + 38), GINGD, 1)
    cv2.fillPoly(img, [np.array([(x - 14, y + 12), (x + 14, y + 12), (x + 19, y + 22), (x + 6, y + 16), (x - 6, y + 16), (x - 19, y + 22)])], GINGD)
    mouth(img, x, y + 19, 'shout' if (shout or fear) else 'calm')
    cv2.ellipse(img, (x, y - 22), (26, 15), 0, 0, 360, (240, 236, 224), -1)          # sarık
    cv2.ellipse(img, (x + 8, y - 20), (16, 11), 0, -60, 100, (200, 194, 180), -1)
    for k in range(4):
        cv2.ellipse(img, (x, y - 22 + k * 3 - 4), (25 - k, 3), 0, 200, 340, (200, 194, 180), 1)
    cv2.fillPoly(img, [np.array([(x - 10, y - 32), (x + 10, y - 32), (x + 6, y - 50), (x - 6, y - 50)])], RED)   # külah
    cv2.ellipse(img, (x, y - 50), (6, 2), 0, 0, 360, RD, -1)


def cannonball(img, x, y, r, t):
    for k in range(6):                                                                # duman izi
        cv2.circle(img, (int(x + 10 + k * 8), int(y - 6 - k * 6)), max(1, int(r * 0.7 - k)), (200, 196, 190), -1)
    cv2.circle(img, (int(x), int(y)), int(r), (30, 28, 34), -1)
    cv2.circle(img, (int(x - r * 0.35), int(y - r * 0.35)), max(1, int(r * 0.3)), (110, 110, 120), -1)


def s_oruc(t):
    img = np.zeros((CH, CW, 3), np.uint8)
    if t < SHOT:                                                                       # gülle tam üstüne geliyor
        sea_bg(img, t)
        fortress(img, 120, 110, 56)
        big_ship(img, 30, 160, 0.6, t)
        oruc_bust(img, 82, 128, t, arm='intact', fear=t > 0.45)
        k = t / SHOT
        cannonball(img, 170 - 140 * k, 40 + 130 * k ** 3, 8 + 10 * k, t)
        return img
    if t < DROP:                                                                       # kolunu koparıyor
        u = t - SHOT
        vgrad(img, [(90, 16, 26), (150, 26, 30), (226, 52, 44)], 0, CH)
        rng = np.random.default_rng(int(t * 12))
        for _ in range(10):                                                            # duman ve kıvılcım
            cv2.circle(img, (int(rng.uniform(10, 170)), int(rng.uniform(40, 200))), int(rng.uniform(6, 16)), (110, 70, 70), -1)
        r = int(20 + 70 * ease(u, 0.3))
        cv2.circle(img, (40, 150), r, FIRE, -1 if u < 0.35 else 2); cv2.circle(img, (40, 150), r // 2, FIRE2, -1 if u < 0.25 else 1)
        x0, y0 = 92, 134
        if u < 0.12:                                                                   # gülle omzuna çarpıyor
            oruc_bust(img, x0, y0, t, arm='intact', fear=True)
            cannonball(img, x0 - 56, y0 + 44, 18, t)
        else:                                                                          # kol kopup dönerek uçuyor
            oruc_bust(img, x0, y0, t, arm='torn', fear=True)
            k = u - 0.12
            ax = x0 - 62 + 25 * k; ay = y0 + 18 - 200 * k + 170 * k * k
            for j in range(5):                                                         # duman izi
                kk = max(0.0, k - j * 0.08)
                cv2.circle(img, (int(x0 - 62 + 25 * kk), int(y0 + 18 - 200 * kk + 170 * kk * kk)), 7 - j, (200, 196, 190), -1)
            forearm(img, int(ax), int(ay), -math.pi / 2 - 0.12 - 5.0 * k, torn=True)
            cannonball(img, x0 - 56 - 200 * k, y0 + 44 + 30 * k, 14, t)
        if u < 0.18:
            flash(img, (255, 236, 190), 0.8 * (1 - u / 0.18))
        return np.roll(img, shake(t, SHOT, 0.6, 7), 1)
    if t < CATCH:                                                                      # ama geri çekilmiyor
        u = t - DROP
        sea_bg(img, t, dusk=True)
        for k in range(3):
            big_ship(img, 20 + k * 60, 166 - (k % 2) * 6, 0.45, t + k)
        oruc_bust(img, 90, 136, t, arm='lost', shout=True)
        blink_in(img, t, DROP, CREAM, 0.4)
        return np.roll(img, shake(t, DROP, 0.4, 5), 1)
    if t < PARDON:                                                                     # gümüş kol
        u = t - CATCH
        vgrad(img, [(20, 16, 40), (44, 40, 60), (90, 84, 100)], 0, CH)
        glow(img, 90, 130, 80, SILVL, 0.25 + 0.1 * math.sin(t * 6))
        rays(img, 90, 130, t, 16, 46, 70, SILV, 1)
        cv2.rectangle(img, (40, 186), (140, 200), BROWND, -1)                          # demirci örsü
        cv2.fillPoly(img, [np.array([(70, 186), (110, 186), (120, 176), (60, 176)])], GREYD)
        ax = 90; ay = int(150 - 20 * ease(u, 0.6))                                     # yükselen gümüş kol
        cv2.line(img, (ax, ay + 30), (ax, ay - 30), SILVD, 16); cv2.line(img, (ax, ay + 30), (ax, ay - 30), SILV, 12)
        cv2.line(img, (ax - 3, ay + 28), (ax - 3, ay - 28), SILVL, 3)
        for k in range(4):
            cv2.line(img, (ax - 7, ay + 18 - k * 12), (ax + 7, ay + 18 - k * 12), SILVD, 1)
        cv2.rectangle(img, (ax - 13, ay - 56), (ax + 13, ay - 30), SILVD, -1)                 # gümüş yumruk
        cv2.rectangle(img, (ax - 11, ay - 54), (ax + 11, ay - 32), SILV, -1)
        for k in range(3):
            cv2.line(img, (ax - 11, ay - 47 + k * 6), (ax + 9, ay - 47 + k * 6), SILVD, 1)
        cv2.rectangle(img, (ax - 16, ay - 46), (ax - 10, ay - 34), SILV, -1)                  # başparmak
        cv2.line(img, (ax - 8, ay - 52), (ax + 6, ay - 52), SILVL, 2)
        rng = np.random.default_rng(int(t * 10))
        for _ in range(10):
            a = rng.uniform(0, 6.28); rr = rng.uniform(20, 50)
            ok(img, int(ax + math.cos(a) * rr), int(ay + math.sin(a) * rr), SILVL)
        return img
    u = t - PARDON                                                                     # AURA: gümüş kolla savaşa dönüyor
    vgrad(img, [(150, 96, 70), (190, 130, 40), (255, 214, 60)], 0, CH)
    rays(img, 90, 120, t, 20, 56, 90, GOLD, 2)
    for k in range(2):
        big_ship(img, 30 + k * 120, 196, 0.5, t + k)
    oruc_bust(img, 96, 140, t, arm='silver', shout=u < 0.6)
    stamp(img, t, PARDON + 0.2, y=62)
    name_tag(img, "ORUÇ REİS", 200)
    blink_in(img, t, PARDON, CREAM, 0.45)
    return zoom(img, 92, 150, 1.0 + 0.05 * ease(u, 0.4))


# ================================================================= 2) SÜTÇÜ İMAM – MARAŞ (1919)
def maras_bg(img, t, dark=False):
    if dark:
        sky(img, (20, 16, 40), (44, 40, 60), (90, 60, 80))
    else:
        sky(img, (90, 120, 160), (170, 180, 200), (230, 220, 200))
    cv2.fillPoly(img, [np.array([(0, 110), (40, 90), (80, 84), (130, 96), (CW, 88), (CW, 170), (0, 170)])], (110, 100, 96) if not dark else (50, 40, 60))
    cv2.rectangle(img, (86, 60), (130, 88), (150, 130, 110) if not dark else (70, 60, 76), -1)   # kale
    for k in range(86, 130, 8):
        cv2.rectangle(img, (k, 55), (k + 4, 60), (150, 130, 110) if not dark else (70, 60, 76), -1)
    for i, x in enumerate(range(0, CW, 30)):                                            # ahşap çıkmalı evler
        h = 40 + (i % 3) * 10
        cv2.rectangle(img, (x, 170 - h), (x + 26, 170), (210, 190, 160) if not dark else (90, 76, 80), -1)
        cv2.rectangle(img, (x + 18, 170 - h), (x + 26, 170), (170, 150, 126) if not dark else (70, 60, 66), -1)
        cv2.fillPoly(img, [np.array([(x - 3, 170 - h), (x + 13, 170 - h - 10), (x + 29, 170 - h)])], (150, 70, 50) if not dark else (80, 40, 50))
        cv2.rectangle(img, (x + 6, 180 - h), (x + 12, 188 - h), (40, 30, 40) if not dark else FIRE2, -1)
    img[170:] = (130, 120, 110) if not dark else (40, 34, 50)


def kepi_soldier(img, x, y, t, reach=False, face=1):
    """İşgal askeri: kepi şapka, haki ceket, bıyık (yüz sert, karikatürsüz)."""
    torso(img, x, y, KHAKI, KHAKID, 56)
    for k in range(4):
        cv2.circle(img, (x, y + 46 + k * 12), 1, GOLD, -1)
    if reach:
        cv2.line(img, (x - face * 40, y + 70), (x - face * 92, y + 10), KHAKI, 9)
        cv2.circle(img, (x - face * 94, y + 8), 5, SK3, -1)
    head(img, x, y, skin=(SK3, SK4, SK2))
    eyes(img, x - face * 2, y + 2, 9, brow='angry')
    cv2.fillPoly(img, [np.array([(x - 11, y + 12), (x, y + 10), (x + 11, y + 12), (x + 8, y + 15), (x, y + 13), (x - 8, y + 15)])], BLK)
    mouth(img, x, y + 19, 'calm')
    cv2.fillPoly(img, [np.array([(x - 15, y - 12), (x + 15, y - 12), (x + 12, y - 38), (x - 12, y - 34)])], (40, 60, 110))
    cv2.rectangle(img, (x - 18, y - 14), (x + 18, y - 10), BLK, -1)
    cv2.rectangle(img, (x - 15, y - 20), (x + 15, y - 17), GOLD, -1)


def veiled_woman(img, x, y, t):
    cv2.ellipse(img, (x, y + 70), (38, 80), 0, 0, 360, (30, 26, 40), -1)
    cv2.ellipse(img, (x, y), (22, 28), 0, 0, 360, (30, 26, 40), -1)
    cv2.ellipse(img, (x + 8, y + 40), (20, 60), 0, 0, 360, (20, 16, 30), -1)
    cv2.rectangle(img, (x - 12, y - 4), (x + 12, y + 4), (60, 54, 70), -1)            # peçe aralığı
    for sx in (-6, 6):
        cv2.ellipse(img, (x + sx, y), (3, 2), 0, 0, 360, TW, -1); ok(img, x + sx, y, BLK)


def sutcu_bust(img, x, y, t, gun=False, fire=0.0):
    """Sütçü İmam: beyaz sarıklı fes, kırçıl sakal, yelek + şalvar kuşağı; sert, kararlı."""
    torso(img, x, y, (90, 70, 50), (60, 46, 34), 60)
    cv2.fillPoly(img, [np.array([(x - 12, y + 34), (x + 12, y + 34), (x + 8, CH), (x - 8, CH)])], (236, 230, 214))
    cv2.rectangle(img, (x - 50, y + 82), (x + 50, y + 88), RD, -1); cv2.line(img, (x - 50, y + 82), (x + 50, y + 82), GOLD, 1)
    if gun:
        gx, gy = x + 40, y + 20
        cv2.line(img, (x + 40, y + 80), (gx, gy + 6), (90, 70, 50), 10); cv2.circle(img, (gx, gy + 6), 6, SK3, -1)
        cv2.rectangle(img, (gx - 3, gy - 22), (gx + 3, gy + 2), (40, 40, 48), -1); cv2.rectangle(img, (gx - 4, gy - 4), (gx + 6, gy + 4), BROWND, -1)
        if fire > 0:
            r = int(4 + 10 * fire)
            cv2.circle(img, (gx, gy - 28), r, FIRE, -1); cv2.circle(img, (gx, gy - 28), r // 2, FIRE2, -1)
    head(img, x, y)
    eyes(img, x, y + 2, 9, brow='angry')
    beard(img, x, y + 2, (110, 104, 100), w=17)
    for k in range(4):
        cv2.line(img, (x - 8 + k * 5, y + 22), (x - 7 + k * 5, y + 32), (170, 166, 160), 1)
    cv2.fillPoly(img, [np.array([(x - 12, y + 12), (x + 12, y + 12), (x + 15, y + 20), (x + 6, y + 16), (x - 6, y + 16), (x - 15, y + 20)])], (80, 76, 72))
    mouth(img, x, y + 19, 'calm')
    cv2.fillPoly(img, [np.array([(x - 14, y - 16), (x + 14, y - 16), (x + 11, y - 40), (x - 11, y - 40)])], RD)   # fes
    cv2.ellipse(img, (x, y - 18), (22, 8), 0, 0, 360, (236, 230, 214), -1)            # sarık
    cv2.ellipse(img, (x + 8, y - 17), (12, 6), 0, -60, 100, (200, 192, 176), -1)


def s_sutcu(t):
    img = np.zeros((CH, CW, 3), np.uint8)
    if t < RANSOM:                                                                     # Maraş işgal altında
        u = t - CAES
        maras_bg(img, t)
        fx = 150; cv2.line(img, (fx, 170), (fx, 40), BROWND, 2)                        # işgal bayrağı (renkli şerit, sembol yok)
        for k, c in enumerate(((40, 60, 140), TW, RED)):
            cv2.rectangle(img, (fx + 1 + k * 9, 40 + int(2 * math.sin(t * 5 + k))), (fx + 9 + k * 9, 58 + int(2 * math.sin(t * 5 + k))), c, -1)
        kepi_soldier(img, 70, 150, t)
        blink_in(img, t, CAES, CREAM, 0.35)
        return img
    if t < LAUGH:                                                                      # peçesine uzanıyor
        maras_bg(img, t, dark=True)
        veiled_woman(img, 40, 110, t)
        kepi_soldier(img, 130, 150, t, reach=True, face=1)
        return img
    if t < THREAT:                                                                     # herkes susuyor
        u = t - LAUGH
        maras_bg(img, t, dark=True)
        for k in range(9):                                                             # başı önde kalabalık
            x = 6 + k * 21; y = 150 + (k % 2) * 8
            cv2.ellipse(img, (x, y + 30), (11, 26), 0, 0, 360, (24, 20, 34), -1)
            cv2.circle(img, (x, y + 2 + 2), 7, (34, 28, 44), -1)
        return img
    if t < KEPT:                                                                       # bir sütçü silahını çekiyor
        u = t - THREAT
        vgrad(img, [(90, 16, 26), (150, 26, 30), (226, 52, 44)], 0, CH)
        rays(img, 90, 120, t, 20, 58, 92, (255, 236, 190), 2)
        cv2.rectangle(img, (6, 190), (30, 220), (200, 200, 210), -1); cv2.ellipse(img, (18, 190), (12, 4), 0, 0, 360, (236, 236, 240), -1)   # süt güğümü
        sutcu_bust(img, 86, 142, t, gun=u > 0.15)
        if u < 0.18:
            flash(img, (255, 236, 190), 0.7 * (1 - u / 0.18))
        return np.roll(img, shake(t, THREAT, 0.5, 6), 1)
    u = t - KEPT                                                                       # AURA: ilk kurşun
    vgrad(img, [(150, 96, 70), (190, 130, 40), (255, 214, 60)], 0, CH)
    rays(img, 90, 120, t, 20, 56, 90, GOLD, 2)
    for k in range(7):                                                                 # ayağa kalkan halk
        x = 6 + k * 28; cv2.ellipse(img, (x, 210), (11, 30), 0, 0, 360, (120, 70, 40), -1); cv2.circle(img, (x, 176), 7, (150, 96, 60), -1)
        cv2.line(img, (x + 6, 190), (x + 12, 160 - int(4 * math.sin(t * 6 + k))), (120, 70, 40), 3)
    sutcu_bust(img, 90, 136, t, gun=True, fire=max(0, 1 - u / 0.3))
    stamp(img, t, KEPT + 0.2, y=62)
    name_tag(img, "SÜTÇÜ İMAM", 200)
    if u < 0.15:
        flash(img, (255, 236, 190), 0.6 * (1 - u / 0.15))
    return np.roll(zoom(img, 90, 150, 1.0 + 0.05 * ease(u, 0.4)), shake(t, KEPT, 0.3, 4), 1)


# ================================================================= 3) TANK ADAMI (1989)
def avenue_bg(img, t):
    sky(img, (120, 130, 150), (170, 176, 186), (210, 210, 206))
    for i, x in enumerate(range(-4, CW, 24)):
        h = 50 + (i * 37) % 40
        cv2.rectangle(img, (x, 150 - h), (x + 20, 150), (130, 126, 130), -1)
        for wy in range(150 - h + 6, 146, 9):
            cv2.rectangle(img, (x + 4, wy), (x + 8, wy + 4), (90, 90, 100), -1); cv2.rectangle(img, (x + 12, wy), (x + 16, wy + 4), (90, 90, 100), -1)
    img[150:] = (150, 150, 146)
    for k in range(6):
        cv2.line(img, (90, 150), (int(-200 + k * 116), CH), (190, 190, 180), 1)


def tank(img, x, y, s, t, turn=0.0):
    """Önden tank: gövde, taret, namlu (turn: -1..1 namlu/gövde kayması)."""
    k = s; tx = int(turn * 10 * k)
    cv2.rectangle(img, (int(x - 40 * k), int(y - 10 * k)), (int(x + 40 * k), int(y + 14 * k)), TANKD, -1)       # paletler
    for j in range(8):
        cv2.line(img, (int(x - 40 * k + j * 10 * k), int(y - 10 * k)), (int(x - 40 * k + j * 10 * k), int(y + 14 * k)), BLK, 1)
    cv2.rectangle(img, (int(x - 30 * k), int(y - 22 * k)), (int(x + 30 * k), int(y)), TANKC, -1)
    cv2.rectangle(img, (int(x + 10 * k), int(y - 22 * k)), (int(x + 30 * k), int(y)), TANKD, -1)
    cv2.ellipse(img, (x + tx, int(y - 26 * k)), (int(20 * k), int(10 * k)), 0, 0, 360, TANKC, -1)
    cv2.ellipse(img, (x + tx + int(6 * k), int(y - 26 * k)), (int(12 * k), int(8 * k)), 0, -60, 90, TANKD, -1)
    cv2.circle(img, (x + tx, int(y - 22 * k)), max(2, int(5 * k)), BLK, -1)                                 # namlu ağzı (bize bakıyor)
    cv2.circle(img, (x + tx, int(y - 22 * k)), max(1, int(3 * k)), (20, 16, 20), -1)
    cv2.line(img, (int(x - 30 * k), int(y - 22 * k)), (int(x + 30 * k), int(y - 22 * k)), TANKL, 1)


def tank_man(img, x, y, t, s=1.0, back=False):
    """Beyaz gömlek, siyah pantolon, iki elinde poşet; yüzü bilinmiyor → arkadan."""
    k = s
    cv2.rectangle(img, (int(x - 6 * k), int(y + 18 * k)), (int(x + 6 * k), int(y + 44 * k)), (24, 22, 30), -1)
    cv2.line(img, (x, int(y + 26 * k)), (x, int(y + 44 * k)), (60, 60, 70), 1)
    cv2.rectangle(img, (int(x - 8 * k), int(y - 2 * k)), (int(x + 8 * k), int(y + 20 * k)), TW, -1)
    for sx in (-1, 1):
        cv2.line(img, (int(x + sx * 8 * k), int(y)), (int(x + sx * 12 * k), int(y + 18 * k)), TW, max(1, int(3 * k)))
        cv2.rectangle(img, (int(x + sx * 12 * k - 3 * k), int(y + 18 * k)), (int(x + sx * 12 * k + 3 * k), int(y + 28 * k)), (236, 236, 230), -1)
    cv2.circle(img, (x, int(y - 8 * k)), max(2, int(6 * k)), BLK if back else SK2, -1)


def s_tank(t):
    img = np.zeros((CH, CW, 3), np.uint8)
    if t < DEMAND:                                                                     # tanklar caddeye giriyor
        u = t - ARMY
        avenue_bg(img, t)
        for j in range(4):                                                             # arkadan öne gelen kolon
            s = 0.35 + j * 0.28 + 0.04 * u
            tank(img, 90, int(150 + j * 16 + u * 3), s, t)
        blink_in(img, t, ARMY, CREAM, 0.35)
        return np.roll(img, int(1.2 * math.sin(t * 30)), 0)
    if t < FEW:                                                                        # herkes kaçıyor
        u = t - DEMAND
        avenue_bg(img, t)
        tank(img, 90, 166, 0.9, t)
        for k in range(10):
            x = int((k * 19 + u * (60 + k * 6)) % (CW + 20)) - 10; y = 190 + (k % 3) * 10
            cv2.rectangle(img, (x - 3, y - 6), (x + 3, y + 8), (60 + k * 8, 60, 90), -1); cv2.circle(img, (x, y - 10), 3, SK3, -1)
            cv2.line(img, (x - 2, y + 8), (x - 5 + int(3 * math.sin(t * 20 + k)), y + 16), BLK, 1)
        return img
    if t < REPLY:                                                                      # bir adam poşetlerle duruyor
        u = t - FEW
        avenue_bg(img, t)
        for j in range(3):
            tank(img, 90, 140 + j * 12, 0.5 + j * 0.25, t)
        tank_man(img, 90, 196, t, 1.5, back=True)
        return img
    if t < WALL:                                                                       # ilk tank duruyor
        u = t - REPLY
        avenue_bg(img, t)
        tank(img, 90, 170, 2.0, t)
        tank_man(img, 90, 222, t, 1.1, back=True)
        if u < 0.18:
            flash(img, (255, 236, 190), 0.6 * (1 - u / 0.18))
        return np.roll(img, shake(t, REPLY, 0.4, 5), 1)
    if t < L_ST:                                                                       # AURA: sağa dönüyor, o da sağa
        u = t - WALL
        vgrad(img, [(150, 96, 70), (190, 130, 40), (255, 214, 60)], 0, CH)
        rays(img, 90, 110, t, 20, 56, 90, GOLD, 2)
        img[176:] = (150, 120, 70)
        sh = math.sin(min(1.0, u / 0.5) * math.pi / 2)
        tank(img, 90 + int(26 * sh), 176, 1.9, t, turn=sh)
        tank_man(img, 90 + int(26 * ease(u - 0.25, 0.4)), 220, t, 1.2, back=True)
        stamp(img, t, WALL + 0.6, y=62)
        return zoom(img, 100, 160, 1.0 + 0.05 * ease(u - 0.6, 0.3))
    u = t - L_ST                                                                       # adını kimse bilmiyor
    vgrad(img, [(20, 16, 40), (44, 40, 60), (90, 84, 100)], 0, CH)
    glow(img, 90, 150, 70, CREAM, 0.25)
    tank_man(img, 90, 140, t, 2.6, back=False)
    cv2.circle(img, (90, 119), 16, (24, 20, 34), -1)
    press_text(img, "?", 90, 120, 16, GOLD)
    name_tag(img, "TANK ADAMI", 200)
    return img


# ================================================================= 4) GAZİ OSMAN PAŞA – PLEVNE (1877)
def plevne_bg(img, t, dusk=False):
    sky(img, (110, 120, 150), (170, 180, 200), (226, 230, 240)) if not dusk else sky(img, (40, 30, 70), (110, 70, 100), (200, 120, 110))
    cv2.fillPoly(img, [np.array([(0, 150), (50, 120), (100, 136), (150, 112), (CW, 126), (CW, 170), (0, 170)])], (150, 156, 170) if not dusk else (90, 80, 110))
    img[170:] = SNOW if not dusk else (170, 160, 190)
    cv2.rectangle(img, (0, 172), (CW, 180), (120, 100, 80), -1)                       # tabya hendeği
    rng = np.random.default_rng(3)
    for k in range(40):                                                                # kar
        x = int((rng.uniform(0, CW) + t * 6) % CW); y = int((rng.uniform(0, CH) + t * 30) % CH)
        ok(img, x, y, TW)


def osman_bust(img, x, y, t, sword=False, wounded=False, shout=False):
    """Gazi Osman Paşa: kırmızı fes, siyah gür sakal, koyu lacivert paşa üniforması, altın kordon ve nişanlar."""
    torso(img, x, y, NAVYD, (12, 30, 56), 60)
    for sx in (-1, 1):
        cv2.rectangle(img, (x + sx * 34 - 10, y + 40), (x + sx * 34 + 10, y + 46), GOLD, -1)
        for k in range(4):
            cv2.line(img, (x + sx * 34 - 9 + k * 6, y + 46), (x + sx * 34 - 9 + k * 6, y + 52), GOLD, 1)
    for k in range(5):
        cv2.circle(img, (x - 6, y + 46 + k * 11), 2, GOLD, -1)
    cv2.circle(img, (x + 22, y + 66), 5, (230, 230, 240), -1); cv2.circle(img, (x + 22, y + 66), 2, RED, -1)   # nişan
    cv2.circle(img, (x + 34, y + 70), 4, GOLD, -1)
    if wounded:
        cv2.line(img, (x - 50, y + 60), (x - 20, y + 100), (230, 222, 206), 6)        # kolunda sargı
    if sword:
        cv2.line(img, (x + 44, y + 70), (x + 66, y - 50), GREYL, 4); cv2.line(img, (x + 46, y + 70), (x + 68, y - 50), TW, 1)
        cv2.line(img, (x + 38, y + 66), (x + 52, y + 64), GOLD, 3); cv2.circle(img, (x + 45, y + 70), 6, SK2, -1)
    head(img, x, y)
    eyes(img, x, y + 2, 9, brow='angry')
    beard(img, x, y + 2, (34, 28, 30), w=18)
    cv2.fillPoly(img, [np.array([(x - 13, y + 12), (x + 13, y + 12), (x + 17, y + 21), (x + 6, y + 16), (x - 6, y + 16), (x - 17, y + 21)])], (24, 20, 22))
    mouth(img, x, y + 19, 'shout' if shout else 'calm')
    cv2.fillPoly(img, [np.array([(x - 16, y - 12), (x + 16, y - 12), (x + 13, y - 42), (x - 13, y - 42)])], RED)
    cv2.fillPoly(img, [np.array([(x + 4, y - 12), (x + 16, y - 12), (x + 13, y - 42), (x + 4, y - 42)])], RD)
    cv2.ellipse(img, (x, y - 42), (13, 3), 0, 0, 360, RD, -1)
    cv2.line(img, (x, y - 43), (x - 10, y - 30), BLK, 2)                               # püskül


def tsar_bust(img, x, y, t, give=0.0):
    """Rus Çarı: beyaz üniforma, altın apolet, kırlaşmış favori + bıyık, saygılı ifade."""
    torso(img, x, y, (230, 230, 236), (190, 190, 200), 58)
    for sx in (-1, 1):
        cv2.rectangle(img, (x + sx * 32 - 10, y + 40), (x + sx * 32 + 10, y + 46), GOLD, -1)
    cv2.line(img, (x - 40, y + 50), (x + 30, y + 110), (60, 110, 200), 4)              # kuşak
    head(img, x, y, skin=(SK1, SK2, (255, 220, 190)))
    eyes(img, x, y + 2, 9, brow='calm')
    for sx in (-1, 1):                                                                 # favoriler
        cv2.fillPoly(img, [np.array([(x + sx * 17, y - 4), (x + sx * 17, y + 18), (x + sx * 8, y + 16), (x + sx * 12, y)])], (150, 140, 130))
    cv2.fillPoly(img, [np.array([(x - 16, y + 12), (x, y + 10), (x + 16, y + 12), (x + 12, y + 17), (x, y + 14), (x - 12, y + 17)])], (150, 140, 130))
    mouth(img, x, y + 20, 'calm')
    cv2.ellipse(img, (x, y - 14), (17, 9), 0, 180, 360, (150, 140, 130), -1)
    if give > 0:                                                                       # kılıcı iki eliyle uzatıyor
        L = int(20 + 60 * give)
        cv2.line(img, (x - 30, y + 56), (x - 30 - L, y + 46), GREYL, 4); cv2.line(img, (x - 30, y + 55), (x - 30 - L, y + 45), TW, 1)
        cv2.line(img, (x - 26, y + 50), (x - 22, y + 64), GOLD, 4)
        cv2.circle(img, (x - 24, y + 58), 6, SK2, -1); cv2.circle(img, (x - 30 - L // 2, y + 52), 5, SK2, -1)


def s_osman(t):
    img = np.zeros((CH, CW, 3), np.uint8)
    if t < WIFE:                                                                       # Plevne 5 ay kuşatmada
        u = t - HORSE
        plevne_bg(img, t)
        for k in range(6):                                                             # tabyada askerler (fesli)
            x = 8 + k * 32; cv2.circle(img, (x, 168), 4, SK2, -1); cv2.rectangle(img, (x - 3, 160), (x + 3, 165), RED, -1)
        for k in range(3):                                                             # Rus top ateşi
            bx = int(150 - ((t * 60 + k * 40) % 140)); by = int(40 + ((t * 60 + k * 40) % 140) * 0.6)
            cv2.circle(img, (bx, by), 2, BLK, -1)
        osman_bust(img, 90, 142, t)
        blink_in(img, t, HORSE, CREAM, 0.35)
        return img
    if t < LAND:                                                                       # aç, yaralı, teslim olmuyor
        u = t - WIFE
        plevne_bg(img, t, dusk=True)
        for k in range(4):
            cv2.circle(img, (int(20 + k * 46), 120 + (k % 2) * 10), 8 + k % 3 * 3, (90, 80, 90), -1)   # duman
        osman_bust(img, 90, 140, t, wounded=True)
        if u > 0.4 and u < 0.55:
            flash(img, (255, 236, 190), 0.3)
        return img
    if t < NO:                                                                         # sonunda Rus Çarı
        plevne_bg(img, t, dusk=True)
        tsar_bust(img, 90, 140, t)
        return img
    if t < CHARGE:                                                                     # kılıcını ona geri veriyor
        u = t - NO
        vgrad(img, [(60, 50, 90), (130, 100, 120), (220, 180, 150)], 0, CH)
        glow(img, 90, 140, 90, GOLD, 0.3)
        osman_bust(img, 46, 150, t, wounded=True)
        tsar_bust(img, 150, 150, t, give=ease(u, 0.6))
        return img
    u = t - CHARGE                                                                     # AURA: GAZİ
    vgrad(img, [(150, 96, 70), (190, 130, 40), (255, 214, 60)], 0, CH)
    rays(img, 90, 120, t, 22, 58, 92, GOLD, 2)
    img[186:] = (200, 190, 200)
    fx = 150; fy = int(186 - 80 * ease(u, 0.5))                                         # yükselen sancak (hilal yıldız yerine sade al)
    cv2.line(img, (fx, 186), (fx, fy), BROWND, 2)
    cv2.fillPoly(img, [np.array([(fx, fy), (fx + 26, fy + 2 + int(3 * math.sin(t * 6))), (fx + 26, fy + 20 + int(3 * math.sin(t * 6))), (fx, fy + 18)])], RED)
    osman_bust(img, 80, 140, t, sword=True, shout=u < 0.5)
    if u < 0.18:
        flash(img, (255, 236, 190), 0.7 * (1 - u / 0.18))
    stamp(img, t, CHARGE + 0.2, y=62)
    name_tag(img, "GAZİ OSMAN PAŞA", 200)
    return zoom(img, 86, 150, 1.0 + 0.05 * ease(u, 0.4))


# ================================================================= SON KART
_THUMBS = {}


def _thumbs():
    if not _THUMBS:
        spec = [(s_hasan, 9.4), (s_leon, 18.2), (s_tank, 27.9), (Q.s_mete, 37.6)]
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
        img = s_hasan(t)
    elif t < ARMY:
        img = s_leon(t)
    elif t < HORSE:
        img = s_tank(t)
    elif t < END:
        img = Q.s_mete(t)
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
