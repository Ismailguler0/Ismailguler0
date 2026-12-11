"""EŞİK – Tarihin En Aura Anları #8 (B1 görsel diliyle). 8-bit, seslendirmesiz (Aura Farming 0:00'dan, kullanıcı uygulamada ekler).
Görsel dil = Bölüm 1 (aura.py): akşam/gece noktalı gökyüzü, yıldız, deniz, olayı gösteren geniş sahne, orta boy portre
(Roosevelt ölçüsü), altta koyu kalabalık siluetleri, küçük piksel insanlar. Büyük göğüs büstü ve ışınlı kırmızı ekran YOK.
Dörtlü: Hasan Tahsin (İzmir 1919) / Leonidas ("Gel de al!", 16. sn) / Tank Adamı (1989) / Mete Han (final).
Önceki denemeler: aura8_oruc_yedek.py (Oruç Reis'li), aura8_v2_yedek.py (büst tarzı)."""
import math, sys, importlib.util
import os as _os
import numpy as np, cv2
sys.path.insert(0, '/home/user/Ismailguler0/.claude/skills/sekiz-bit-aksam-video/scripts')
_sp = importlib.util.spec_from_file_location('aura6m8', '/home/user/esik-araclar/aura/aura6.py')
M = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(M)
A = M.A                                                                                  # Bölüm 1 (aura.py) yardımcıları
from pix8 import signature, captions
from ymotor import CW, CH, BAY, pal8, glow, press_text, vgrad, flash, shake

new, stars, sea, figure, ss = A.new, A.stars, A.sea, A.figure, A.ss
zoom, horse = M.zoom, M.horse
SKIN, SKIN_D, OUT, GOLD, CREAM, RED = A.SKIN, A.SKIN_D, A.OUT, A.GOLD, A.CREAM, A.RED
DUSK, NIGHT = A.DUSK, A.NIGHT
TW = (246, 242, 232)
RD, RDD = (150, 26, 30), (90, 16, 26)
GREY, GREYD, GREYL = (150, 156, 168), (100, 106, 118), (210, 214, 222)
BROWN, BROWND, DARK = (110, 70, 50), (70, 46, 34), (40, 28, 24)
SIL, SIL2 = (20, 16, 40), (10, 8, 20)
FIRE, FIRE2 = (255, 120, 40), (255, 214, 60)
BRONZE, BRONZED = (190, 130, 40), (150, 96, 70)
KAF, KAFD = (30, 78, 118), (18, 50, 84)
BLK, SK2, SK3 = OUT, SKIN, SKIN_D
blink_in = M.blink_in

DUR, FPS, SIG_T = 41.8, 30, 39.6
MUSIC = dict(style='yok')
CY1, CY2 = A.CY1, A.CY2
SHOT, DROP, CATCH, PARDON = 1.0, 3.99, 6.18, 8.35
CAES, RANSOM, LAUGH, THREAT, KEPT = 10.53, 12.7, 14.88, 15.95, 17.06
ARMY, DEMAND, FEW, REPLY, WALL, L_ST = 19.23, 21.41, 22.4, 25.0, 27.4, 28.5
HORSE, WIFE, LAND, NO, CHARGE, END = 30.12, 32.3, 34.47, 35.56, 36.65, 38.8
FIRE_T = CATCH + 0.9                                                                     # Hasan Tahsin'in tetiği
HEAD_Y = 205                                                                             # sabit merak başlığı + sayaç

CAPS = [(-0.3, CAES, "4'Ü DE GERİ ADIM ATMADI… [1/4]", HEAD_Y),
        (CAES, ARMY, "4'Ü DE GERİ ADIM ATMADI… [2/4]", HEAD_Y),
        (ARMY, HORSE, "4'Ü DE GERİ ADIM ATMADI… [3/4]", HEAD_Y),
        (HORSE, END, "4'Ü DE GERİ ADIM ATMADI… [4/4]", HEAD_Y),
        (-0.3, SHOT, "Düşman ordusu [İzmir'e] çıkıyor!", CY1),
        (SHOT, DROP, "Herkes başını eğiyor... [O HARİÇ]!", CY1),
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
        (END + 0.2, DUR - 1.0, "Bence en [AURA] [4]... ama sence?", 1312),
        (DUR - 1.0, DUR + 0.5, "Ve her şey [İzmir'de] başladı...", 1312),                # döngü: başa (İzmir) bağlanır
        (END + 0.5, DUR, "Bölüm 9 için [takip et]", 1398)]
