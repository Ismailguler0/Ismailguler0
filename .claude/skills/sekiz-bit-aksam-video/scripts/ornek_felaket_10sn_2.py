"""EŞİK – Felaketten 10 Saniye Önce #2: Çernobil. 8-bit gece, seslendirmesiz (müziği kullanıcı ekler).
Açılış dersi (Felaket #1: 4. sn'de %49): ilk karede ÇERNOBİL + tehlike + büyük yüz + büyük kanca yazısı;
0-1,2 sn düğmeye basış, 1,2 sn PATLAMA (ileri sarma), 2,8 sn geri sarma "40 SANİYE ÖNCE".
Gerçekler (26 Nisan 1986): gece test, acil soğutma sistemi kapalı, çubukların çoğu dışarıda; 01:23:40 AZ-5'e basıldı,
grafit uçlu çubuklar gücü artırdı, birkaç sn sonra patlama, ~1.000 tonluk üst kapak kalktı. Bulut Türkiye'ye ulaştı;
Karadeniz çayı; Bakan Cahit Aral TV'de çay içip "Bir sorun olsaydı ben içmezdim" dedi; sonra on binlerce ton çay gömüldü."""
import math, sys, importlib.util
import os as _os
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, '/home/user/Ismailguler0/.claude/skills/sekiz-bit-aksam-video/scripts')
_sp = importlib.util.spec_from_file_location('aura8m_c1', '/home/user/esik-araclar/aura/aura8.py')
P = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(P)
A, Mz = P.A, P.M
from pix8 import signature, captions
from ymotor import CW, CH, BAY, pal8, glow, press_text, vgrad, flash, shake, set_palette, PRESS

new, stars, figure, ss, zoom = A.new, A.stars, A.figure, A.ss, Mz.zoom
SKIN, SKIN_D, OUT, GOLD, CREAM, RED = A.SKIN, A.SKIN_D, A.OUT, A.GOLD, A.CREAM, A.RED
NIGHT = A.NIGHT
ok, ease, portrait = P.ok, P.ease, P.portrait
TW, GREY, GREYD, GREYL = (246, 242, 232), (150, 156, 168), (100, 106, 118), (210, 214, 222)
BROWN, BROWND, DARK = (110, 70, 50), (70, 46, 34), (40, 28, 24)
NAVY, NAVYD = (36, 28, 66), (20, 16, 40)
SIL = (20, 16, 40)
FIRE, FIRE2 = (255, 120, 40), (255, 214, 60)
RD, RDD = (150, 26, 30), (90, 16, 26)
WALL, WALLD, WALLL = (96, 116, 104), (62, 78, 70), (140, 158, 140)               # Sovyet kontrol odası yeşil-gri
COAT, COATD = (236, 236, 226), (176, 178, 170)                                    # beyaz önlük + bone
BEAM, BEAM2 = (150, 210, 255), (90, 150, 230)                                     # iyonlaşmış havanın mavi ışığı
TEA, TEAD, TEAL = (46, 118, 74), (30, 84, 54), (84, 156, 100)
RAD, RADD = (200, 214, 60), (130, 150, 40)                                        # radyasyon bulutu sarı-yeşil
HAIR = (70, 46, 34)

set_palette(Mz.A_PAL + [TEA, TEAD, TEAL, (222, 214, 198), (176, 166, 150), (220, 164, 124), (190, 130, 40),
                        WALL, WALLD, WALLL, COATD, BEAM, BEAM2, RAD, RADD, (232, 120, 30), (60, 90, 140)])

# ---------------------------------------------------------------- zamanlama
PRESS0, BOOM0, REW, TEST = 0.7, 1.2, 2.8, 3.4
SAFE, RODS, T10 = 6.4, 9.4, 12.4                                               # T10: son 10 saniye GERÇEK ZAMANLI başlar
GAUGE, FACE, HAND = T10, T10 + 1.6, T10 + 3.0
ORDER, BOOST, SURGE, LID, BLUE = 16.0, 17.6, 20.0, 22.4, 25.0
CLOUD, TEAF, TV, QUOTE, BURY, END = 26.8, 29.2, 31.8, 33.4, 35.2, 37.6
DUR, FPS, SIG_T = 40.8, 30, 38.4
HEAD_Y = 330
CY1 = 1390
TIKTOK = bool(_os.environ.get('TIKTOK'))

MUSIC = dict(style='yok')

# büyük kanca yazıları (altyazı hapı DEĞİL; kapaktaki cümle ilk karede de büyük)
BIG = [(0.0, BOOM0, ["ÇERNOBİL, 1986", "GÜVENLİK [DÜĞMESİNE]", "BASTI..."]),
       (BOOM0, REW, ["...VE REAKTÖR", "[PATLADI!]"]),
       (REW, TEST, ["[40 SANİYE]", "ÖNCE..."]),
       (CLOUD, CLOUD + 2.4, ["VE BULUT...", "[TÜRKİYE'YE]", "GELİYOR!"])]

