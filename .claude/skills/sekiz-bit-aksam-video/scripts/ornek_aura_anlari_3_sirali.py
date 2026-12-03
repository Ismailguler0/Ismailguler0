"""EŞİK – Tarihin En Aura Anları #3 (sıra: Atatürk, Roy Sullivan, Hiroo Onoda, Vesna Vulović).
8-bit, seslendirmesiz (Aura Farming 1:14.5). Açılış: Atatürk yakın plan + ters köşe hemen."""
import math, sys, importlib.util
import numpy as np, cv2
sys.path.insert(0, '/home/user/Ismailguler0/.claude/skills/sekiz-bit-aksam-video/scripts')
_sp = importlib.util.spec_from_file_location('aura3bm', '/home/user/esik-araclar/aura/aura3b.py')
C = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(C)
A, B = C.A, C.B
from pix8 import signature, captions
from ymotor import CW, CH, BAY, pal8, glow, press_text, vgrad, flash, shake

DUR, FPS, SIG_T = 41.5, 30, 39.3
HIT, WATCH, ONWARD, TAKEN, K_ST = 0.45, 1.8, 3.99, 6.18, 8.35
ROY, AGAIN, SEVEN, R_ST = 10.53, 12.7, 14.88, 17.06
VES, NOPARA, IMPACT, FOUNDV, V_ST = 19.23, 21.41, 22.4, 25.0, 27.4
ONODA, NOIDEA, JUNGLE, YEARS, SURR, O_ST, END = 30.12, 31.2, 32.3, 34.47, 36.65, 36.65, 38.8
STRIKES = (10.53, 11.62, 12.7, 13.24, 13.79, 14.33, 14.88)
MUSIC = dict(style='yok')
CY1, CY2 = A.CY1, A.CY2
CAPS = [(-0.2, END, "Tarihin En [Aura] Anları #3", 230),
        (-0.2, WATCH, "[1915]. Göğsüne [şarapnel] isabet etti!", CY1),
        (WATCH, ONWARD, "...ama cebindeki [SAAT] durdurdu!", CY1),
        (ONWARD, TAKEN, "Mustafa Kemal savaşmaya [devam etti]", CY1),
        (TAKEN, K_ST, "Conkbayırı [geri alındı]", CY1),
        (K_ST, ROY, "10 Ağustos 1915. [Çanakkale]", CY1),
        (ROY, AGAIN, "Roy Sullivan'a [yıldırım] çarptı...", CY1),
        (AGAIN, SEVEN, "Bir daha... [bir daha]...", CY1),
        (SEVEN, R_ST, "Tam [7 kez]!", CY1),
        (R_ST, VES, "[7'sinde de] yaşadı", CY1),
        (VES, NOPARA, "[1972]. Uçağı [10 km] yüksekte patladı...", CY1),
        (NOPARA, IMPACT, "...ve paraşütsüz [düştü]!", CY1),
        (IMPACT, FOUNDV, "Karlı ağaçlara [çarptı]...", CY1),
        (FOUNDV, V_ST, "Kurtarıcılar onu [enkazda] buldu", CY1),
        (V_ST, ONODA, "Ve [YAŞADI]! Guinness rekoru", CY1),
        (ONODA, NOIDEA, "[1945]. Savaş bitti...", CY1),
        (NOIDEA, JUNGLE, "Ama Onoda'nın [haberi yok]", CY1),
        (JUNGLE, YEARS, "Ormanda savaşmaya [devam] ediyor...", CY1),
        (YEARS, SURR, "Tam [29 yıl]!", CY1),
        (SURR, END, "Komutanı gelince [teslim oldu]", CY1),
        (END, DUR, "Bence en aura [1]'dir.", 1150),
        (END + 0.2, DUR, "Peki sence [hangisi]?", 1240),
        (END + 0.5, DUR, "Bölüm 4 için [takip et]", 1330)]