SFX = [(0.0, 'whoosh'), (0.1, 'rumble'), (SHOT, 'farboom'), (SHOT + 0.1, 'wind'), (DROP, 'whoosh'), (DROP + 0.4, 'tick'),
       (CATCH, 'boom'), (FIRE_T, 'crash'), (FIRE_T + 0.02, 'glare'), (PARDON, 'boom'), (PARDON + 0.05, 'sparkle'),
       (CAES, 'farboom'), (CAES + 0.2, 'rumble'), (RANSOM, 'boom'), (LAUGH, 'wind'),
       (THREAT, 'boom'), (THREAT + 0.05, 'glare'), (KEPT, 'crash'), (KEPT + 0.3, 'boom'), (KEPT + 0.35, 'sparkle'),
       (ARMY, 'farboom'), (ARMY + 0.2, 'rumble'), (DEMAND, 'crash'), (DEMAND + 0.2, 'wind'), (FEW, 'tick'),
       (REPLY, 'boom'), (REPLY + 0.05, 'glare'), (WALL, 'rumble'), (WALL + 0.6, 'boom'), (WALL + 0.65, 'sparkle'), (L_ST, 'chime'),
       (HORSE, 'whoosh'), (HORSE + 0.1, 'wind'), (WIFE, 'tick'), (LAND, 'rumble'),
       (NO, 'boom'), (NO + 0.05, 'glare'), (NO + 0.25, 'sparkle'), (CHARGE, 'rumble'), (CHARGE + 0.25, 'boom'), (CHARGE + 0.3, 'chime'),
       (END, 'whoosh'), (SIG_T + 0.05, 'chime')]


def stamp(img, t, t0, y=72, col=GOLD):
    """B1'deki "AURA +1000" damgası (vuruş nabzı + kıvılcım); 780 px kuralı için punto 12."""
    if _os.environ.get('KAPAK'):
        return
    u = t - t0
    if u < 0:
        return
    bt = A.beat(t) if t < END else 0.0
    y = int(y - 3 * bt - (24 * (1 - u / 0.18) ** 2 if u < 0.18 else 0))
    glow(img, 90, y, 60 + int(14 * bt), GOLD, 0.22 + 0.18 * bt)
    rng = np.random.default_rng(int(t * 10))
    for _ in range(14):
        a = rng.uniform(0, 6.28); r = rng.uniform(30, 70)
        px, py = int(90 + math.cos(a) * r), int(y + math.sin(a) * r * 0.5)
        if 0 <= px < CW and 0 <= py < CH:
            img[py, px] = CREAM
    if u < 0.12:
        flash(img, CREAM, 0.35 * (1 - u / 0.12))
    press_text(img, "AURA +1000", 90 + shake(t, t0, 0.3, 3), y, 12, col)


def ok(img, x, y, c):
    if 0 <= x < CW and 0 <= y < CH:
        img[y, x] = c


def ease(u, d):
    return max(0.0, min(1.0, u / d))


def crowd(img, t, bow=0.0, part=0.0, cheer=False, y0=214):
    """B1'deki gibi iki sıra koyu kalabalık siluet. bow: başlar öne eğik, part: ortadan açılıyor, cheer: kollar havada."""
    for i in range(14):
        hx = 6 + i * 13; hx += int((-1 if hx < 90 else 1) * part * 26)
        bob = int(2 * abs(math.sin(t * 6 + i))) if cheer else 0
        hy = y0 - bob + int(6 * bow)
        cv2.circle(img, (hx, hy), 7, SIL, -1)
        cv2.ellipse(img, (hx, y0 + 18 - bob), (9, 12), 0, 180, 360, SIL, -1)
        if cheer and i % 3 == 0:
            cv2.line(img, (hx + 5, y0 + 8 - bob), (hx + 8, y0 - 14 - bob), SIL, 2)
    for i in range(9):
        hx = 10 + i * 21; hx += int((-1 if hx < 90 else 1) * part * 40)
        bob = int(3 * abs(math.sin(t * 6 + i * 1.7))) if cheer else 0
        hy = y0 + 48 - bob + int(8 * bow)
        cv2.circle(img, (hx, hy), 11, SIL2, -1)
        cv2.ellipse(img, (hx, y0 + 86 - bob), (15, 30), 0, 0, 360, SIL2, -1)
        if cheer and i % 2:
            cv2.line(img, (hx + 9, y0 + 66 - bob), (hx + 14, y0 + 26 - bob), SIL2, 4)