CAPS = [(TEST, SAFE, "Gece yarısı bir [TEST] başlıyor", CY1),
        (SAFE, RODS, "Acil güvenlik sistemi [KAPALI]", CY1),
        (RODS, T10, "Fren çubuklarının çoğu [dışarıda]", CY1),
        (GAUGE, FACE, "[Son 10 saniye.] Test bitiyor...", CY1),
        (FACE, HAND, "Şef reaktörü [durdurmak] istiyor", CY1),
        (HAND, ORDER, "El [kırmızı düğmeye] uzanıyor...", CY1),
        (ORDER, BOOST, "Şef bağırıyor: \"[BAS!] Durdur!\"", CY1),
        (BOOST, SURGE, "Ama çubuklar ateşi [BÜYÜTÜYOR!]", CY1),
        (SURGE, LID, "Reaktör [kontrolden çıkıyor!]", CY1),
        (LID, BLUE, "1.000 tonluk kapak [havaya uçuyor]", CY1),
        (BLUE, CLOUD - 0.25, "Gökyüzüne [mavi bir ışık] yükseliyor", CY1),
        (TEAF, TV, "Karadeniz'de [çay] toplanıyor...", CY1),
        (TV, QUOTE, "Bakan televizyonda [çay içiyor]", CY1),
        (QUOTE, BURY, "\"Sorun olsaydı [ben içmezdim!]\"", CY1),
        (BURY, END, "Sonra [tonlarca çay] toprağa gömülüyor", CY1),
        (END + 0.1, DUR - 1.0, "Sen o çayı [içer miydin?]", 1312),
        (DUR - 1.0, DUR + 0.5, "Ve her şey tek bir [düğmeyle] başladı...", 1312),
        (END + 0.4, DUR, "Bölüm 3: [Pompeii]. Takip et", 1398)]

SFX = [(0.0, 'rumble'), (0.15, 'tick'), (0.45, 'tick'), (PRESS0, 'crash'), (BOOM0, 'boom'), (BOOM0 + 0.02, 'glare'),
       (BOOM0 + 0.3, 'rumble'), (REW, 'whoosh'), (TEST, 'tick'), (SAFE, 'tick'), (SAFE + 0.4, 'tick'), (RODS, 'whoosh'),
       (ORDER, 'boom'), (ORDER + 0.5, 'crash'), (BOOST, 'rumble'), (LID, 'boom'), (LID + 0.05, 'crash'), (LID + 0.3, 'farboom'),
       (BLUE, 'wind'), (CLOUD - 0.25, 'tick'), (CLOUD, 'boom'), (CLOUD + 0.02, 'glare'), (CLOUD + 0.3, 'wind'),
       (TEAF, 'whoosh'), (TV, 'whoosh'), (QUOTE, 'tick'), (BURY, 'rumble'), (END, 'whoosh'), (SIG_T + 0.05, 'chime')]


# ---------------------------------------------------------------- sayaç (sabit merak başlığı)
def head_text(t):
    if t < BOOM0:
        return "PATLAMAYA [00:0" + str(max(0, int(4 - 4 * t / BOOM0))) + "]"
    if t < TEST:
        return "PATLADI [01:23:44]"
    if t < LID:
        s = 40 - 30 * (t - TEST) / (T10 - TEST) if t < T10 else LID - t
        return f"PATLAMAYA [00:{max(0, math.ceil(s - 1e-6)):02d}]"
    if t < CLOUD:
        return "PATLADI [01:23:44]"
    return "RADYASYON [TÜRKİYE'DE]"


# ---------------------------------------------------------------- büyük yazı (1080 karede, piksel yazı)
_BIGF = {}
PIXB = '/home/user/esik-araclar/fontlar/node_modules/@expo-google-fonts/pixelify-sans/700Bold/PixelifySans_700Bold.ttf'


def big_text(fr, lines, t, t0, y0=400, size=80):
    """Türkçe harfleri tam destekleyen piksel yazı (Pixelify Sans). [..] = turuncu; ilk kancada 1. satır kırmızı."""
    f = _BIGF.setdefault(size, ImageFont.truetype(PIXB, size))
    im = Image.fromarray(fr); d = ImageDraw.Draw(im)
    pop = min(1.0, (t - t0) / 0.12)
    for i, ln in enumerate(lines):
        segs, col, buf = [], TW, ''
        for ch in ln:
            if ch in '[]':
                segs.append((buf, col)); buf = ''; col = (255, 150, 60) if ch == '[' else TW
            else:
                buf += ch
        segs.append((buf, col))
        if i == 0 and t0 == 0.0:
            segs = [(ln, (255, 90, 70))]
        w = sum(d.textlength(s_, font=f) for s_, _ in segs)
        x = 540 - w / 2; y = y0 + i * int(size * 1.08) - int(30 * (1 - pop))
        for s_, c in segs:
            d.text((x, y), s_, font=f, fill=c, stroke_width=8, stroke_fill=(10, 8, 20))
            x += d.textlength(s_, font=f)
    fr[:] = np.array(im)