SFX = ([(0.0, 'farboom'), (0.0, 'wind'), (HIT, 'boom'), (HIT, 'crash'), (WATCH, 'tick'), (WATCH + 0.45, 'tick'), (WATCH + 0.9, 'tick'), (WATCH + 1.35, 'tick'),
        (ONWARD, 'boom'), (ONWARD, 'glare'), (TAKEN, 'chime'), (K_ST, 'boom'), (K_ST + 0.05, 'sparkle')] +
       [(s, 'boom') for s in STRIKES] + [(s, 'crash') for s in STRIKES] + [(R_ST, 'sparkle'),
        (VES, 'boom'), (VES, 'wind'), (NOPARA, 'whoosh'), (IMPACT, 'boom'), (IMPACT, 'crash'), (FOUNDV, 'bell'), (V_ST, 'chime'), (V_ST + 0.05, 'sparkle'),
        (ONODA, 'boom'), (ONODA + 0.3, 'flutter'), (JUNGLE, 'wind'), (YEARS, 'chime'), (O_ST, 'boom'), (O_ST + 0.05, 'sparkle'),
        (END, 'whoosh'), (SIG_T + 0.05, 'chime')])

SKIN, SKIN_D, OUT, GOLD, CREAM, RED = A.SKIN, A.SKIN_D, A.OUT, A.GOLD, A.CREAM, A.RED
NIGHT = A.NIGHT
ss, new, stars, figure, stamp = A.ss, A.new, A.stars, A.figure, B.stamp
KHAKI, KHAKI_D, KHAKI_L = (120, 130, 70), (80, 88, 50), (150, 156, 100)
FUR, FUR_D = (150, 146, 140), (100, 106, 118)


# ================================================================= 1) MUSTAFA KEMAL (yakın plan portre)
def battle_sky(img, t, dawn=0.0):
    vgrad(img, [(40, 28, 24), (110, 70, 50), (220, 110, 120), (250, 150, 110), (255, 200, 130)], 0, 230)
    cv2.circle(img, (40, 200), 18, (255, 214, 140), -1); glow(img, 40, 200, 70, (255, 200, 130), 0.3 + 0.2 * dawn)
    for k in range(7):                                                                     # yavaş duman bulutları (noktalı)
        x = (k * 41 + int(t * 8)) % (CW + 60) - 30; y = 120 + (k % 3) * 26
        m = np.zeros((CH, CW), np.uint8); cv2.ellipse(m, (x, y), (30 + k % 3 * 8, 10 + k % 2 * 4), 0, 0, 360, 1, -1)
        m = (m > 0) & (BAY < 0.5)
        img[m] = (img[m] * 0.45 + np.array((140, 126, 110)) * 0.55).astype(np.uint8)
    for k in range(4):                                                                     # uzak patlamalar
        ph = (t * 0.9 + k * 0.47) % 1.6
        if ph < 0.25:
            x = 20 + k * 46; r = int(4 + ph * 30)
            cv2.circle(img, (x, 214), r, (255, 120, 40), -1); cv2.circle(img, (x, 214), max(1, r - 4), CREAM, -1)
    cv2.fillPoly(img, [np.array([(0, 226), (CW, 214), (CW, CH), (0, CH)])], (110, 74, 52))  # siper toprağı
    for k in range(5):
        cv2.line(img, (0, 240 + k * 16), (CW, 230 + k * 16), (70, 46, 34), 2)
    for k in range(18):                                                                    # uçuşan kıvılcım/toz
        x = int((k * 29 + t * 30) % CW); y = int(220 - ((t * 20 + k * 13) % 200))
        img[y, x] = (255, 200, 130) if k % 3 else CREAM