def portrait(img, x, y, suit, hat, hair=(70, 46, 34), must=None, beard=None, arm=0.0, item=None, fire=0.0, mouth=False, brow='calm'):
    """Bölüm 1'deki Roosevelt ölçüsünde orta boy portre (kafa 13x16). arm 0..1: sağ kol havaya kalkar; item: 'pistol', 'sword', 'spear'."""
    cv2.ellipse(img, (x, y + 66), (34, 30), 0, 180, 360, suit, -1)
    cv2.rectangle(img, (x - 34, y + 66), (x + 34, CH), suit, -1)
    cv2.ellipse(img, (x + 14, y + 70), (20, 26), 0, 180, 360, tuple(int(c * 0.7) for c in suit), -1)
    cv2.rectangle(img, (x + 14, y + 70), (x + 34, CH), tuple(int(c * 0.7) for c in suit), -1)
    cv2.rectangle(img, (x - 6, y + 28), (x + 6, y + 38), SKIN_D, -1)
    cv2.ellipse(img, (x, y + 14), (13, 16), 0, 0, 360, SKIN, -1)
    cv2.ellipse(img, (x + 4, y + 16), (8, 12), 0, -60, 60, SKIN_D, 1)
    cv2.circle(img, (x - 13, y + 16), 3, SKIN_D, -1); cv2.circle(img, (x + 13, y + 16), 3, SKIN_D, -1)
    for gx in (x - 5, x + 5):                                                            # gözler
        cv2.line(img, (gx - 2, y + 13), (gx + 2, y + 13), OUT, 1); ok(img, gx, y + 14, OUT)
    if brow == 'angry':
        cv2.line(img, (x - 8, y + 8), (x - 2, y + 10), OUT, 1); cv2.line(img, (x + 8, y + 8), (x + 2, y + 10), OUT, 1)
    else:
        cv2.line(img, (x - 8, y + 9), (x - 3, y + 9), hair, 1); cv2.line(img, (x + 3, y + 9), (x + 8, y + 9), hair, 1)
    if beard is not None:
        cv2.ellipse(img, (x, y + 24), (12, 9), 0, 0, 180, beard, -1)
        cv2.rectangle(img, (x - 12, y + 18), (x - 9, y + 25), beard, -1); cv2.rectangle(img, (x + 9, y + 18), (x + 12, y + 25), beard, -1)
    if must == 'short':
        cv2.ellipse(img, (x, y + 22), (7, 2), 0, 0, 360, hair, -1)
    elif must == 'long':                                                                  # sarkık Hun bıyığı
        cv2.ellipse(img, (x, y + 21), (6, 2), 0, 0, 360, OUT, -1)
        cv2.line(img, (x - 6, y + 21), (x - 8, y + 31), OUT, 2); cv2.line(img, (x + 6, y + 21), (x + 8, y + 31), OUT, 2)
    if mouth:
        cv2.ellipse(img, (x, y + 26), (3, 2), 0, 0, 360, RDD, -1)
    if hat == 'fez':
        cv2.fillPoly(img, [np.array([(x - 11, y + 2), (x + 11, y + 2), (x + 9, y - 14), (x - 9, y - 14)])], RED)
        cv2.fillPoly(img, [np.array([(x + 3, y + 2), (x + 11, y + 2), (x + 9, y - 14), (x + 3, y - 14)])], RD)
        cv2.line(img, (x, y - 14), (x - 7, y - 4), OUT, 1)
    elif hat == 'helm':                                                                   # Korint miğferi + yatay kırmızı sorguç
        cv2.ellipse(img, (x, y + 8), (15, 15), 0, 180, 360, BRONZE, -1)
        cv2.rectangle(img, (x - 15, y + 8), (x - 9, y + 26), BRONZE, -1); cv2.rectangle(img, (x + 9, y + 8), (x + 15, y + 26), BRONZED, -1)
        cv2.rectangle(img, (x - 2, y + 8), (x + 2, y + 20), BRONZE, -1)
        cv2.ellipse(img, (x, y - 8), (20, 6), 0, 180, 360, RED, -1)
        cv2.line(img, (x - 20, y - 8), (x + 20, y - 8), RD, 2)
    elif hat == 'bork':                                                                   # sivri Hun börkü + kürk kenar
        cv2.fillPoly(img, [np.array([(x - 13, y + 2), (x + 13, y + 2), (x, y - 26)])], KAF)
        cv2.fillPoly(img, [np.array([(x, y + 2), (x + 13, y + 2), (x, y - 26)])], KAFD)
        cv2.rectangle(img, (x - 15, y - 2), (x + 15, y + 4), BROWN, -1)
        for k in range(8):
            ok(img, x - 14 + k * 4, y + 1, BROWND)
        ok(img, x, y - 27, GOLD)
    if hat != 'helm':
        cv2.rectangle(img, (x - 13, y + 2), (x - 11, y + 10), hair, -1); cv2.rectangle(img, (x + 11, y + 2), (x + 13, y + 10), hair, -1)
    if arm > 0:                                                                            # sağ kol havada
        e = ss(arm); fx, fy = int(x + 30 + 8 * e), int(y + 70 - 60 * e)
        cv2.line(img, (x + 28, y + 70), (fx, fy), suit, 8); cv2.circle(img, (fx, fy - 2), 5, SKIN, -1)
        if item == 'pistol':
            cv2.rectangle(img, (fx - 2, fy - 16), (fx + 2, fy - 4), (60, 64, 76), -1); cv2.rectangle(img, (fx - 3, fy - 6), (fx + 4, fy), BROWND, -1)
            if fire > 0:
                r = int(3 + 9 * fire)
                cv2.circle(img, (fx, fy - 20), r, FIRE, -1); cv2.circle(img, (fx, fy - 20), max(1, r // 2), CREAM, -1)
        elif item == 'sword':
            cv2.line(img, (fx - 5, fy - 6), (fx + 5, fy - 6), GOLD, 2)
            cv2.line(img, (fx, fy - 6), (fx + 8, fy - 52), GREYL, 3); cv2.line(img, (fx + 1, fy - 6), (fx + 9, fy - 52), TW, 1)
            if int(t_glob[0] * 8) % 3 == 0:
                ok(img, fx + 8, fy - 52, TW)
        elif item == 'spear':
            cv2.line(img, (fx, fy + 40), (fx + 2, fy - 60), BROWN, 2)
            cv2.fillPoly(img, [np.array([(fx - 1, fy - 60), (fx + 5, fy - 60), (fx + 2, fy - 70)])], GREYL)


t_glob = [0.0]


# ================================================================= 1) HASAN TAHSİN – İZMİR, 15 MAYIS 1919
def warship(img, x, y, s=1.0):
    A.battleship(img, x, y, s)


def izmir_bg(img, t, dark=0.0):
    vgrad(img, DUSK if dark < 0.5 else NIGHT + [(100, 60, 120), (220, 110, 120)], 0, 150); stars(img, t, 60)
    cv2.circle(img, (150, 124), 10, (255, 200, 130), -1); glow(img, 150, 124, 44, (255, 200, 130), 0.3)
    for x, h in ((4, 18), (22, 26), (36, 14)):                                             # Kadifekale tepesi + uzak şehir
        cv2.rectangle(img, (x, 150 - h), (x + 12, 150), (60, 42, 96), -1)
        ok(img, x + 5, 150 - h // 2, (255, 200, 130))
    sea(img, 150, t)
    for i, bx in enumerate((40, 104, 156)):                                               # gri savaş gemileri
        warship(img, bx, 160 - i, 0.6 + 0.1 * i)
    for k in range(3):                                                                    # çıkarma sandalları
        bx = int(30 + k * 50 + (t * 4) % 20); by = 182 + (k % 2) * 6
        cv2.ellipse(img, (bx, by), (12, 3), 0, 0, 180, (60, 64, 76), -1)
        for j in range(4):
            figure(img, bx - 7 + j * 5, by, 9, (80, 96, 120))
    cv2.rectangle(img, (0, 196), (CW, CH), DARK, -1)                                       # Kordon taşları
    cv2.rectangle(img, (0, 194), (CW, 198), (150, 140, 128), -1)


def soldiers(img, t, march=0.0, y=210):
    """Rıhtıma çıkmış süngülü askerler (sağdan sola yürüyor)."""
    for k in range(6):
        x = int(CW - (k * 30 + march * 22) % (CW + 30))
        if 52 < x < 128:
            continue                                                                       # portrenin arkasına girmesin
        figure(img, x, y, 24, (80, 96, 120), 'cap', arms='down', ph=t * 8 + k, legs=(50, 62, 84))
        cv2.line(img, (x + 6, y - 6), (x + 8, y - 32), BROWND, 1); ok(img, x + 8, y - 33, GREYL)


def s_hasan(t):
    img = np.zeros((CH, CW, 3), np.uint8)
    dark = 0.0 if t < SHOT else 1.0
    izmir_bg(img, t, dark)
    if t >= SHOT:
        soldiers(img, t, t - SHOT)
    step = int(14 * ss(ease(t - DROP, 0.9))) if t >= DROP else 0                          # kalabalığı yarıp öne çıkıyor
    arm = ease(t - CATCH, 0.5) if t >= CATCH else 0.0
    fire = max(0.0, 1 - abs(t - FIRE_T) / 0.2) if FIRE_T - 0.2 < t < FIRE_T + 0.3 else 0.0
    sx = shake(t, SHOT, 0.4, 4) + shake(t, FIRE_T, 0.5, 6)
    portrait(img, 90 + sx, 92 + 6 - step, (44, 40, 60), 'fez', hair=(40, 28, 24), must='short',
             arm=arm, item='pistol', fire=fire, mouth=FIRE_T <= t < PARDON, brow='angry' if t >= SHOT else 'calm')
    cv2.fillPoly(img, [np.array([(82, 136 - step), (98, 136 - step), (90, 160 - step)])], TW)    # yaka + kravat
    cv2.line(img, (90, 140 - step), (90, 158 - step), RED, 2)
    crowd(img, t, bow=1.0 if SHOT <= t < PARDON else 0.0, part=ss(ease(t - DROP, 0.9)) if t >= DROP else 0.0, cheer=t >= PARDON)
    if t < SHOT:                                                                           # ilk kare: süngüler kameraya doğru
        for k in range(3):
            bx = 150 + k * 10
            cv2.line(img, (bx, 214), (bx - 6, 176 - k * 4), BROWND, 2); cv2.line(img, (bx - 6, 176 - k * 4), (bx - 8, 168 - k * 4), GREYL, 1)
    if SHOT <= t < SHOT + 0.12:
        flash(img, CREAM, 0.4)
    if FIRE_T <= t < FIRE_T + 0.12:
        flash(img, CREAM, 0.6)
    if t >= PARDON:
        glow(img, 90, 110, 60, CREAM, 0.15)
        stamp(img, t, PARDON)
    if SHOT <= t < DROP:                                                                   # "O HARİÇ": yüzüne kısa yakınlaşma
        u = t - SHOT
        z = 1.0 + 0.25 * ss(ease(u, 0.25)) * (1 - ss(ease(u - (DROP - SHOT - 0.4), 0.4)))
        img = zoom(img, 90, 120, z)
    return img


# ================================================================= 2) LEONİDAS – THERMOPYLAE
def pass_bg(img, t, night=False):
    vgrad(img, DUSK if not night else NIGHT + [(100, 60, 120)], 0, 200); stars(img, t, 70)
    cv2.circle(img, (40, 140), 12, (255, 200, 130), -1); glow(img, 40, 140, 50, (255, 200, 130), 0.3)
    sea(img, 170, t)                                                                       # geçidin bir yanı deniz
    cv2.fillPoly(img, [np.array([(CW, 20), (130, 90), (118, 200), (CW, 200)])], (60, 42, 96))   # dağ duvarı
    cv2.fillPoly(img, [np.array([(CW, 60), (146, 110), (138, 200), (CW, 200)])], DARK)
    cv2.rectangle(img, (0, 200), (CW, CH), DARK, -1)


def persian_mass(img, t, x0=0, x1=CW, y0=150, rows=5, adv=0.0):
    for r in range(rows):
        y = y0 + r * 9
        for k in range(26):
            x = int(x0 + (k * (x1 - x0) / 26 + r * 3 + t * 3) % (x1 - x0))
            cv2.rectangle(img, (x - 2, y - 6), (x + 2, y), (100, 60, 120), -1); cv2.circle(img, (x, y - 8), 2, SKIN_D, -1)
            cv2.line(img, (x + 3, y - 2), (x + 3, y - 14), OUT, 1)


def spartan(img, x, yb, h=40, t=0.0, spear_up=True):
    k = h / 40
    figure(img, x, yb, h, RD, None, arms='none', legs=BROWND)
    hy = int(yb - h + 5 * k)
    cv2.ellipse(img, (x, hy), (int(5 * k), int(5 * k)), 0, 180, 360, BRONZE, -1)
    cv2.line(img, (x - int(6 * k), hy - int(6 * k)), (x + int(6 * k), hy - int(6 * k)), RED, max(1, int(2 * k)))
    cv2.circle(img, (x - int(4 * k), int(yb - 18 * k)), int(8 * k), BRONZE, -1)              # yuvarlak kalkan
    cv2.circle(img, (x - int(4 * k), int(yb - 18 * k)), int(8 * k), BRONZED, 1)
    cv2.line(img, (x - int(7 * k), int(yb - 15 * k)), (x - int(4 * k), int(yb - 22 * k)), RD, 1); cv2.line(img, (x - int(4 * k), int(yb - 22 * k)), (x - int(1 * k), int(yb - 15 * k)), RD, 1)
    if spear_up:
        cv2.line(img, (x + int(6 * k), yb), (x + int(6 * k), int(yb - h - 14 * k)), BROWN, 1); ok(img, x + int(6 * k), int(yb - h - 15 * k), GREYL)
    else:                                                                                    # mızrak öne
        cv2.line(img, (x - int(4 * k), int(yb - 22 * k)), (x + int(26 * k), int(yb - 26 * k)), BROWN, 1)


def s_leon(t):
    img = np.zeros((CH, CW, 3), np.uint8)
    if t < RANSOM:                                                                         # dev bir ordu geliyor
        u = t - CAES
        pass_bg(img, t)
        persian_mass(img, t, 0, 130, 140 + int(4 * u), 6)
        for k in range(5):                                                                 # sancaklar
            fx = 10 + k * 24; cv2.line(img, (fx, 146), (fx, 120), OUT, 1); cv2.rectangle(img, (fx, 120), (fx + 8, 126), (100, 60, 120), -1)
        crowd(img, t, y0=222)
        return np.roll(img, int(1.5 * math.sin(t * 20)), 0)
    if t < LAUGH:                                                                          # "Silahlarınızı teslim edin!"
        pass_bg(img, t)
        persian_mass(img, t, 0, 130, 160, 3)
        portrait(img, 90, 96, (100, 60, 120), None, hair=OUT, beard=OUT, mouth=True, brow='angry')
        cv2.rectangle(img, (77, 88), (103, 100), GOLD, -1); cv2.rectangle(img, (79, 80), (101, 88), GOLD, -1)   # Pers tacı
        for k in range(4):
            ok(img, 81 + k * 6, 79, CREAM)
        crowd(img, t, y0=232)
        return np.roll(img, shake(t, RANSOM, 0.4, 4), 1)
    if t < THREAT:                                                                         # sadece 300 asker
        pass_bg(img, t, night=True)
        for k in range(9):
            spartan(img, 14 + k * 19, 216 + (k % 2) * 4, 40, t)
        press_text(img, "300", 90, 150, 16, GOLD)
        return img
    if t < KEPT:                                                                           # GEL DE AL!
        u = t - THREAT
        pass_bg(img, t, night=True)
        persian_mass(img, t, 0, 120, 176, 3)
        portrait(img, 90, 96, RD, 'helm', hair=OUT, beard=(60, 40, 30), arm=ease(u, 0.3), item='spear', mouth=True, brow='angry')
        crowd(img, t, y0=232)
        if u < 0.14:
            flash(img, CREAM, 0.55 * (1 - u / 0.14))
        return np.roll(img, shake(t, THREAT, 0.5, 6), 1)
    u = t - KEPT                                                                           # kalkan duvarı, oklar
    pass_bg(img, t, night=True)
    for k in range(30):
        ax = int((k * 23 + t * 90) % 220) - 20; ay = int((k * 41 + t * 120) % 190)
        cv2.line(img, (ax, ay), (ax + 4, ay + 5), OUT, 1)
    for k in range(8):
        spartan(img, 14 + k * 21, 226, 46, t, spear_up=False)
    stamp(img, t, KEPT + 0.2)
    return np.roll(img, shake(t, KEPT, 0.3, 4), 1)


# ================================================================= 4) METE HAN – "TOPRAK DEVLETİN TEMELİDİR!"
def steppe_bg(img, t, barren=False, night=False):
    vgrad(img, DUSK if not night else NIGHT + [(100, 60, 120), (220, 110, 120)], 0, 170); stars(img, t, 70)
    cv2.circle(img, (34, 150), 12, (255, 200, 130), -1); glow(img, 34, 150, 50, (255, 200, 130), 0.3)
    cv2.fillPoly(img, [np.array([(0, 170), (40, 150), (90, 162), (140, 146), (CW, 158), (CW, 170)])], (60, 42, 96))
    vgrad(img, [(110, 70, 50) if barren else (80, 88, 50), DARK], 170, CH)
    for k in range(40):
        x = (k * 37) % CW; y = 176 + (k * 13) % 40
        cv2.line(img, (x, y), (x + 2, y - 2), BROWND if barren else (120, 130, 70), 1)


def yurt(img, x, yb, s=1.0):
    w, h = int(16 * s), int(10 * s)
    cv2.rectangle(img, (x - w, yb - h), (x + w, yb), (210, 200, 180), -1)
    cv2.ellipse(img, (x, yb - h), (w, int(8 * s)), 0, 180, 360, TW, -1)
    cv2.rectangle(img, (x - 3, yb - int(8 * s)), (x + 3, yb), RD, -1)
    ok(img, x - 6, yb - h + 3, (255, 200, 130))


def envoy(img, x, yb, t, h=40, point=False):
    figure(img, x, yb, h, (100, 60, 120), 'cap', arms='none', legs=SIL)
    k = h / 40; hy = int(yb - h + 5 * k)
    if point:
        cv2.line(img, (x + int(6 * k), hy + int(8 * k)), (x + int(18 * k), hy + int(4 * k)), (100, 60, 120), max(1, int(2 * k)))


def rider(img, x, yb, t, ph=0.0, s=1.0, lead=False):
    horse(img, x, yb, BROWND, t, ph, 1.0, s)
    k = s
    cv2.rectangle(img, (x - int(4 * k), yb - int(16 * k)), (x + int(4 * k), yb - int(4 * k)), KAF, -1)
    cv2.circle(img, (x, yb - int(19 * k)), max(1, int(3 * k)), SKIN, -1)
    cv2.fillPoly(img, [np.array([(x - int(3 * k), yb - int(21 * k)), (x + int(3 * k), yb - int(21 * k)), (x, yb - int(27 * k))])], KAFD)
    cv2.line(img, (x + int(5 * k), yb - int(12 * k)), (x + int(12 * k), yb - int(26 * k)), GREYL, max(1, int(k)))


def mete(img, x, y, t, arm=0.0, angry=False, shout=False):
    portrait(img, x, y, KAF, 'bork', hair=OUT, must='long', arm=arm, item='sword', mouth=shout, brow='angry' if angry else 'calm')
    for sx in (-1, 1):                                                                     # kürk yaka
        cv2.fillPoly(img, [np.array([(x + sx * 6, y + 36), (x + sx * 30, y + 46), (x + sx * 26, y + 58), (x + sx * 6, y + 64)])], BROWN)
    cv2.line(img, (x - 30, y + 104), (x + 30, y + 104), GOLD, 2)


def s_mete(t):
    img = np.zeros((CH, CW, 3), np.uint8)
    if t < WIFE:                                                                           # atını istiyor... veriyor
        u = t - HORSE
        steppe_bg(img, t)
        yurt(img, 150, 176)
        hx = int(40 - max(0.0, u - 0.8) * 36)
        horse(img, hx, 196, TW, t, 0, 0.6 if u > 0.8 else 0.0, 2.0)
        envoy(img, hx - 26, 214, t, 34)
        mete(img, 120, 104, t)
        crowd(img, t, y0=236)
        return img
    if t < LAND:                                                                           # eşini istiyor... veriyor
        u = t - WIFE
        steppe_bg(img, t)
        yurt(img, 150, 176)
        wx = int(48 - max(0.0, u - 0.8) * 30)
        figure(img, wx, 214, 40, RED, None, arms='down', legs=RD)
        hy = 214 - 40 + 5
        cv2.rectangle(img, (wx - 5, hy - 9), (wx + 5, hy - 4), GOLD, -1)                   # başlık
        cv2.line(img, (wx - 5, hy), (wx - 6, hy + 12), OUT, 1); cv2.line(img, (wx + 5, hy), (wx + 6, hy + 12), OUT, 1)
        envoy(img, wx - 22, 214, t, 34)
        mete(img, 120, 104, t)
        crowd(img, t, y0=236)
        return img
    if t < NO:                                                                             # çorak toprak
        steppe_bg(img, t, barren=True, night=True)
        envoy(img, 50, 236, t, 70, point=True)
        k = 0.5 + 0.5 * math.sin(t * 6)
        cv2.ellipse(img, (128, 200), (int(36 + 4 * k), 12), 0, 0, 360, GOLD, 1)
        press_text(img, "?", 128, 160, 16, GOLD)
        return img
    if t < CHARGE:                                                                         # TOPRAK DEVLETİN TEMELİDİR!
        u = t - NO
        steppe_bg(img, t, night=True)
        mete(img, 90, 96, t, arm=ease(u, 0.3), angry=True, shout=True)
        crowd(img, t, cheer=True, y0=226)
        if u < 0.15:
            flash(img, CREAM, 0.6 * (1 - u / 0.15))
        stamp(img, t, NO + 0.2)
        return np.roll(img, shake(t, NO, 0.5, 6), 1)
    u = t - CHARGE                                                                         # akın
    steppe_bg(img, t)
    for k in range(12):
        x = int((-30 + (k % 6) * 36 + (k // 6) * 18 + u * 70) % (CW + 40)) - 20
        rider(img, x, 178 + (k // 6) * 18, t, k, 1.0 + 0.3 * (k // 6))
    rider(img, 96, 244, t, 0.5, 2.4)                                                       # en önde Mete
    if u < 0.15:
        flash(img, CREAM, 0.5 * (1 - u / 0.15))
    stamp(img, t, CHARGE + 0.2)
    press_text(img, "METE HAN", 90, 112, 10, CREAM)
    return np.roll(img, shake(t, CHARGE + 0.25, 0.3, 4), 1)


# ================================================================= 3) TANK ADAMI – PEKİN, 5 HAZİRAN 1989
TANKC, TANKD, TANKL = (96, 110, 80), (60, 70, 52), (140, 156, 116)


def avenue_bg(img, t):
    vgrad(img, NIGHT + [(100, 60, 120), (220, 110, 120)], 0, 150); stars(img, t, 60)
    for i, x in enumerate(range(-4, CW, 24)):                                            # silüet binalar, yanan pencereler
        h = 50 + (i * 37) % 40
        cv2.rectangle(img, (x, 150 - h), (x + 20, 150), (60, 42, 96), -1)
        for wy in range(150 - h + 6, 146, 9):
            for wx in (x + 4, x + 12):
                if (wx * 7 + wy * 3 + i) % 5 < 2:
                    cv2.rectangle(img, (wx, wy), (wx + 3, wy + 3), (255, 200, 130), -1)
    img[150:] = (40, 28, 24)
    for k in range(6):
        cv2.line(img, (90, 150), (int(-200 + k * 116), CH), (70, 46, 34), 1)
    for lx in (20, 160):                                                                  # sokak lambaları
        cv2.line(img, (lx, 172), (lx, 120), (60, 64, 76), 2); cv2.circle(img, (lx, 118), 3, (255, 214, 60), -1)
        glow(img, lx, 120, 34, (255, 200, 130), 0.3)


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
        avenue_bg(img, t)
        sh = math.sin(min(1.0, u / 0.5) * math.pi / 2)
        tank(img, 90 + int(26 * sh), 176, 1.9, t, turn=sh)
        tank_man(img, 90 + int(26 * ease(u - 0.25, 0.4)), 220, t, 1.2, back=True)
        stamp(img, t, WALL + 0.6)
        return img
    u = t - L_ST                                                                       # adını kimse bilmiyor
    vgrad(img, NIGHT + [(36, 28, 66)], 0, CH); stars(img, t, 200)
    glow(img, 90, 150, 70, CREAM, 0.2)
    tank_man(img, 90, 140, t, 2.6, back=False)
    cv2.circle(img, (90, 119), 16, (24, 20, 34), -1)
    press_text(img, "?", 90, 120, 16, GOLD)
    press_text(img, "TANK ADAMI", 90, 212, 10, CREAM)
    return img




# ================================================================= SON KART
_THUMBS = {}


def _thumbs():
    if not _THUMBS:
        spec = [(s_hasan, 9.4), (s_leon, 17.8), (s_tank, 27.9), (s_mete, 36.2)]
        for k, (fn, tt) in enumerate(spec):
            _THUMBS[k] = cv2.resize(fn(tt)[50:250, 10:170], (64, 80), interpolation=cv2.INTER_AREA)
    return _THUMBS


def s_end(t):
    img = new(NIGHT + [(100, 60, 120), (220, 110, 120)], 230); stars(img, t, 200)
    img[230:] = SIL
    th = _thumbs()
    for i, (dx, dy) in enumerate([(20, 36), (96, 36), (20, 124), (96, 124)]):
        if t - END - i * 0.1 > 0:
            cv2.rectangle(img, (dx - 2, dy - 2), (dx + 65, dy + 81), (255, 200, 130), 1)
            img[dy:dy + 80, dx:dx + 64] = th[i]
            if i == 3:
                cv2.rectangle(img, (dx - 4, dy - 4), (dx + 67, dy + 83), GOLD, 1)
            press_text(img, str(i + 1), dx + 8, dy + 9, 8, GOLD)
    return img


def frame_at(t):
    t_glob[0] = t
    if t < CAES:
        img = s_hasan(t)
    elif t < ARMY:
        img = s_leon(t)
    elif t < HORSE:
        img = s_tank(t)
    elif t < END:
        img = s_mete(t)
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


if _os.environ.get('TIKTOK'):                                                          # TikTok: yazılar güvenli alana (daha yukarı)
    _MAP = {CY1: 1170, CY2: 1258}
    CAPS[:] = [(a, b, txt, _MAP.get(y, y)) for a, b, txt, y in CAPS]