# ---------------------------------------------------------------- kontrol odası
def control_room(img, t, alarm=0.0, off=0.0, jit=0.0):
    vgrad(img, [WALLL, WALL, WALLD], 0, 200)
    cv2.rectangle(img, (6, 8), (174, 58), WALLD, -1); cv2.rectangle(img, (6, 8), (174, 58), OUT, 1)
    for r in range(5):                                                           # meşhur yuvarlak çubuk göstergesi
        for c in range(15):
            x, y = 14 + c * 11, 15 + r * 9
            on = (c * 7 + r * 3 + int(t * 2)) % 9 != 0
            lit = on and (c / 15 > off)
            col = (255, 236, 190) if lit else (40, 52, 48)
            if alarm > 0 and (c + r + int(t * 10)) % 4 == 0:
                col = RED
            cv2.circle(img, (x, y), 3, (30, 40, 36), -1); cv2.circle(img, (x, y), 2, col, -1)
    for k in range(4):                                                           # göstergeler
        gx = 22 + k * 44
        cv2.rectangle(img, (gx - 14, 64), (gx + 14, 84), GREYD, -1); cv2.rectangle(img, (gx - 14, 64), (gx + 14, 84), OUT, 1)
        a = math.sin(t * 1.3 + k) * 0.4 + (alarm * 1.2 if k == 1 else 0) + jit * 0.25 * math.sin(t * 37 + k * 2)
        cv2.line(img, (gx, 82), (int(gx + 11 * math.sin(a)), int(82 - 11 * math.cos(a))), RED if k == 1 else OUT, 1)
    if alarm > 0:                                                                # tavan alarm lambası
        on = int(t * 6) % 2
        cv2.circle(img, (160, 98), 5, RED if on else RDD, -1)
        if on:
            glow(img, 160, 98, 60, (255, 60, 40), 0.35 * alarm)
            img[:] = (img * (1 - 0.18 * alarm) + np.array((120, 0, 0)) * 0.18 * alarm).astype(np.uint8)


def operator(img, t, x=84, y=96, brow='calm', mouth=False, reach=0.0, press=0.0):
    portrait(img, x, y, COAT, None, hair=HAIR, brow=brow, mouth=mouth)
    cv2.ellipse(img, (x, y + 5), (15, 11), 0, 180, 360, COAT, -1)                # beyaz bone
    cv2.rectangle(img, (x - 15, y + 2), (x + 15, y + 6), COAT, -1)
    cv2.line(img, (x - 15, y + 6), (x + 15, y + 6), COATD, 1)
    cv2.line(img, (x - 6, y + 44), (x, y + 54), COATD, 2); cv2.line(img, (x + 6, y + 44), (x, y + 54), COATD, 2)
    ok(img, x - 18, y + 62, (60, 90, 140)); cv2.rectangle(img, (x - 22, y + 58), (x - 14, y + 64), (60, 90, 140), 1)   # yaka kartı


def desk(img, t, x=84, y=96, reach=0.0, press=0.0, lit=0.0):
    cv2.fillPoly(img, [np.array([(0, 192), (CW, 192), (CW, 232), (0, 232)])], (120, 128, 120))
    cv2.line(img, (0, 192), (CW, 192), (190, 198, 186), 1)
    cv2.rectangle(img, (0, 232), (CW, CH), DARK, -1)
    for k in range(9):                                                           # küçük düğmeler
        ok(img, 10 + k * 8, 200, GOLD if (k + int(t * 3)) % 3 else (40, 52, 48)); ok(img, 10 + k * 8, 206, (40, 52, 48))
    bx, by = 136, 204                                                            # AZ-5
    cv2.rectangle(img, (bx - 16, by - 9), (bx + 16, by + 9), GOLD, -1)
    for k in range(-16, 16, 6):
        cv2.line(img, (bx + k, by - 9), (bx + k + 5, by - 4), OUT, 2)
    cv2.circle(img, (bx, by + 1), 7 - int(press), RED, -1)
    cv2.circle(img, (bx - 2, by - 1), 2, (255, 150, 140), -1)
    if lit > 0:
        glow(img, bx, by, 26, (255, 60, 40), 0.5 * lit)
    press_text(img, "AZ-5", bx - 34, by, 6, CREAM)
    e = ss(reach)                                                                # kol düğmeye uzanıyor
    hx, hy = int(x + 26 + (bx - x - 26) * e), int(y + 80 + (by - 6 - y - 80) * e + 3 * press)
    cv2.line(img, (x + 22, y + 66), (hx, hy), COAT, 8); cv2.line(img, (x + 22, y + 70), (hx, hy + 3), COATD, 2)
    cv2.circle(img, (hx, hy), 5, SKIN, -1); cv2.circle(img, (hx + 2, hy + 2), 2, SKIN_D, -1)