def kemal_bust(img, x, y, t, arm=0.0, hurt=0.0, face='calm'):
    """Mustafa Kemal, göğüsten yukarı, doğal ölçekte ve saygılı. y = yüzün merkezi.
    face: 'calm' (kararlı) / 'steel' (bakış keskinleşir) / 'resolute' (dimdik, kahraman bakışı). Abartılı ifade YOK."""
    SK, SKD, SKL = (230, 180, 140), (196, 140, 104), (246, 206, 170)
    BR, HAIR = (120, 84, 56), (176, 140, 96)
    # gövde + omuzlar + kollar
    cv2.ellipse(img, (x, y + 44), (52, 22), 0, 180, 360, KHAKI, -1)
    cv2.rectangle(img, (x - 52, y + 44), (x + 52, CH), KHAKI, -1)
    cv2.fillPoly(img, [np.array([(x - 52, y + 42), (x - 62, y + 62), (x - 64, y + 150), (x - 44, y + 150), (x - 40, y + 60)])], KHAKI_D)
    if arm <= 0:
        cv2.fillPoly(img, [np.array([(x + 52, y + 42), (x + 62, y + 62), (x + 64, y + 150), (x + 44, y + 150), (x + 40, y + 60)])], KHAKI_D)
    cv2.line(img, (x + 1, y + 36), (x + 1, CH), KHAKI_D, 1)                                    # düğme hattı
    for k in range(5):
        cv2.circle(img, (x + 4, y + 46 + k * 15), 1, GOLD, -1)
    cv2.rectangle(img, (x - 14, y + 26), (x + 14, y + 36), KHAKI_L, -1)                         # dik yaka
    cv2.rectangle(img, (x - 14, y + 30), (x - 7, y + 35), RED, -1); cv2.rectangle(img, (x + 7, y + 30), (x + 14, y + 35), RED, -1)
    cv2.line(img, (x - 14, y + 36), (x + 14, y + 36), KHAKI_D, 1)
    cv2.rectangle(img, (x - 50, y + 32), (x - 32, y + 37), GOLD, -1); cv2.rectangle(img, (x + 32, y + 32), (x + 50, y + 37), GOLD, -1)  # apoletler
    for xx in range(-49, -32, 3): img[y + 37, x + xx] = (200, 160, 80)
    for xx in range(33, 50, 3): img[y + 37, x + xx] = (200, 160, 80)
    cv2.rectangle(img, (x - 32, y + 56), (x - 14, y + 70), KHAKI_D, 1)                          # sol göğüs cebi (saat)
    cv2.line(img, (x - 23, y + 56), (x - 12, y + 48), GOLD, 1)
    cv2.line(img, (x - 8, y + 26), (x + 10, y + 58), (40, 28, 24), 1); cv2.line(img, (x + 8, y + 26), (x + 18, y + 54), (40, 28, 24), 1)  # dürbün
    cv2.rectangle(img, (x + 10, y + 54), (x + 24, y + 66), (40, 40, 52), -1); cv2.rectangle(img, (x + 11, y + 66), (x + 23, y + 70), (60, 64, 76), -1)
    cv2.rectangle(img, (x - 7, y + 18), (x + 7, y + 27), SKD, -1)                               # boyun
    # yüz: köşeli çene, belirgin elmacık
    fp = np.array([(x - 17, y - 12), (x + 17, y - 12), (x + 18, y + 2), (x + 15, y + 12), (x + 8, y + 20), (x - 8, y + 20), (x - 15, y + 12), (x - 18, y + 2)])
    cv2.fillPoly(img, [fp], SK)
    cv2.fillPoly(img, [np.array([(x + 9, y + 2), (x + 16, y + 2), (x + 13, y + 12), (x + 7, y + 18)])], SKD)   # yanak gölgesi
    cv2.fillPoly(img, [np.array([(x - 9, y + 2), (x - 15, y + 3), (x - 12, y + 10)])], SKD)
    cv2.line(img, (x - 10, y - 9), (x + 6, y - 9), SKL, 1)                                       # alın ışığı
    cv2.ellipse(img, (x - 18, y + 1), (3, 5), 0, 0, 360, SKD, -1); cv2.ellipse(img, (x + 18, y + 1), (3, 5), 0, 0, 360, SKD, -1)   # kulaklar
    cv2.line(img, (x - 16, y - 11), (x - 16, y - 4), HAIR, 2); cv2.line(img, (x + 16, y - 11), (x + 16, y - 4), HAIR, 2)       # şakaklar
    # kaşlar ve keskin mavi gözler
    lift = {'calm': 0, 'steel': 1, 'resolute': 1}[face]
    for sx in (-1, 1):
        gx = x + sx * 7
        cv2.line(img, (gx + 5 * sx, y - 5), (gx - 4 * sx, y - 5 + lift), BR, 2)                 # kaş: iç uç hafif aşağı (kararlı)
        open_h = 2 if face == 'calm' else 1
        cv2.rectangle(img, (gx - 3, y - 1), (gx + 3, y - 1 + open_h), (250, 246, 236), -1)      # göz akı
        cv2.rectangle(img, (gx - 1, y - 1), (gx + 1, y - 1 + open_h), (60, 140, 200), -1)       # mavi iris
        img[y - 1, gx] = (20, 30, 60)
        cv2.line(img, (gx - 3, y - 2), (gx + 3, y - 2), (70, 46, 34), 1)                         # üst kirpik
    cv2.line(img, (x, y - 1), (x - 1, y + 7), SKD, 1); cv2.line(img, (x - 2, y + 8), (x + 2, y + 8), SKD, 1)   # burun
    cv2.line(img, (x - 8, y + 11), (x + 8, y + 11), (130, 90, 60), 2)                            # düzgün bıyık
    cv2.line(img, (x - 4, y + 15), (x + 4, y + 15), (170, 110, 90), 1)                           # dudak
    # kalpak
    kp = np.array([(x - 18, y - 11), (x + 18, y - 11), (x + 19, y - 34), (x - 19, y - 34)])
    cv2.fillPoly(img, [kp], FUR); cv2.polylines(img, [kp], True, FUR_D, 1)
    for jj in range(7):
        for ii in range(9):
            img[y - 32 + jj * 3, x - 16 + ii * 4 + (jj % 2) * 2] = FUR_D
    cv2.line(img, (x - 18, y - 12), (x + 18, y - 12), (80, 76, 80), 2)
    cv2.line(img, (x - 19, y - 34), (x + 19, y - 34), (110, 106, 112), 1)
    # "İleri!" kolu
    if arm > 0:
        e = ss(arm); fx, fy = int(x + 58 + 12 * e), int(y + 60 - 78 * e)
        cv2.fillPoly(img, [np.array([(x + 40, y + 44), (x + 54, y + 52), (fx + 8, fy + 6), (fx - 8, fy + 4)])], KHAKI_D)
        cv2.circle(img, (fx, fy), 8, SK, -1); cv2.circle(img, (fx, fy), 8, SKD, 1)
        for kk in range(3):
            img[fy - 4 + kk * 3, fx - 5:fx + 5] = SKD
    if hurt > 0:                                                                                  # cebe saplanan parça
        cv2.fillPoly(img, [np.array([(x - 27, y + 58), (x - 19, y + 57), (x - 18, y + 65), (x - 26, y + 66)])], (60, 64, 76))
        cv2.circle(img, (x - 22, y + 61), 2, GOLD if int(t * 8) % 2 else CREAM, -1)