def s_room(t, mode):
    img = np.zeros((CH, CW, 3), np.uint8)
    if mode == 'hook':
        u = t
        control_room(img, t, alarm=1.0 if t > PRESS0 else 0.3)
        operator(img, t, y=118, brow='angry', mouth=t > PRESS0)
        desk(img, t, y=118, reach=ease(u, PRESS0), press=3.0 if t > PRESS0 else 0, lit=1.0 if t > PRESS0 else 0)
        if t > PRESS0 and t - PRESS0 < 0.15:
            flash(img, (255, 80, 60), 0.4)
        dx = shake(t, PRESS0, 0.4, 3); img = np.roll(img, dx, axis=1) if dx else img
    elif mode == 'test':
        control_room(img, t)
        operator(img, t, x=70)
        figure(img, 140, 196, 62, COAT, None)                                   # ikinci operatör
        desk(img, t, x=70, reach=0.0)
        img = zoom(img, 95, 140, 1.0 + 0.06 * ss(ease(t - TEST, 2)))
    elif mode == 'safe':                                                         # ışıklar teker teker sönüyor
        control_room(img, t, off=ease(t - SAFE, 1.4))
        operator(img, t, x=70)
        figure(img, 140, 196, 62, COAT, None)
        desk(img, t, x=70)
        panel_off(img, t - SAFE)
    elif mode == 'tense':                                                        # son 10 sn: yakın planlar
        control_room(img, t, alarm=0.25 + 0.5 * ease(t - GAUGE, ORDER - GAUGE), jit=ease(t - GAUGE, 3.0))
        operator(img, t, brow='angry' if t >= FACE else 'calm')
        if t >= FACE:                                                           # ter damlası
            v = ((t - FACE) * 0.7) % 1.0
            cv2.circle(img, (75, int(103 + 14 * v)), 1, (180, 220, 240), -1); ok(img, 75, int(101 + 14 * v), (180, 220, 240))
            cv2.circle(img, (94, int(106 + 10 * ((v + 0.5) % 1))), 1, (180, 220, 240), -1)
        desk(img, t, reach=0.55 * ease(t - HAND, ORDER - HAND) if t >= HAND else 0.0, lit=0.4 * (int(t * 4) % 2))
        if t < FACE:
            img = zoom(img, 66, 76, 2.4 + 0.15 * (t - GAUGE))
        elif t < HAND:
            img = zoom(img, 84, 116, 2.0 + 0.15 * (t - FACE))
        else:
            img = zoom(img, 124, 190, 1.8 + 0.2 * (t - HAND))
        dx = int(round(math.sin(t * 47) * 1.0)) if t > HAND else 0
        img = np.roll(img, dx, axis=1) if dx else img
    elif mode == 'order':
        u = t - ORDER
        control_room(img, t, alarm=0.6)
        operator(img, t, brow='angry', mouth=int(t * 8) % 2 == 0)
        desk(img, t, reach=ease(u - 0.2, 0.3), press=3.0 if u > 0.5 else 0, lit=1.0 if u > 0.5 else 0)
        press_text(img, "BAS!", 140, 96 - int(10 * (1 - ease(u, 0.15))), 16, RED)
        img = zoom(img, 100, 150, 1.12 + 0.1 * ss(ease(u, 1.2)))
        dx = shake(t, ORDER + 0.5, 0.4, 3); img = np.roll(img, dx, axis=1) if dx else img
    return img


def panel_off(img, u):
    x, y = 140, 102                                                              # "ACİL SOĞUTMA" levhası, kırmızı çarpı
    cv2.rectangle(img, (x - 34, y - 14), (x + 34, y + 14), RDD, -1); cv2.rectangle(img, (x - 34, y - 14), (x + 34, y + 14), OUT, 1)
    press_text(img, "ACİL", x, y - 6, 8, CREAM); press_text(img, "SOĞUTMA", x, y + 6, 8, CREAM)
    if u > 0.6:
        k = ease(u - 0.6, 0.2)
        cv2.line(img, (x - 34, y - 14), (int(x - 34 + 68 * k), int(y - 14 + 28 * k)), RED, 2)
        cv2.line(img, (x + 34, y - 14), (int(x + 34 - 68 * k), int(y - 14 + 28 * k)), RED, 2)


# ---------------------------------------------------------------- reaktör kesiti (çubuklar)
def s_core(t, mode):
    img = np.zeros((CH, CW, 3), np.uint8)
    vgrad(img, [(30, 26, 40), (20, 16, 28)], 0, 232)
    heat = 0.25
    if mode == 'rods':
        heat = 0.35
    elif mode == 'boost':
        heat = 0.35 + 0.65 * ss(ease(t - BOOST, LID - BOOST - 0.4))
    x0, x1, y0, y1 = 18, 162, 92, 186
    cv2.rectangle(img, (x0 - 6, y0 - 6), (x1 + 6, y1 + 6), GREYD, -1); cv2.rectangle(img, (x0 - 6, y0 - 6), (x1 + 6, y1 + 6), OUT, 1)
    core_col = np.array([90, 30, 20]) * (1 - heat) + np.array([255, 200, 120]) * heat
    cv2.rectangle(img, (x0, y0), (x1, y1), tuple(int(c) for c in core_col * 0.6), -1)
    for k in range(13):                                                          # yakıt kanalları
        cx = x0 + 6 + k * 11
        c = core_col * (0.8 + 0.2 * math.sin(t * 9 + k))
        cv2.line(img, (cx, y0 + 2), (cx, y1 - 2), tuple(int(min(255, v)) for v in c), 3)
    glow(img, 90, 150, 90, tuple(int(v) for v in core_col), 0.25 + 0.45 * heat)
    if mode == 'rods':                                                           # çubuklar yukarı çekiliyor (çoğu dışarıda)
        lift = ss(ease(t - RODS, 1.2))
        for k in range(6):
            rx = x0 + 12 + k * 24
            ins = 0.15 if k != 2 else 0.6
            top = int(y0 - 70 + (110 * ins) * (1 - lift) + 10 * (1 - lift))
            rod(img, rx, top)
        press_text(img, "FREN", 90, 20, 8, CREAM)
        press_text(img, "ÇUBUKLARI", 90, 32, 8, CREAM)
        for k in range(3):                                                       # yukarı oklar
            ax = 40 + k * 50; ay = 66 - int(6 * ((t * 2 + k * 0.3) % 1))
            cv2.fillPoly(img, [np.array([(ax - 5, ay + 4), (ax + 5, ay + 4), (ax, ay - 3)])], GOLD)
    else:                                                                        # çubuklar iniyor, grafit uç ateşi büyütüyor
        d = ss(ease(t - BOOST, 2.6))
        for k in range(6):
            rx = x0 + 12 + k * 24
            rod(img, rx, int(y0 - 70 + 50 * d))
        for k in range(6):
            rx = x0 + 12 + k * 24; ty = int(y0 - 70 + 50 * d) + 64
            glow(img, rx, ty, 14, (255, 230, 160), 0.5 * d)
        bar = int(150 * heat)                                                    # güç çubuğu
        cv2.rectangle(img, (14, 206), (166, 216), GREYD, -1)
        cv2.rectangle(img, (16, 208), (16 + bar, 214), RED if heat > 0.6 else GOLD, -1)
        press_text(img, "GÜÇ", 20, 198, 8, CREAM)
        if t >= SURGE and int(t * 6) % 2:
            press_text(img, "TEHLİKE!", 90, 60, 10, RED)
        if heat > 0.8 and int(t * 10) % 2:
            flash(img, (255, 230, 200), 0.15)
        dx = int(2 * heat * math.sin(t * 60)); img = np.roll(img, dx, axis=1) if dx else img
    return img


def rod(img, x, top):
    cv2.rectangle(img, (x - 3, top), (x + 3, top + 56), (60, 64, 76), -1)
    cv2.rectangle(img, (x - 3, top + 56), (x + 3, top + 66), (170, 170, 176), -1)  # grafit uç
    cv2.rectangle(img, (x - 3, top), (x + 3, top + 66), OUT, 1)
    cv2.line(img, (x - 2, top + 1), (x - 2, top + 54), GREYD, 1)


# ---------------------------------------------------------------- dış görünüş + patlama
def plant(img, t, boom=-1.0, beam=0.0):
    vgrad(img, NIGHT, 0, 200); stars(img, t, 150)
    cv2.rectangle(img, (0, 200), (CW, 232), (24, 22, 34), -1)
    cv2.rectangle(img, (0, 232), (CW, CH), DARK, -1)
    for k in range(6):                                                           # baca: kırmızı-beyaz
        cv2.rectangle(img, (128, 40 + k * 22), (138, 62 + k * 22), RED if k % 2 == 0 else COAT, -1)
    cv2.rectangle(img, (128, 40), (138, 172), OUT, 1)
    cv2.rectangle(img, (20, 120), (160, 200), (120, 124, 130), -1)               # 4. ünite binası
    cv2.rectangle(img, (110, 120), (160, 200), (90, 94, 104), -1)
    cv2.rectangle(img, (44, 96), (104, 120), (130, 134, 140), -1)
    cv2.rectangle(img, (20, 120), (160, 200), OUT, 1); cv2.rectangle(img, (44, 96), (104, 120), OUT, 1)
    for k in range(10):
        ok(img, 28 + k * 13, 150, (255, 214, 60) if (k + int(t)) % 4 else (60, 64, 76))
        ok(img, 28 + k * 13, 176, (255, 214, 60) if (k * 3) % 5 else (60, 64, 76))
    press_text(img, "4", 74, 108, 8, OUT)
    if boom >= 0:
        u = boom
        rng = np.random.default_rng(11)
        g = ss(ease(u, 0.7))
        cv2.fillPoly(img, [np.array([(40, 121), (52, 104), (60, 112), (70, 96), (82, 110), (94, 100), (108, 121)])], OUT)  # yırtılan çatı
        blobs = []                                                              # ateş topu + yükselen sütun (pürüzlü, noktalı)
        for i in range(46):
            a = rng.uniform(0, 6.28); d = rng.uniform(0, 1) ** 0.6
            rise = rng.uniform(0, 1)
            bx = 74 + math.cos(a) * d * 34 * g * (1 - 0.4 * rise)
            by = 104 - rise * 70 * g + math.sin(a) * d * 22 * g - 6 * u
            blobs.append((bx, by, (4 + 9 * (1 - d)) * (0.4 + g), d))
        layers = [(1.25, (60, 52, 66)), (1.0, RD), (0.8, FIRE), (0.55, FIRE2), (0.3, CREAM)]
        for k, (sc, col) in enumerate(layers):
            tmp = img.copy()
            for bx, by, r, d in blobs:
                if k >= 3 and d > 0.75:
                    continue
                cv2.circle(tmp, (int(bx), int(by)), max(1, int(r * sc)), col, -1)
            m = (tmp != img).any(-1)
            if k in (0, 2):
                m &= (BAY < 0.85)
            img[m] = tmp[m]
        glow(img, 74, 90, 110, (255, 160, 90), 0.45 * (1 - 0.4 * ease(u - 1.5, 2)))
        for fx in (40, 58, 96, 106):                                            # binada yangın
            h = 6 + 4 * math.sin(t * 13 + fx)
            cv2.fillPoly(img, [np.array([(fx - 4, 121), (fx + 4, 121), (fx, int(121 - h))])], FIRE)
            ok(img, fx, int(121 - h * 0.4), FIRE2)
        lx, ly = 74 + int(6 * u), int(92 - 90 * ss(ease(u, 1.2)))                # 1.000 tonluk kapak havada dönüyor
        ang = u * 220
        box = cv2.boxPoints(((lx, ly), (36, 6), ang)).astype(np.int32)
        cv2.fillPoly(img, [box], GREYL); cv2.polylines(img, [box], True, OUT, 1)
        for i in range(40):                                                      # moloz
            a = rng.uniform(-3.0, -0.1); v = rng.uniform(40, 110)
            px = 74 + math.cos(a) * v * u; py = 100 + math.sin(a) * v * u + 60 * u * u
            ok(img, int(px), int(py), FIRE2 if i % 3 else GREYL)
            ok(img, int(px) + 1, int(py), FIRE if i % 2 else OUT)
        if u < 0.15:
            flash(img, CREAM, 0.7 * (1 - u / 0.15))
    if beam > 0:                                                                 # mavi ışık sütunu
        w = int(4 + 4 * beam)
        tmp = img.copy(); cv2.rectangle(tmp, (74 - w, 0), (74 + w, 100), BEAM2, -1); cv2.rectangle(tmp, (74 - w // 2, 0), (74 + w // 2, 100), BEAM, -1)
        m = (BAY < 0.4 + 0.5 * beam); img[m] = tmp[m]
        glow(img, 74, 60, 50, BEAM, 0.35 * beam)


def s_boom(t, mode):
    img = np.zeros((CH, CW, 3), np.uint8)
    if mode == 'hook':
        plant(img, t, boom=t - BOOM0)
        img = zoom(img, 80, 130, 1.25 - 0.15 * ss(ease(t - BOOM0, 1.2)))
        dx = shake(t, BOOM0, 0.8, 5); img = np.roll(img, dx, axis=1) if dx else img
    elif mode == 'rew':                                                          # geri sarma: patlama tersine
        u = t - REW
        plant(img, t, boom=max(0.0, 1.0 - u * 2.5))
        g = img.mean(-1, keepdims=True); img = (img * 0.4 + g * 0.6).astype(np.uint8)
        rng = np.random.default_rng(int(t * 30))
        for _ in range(5):
            y = int(rng.uniform(0, 232)); img[y:y + 2] = np.roll(img[y:y + 2], int(rng.uniform(-12, 12)), axis=1)
        for k in range(2):                                                       # ◄◄
            x = 150 + k * 12
            cv2.fillPoly(img, [np.array([(x, 20), (x + 11, 12), (x + 11, 28)])], TW)
    elif mode == 'lid':
        plant(img, t, boom=t - LID)
        dx = shake(t, LID, 0.8, 5); img = np.roll(img, dx, axis=1) if dx else img
    elif mode == 'blue':
        plant(img, t, boom=1.6 + (t - BLUE) * 0.2, beam=ss(ease(t - BLUE, 0.8)))
        img = zoom(img, 80, 120, 1.0 + 0.08 * ss(ease(t - BLUE, 2)))
    return img


# ---------------------------------------------------------------- harita: bulut Türkiye'ye
def s_map(t):
    img = np.zeros((CH, CW, 3), np.uint8)
    u = t - CLOUD
    img[:232] = (84, 110, 70)                                                    # kara
    sea_poly = np.array([(14, 120), (40, 100), (90, 96), (140, 92), (170, 104), (172, 140), (150, 158), (100, 160),
                         (50, 156), (20, 146)])
    cv2.fillPoly(img, [sea_poly], (30, 78, 118)); cv2.polylines(img, [sea_poly], True, (120, 180, 210), 1)
    for k in range(6):
        y = 110 + k * 8
        cv2.line(img, (40 + (k * 13 + int(t * 6)) % 90, y), (48 + (k * 13 + int(t * 6)) % 90, y), (60, 120, 160), 1)
    m = (BAY < 0.2); img[:232][m[:232]] = (np.array((84, 110, 70)) * 0.8).astype(np.uint8)
    cv2.fillPoly(img, [sea_poly], (30, 78, 118))
    cx, cy = 70, 40                                                              # Çernobil + radyasyon işareti
    cv2.circle(img, (cx, cy), 9, GOLD, -1)
    for a in (90, 210, 330):
        cv2.ellipse(img, (cx, cy), (8, 8), 0, a - 30, a + 30, OUT, -1)
    cv2.circle(img, (cx, cy), 2, OUT, -1)
    p = ss(ease(u, 2.2))                                                         # bulut güneye kayıyor
    bx, by = int(cx + 30 * p), int(cy + 12 + 130 * p)
    tmp = img.copy()
    for k in range(8):
        r = 16 + 3 * (k % 3) + int(10 * p)
        cv2.circle(tmp, (bx - 30 + k * 9, by + int(6 * math.sin(k * 1.7 + t * 2))), r, RAD, -1)
    mm = (tmp != img).any(-1) & (BAY < 0.75); img[mm] = tmp[mm]
    mm2 = (tmp != img).any(-1) & (BAY < 0.25); img[mm2] = RADD
    press_text(img, "ÇERNOBİL", cx, cy - 20, 8, CREAM)
    press_text(img, "KARADENİZ", 94, 138, 6, (120, 180, 210))
    press_text(img, "TÜRKİYE", 90, 206, 10, CREAM)
    cv2.rectangle(img, (0, 232), (CW, CH), DARK, -1)
    if u < 0.15:
        flash(img, CREAM, 0.6 * (1 - u / 0.15))
    return img


# ---------------------------------------------------------------- çay bahçesi
def s_tea(t):
    img = np.zeros((CH, CW, 3), np.uint8)
    vgrad(img, [(150, 150, 120), (176, 170, 130), (190, 184, 140)], 0, 120)
    for j in range(5):                                                           # teraslı yamaçlar
        y = 100 + j * 24
        col = TEAL if j % 2 else TEA
        pts = [(0, y + 10)] + [(x, int(y + 6 * math.sin(x / 26 + j))) for x in range(0, CW + 1, 6)] + [(CW, CH), (0, CH)]
        cv2.fillPoly(img, [np.array(pts)], col)
        for x in range(4, CW, 10):
            yy = int(y + 6 * math.sin(x / 26 + j))
            cv2.ellipse(img, (x, yy + 2), (6, 4), 0, 180, 360, TEAD if j % 2 == 0 else TEA, -1)
    figure(img, 120, 176, 44, (190, 60, 70), None)                               # çay toplayan kadın + sepet
    cv2.rectangle(img, (128, 150), (140, 166), BROWN, -1); cv2.rectangle(img, (128, 150), (140, 166), OUT, 1)
    cv2.circle(img, (120, 136), 7, (230, 200, 90), -1)                            # yemeni
    rng = np.random.default_rng(int(t * 12))                                     # sarımsı yağmur
    for _ in range(60):
        x = int(rng.uniform(0, CW)); y = int(rng.uniform(0, 232))
        cv2.line(img, (x, y), (x - 1, y + 4), RAD, 1)
    tmp = img.copy()
    for k in range(9):
        cv2.circle(tmp, (k * 22, 14 + int(5 * math.sin(k + t))), 20, RADD, -1)
    mm = (BAY < 0.6); img[:40][mm[:40]] = tmp[:40][mm[:40]]
    cv2.rectangle(img, (0, 232), (CW, CH), DARK, -1)
    return img


# ---------------------------------------------------------------- 1986 televizyonu: bakan çay içiyor
def tea_glass(img, x, y, s=1.0):
    pts = np.array([(-5, 0), (5, 0), (3, 7), (5, 14), (-5, 14), (-3, 7)], float) * s
    cv2.fillPoly(img, [(pts + (x, y)).astype(np.int32)], (180, 40, 20))
    cv2.polylines(img, [(pts + (x, y)).astype(np.int32)], True, CREAM, 1)
    cv2.ellipse(img, (x, int(y + 16 * s)), (int(8 * s), int(2 * s)), 0, 0, 360, GREYL, -1)


def s_tv(t):
    img = np.zeros((CH, CW, 3), np.uint8)
    vgrad(img, [(70, 52, 60), (50, 38, 44)], 0, 232)
    for x in range(0, CW, 14):
        cv2.line(img, (x, 0), (x, 232), (62, 46, 52), 1)
    cv2.rectangle(img, (14, 56), (166, 196), BROWND, -1); cv2.rectangle(img, (14, 56), (166, 196), OUT, 1)   # ahşap TV
    cv2.rectangle(img, (22, 64), (140, 172), (20, 20, 24), -1)
    sx0, sy0, sx1, sy1 = 26, 68, 136, 168
    scr = np.zeros((sy1 - sy0, sx1 - sx0, 3), np.uint8); scr[:] = (60, 90, 140)
    cv2.rectangle(scr, (0, 70), (110, 100), (110, 70, 50), -1)                   # masa
    u = t - TV
    sip = ss(ease(u - 0.6, 0.4)) * (1 - ss(ease(u - 1.6, 0.4)))
    tmp = np.zeros((CH, CW, 3), np.uint8); tmp[:] = (60, 90, 140)
    portrait(tmp, 90, 70, (40, 44, 60), None, hair=(90, 90, 96), must='short', mouth=t >= QUOTE and int(t * 8) % 2 == 0)
    cv2.line(tmp, (84, 112), (90, 124), TW, 2); cv2.line(tmp, (96, 112), (90, 124), TW, 2)
    cv2.line(tmp, (90, 118), (90, 140), RD, 3)                                    # kravat
    gx, gy = int(118 - 22 * sip), int(124 - 34 * sip)
    cv2.line(tmp, (112, 140), (gx, gy + 10), (40, 44, 60), 7); cv2.circle(tmp, (gx, gy + 10), 4, SKIN, -1)
    tea_glass(tmp, gx, gy - 4, 1.0)
    scr[:] = cv2.resize(tmp[40:140, 40:150], (sx1 - sx0, sy1 - sy0), interpolation=cv2.INTER_NEAREST)
    scr[1::3] = (scr[1::3] * 0.75).astype(np.uint8)                              # tarama çizgileri
    img[sy0:sy1, sx0:sx1] = scr
    for k in range(2):
        cv2.circle(img, (154, 86 + k * 22), 6, GREY, -1); cv2.circle(img, (154, 86 + k * 22), 6, OUT, 1)
    cv2.rectangle(img, (146, 150), (162, 188), (60, 40, 30), -1)
    for k in range(5):
        cv2.line(img, (148, 154 + k * 6), (160, 154 + k * 6), BROWN, 1)
    cv2.line(img, (60, 56), (40, 24), GREYD, 1); cv2.line(img, (110, 56), (130, 22), GREYD, 1)   # anten
    glow(img, 81, 118, 70, (120, 160, 220), 0.25)
    cv2.rectangle(img, (0, 196), (CW, 232), (90, 60, 44), -1)
    cv2.rectangle(img, (0, 232), (CW, CH), DARK, -1)
    press_text(img, "1986", 36, 186, 8, CREAM)
    return zoom(img, 82, 120, 1.0 + 0.1 * ss(ease(u, 3.0)))


# ---------------------------------------------------------------- çay gömülüyor
def s_bury(t):
    img = np.zeros((CH, CW, 3), np.uint8)
    vgrad(img, [(70, 60, 80), (110, 90, 100), (150, 120, 110)], 0, 140)
    cv2.rectangle(img, (0, 140), (CW, 232), BROWN, -1)
    cv2.ellipse(img, (96, 182), (64, 26), 0, 0, 360, BROWND, -1)                 # çukur
    cv2.ellipse(img, (96, 182), (64, 26), 0, 0, 360, OUT, 1)
    u = t - BURY
    for k in range(14):                                                          # çuvallar
        x = 50 + (k * 23) % 90; y = 172 + (k * 11) % 20
        cv2.rectangle(img, (x - 7, y - 5), (x + 7, y + 5), (222, 214, 198), -1); cv2.rectangle(img, (x - 7, y - 5), (x + 7, y + 5), OUT, 1)
        ok(img, x, y, TEA)
    press_text(img, "ÇAY", 96, 160, 8, CREAM)
    bx = int(186 - 50 * ss(ease(u, 1.5)))                                        # iş makinesi toprağı itiyor
    cv2.fillPoly(img, [np.array([(bx - 40, 176), (bx - 34, 146), (bx - 34, 176)])], (176, 166, 150))
    cv2.rectangle(img, (bx - 34, 140), (bx + 10, 176), GOLD, -1); cv2.rectangle(img, (bx - 20, 120), (bx + 4, 140), GOLD, -1)
    cv2.rectangle(img, (bx - 16, 124), (bx, 136), (60, 90, 140), -1)
    cv2.rectangle(img, (bx - 36, 176), (bx + 12, 188), (40, 40, 44), -1)
    for k in range(4):
        cv2.circle(img, (bx - 30 + k * 13, 182), 4, GREYD, -1)
    cv2.rectangle(img, (bx - 34, 140), (bx + 10, 176), OUT, 1)
    dirt = ss(ease(u, 1.8))
    cv2.ellipse(img, (bx - 46, 176), (int(4 + 22 * dirt), int(4 + 8 * dirt)), 0, 180, 360, BROWND, -1)
    cv2.rectangle(img, (0, 232), (CW, CH), DARK, -1)
    return img


# ---------------------------------------------------------------- son kart
def s_end(t):
    img = np.zeros((CH, CW, 3), np.uint8)
    control_room(img, t, off=0.85)
    operator(img, t)
    desk(img, t, reach=0.7)
    img = (img * 0.55).astype(np.uint8)
    tea_glass(img, 40, 172, 1.4)
    return zoom(img, 100, 150, 1.12)


def frame_at(t):
    P.t_glob[0] = t
    if t < BOOM0:
        img = s_room(t, 'hook')
    elif t < REW:
        img = s_boom(t, 'hook')
    elif t < TEST:
        img = s_boom(t, 'rew')
    elif t < SAFE:
        img = s_room(t, 'test')
    elif t < RODS:
        img = s_room(t, 'safe')
    elif t < T10:
        img = s_core(t, 'rods')
    elif t < ORDER:
        img = s_room(t, 'tense')
    elif t < BOOST:
        img = s_room(t, 'order')
    elif t < LID:
        img = s_core(t, 'boost')
    elif t < BLUE:
        img = s_boom(t, 'lid')
    elif t < CLOUD:
        img = s_boom(t, 'blue')
    elif t < TEAF:
        img = s_map(t)
    elif t < TV:
        img = s_tea(t)
    elif t < BURY:
        img = s_tv(t)
    elif t < END:
        img = s_bury(t)
    else:
        img = s_end(t)
    if CLOUD - 0.25 <= t < CLOUD or ORDER - 0.2 <= t < ORDER:                    # vuruş öncesi kısa karartma (16. sn ve bulut)
        img = (img * 0.15).astype(np.uint8)
    img = pal8(img)
    fr = np.ascontiguousarray(cv2.resize(img, (1080, 1920), interpolation=cv2.INTER_NEAREST))
    if t > END - 0.3:
        k = min(1.0, (t - END + 0.3) / 0.6); yy = np.arange(1920)[:, None, None]
        fr[:] = (fr * (1 - 0.55 * k * np.clip((yy - 1150) / 300, 0, 1))).astype(np.uint8)
    for a, b, lines in BIG:
        if a <= t < b:
            big_text(fr, lines, t, a)
    captions(fr, t, CAPS + [(-1.0, DUR + 1, head_text(t), HEAD_Y)])
    signature(fr, t, SIG_T)
    return fr


if TIKTOK:
    _MAP = {CY1: 1170, 1312: 1100, 1398: 1186}
    CAPS[:] = [(a, b, txt, _MAP.get(y, y)) for a, b, txt, y in CAPS]