def kemal_big(img, x, y, t, arm=0.0, hurt=0.0, face='calm', aura=0.0):
    """Portre (doğal ölçek): gölge, gün batımı kenar ışığı, aura>0 ise altın aura."""
    lay = np.zeros_like(img); lay[:] = (1, 2, 3)
    kemal_bust(lay, x, y, t, arm, hurt, face)
    mw = np.any(lay != (1, 2, 3), axis=-1)
    if aura > 0:
        outer = cv2.dilate(mw.astype(np.uint8), np.ones((9, 9), np.uint8), iterations=1 + int(2 * aura)) > 0
        ring = outer & ~mw & (BAY < 0.25 + 0.25 * math.sin(t * 9) ** 2)
        img[ring] = (img[ring] * 0.3 + np.array(GOLD) * 0.7).astype(np.uint8)
        edge = (cv2.dilate(mw.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0) & ~mw
        img[edge] = (255, 236, 190)
    img[mw] = lay[mw]
    XX = np.arange(CW)[None, :].repeat(CH, 0)
    sh = mw & (XX < x - 8) & (BAY < 0.5) & (np.arange(CH)[:, None] > y + 20)
    img[sh] = (img[sh] * 0.76).astype(np.uint8)
    rim = mw & ~np.roll(mw, -2, axis=1)
    img[rim] = (img[rim] * 0.4 + np.array((255, 200, 130)) * 0.6).astype(np.uint8)
    return (x - 22, y + 61)


def s_kemal(t):
    img = np.zeros((CH, CW, 3), np.uint8)
    if WATCH <= t < ONWARD:                                                                    # saat yakın plan
        C.watch_closeup(img, t)
        if t - WATCH < 0.1:
            flash(img, CREAM, 0.4)
        return img
    battle_sky(img, t, 1.0 if t >= ONWARD else 0.0)
    if t >= ONWARD:                                                                            # hücum + bayrak
        u = t - ONWARD
        for k in range(8):
            fx = int(-20 + ((u * 26 + k * 24) % 220)); fy = 248 + (k % 2) * 6
            figure(img, fx, fy, 24, KHAKI, 'kabalak', legs=KHAKI_D, ph=t * 12 + k)
            cv2.line(img, (fx + 4, fy - 18), (fx + 12, fy - 26), (150, 156, 168), 1)
        B.flagpole(img, 152, 196, t, 1.4)
        for j in range(16):                                                                    # baş arkasında aura ışınları
            a = j / 16 * 6.28 + t * 0.6; r0, r1 = 34, 52 + 8 * math.sin(t * 5 + j)
            cv2.line(img, (int(80 + math.cos(a) * r0), int(108 + math.sin(a) * r0)), (int(80 + math.cos(a) * r1), int(108 + math.sin(a) * r1)), GOLD, 1)
    face = 'calm' if t < HIT else ('steel' if t < ONWARD else 'resolute')
    sway = int(2 * math.sin(t * 1.3))
    stag = 0                                                                                   # sarsılmıyor: dimdik
    arm = (t - ONWARD) / 0.45 if t >= ONWARD else 0
    aura = min(1.0, (t - ONWARD) / 0.4) if t >= ONWARD else 0
    px, py = kemal_big(img, 80 + sway, 124, t, arm, (t - HIT) if t >= HIT else 0, face, aura)
    if t < HIT:                                                                                # gelen şarapnel (iz + kor)
        e = t / HIT; sx0, sy0 = 176, 40
        hx, hy = int(sx0 + (px - sx0) * e), int(sy0 + (py - sy0) * e)
        tx, ty = int(sx0 + (px - sx0) * max(0, e - 0.35)), int(sy0 + (py - sy0) * max(0, e - 0.35))
        cv2.line(img, (tx, ty), (hx, hy), (255, 120, 40), 2); cv2.line(img, (tx, ty), (hx, hy), CREAM, 1)
        cv2.circle(img, (hx, hy), 3, CREAM, -1); glow(img, hx, hy, 14, (255, 200, 130), 0.4)
    if HIT <= t < HIT + 0.3:                                                                   # çarpma kıvılcımı
        u = t - HIT
        for k in range(16):
            a = k / 16 * 6.28; r = 4 + u * 70
            ex, ey = int(px + math.cos(a) * r), int(py + math.sin(a) * r)
            if 0 <= ex < CW and 0 <= ey < CH:
                cv2.line(img, (px, py), (ex, ey), CREAM if k % 2 else (255, 120, 40), 1)
        flash(img, CREAM, 0.35 * (1 - u / 0.3))
    if HIT <= t < HIT + 0.7:                                                                   # kamera çarpma noktasına yaklaşır (2x)
        z = 2.0 if t < HIT + 0.5 else 2.0 - (t - HIT - 0.5) / 0.2
        cw, ch = int(CW / z), int(CH / z)
        cx = min(max(px, cw // 2), CW - cw // 2); cy = min(max(py, ch // 2), CH - ch // 2)
        crop = img[cy - ch // 2:cy - ch // 2 + ch, cx - cw // 2:cx - cw // 2 + cw]
        img = cv2.resize(crop, (CW, CH), interpolation=cv2.INTER_NEAREST)
    img = np.roll(img, shake(t, HIT, 0.3, 3), 1)
    if t >= K_ST:
        stamp(img, t, K_ST, y=66)
    return img


# ================================================================= 2) ROY SULLIVAN (7 yıldırım)
def s_roy(t):
    img = new([(10, 8, 20), (20, 16, 40), (36, 28, 66), (60, 64, 76)], 220)
    for k in range(5):
        cv2.ellipse(img, (int((k * 50 + t * 5) % 240) - 30, 40 + k * 14), (40, 8), 0, 0, 360, (44, 40, 60), -1)
    img[220:] = (40, 46, 34)
    for k in range(9):
        cv2.line(img, (k * 22, 236), (k * 22 + 4, 226), (60, 88, 50), 1)
    x, yb = 90, 240
    figure(img, x, yb, 50, KHAKI, None, arms='down', legs=KHAKI_D)
    k = 50 / 40; hy = int(yb - 50 + 5 * k)
    cv2.ellipse(img, (x, hy - 4), (13, 3), 0, 0, 360, (110, 70, 50), -1)
    cv2.rectangle(img, (x - 5, hy - 11), (x + 5, hy - 4), (110, 70, 50), -1)
    n = sum(1 for s in STRIKES if t >= s)
    for s in STRIKES:
        u = t - s
        if 0 <= u < 0.16:
            C.bolt(img, 60 + (int(s * 10) % 50), x, hy - 11, int(s * 100))
            flash(img, (230, 246, 250), (0.75 if s == STRIKES[-1] else 0.5) * (1 - u / 0.16))
    if n:
        for j in range(min(n, 4)):
            sy = int(hy - 14 - ((t * 20 + j * 6) % 24)); cv2.circle(img, (x + j * 2 - 3, sy), 2 + j % 2, (100, 106, 118), -1)
        press_text(img, str(n), 90, 80, 32, RED if n < 7 else GOLD)
    img = np.roll(img, sum(shake(t, s, 0.25, 4 if s != STRIKES[-1] else 8) for s in STRIKES), 1)
    if t >= R_ST:
        stamp(img, t, R_ST, y=130)
    return img


# ================================================================= 4) VESNA (ikinci drop'ta düşüş, 34.47'de çarpma)
def s_vesna(t):
    if t < IMPACT:
        u = t - VES; D = IMPACT - VES
        img = new([(60, 120, 160), (120, 180, 210), (250, 150, 110), (255, 200, 130)], CH)
        for k in range(10):
            y = int((k * 47 - u * 160) % (CH + 60)) - 30; x = (k * 61) % CW
            cv2.ellipse(img, (x, y), (26 + k % 3 * 8, 6), 0, 0, 360, (246, 242, 232), -1)
        for k in range(14):
            x = (k * 13 + 5) % CW; y = int((k * 37 - u * 400) % CH)
            cv2.line(img, (x, y), (x, y + 10), (230, 246, 250), 1)
        gy = int(CH + 40 - max(0.0, u - D + 1.4) / 1.4 * 150) if u > D - 1.4 else CH + 40
        if gy < CH:
            cv2.fillPoly(img, [np.array([(0, gy + 30), (60, gy), (120, gy + 20), (CW, gy - 10), (CW, CH), (0, CH)])], C.SNOW)
            for k in range(9):
                C.pine(img, 10 + k * 20, gy + 30 + (k % 3) * 6, 1.2)
        C.fuselage(img, 92, 140 + int(6 * math.sin(t * 3)), 0.25 * math.sin(t * 1.7) + 0.35 + u * 0.12, 1.6, t)
        h = max(0, int(10160 * (1 - u / D)))
        press_text(img, f"{h} M", 90, 70, 16, RED if h < 3000 else CREAM)
        if u < 0.15:
            flash(img, CREAM, 0.4 * (1 - u / 0.15))
        return img
    img = new([(60, 120, 160), (150, 156, 168), (210, 214, 222)], 200)
    img[200:] = C.SNOW
    cv2.fillPoly(img, [np.array([(0, 210), (70, 170), (130, 196), (CW, 160), (CW, 220), (0, 220)])], (210, 214, 222))
    for k in range(10):
        C.pine(img, 6 + k * 19, 214 + (k % 2) * 8, 1.4)
    u = t - IMPACT
    if t < V_ST:
        C.fuselage(img, 100, 222, 0.35, 1.2, t, smoke=False)
        if u < 0.8:
            for k in range(20):
                a = k / 20 * 3.14; r = u * 70
                px, py = int(100 + math.cos(a) * r), int(222 - math.sin(a) * r * 0.8 + 30 * u * u)
                if 0 <= px < CW and 0 <= py < CH: cv2.circle(img, (px, py), 2, C.SNOW, -1)
        if u < 0.12:
            flash(img, C.SNOW, 0.6)
        if t >= FOUNDV:
            figure(img, 60, 236, 30, (150, 26, 30), 'cap', arms='down')
            glow(img, 100, 216, 24, (255, 200, 130), 0.3)
        img = np.roll(img, shake(t, IMPACT, 0.5, 6), 1)
        return img
    cv2.circle(img, (140, 120), 14, (255, 214, 140), -1); glow(img, 140, 120, 40, (255, 200, 130), 0.3)
    figure(img, 90, 240, 44, (60, 120, 160), None, arms='down', legs=(44, 40, 60))
    cv2.ellipse(img, (90, 204), (7, 6), 0, 180, 360, (110, 70, 50), -1)
    cv2.rectangle(img, (83, 204), (86, 214), (110, 70, 50), -1); cv2.rectangle(img, (94, 204), (97, 214), (110, 70, 50), -1)
    press_text(img, "10160 M", 90, 150, 12, CREAM)
    stamp(img, t, V_ST)
    return img


def s_onoda(t):
    """Onoda sahnesi 8,7 sn'ye sıkıştırıldı (ikinci drop): eski zaman çizelgesine eşlenir."""
    told = float(np.interp(t, [ONODA, NOIDEA, JUNGLE, YEARS, SURR, END], [C.ONODA, C.NOIDEA, C.JUNGLE, C.YEARS, C.SURR, C.SURR + 2.15]))
    img = C.s_onoda(min(told, C.O_ST - 0.01))
    if t >= O_ST:
        stamp(img, t, O_ST, col=CREAM, y=110)
    return img


def s_end(t):
    img = new(NIGHT + [(100, 60, 120), (220, 110, 120)], 230); stars(img, t, 200)
    img[230:] = (20, 16, 40)
    press_text(img, "SENCE?", 90, 40, 12, GOLD)
    for i, (txt, col) in enumerate((("1 ATATÜRK", GOLD), ("2 SULLIVAN", CREAM), ("3 VESNA", CREAM), ("4 ONODA", CREAM))):
        if t - END > i * 0.12:
            press_text(img, txt, 90, 80 + i * 22, 9, col)
    return img


def frame_at(t):
    if t < ROY:
        img = s_kemal(t)
    elif t < VES:
        img = s_roy(t)
    elif t < ONODA:
        img = s_vesna(t)
    elif t < END:
        img = s_onoda(t)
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
