"""EŞİK – Tarihin En -1000 AURA Anları #1 (Aura serisinin tersi: komik, utanç verici anlar). 8-bit, seslendirmesiz.
Şarkı: Aura Farming 1:14.5 (kullanıcı uygulamadan ekler). Bölüm 1 kuralları: yıl + kurulum → ters köşe (1. sn) → sonuç; kısa yazılar.
Dörtlü: Emu Savaşı (gerçek) / Napolyon ve tavşanlar (anı, "anlatılır ki") / Karánsebeş (efsane, "anlatılır ki") / Maginot Hattı (gerçek).
Türk tarihinden kimse bu seriye konmaz."""
import math, sys, importlib.util
import numpy as np, cv2
sys.path.insert(0, '/home/user/Ismailguler0/.claude/skills/sekiz-bit-aksam-video/scripts')
_sp = importlib.util.spec_from_file_location('aura2m', '/home/user/esik-araclar/aura/aura2.py')
B = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(B)
A = B.A
from pix8 import signature, captions
from ymotor import CW, CH, BAY, pal8, glow, press_text, vgrad, flash, shake
new, stars, figure, beat = A.new, A.stars, A.figure, A.beat

DUR, FPS, SIG_T = 41.5, 30, 39.3
EMU, TWIST, DROP, JAM, RETREAT = 0.0, 1.0, 3.99, 6.18, 8.35
NAP, RELEASE, NOTRUN, ATTACK, FLEE = 10.53, 12.7, 14.88, 15.95, 17.06
KAR, DRINK, SHOUT, CHAOS, NOTURK, K_ST = 19.23, 21.41, 22.4, 25.0, 27.4, 28.5
MAG, BUILD, AROUND, FALL, END = 30.12, 32.3, 34.47, 36.65, 38.8
MUSIC = dict(style='yok')
CY1, CY2 = A.CY1, A.CY2
CAPS = [(0.0, END, "Tarihin En [-1000 Aura] Anları #1", 230),
        (0.0, TWIST, "[1932]. Avustralya ordusu...", CY1),
        (TWIST, DROP, "...[kuşlara] savaş açıyor!", CY1),
        (DROP, JAM, "Makineli tüfekle [binlerce] mermi", CY1),
        (JAM, RETREAT, "Emular [hepsinden] kaçıyor", CY1),
        (RETREAT, NAP, "Ordu [kuşlara] yeniliyor", CY1),
        (NAP, RELEASE, "[1807]. Napolyon [tavşan avı] istiyor", CY1),
        (RELEASE, NOTRUN, "Yüzlerce tavşan [salınıyor]...", CY1),
        (NOTRUN, ATTACK, "Anlatılır ki tavşanlar [kaçmadı]...", CY1),
        (ATTACK, FLEE, "...[Napolyon'a] saldırdı!", CY1),
        (FLEE, KAR, "İmparator [arabasına] kaçıyor", CY1),
        (KAR, DRINK, "[1788]. Avusturya ordusu [gece] yürüyor", CY1),
        (DRINK, SHOUT, "Askerler [içki] buluyor...", CY1),
        (SHOUT, CHAOS, "Biri bağırıyor: \"[Türkler geliyor!]\"", CY1),
        (CHAOS, NOTURK, "Anlatılır ki ordu [kendi kendine] savaştı", CY1),
        (NOTURK, MAG, "Ortada [tek bir Türk] yoktu", CY1),
        (MAG, BUILD, "[1930'lar]. Fransa dev bir [duvar] örüyor", CY1),
        (BUILD, AROUND, "Yıllarca, [milyarlarca] frank...", CY1),
        (AROUND, FALL, "Almanlar [etrafından] dolaşıyor!", CY1),
        (FALL, END, "Fransa [6 haftada] düşüyor", CY1),
        (END + 0.3, DUR, "Sence en çok [aura] kaybeden hangisi?", 1312),
        (END + 0.7, DUR, "[1-2-3-4] yorumlara yaz", 1398)]
SFX = [(0.0, 'whoosh'), (TWIST, 'boom'), (TWIST + 0.05, 'glare'), (DROP, 'boom'), (DROP + 0.1, 'crash'), (JAM, 'whoosh'), (RETREAT, 'farboom'), (RETREAT + 0.05, 'crash'),
       (NAP, 'whoosh'), (NAP + 0.2, 'wind'), (RELEASE, 'flutter'), (NOTRUN, 'wind'), (ATTACK, 'boom'), (ATTACK + 0.05, 'crash'), (FLEE, 'farboom'), (FLEE + 0.05, 'crash'),
       (KAR, 'whoosh'), (KAR + 0.2, 'wind'), (DRINK, 'bell'), (SHOUT, 'glare'), (CHAOS, 'boom'), (CHAOS + 0.2, 'crash'), (NOTURK, 'boom'), (K_ST, 'crash'),
       (MAG, 'whoosh'), (BUILD, 'rumble'), (AROUND, 'boom'), (AROUND + 0.1, 'rumble'), (FALL, 'farboom'), (FALL + 0.05, 'crash'),
       (END, 'whoosh'), (SIG_T + 0.05, 'chime')]

SKIN, GOLD, CREAM, RED, OUT = A.SKIN, A.GOLD, A.CREAM, A.RED, A.OUT
NIGHT = A.NIGHT
WHITE = (246, 242, 232)
BAD = (226, 52, 44)


def minus_stamp(img, t, t0):
    """Kırmızı '-1000 AURA' damgası + ekran çatlağı + kısa kırmızı flaş."""
    u = t - t0
    if u < 0:
        return img
    if u < 0.15:
        flash(img, BAD, 0.45 * (1 - u / 0.15))
    rng = np.random.default_rng(7)
    cx, cy = 90, 150
    for k in range(9):                                                                    # çatlak
        a = k / 9 * 6.28 + rng.uniform(-0.3, 0.3); x, y = cx, cy
        L = min(1.0, u / 0.12) * rng.uniform(60, 130)
        for s in range(6):
            nx = int(x + math.cos(a) * L / 6 + rng.uniform(-5, 5)); ny = int(y + math.sin(a) * L / 6 + rng.uniform(-5, 5))
            cv2.line(img, (x, y), (nx, ny), (240, 240, 250), 1); x, y = nx, ny
    y = int(76 - (24 * (1 - u / 0.18) ** 2 if u < 0.18 else 0))
    glow(img, 90, y, 70, BAD, 0.3)
    press_text(img, "AURA -1000", 90 + shake(t, t0, 0.35, 4), y, 16, BAD)
    return np.roll(img, shake(t, t0, 0.35, 5), 1)


def Z(img, cx=100, cy=206, z=1.7):
    """Sahneyi yakınlaştır (küçük figürler büyük görünsün)."""
    cw, ch = int(CW / z), int(CH / z)
    x0 = int(min(max(0, cx - cw // 2), CW - cw)); y0 = int(min(max(0, cy - ch // 2), CH - ch))
    return cv2.resize(img[y0:y0 + ch, x0:x0 + cw], (CW, CH), interpolation=cv2.INTER_NEAREST)


def qmark(img, x, y, t, col=WHITE):
    press_text(img, "?", x, y + int(2 * math.sin(t * 8 + x)), 10, col)


# ================================================================= MEME YÜZLERİ (yakın plan, komik ifade)
def meme_bg(img, col, t, dim=0.45):
    img[:] = (img * dim).astype(np.uint8)
    for j in range(18):
        a = j / 18 * 6.28 + t * 0.7; r0, r1 = 62, 86 + 8 * math.sin(t * 6 + j)
        cv2.line(img, (int(90 + math.cos(a) * r0), int(140 + math.sin(a) * r0)), (int(90 + math.cos(a) * r1), int(140 + math.sin(a) * r1)), col, 2)


def zoom_in(img, u, cx, cy, z=3.0):
    """Anlık yaklaşma: ilk 0.12 sn'de 1x -> z."""
    zz = z if u > 0.12 else 1.0 + (z - 1.0) * (u / 0.12)
    return Z(img, cx, cy, zz)


def sunglasses(img, x, y, u, w=24):
    e = min(1.0, max(0.0, (u - 0.25) / 0.35)); gy = int(y - 130 * (1 - e) ** 2)
    cv2.rectangle(img, (x - w - 8, gy - 3), (x + w + 8, gy), (10, 8, 12), -1)
    for sx in (-1, 1):
        cv2.rectangle(img, (x + sx * (w // 2 + 4) - 12, gy - 3), (x + sx * (w // 2 + 4) + 12, gy + 9), (10, 8, 12), -1)
        cv2.rectangle(img, (x + sx * (w // 2 + 4) - 9, gy + 1), (x + sx * (w // 2 + 4) - 6, gy + 3), WHITE, -1)


def face_emu(img, t, u):
    """Kendini beğenmiş emu + inen 'deal with it' gözlüğü."""
    meme_bg(img, GOLD, t)
    NECK, NECKD, FEA, FEAD = (90, 110, 150), (60, 80, 120), (96, 74, 62), (64, 48, 40)
    cv2.fillPoly(img, [np.array([(70, CH), (78, 190), (102, 190), (116, CH)])], NECK)                       # uzun boyun
    cv2.fillPoly(img, [np.array([(96, 190), (102, 190), (116, CH), (104, CH)])], NECKD)
    for k in range(10):
        cv2.line(img, (60 + k * 7, 236 + (k % 3) * 8), (66 + k * 7, CH), FEA, 3)                              # gövde tüyleri
    cv2.ellipse(img, (90, 150), (40, 44), 0, 0, 360, FEA, -1)                                                # kafa: tüylü
    for k in range(14):
        a = k / 14 * 6.28; cv2.line(img, (int(90 + math.cos(a) * 36), int(150 + math.sin(a) * 40)), (int(90 + math.cos(a) * 46), int(150 + math.sin(a) * 50)), FEAD, 2)
    cv2.ellipse(img, (92, 150), (28, 30), 0, 0, 360, NECK, -1)                                               # mavi yüz derisi
    cv2.fillPoly(img, [np.array([(110, 158), (150, 164), (146, 172), (110, 172)])], (70, 60, 50))           # gaga
    cv2.line(img, (112, 166), (146, 168), (40, 34, 30), 1)
    cv2.line(img, (138, 168), (146, 162), (40, 34, 30), 2)                                                   # gaga ucunda sırıtış
    cv2.ellipse(img, (84, 142), (9, 6), 0, 0, 360, (230, 120, 40), -1); cv2.line(img, (74, 139), (94, 139), NECKD, 3)   # yarı kapalı turuncu göz
    img[143, 86] = (10, 8, 12)
    sunglasses(img, 88, 142, u, 22)


def face_cry(img, t, u):
    """Ağlayan Avustralyalı asker: yamuk kaşlar, dev ıslak gözler, gözyaşı şelalesi."""
    meme_bg(img, (80, 140, 220), t)
    SK, SKD = (236, 188, 150), (200, 140, 104)
    cv2.fillPoly(img, [np.array([(30, CH), (40, 230), (140, 230), (150, CH)])], (150, 130, 80))             # üniforma
    cv2.ellipse(img, (90, 150), (40, 48), 0, 0, 360, SK, -1)
    cv2.ellipse(img, (100, 152), (28, 44), 0, -70, 90, SKD, -1)
    cv2.ellipse(img, (90, 108), (66, 12), 0, 0, 360, (110, 96, 60), -1)                                      # kabalak şapka (bir yanı katlı)
    cv2.ellipse(img, (90, 100), (38, 22), 0, 180, 360, (130, 114, 70), -1)
    cv2.fillPoly(img, [np.array([(130, 108), (156, 84), (150, 110)])], (110, 96, 60))
    for sx in (-1, 1):
        cv2.line(img, (90 + sx * 30, 130), (90 + sx * 8, 122), (60, 40, 30), 4)                             # içe kalkık üzgün kaşlar
        ex = 90 + sx * 17
        cv2.ellipse(img, (ex, 144), (12, 13), 0, 0, 360, WHITE, -1)
        w = int(2 * math.sin(t * 20 + sx))
        cv2.circle(img, (ex + w, 147), 6, (40, 30, 30), -1); cv2.circle(img, (ex + w - 2, 144), 2, WHITE, -1)
        cv2.ellipse(img, (ex, 156), (12, 4), 0, 0, 180, (120, 180, 230), 2)                                  # dolmuş göz
        for k in range(3):                                                                                   # gözyaşı akıntısı
            ty = int(160 + ((t * 120 + k * 30) % 90))
            cv2.line(img, (ex + sx * 6, 158), (ex + sx * (8 + k * 2), ty), (120, 180, 240), 3)
    cv2.ellipse(img, (90, 182), (14, 8), 0, 180, 360, (110, 50, 50), -1)                                     # titreyen ters gülüş
    cv2.ellipse(img, (90, 184), (10, 3), 0, 180, 360, (60, 30, 30), -1)


def face_scream(img, t, u):
    """Dehşet içinde Napolyon: dev bikorn şapka, fırlamış gözler, çığlık; şapkada tavşanlar."""
    meme_bg(img, BAD, t, 0.4)
    SK = (240, 214, 196)
    cv2.fillPoly(img, [np.array([(28, CH), (40, 226), (140, 226), (152, CH)])], (110, 106, 118))
    cv2.line(img, (90, 226), (90, CH), GOLD, 2)
    cv2.ellipse(img, (90, 152), (38, 48), 0, 0, 360, SK, -1)
    cv2.fillPoly(img, [np.array([(18, 114), (162, 114), (130, 76), (50, 76)])], (24, 20, 26))                # bikorn şapka
    cv2.ellipse(img, (90, 82), (40, 14), 0, 180, 360, (24, 20, 26), -1)
    cv2.circle(img, (60, 100), 5, (40, 70, 140), -1); cv2.circle(img, (60, 100), 2, RED, -1)
    for k, rx in enumerate((70, 112)):                                                                       # şapkada tavşanlar
        ry = 70 - int(3 * abs(math.sin(t * 12 + k)))
        cv2.ellipse(img, (rx, ry), (10, 7), 0, 0, 360, (210, 200, 190), -1); cv2.circle(img, (rx + 7, ry - 6), 5, (210, 200, 190), -1)
        cv2.line(img, (rx + 6, ry - 10), (rx + 4, ry - 22), (210, 200, 190), 2); cv2.line(img, (rx + 9, ry - 10), (rx + 11, ry - 22), (210, 200, 190), 2)
        img[ry - 7, rx + 9] = (10, 8, 12)
    for sx in (-1, 1):
        cv2.circle(img, (90 + sx * 16, 140), 13, WHITE, -1); cv2.circle(img, (90 + sx * 16, 140), 3, (10, 8, 12), -1)   # fırlamış gözler
        cv2.line(img, (90 + sx * 30, 120), (90 + sx * 6, 116), (60, 50, 50), 3)                              # havaya kalkmış kaşlar
    cv2.ellipse(img, (90, 180), (14, 20), 0, 0, 360, (60, 20, 24), -1)                                       # çığlık
    cv2.ellipse(img, (90, 192), (8, 6), 0, 0, 360, (200, 80, 90), -1)
    for k in range(4):
        cv2.line(img, (40 - k * 6, 150 + k * 10), (26 - k * 6, 150 + k * 10), WHITE, 1)                       # titreme çizgileri
        cv2.line(img, (140 + k * 6, 150 + k * 10), (154 + k * 6, 150 + k * 10), WHITE, 1)


def face_confused(img, t, u):
    """Kafası karışmış Avusturya askeri: biri yukarı biri aşağı kaş, şaşı gözler, etrafta soru işaretleri ve sayılar."""
    meme_bg(img, (160, 160, 200), t)
    SK, SKD = (236, 188, 150), (200, 140, 104)
    cv2.fillPoly(img, [np.array([(28, CH), (40, 226), (140, 226), (152, CH)])], (230, 228, 220))
    cv2.line(img, (60, 236), (120, 236), RED, 3)
    cv2.ellipse(img, (90, 152), (38, 46), 0, 0, 360, SK, -1)
    cv2.ellipse(img, (100, 154), (26, 42), 0, -70, 90, SKD, -1)
    cv2.rectangle(img, (52, 92), (128, 112), (24, 20, 26), -1)                                               # siyah şapka
    cv2.rectangle(img, (46, 108), (134, 114), (24, 20, 26), -1)
    cv2.circle(img, (90, 100), 4, GOLD, -1)
    cv2.line(img, (60, 128), (82, 120), (60, 40, 30), 4)                                                     # sol kaş yukarı
    cv2.line(img, (98, 132), (120, 134), (60, 40, 30), 4)                                                    # sağ kaş düz
    for sx, (px, py) in ((-1, (-4, -3)), (1, (4, 3))):                                                       # şaşı gözler
        cv2.circle(img, (90 + sx * 17, 144), 10, WHITE, -1)
        cv2.circle(img, (90 + sx * 17 + px, 144 + py), 4, (10, 8, 12), -1)
    cv2.circle(img, (96, 182), 5, (110, 50, 50), -1)                                                         # küçük "o" ağız
    cv2.circle(img, (96, 182), 2, (60, 30, 30), -1)
    sym = ["?", "?", "!?", "1+1", "?", "x"]
    for k, sy in enumerate(sym):                                                                             # dönen semboller
        a = k / len(sym) * 6.28 + t * 1.5
        press_text(img, sy, int(90 + math.cos(a) * 66), int(150 + math.sin(a) * 70), 8, CREAM if k % 2 else GOLD)


def face_sideeye(img, t, u):
    """Fransız asker: önce kendinden emin, sonra gözler yana kayıyor, terliyor."""
    meme_bg(img, (120, 140, 200), t)
    SK, SKD = (236, 188, 150), (200, 140, 104)
    cv2.fillPoly(img, [np.array([(28, CH), (40, 226), (140, 226), (152, CH)])], (60, 80, 140))
    cv2.ellipse(img, (90, 152), (38, 46), 0, 0, 360, SK, -1)
    cv2.ellipse(img, (100, 154), (26, 42), 0, -70, 90, SKD, -1)
    cv2.rectangle(img, (56, 84), (124, 110), (60, 80, 140), -1)                                              # kepi
    cv2.rectangle(img, (56, 84), (124, 92), (190, 40, 50), -1)
    cv2.ellipse(img, (90, 112), (40, 6), 0, 0, 180, (30, 30, 40), -1)
    e = min(1.0, max(0.0, (u - 0.4) / 0.5))                                                                  # gözler yavaşça sağa kayar
    for sx in (-1, 1):
        cv2.ellipse(img, (90 + sx * 17, 144), (11, 6), 0, 0, 360, WHITE, -1)
        cv2.circle(img, (90 + sx * 17 + int(-2 + 9 * e), 144), 4, (10, 8, 12), -1)
        cv2.line(img, (90 + sx * 17 - 11, 137), (90 + sx * 17 + 11, 137 - int(2 * e)), (60, 40, 30), 3)
    cv2.line(img, (72, 172), (108, 172), (60, 40, 30), 4)                                                    # bıyık
    cv2.line(img, (82, 184), (100, 184), (110, 50, 50), 2)                                                   # gergin düz ağız
    if e > 0.3:                                                                                              # ter damlası
        dy = int((t * 40) % 30)
        cv2.ellipse(img, (128, 120 + dy), (4, 6), 0, 0, 360, (140, 200, 250), -1)
        cv2.ellipse(img, (60, 128 + (dy + 12) % 30), (3, 5), 0, 0, 360, (140, 200, 250), -1)


# ================================================================= 1) BÜYÜK EMU SAVAŞI (1932)
def outback(img, t):
    vgrad(img, [(120, 170, 210), (170, 200, 220), (240, 200, 150), (250, 170, 110)], 0, 180)
    cv2.circle(img, (150, 50), 12, (255, 240, 200), -1); glow(img, 150, 50, 34, (255, 230, 170), 0.3)
    cv2.fillPoly(img, [np.array([(0, 170), (60, 150), (120, 166), (CW, 148), (CW, 186), (0, 186)])], (190, 110, 70))
    img[184:] = (210, 150, 80)
    for y in range(190, CH, 7):                                                           # buğday tarlası
        for x in range((y * 3) % 9, CW, 9):
            cv2.line(img, (x, y), (x + 1, y - 4), (230, 190, 90), 1)
    rng = np.random.default_rng(3)
    for _ in range(6):
        bx = int(rng.uniform(0, CW)); by = int(rng.uniform(186, 200))
        cv2.circle(img, (bx, by), 3, (120, 130, 70), -1)


def emu(img, x, yb, t, ph, run=True, s=1.0):
    """Emu: koyu kahverengi tüylü gövde, uzun boyun, küçük kafa, uzun bacaklar."""
    body, dark = (90, 70, 60), (60, 46, 40)
    k = s
    st = int(4 * k * math.sin(t * 18 + ph)) if run else 0
    cv2.line(img, (x - int(3 * k), yb - int(14 * k)), (x - int(3 * k) - st, yb), (110, 100, 90), max(1, int(k)))
    cv2.line(img, (x + int(3 * k), yb - int(14 * k)), (x + int(3 * k) + st, yb), (110, 100, 90), max(1, int(k)))
    cv2.ellipse(img, (x, yb - int(18 * k)), (int(9 * k), int(7 * k)), 0, 0, 360, body, -1)
    cv2.ellipse(img, (x - int(2 * k), yb - int(16 * k)), (int(7 * k), int(4 * k)), 0, 0, 360, dark, -1)
    nb = int(2 * k * math.sin(t * 9 + ph))
    cv2.line(img, (x + int(6 * k), yb - int(22 * k)), (x + int(9 * k) + nb, yb - int(34 * k)), (70, 90, 120), max(1, int(2 * k)))
    cv2.circle(img, (x + int(10 * k) + nb, yb - int(35 * k)), max(1, int(2 * k)), dark, -1)
    img[max(0, yb - int(36 * k)), min(CW - 1, x + int(11 * k) + nb)] = (230, 120, 40)
    cv2.line(img, (x + int(11 * k) + nb, yb - int(35 * k)), (x + int(14 * k) + nb, yb - int(35 * k)), (60, 50, 40), 1)


def truck(img, x, y, t, firing=False, jam=False):
    cv2.rectangle(img, (x - 30, y - 14), (x + 18, y), (90, 100, 60), -1)                  # kasa
    cv2.rectangle(img, (x + 18, y - 22), (x + 34, y), (90, 100, 60), -1)                  # kabin
    cv2.rectangle(img, (x + 22, y - 19), (x + 31, y - 12), (150, 190, 210), -1)
    for wx in (x - 20, x + 24):
        cv2.circle(img, (wx, y + 2), 6, (30, 28, 30), -1); cv2.circle(img, (wx, y + 2), 2, (120, 120, 120), -1)
    figure(img, x - 10, y - 14, 24, (150, 130, 80), 'kabalak', arms='none', legs=(110, 96, 60))     # asker
    gx, gy = x - 4, y - 26
    cv2.line(img, (gx, gy), (gx - 26, gy - 4), (50, 50, 56), 3)                           # Lewis makineli tüfek
    cv2.rectangle(img, (gx - 8, gy - 6), (gx - 2, gy - 3), (40, 40, 44), -1)
    if firing and not jam and int(t * 16) % 2 == 0:
        cv2.circle(img, (gx - 28, gy - 4), 3, (255, 220, 120), -1); glow(img, gx - 28, gy - 4, 12, (255, 200, 120), 0.5)
    if jam:
        cv2.circle(img, (gx - 4, gy - 10), 3 + int(t * 10) % 3, (150, 150, 160), -1)      # tutukluk dumanı


def s_emu(t):
    if JAM + 0.8 <= t < RETREAT:
        img = np.zeros((CH, CW, 3), np.uint8); outback(img, t); face_emu(img, t, t - JAM - 0.8); return img
    if t >= RETREAT:
        img = np.zeros((CH, CW, 3), np.uint8); outback(img, t); face_cry(img, t, t - RETREAT); return minus_stamp(img, t, RETREAT)
    return Z(_s_emu(t), 84, 212, 1.5)


def _s_emu(t):
    img = np.zeros((CH, CW, 3), np.uint8); outback(img, t)
    if t < TWIST:                                                                         # ilk kare: ciddi asker, makineli tüfek, karşıda emular
        truck(img, 132, 220, t)
        for k in range(5):
            emu(img, 18 + k * 14, 214 + (k % 2) * 6, t, k, run=False)
        return img
    if t < DROP:                                                                          # savaş ilan: yakın, tüfek kurulu, emular bakıyor
        truck(img, 132, 220, t, firing=t > TWIST + 1.2)
        for k in range(9):
            emu(img, 10 + (k % 5) * 16, 206 + (k // 5) * 14, t, k, run=False, s=1.0)
            if k % 3 == 0:
                qmark(img, 14 + (k % 5) * 16, 168 + (k // 5) * 14, t)
        u = t - TWIST
        if u < 0.12:
            flash(img, CREAM, 0.4 * (1 - u / 0.12))
        return img
    u = t - DROP
    if t < JAM:                                                                           # binlerce mermi: emular zikzak, hepsi ıska
        truck(img, 132, 220, t, firing=True)
        for k in range(12):
            ex = int(10 + (k % 6) * 16 + 10 * math.sin(t * 6 + k)); ey = 204 + (k // 6) * 16 + int(4 * math.sin(t * 9 + k))
            emu(img, ex, ey, t, k)
        rng = np.random.default_rng(int(t * 20))
        for _ in range(6):                                                                # ıskalayan mermiler: toz
            dx = int(rng.uniform(4, 110)); dy = int(rng.uniform(196, 240))
            cv2.circle(img, (dx, dy), 2, (230, 200, 150), -1)
        press_text(img, "10.000", 90, 70, 16, CREAM)
        img = np.roll(img, shake(t, DROP, 0.35, 3), 1)
        return img
    if t < RETREAT:                                                                       # emular dağılıp kaçıyor, tüfek tutukluk
        truck(img, 132, 220, t, jam=True)
        for k in range(12):
            a = k / 12 * 6.28; r = (t - JAM) * 40
            ex = int(60 + math.cos(a) * r); ey = int(220 + math.sin(a) * r * 0.25)
            if -10 < ex < CW + 10:
                emu(img, ex, ey, t, k)
        qmark(img, 122, 170, t, GOLD)
        press_text(img, "0 EMU", 90, 70, 16, CREAM)
        return img
    truck(img, int(132 + (t - RETREAT) * 40), 220, t)                                     # ordu geri çekiliyor, emular galip
    for k in range(10):
        emu(img, 16 + (k % 5) * 18, 210 + (k // 5) * 14, t, k, run=False, s=1.1)
    cv2.line(img, (36, 168), (36, 196), (90, 70, 60), 1)                                  # beyaz bayrak emularda (galip)
    cv2.rectangle(img, (37, 168), (48, 175), (80, 60, 50), -1)
    return minus_stamp(img, t, RETREAT)


# ================================================================= 2) NAPOLYON VE TAVŞANLAR (1807, anı)
def meadow(img, t):
    vgrad(img, [(120, 180, 210), (170, 210, 230), (220, 230, 210)], 0, 170)
    for k, (cx, cy) in enumerate(((40, 40), (130, 60))):
        x = int(cx + (t * 4 + k * 30) % 40)
        cv2.ellipse(img, (x, cy), (18, 5), 0, 0, 360, WHITE, -1)
    cv2.fillPoly(img, [np.array([(0, 166), (70, 150), (130, 160), (CW, 146), (CW, 180), (0, 180)])], (90, 140, 80))
    img[176:] = (110, 160, 80)
    rng = np.random.default_rng(5)
    for _ in range(160):
        img[int(rng.uniform(178, CH)), int(rng.uniform(0, CW))] = (90, 140, 66)
    for tx in (20, 160):
        cv2.line(img, (tx, 176), (tx, 150), (90, 60, 40), 2); cv2.circle(img, (tx, 144), 10, (60, 110, 60), -1)


def napoleon(img, x, yb, t, run=False, scared=False):
    """Napolyon: iki köşeli şapka, gri palto, beyaz pantolon, çizme."""
    ph = t * 16 if run else 0
    figure(img, x, yb, 34, (110, 106, 118), None, arms='none', legs=(230, 230, 230), ph=ph)
    k = 34 / 40; hy = int(yb - 34 + 5 * k)
    cv2.rectangle(img, (x - 4, yb - 4), (x - 1, yb), (30, 26, 30), -1); cv2.rectangle(img, (x + 1, yb - 4), (x + 4, yb), (30, 26, 30), -1)
    cv2.fillPoly(img, [np.array([(x - 10, hy - 3), (x + 10, hy - 3), (x + 4, hy - 9), (x - 4, hy - 9)])], (24, 20, 26))   # bikorn şapka
    cv2.line(img, (x - 1, hy - 8), (x - 1, hy - 4), (40, 70, 140), 1); img[hy - 6, x] = RED
    if scared:
        for s in (-1, 1):
            cv2.line(img, (x + s * 6, hy + 6), (x + s * 10, hy - 4), (110, 106, 118), 2)
        img[hy, x - 2] = (20, 16, 30); img[hy, x + 2] = (20, 16, 30)
        cv2.circle(img, (x, hy + 3), 1, (120, 60, 50), -1)
    else:
        cv2.line(img, (x + 5, hy + 7), (x + 1, hy + 11), (110, 106, 118), 2)              # el paltonun içinde
        cv2.line(img, (x - 6, hy + 7), (x - 8, hy + 17), (110, 106, 118), 2)


def rabbit(img, x, yb, t, ph, hop=True):
    if not (5 <= x < CW - 6 and 14 <= yb < CH):
        return
    h = int(3 * abs(math.sin(t * 12 + ph))) if hop else 0
    y = yb - h
    cv2.ellipse(img, (x, y - 3), (4, 3), 0, 0, 360, (200, 190, 180), -1)
    cv2.circle(img, (x + 3, y - 6), 2, (200, 190, 180), -1)
    cv2.line(img, (x + 3, y - 8), (x + 2, y - 12), (200, 190, 180), 1); cv2.line(img, (x + 4, y - 8), (x + 5, y - 12), (200, 190, 180), 1)
    img[y - 6, x + 4] = (20, 16, 30); img[y - 3, x - 4] = WHITE


def carriage(img, x, y):
    cv2.rectangle(img, (x - 18, y - 22), (x + 14, y - 4), (40, 60, 110), -1)
    cv2.rectangle(img, (x - 12, y - 18), (x - 2, y - 10), (150, 190, 210), -1)
    cv2.line(img, (x - 20, y - 22), (x + 16, y - 22), GOLD, 1)
    for wx in (x - 12, x + 8):
        cv2.circle(img, (wx, y), 6, (90, 60, 40), -1); cv2.circle(img, (wx, y), 6, (40, 30, 24), 1)


def s_nap(t):
    img = np.zeros((CH, CW, 3), np.uint8); meadow(img, t)
    if t < RELEASE:                                                                       # Napolyon havalı, avcılar
        napoleon(img, 70, 222, t)
        for gx in (108, 122, 136):
            figure(img, gx, 222, 26, (40, 60, 110), 'cap', arms='none', legs=(230, 230, 230))
            cv2.line(img, (gx + 3, 204), (gx + 10, 192), (90, 60, 40), 1)
        carriage(img, 156, 236)
        return Z(img)
    if t < ATTACK:                                                                        # tavşanlar salınıyor, ama Napolyon'a doğru geliyor
        napoleon(img, 70, 222, t, scared=t > NOTRUN + 0.4)
        carriage(img, 156, 236)
        u = t - RELEASE
        for k in range(26):
            row = k % 4; x = int(-30 + u * (8 if t < NOTRUN else 22) + (k // 4) * 9 + row * 3); y = 230 + row * 8
            if x < 64:
                rabbit(img, x, y, t, k)
        if t >= NOTRUN:
            qmark(img, 70, 176, t, GOLD)
        return Z(img)
    if ATTACK + 0.35 <= t < FLEE:                                                         # 16. sn: dehşet yüzü
        face_scream(img, t, t - ATTACK)
        return np.roll(img, shake(t, ATTACK + 0.35, 0.5, 4), 1)
    if t < FLEE:                                                                          # tavşan istilası, kırmızı flaş
        u = t - ATTACK
        napoleon(img, 74, 222, t, scared=True)
        for k in range(48):
            a = k / 48 * 6.28 + t * 2; r = 34 - min(20, u * 30) + (k % 4) * 5
            rabbit(img, int(74 + math.cos(a) * r), int(226 + math.sin(a) * r * 0.4), t, k)
        for k in range(5):                                                                # Napolyon'un üstünde tavşanlar
            rabbit(img, 66 + k * 4, 190 + (k % 2) * 6, t, k + 9)
        if u < 0.2:
            flash(img, BAD, 0.45 * (1 - u / 0.2))
        return Z(np.roll(img, shake(t, ATTACK, 0.4, 5), 1))
    u = t - FLEE                                                                          # arabasına kaçıyor
    carriage(img, 150 + int(max(0, u - 0.9) * 50), 236)
    nx = int(74 + min(u, 0.9) * 80)
    if u < 0.9:
        napoleon(img, nx, 222, t, run=True, scared=True)
    else:
        cv2.circle(img, (138 + int(max(0, u - 0.9) * 50), 222), 3, SKIN, -1)              # pencerede kafa
        cv2.rectangle(img, (134 + int(max(0, u - 0.9) * 50), 216), (142 + int(max(0, u - 0.9) * 50), 219), (24, 20, 26), -1)
    for k in range(30):
        rabbit(img, int(20 + (k % 10) * 12 + u * 30), 232 + (k // 10) * 8, t, k)
    return minus_stamp(Z(img), t, FLEE)


# ================================================================= 3) KARÁNSEBEŞ (1788, efsane)
def night_camp(img, t):
    vgrad(img, [(8, 8, 20), (16, 14, 36), (30, 24, 56), (44, 34, 70)], 0, 190)
    stars(img, t, 140)
    cv2.circle(img, (30, 40), 8, (230, 230, 210), -1); cv2.circle(img, (34, 38), 7, (16, 14, 36), -1)   # hilal ay
    cv2.fillPoly(img, [np.array([(0, 180), (50, 160), (110, 176), (CW, 156), (CW, 196), (0, 196)])], (30, 34, 40))
    img[194:] = (40, 46, 40)
    for (tx, ty) in ((24, 194), (150, 192)):                                              # çadırlar
        cv2.fillPoly(img, [np.array([(tx - 16, ty), (tx + 16, ty), (tx, ty - 22)])], (170, 160, 130))
        cv2.fillPoly(img, [np.array([(tx - 3, ty), (tx + 3, ty), (tx, ty - 10)])], (30, 26, 24))


def aus_soldier(img, x, yb, t, ph=0.0, fight=False, drunk=False, h=26):
    """Avusturya askeri: beyaz ceket, kırmızı detay, siyah şapka."""
    sway = int(2 * math.sin(t * 5 + ph)) if drunk else 0
    figure(img, x + sway, yb, h, (230, 228, 220), None, arms='none', legs=(220, 218, 210), ph=t * 12 + ph if fight else 0)
    k = h / 40; hy = int(yb - h + 5 * k)
    cv2.rectangle(img, (x + sway - 4, hy - 6), (x + sway + 4, hy - 3), (24, 20, 26), -1)
    cv2.line(img, (x + sway - 5, hy + 8), (x + sway + 5, hy + 8), RED, 1)
    if fight:
        d = 1 if int(ph) % 2 else -1
        cv2.line(img, (x + sway, hy + 8), (x + sway + d * 12, hy + 2 + int(3 * math.sin(t * 14 + ph))), (90, 60, 40), 2)
        if int(t * 10 + ph) % 4 == 0:
            cv2.circle(img, (x + sway + d * 14, hy + 2), 2, (255, 220, 120), -1)
    if drunk:
        cv2.rectangle(img, (x + sway + 5, hy + 8), (x + sway + 8, hy + 13), (110, 70, 40), -1)


def s_kar(t):
    if t >= NOTURK:
        img = np.zeros((CH, CW, 3), np.uint8); night_camp(img, t); face_confused(img, t, t - NOTURK)
        if NOTURK <= t < K_ST:
            press_text(img, "0 TÜRK", 90, 70, 16, CREAM)
        return minus_stamp(img, t, K_ST)
    return Z(_s_kar(t), 90, 214, 1.5)


def _s_kar(t):
    img = np.zeros((CH, CW, 3), np.uint8); night_camp(img, t)
    fire = (90, 214)
    if t < DRINK:                                                                         # ordu gece yürüyor
        u = t - KAR
        for k in range(18):
            row = k % 2; x = int(-20 + u * 18 + (k // 2) * 14 + row * 6); y = 216 + row * 12
            if -10 < x < CW + 10:
                aus_soldier(img, x, y, t, k)
        return img
    flame = 6 + int(2 * math.sin(t * 14))
    cv2.circle(img, fire, flame, (255, 150, 50), -1); cv2.circle(img, fire, flame // 2, (255, 230, 150), -1)
    glow(img, fire[0], fire[1], 60, (255, 170, 90), 0.35)
    if t < SHOUT:                                                                         # içki fıçıları
        for bx in (46, 134):
            cv2.ellipse(img, (bx, 226), (9, 12), 0, 0, 360, (120, 76, 40), -1)
            cv2.line(img, (bx - 9, 220), (bx + 9, 220), (60, 40, 24), 1); cv2.line(img, (bx - 9, 232), (bx + 9, 232), (60, 40, 24), 1)
        for k, x in enumerate((30, 62, 74, 108, 120, 150)):
            aus_soldier(img, x, 236, t, k, drunk=True)
        return img
    if t < CHAOS:                                                                         # "Türkler geliyor!" bağırışı (müzik sessiz bölüm)
        for k, x in enumerate((30, 62, 74, 108, 120, 150)):
            aus_soldier(img, x, 236, t, k, drunk=True)
        figure(img, 90, 186, 30, (230, 228, 220), None, arms='pull')
        u = t - SHOUT
        if int(u * 4) % 2 == 0:
            press_text(img, "!!!", 90, 140, 14, BAD)
        for k, x in enumerate((30, 62, 108, 150)):
            qmark(img, x, 196, t, CREAM)
        return img
    u = t - CHAOS                                                                         # ordu kendi kendine savaşıyor
    rng = np.random.default_rng(int(t * 10))
    for k in range(22):
        x = int(8 + (k % 11) * 16 + 4 * math.sin(t * 7 + k)); y = 222 + (k // 11) * 16
        aus_soldier(img, x, y, t, k, fight=True)
    for _ in range(6):
        fx, fy = int(rng.uniform(10, 170)), int(rng.uniform(190, 230))
        cv2.circle(img, (fx, fy), 2, (255, 220, 120), -1); glow(img, fx, fy, 8, (255, 200, 120), 0.4)
    for _ in range(4):
        cx_, cy_ = int(rng.uniform(20, 160)), int(rng.uniform(150, 190))
        cv2.circle(img, (cx_, cy_), 8, (110, 106, 118), -1)
    if NOTURK <= t < K_ST:
        press_text(img, "0 TÜRK", 90, 70, 16, CREAM)
    elif t >= K_ST:
        press_text(img, "0 TÜRK", 90, 110, 12, CREAM)
    img = np.roll(img, shake(t, CHAOS, 0.35, 4), 1)
    return minus_stamp(img, t, K_ST)


# ================================================================= 4) MAGİNOT HATTI (1930'lar – 1940)
def fortress(img, x0, x1, yb):
    cv2.rectangle(img, (x0, yb - 26), (x1, yb), (150, 150, 140), -1)
    cv2.rectangle(img, (x0, yb - 26), (x1, yb - 22), (180, 180, 170), -1)
    for x in range(x0 + 6, x1 - 6, 22):                                                   # kuleler ve mazgallar
        cv2.ellipse(img, (x + 6, yb - 26), (8, 6), 0, 180, 360, (120, 120, 116), -1)
        cv2.line(img, (x + 6, yb - 30), (x + 16, yb - 30), (60, 60, 64), 2)
        cv2.rectangle(img, (x, yb - 16), (x + 10, yb - 12), (30, 30, 34), -1)
    for x in range(x0, x1, 8):
        cv2.line(img, (x, yb - 20), (x, yb), (130, 130, 124), 1)


def tank(img, x, y, t, s=1.0):
    k = s
    cv2.rectangle(img, (x - int(14 * k), y - int(8 * k)), (x + int(14 * k), y), (80, 86, 70), -1)
    cv2.rectangle(img, (x - int(6 * k), y - int(14 * k)), (x + int(6 * k), y - int(8 * k)), (80, 86, 70), -1)
    cv2.line(img, (x + int(6 * k), y - int(11 * k)), (x + int(20 * k), y - int(12 * k)), (60, 66, 54), max(1, int(2 * k)))
    cv2.rectangle(img, (x - int(15 * k), y), (x + int(15 * k), y + int(4 * k)), (30, 30, 34), -1)
    for wx in range(-12, 13, 6):
        img[min(CH - 1, y + int(2 * k)), x + int(wx * k)] = (90, 90, 90)
    cv2.line(img, (x - 3, y - int(5 * k)), (x + 3, y - int(5 * k)), (20, 20, 20), 1)


def s_mag(t):
    if t >= FALL:
        img = np.zeros((CH, CW, 3), np.uint8); vgrad(img, [(90, 120, 160), (150, 170, 190)], 0, CH)
        face_sideeye(img, t, t - FALL)
        img = np.roll(img, 18, 0); img[:18] = img[18]                                     # yüzü aşağı al: damga şapkaya binmesin
        if t < FALL + 0.9:
            press_text(img, "6 HAFTA", 90, 70, 16, CREAM)
        return minus_stamp(img, t, FALL + 0.9)
    if t < AROUND:
        return Z(_s_mag(t), 90, 200, 1.45)
    return _s_mag(t)


def _s_mag(t):
    img = np.zeros((CH, CW, 3), np.uint8)
    vgrad(img, [(90, 120, 160), (150, 170, 190), (210, 200, 180)], 0, 170)
    cv2.fillPoly(img, [np.array([(0, 166), (80, 150), (CW, 160), (CW, 180), (0, 180)])], (80, 110, 70))
    img[176:] = (100, 130, 70)
    if t < AROUND:                                                                        # dev duvar
        fortress(img, 0, CW, 214)
        for k in range(7):
            figure(img, 10 + k * 26, 188, 16, (60, 80, 140), 'kabalak', arms='none', legs=(140, 30, 40))
        if t >= BUILD:
            u = t - BUILD
            press_text(img, str(min(1940, 1930 + int(u * 5))), 90, 70, 16, CREAM)
            for k in range(4):                                                            # para torbaları
                cv2.circle(img, (20 + k * 44, 240), 6, (180, 150, 80), -1); press_text(img, "F", 20 + k * 44, 241, 6, (90, 70, 30))
        return img
    u = t - AROUND                                                                        # Almanlar etrafından dolaşıyor (üstten görünüm)
    img[:] = 0
    vgrad(img, [(70, 110, 60), (90, 130, 70)], 0, CH)
    cv2.rectangle(img, (0, 150), (120, 168), (150, 150, 140), -1)                         # Maginot (sağda biter)
    for x in range(4, 120, 14):
        cv2.circle(img, (x, 159), 4, (110, 110, 106), -1)
    rng = np.random.default_rng(12)
    for _ in range(40):                                                                   # Ardennes ormanı (sağ)
        fx, fy = int(rng.uniform(126, CW)), int(rng.uniform(60, 250))
        cv2.circle(img, (fx, fy), 5, (40, 80, 44), -1)
    for k in range(5):                                                                    # tank kolu: yukarıdan gelip duvarın ucundan dolaşıyor
        p = min(1.0, max(0.0, u * 0.45 - k * 0.08))
        if p <= 0:
            continue
        if p < 0.5:
            x, y = 150, int(40 + p * 2 * 120)
        else:
            q = (p - 0.5) * 2; x, y = int(150 - q * 110), int(160 + q * 60)
        tank(img, x, y, t, 1.1)
    for k in range(6):                                                                    # Fransız askerleri hâlâ yukarı bakıyor
        figure(img, 10 + k * 18, 146, 12, (60, 80, 140), 'kabalak', arms='none', legs=(140, 30, 40))
    if u > 0.8:
        for x in (20, 56, 92):
            qmark(img, x, 128, t, GOLD)
    cv2.arrowedLine(img, (165, 60), (165, 150), (240, 240, 240), 1, tipLength=0.1)
    if t >= FALL:
        press_text(img, "6 HAFTA", 90, 110, 12, CREAM)
    return minus_stamp(img, t, FALL)


# ================================================================= NET SAHNELER (v3): büyük figürler + isim etiketleri
# Aşağıdaki s_emu / s_nap / s_kar / s_mag, yukarıdaki eski sürümlerin yerine geçer.
from pix8 import pill, blit
KHAKI, KHAKID = (150, 130, 80), (110, 94, 56)
I = int

# --- tam çözünürlükte isim etiketleri: (başla, bitir, yazı, x, y, ok)
TAGS = [(0.0, TWIST, "AVUSTRALYA [ORDUSU]", 790, 712, True),
        (0.0, TWIST, "[EMULAR]", 300, 770, True),
        (TWIST + 0.15, DROP, "DÜŞMAN: [EMU]", 540, 400, False),
        (NAP, NOTRUN + 0.4, "[NAPOLYON]", 336, 560, True),
        (RELEASE + 0.5, ATTACK, "[TAVŞANLAR]", 760, 960, True),
        (KAR + 0.15, DRINK, "AVUSTURYA [ORDUSU]", 540, 790, False),
        (DRINK + 0.1, SHOUT, "[İÇKİ]", 186, 1010, True),
        (DRINK + 0.1, SHOUT, "[İÇKİ]", 894, 1010, True),
        (SHOUT + 0.1, CHAOS, "\"[TÜRKLER GELİYOR!]\"", 540, 700, True),
        (CHAOS, NOTURK, "AVUSTURYA", 240, 830, True),
        (CHAOS, NOTURK, "AVUSTURYA", 840, 830, True),
        (CHAOS + 0.7, NOTURK, "İKİSİ DE [AYNI ORDU]", 540, 640, False),
        (MAG + 0.2, FALL, "[FRANSA]", 300, 1180, False),
        (MAG + 0.2, FALL, "[ALMANYA]", 900, 1060, False),
        (MAG + 0.2, FALL, "BELÇİKA", 300, 620, False),
        (MAG + 0.8, FALL, "MAGINOT [HATTI]", 680, 790, True),
        (AROUND, FALL, "ALMAN [ORDUSU]", 840, 560, False)]
_TAGC = {}


def draw_tags(fr, t):
    for a, b, text, x, y, ptr in TAGS:
        if not (a <= t < b):
            continue
        if text not in _TAGC:
            _TAGC[text] = pill(text, size=44, alpha=0.92, pad=(26, 10))
        p = _TAGC[text]; al = min(1.0, (t - a) / 0.1, (b - t) / 0.1)
        if ptr and al > 0.5:
            h = p.shape[0]
            cv2.fillPoly(fr, [np.array([(x - 16, y + h // 2 - 3), (x + 16, y + h // 2 - 3), (x, y + h // 2 + 20)])], (30, 26, 26))
        blit(fr, p, x, y, al)


# --- büyük emu
def big_emu(img, x, yb, s, t, ph=0.0, run=False, d=1, tilt=0):
    st = I(5 * s * math.sin(t * 16 + ph)) if run else 0
    yb2 = yb - (I(2 * s * abs(math.sin(t * 16 + ph))) if run else 0)
    LEG = (128, 118, 104); BODY, DARK, LIGHT = (110, 70, 50), (70, 46, 34), (150, 96, 70); NECK = (100, 122, 160)
    hip = yb2 - I(22 * s)
    for sx, o in ((-1, st), (1, -st)):
        kx = x + sx * I(3 * s)
        cv2.line(img, (kx, hip), (kx + o, yb), LEG, max(2, I(2.2 * s)))
        cv2.line(img, (kx + o, yb), (kx + o + d * I(5 * s), yb), LEG, max(1, I(1.4 * s)))
    by = hip - I(8 * s)
    cv2.ellipse(img, (x, by), (I(17 * s), I(12 * s)), 0, 0, 360, BODY, -1)
    for k in range(9):                                                                    # sarkan tüyler
        fx = x - I(15 * s) + I(k * 3.6 * s)
        cv2.line(img, (fx, by), (fx - d * I(2 * s), by + I(13 * s)), DARK if k % 2 else LIGHT, max(1, I(1.2 * s)))
    cv2.ellipse(img, (x - d * I(2 * s), by - I(5 * s)), (I(12 * s), I(5 * s)), 0, 180, 360, LIGHT, max(1, I(1.2 * s)))
    nx0, ny0 = x + d * I(11 * s), by - I(6 * s)
    hx, hy = x + d * I(16 * s), by - I(30 * s) + I(tilt * s)
    cv2.line(img, (nx0, ny0), (hx, hy + I(4 * s)), NECK, max(2, I(4 * s)))
    cv2.line(img, (nx0 - d * I(2 * s), ny0), (hx - d * I(2 * s), hy + I(4 * s)), DARK, max(1, I(1.4 * s)))
    cv2.circle(img, (hx, hy), max(2, I(5 * s)), NECK, -1)
    cv2.circle(img, (hx - d * I(1.5 * s), hy - I(2.5 * s)), max(1, I(3 * s)), DARK, -1)
    cv2.fillPoly(img, [np.array([(hx + d * I(3 * s), hy - I(1 * s)), (hx + d * I(10 * s), hy + I(1 * s)), (hx + d * I(3 * s), hy + I(2.5 * s))])], (64, 54, 46))
    ex, ey = hx + d * I(1.5 * s), hy
    cv2.circle(img, (ex, ey), max(1, I(1.8 * s)), (240, 130, 40), -1)
    cv2.circle(img, (ex + d * I(0.5 * s), ey), max(1, I(0.8 * s)), (10, 8, 12), -1)


# --- makineli tüfekli Avustralyalı asker (sola bakar)
def gunner(img, x, yb, k, t, firing=False, jam=False, scared=False):
    gx, gy = x - I(2 * k), yb - I(22 * k)
    bx, by = x + I(13 * k), yb - I(8 * k)
    cv2.rectangle(img, (bx - I(8 * k), by - I(22 * k)), (bx + I(8 * k), by), KHAKI, -1)
    cv2.line(img, (bx - I(8 * k), by - I(10 * k)), (bx + I(8 * k), by - I(10 * k)), KHAKID, max(1, I(1.5 * k)))
    hx, hy = bx - I(1 * k), by - I(29 * k)
    cv2.rectangle(img, (hx - I(2 * k), hy + I(4 * k)), (hx + I(2 * k), by - I(21 * k)), SKIN, -1)
    cv2.circle(img, (hx, hy), I(6.5 * k), SKIN, -1)
    HAT, HATL = (116, 100, 62), (140, 122, 76)
    cv2.ellipse(img, (hx, hy - I(5 * k)), (I(13 * k), I(3 * k)), 0, 0, 360, HAT, -1)
    cv2.ellipse(img, (hx, hy - I(7 * k)), (I(7.5 * k), I(6.5 * k)), 0, 180, 360, HATL, -1)
    cv2.fillPoly(img, [np.array([(hx + I(6 * k), hy - I(6 * k)), (hx + I(12 * k), hy - I(16 * k)), (hx + I(14 * k), hy - I(5 * k))])], HAT)   # katlı kenar
    cv2.line(img, (hx - I(7 * k), hy - I(6 * k)), (hx + I(7 * k), hy - I(6 * k)), (70, 52, 36), max(1, I(1.4 * k)))
    if scared:
        cv2.circle(img, (hx - I(3.5 * k), hy), max(2, I(2 * k)), WHITE, -1); cv2.circle(img, (hx - I(3.5 * k), hy), max(1, I(0.8 * k)), (10, 8, 12), -1)
        cv2.circle(img, (hx - I(3 * k), hy + I(4 * k)), max(1, I(1.4 * k)), (110, 50, 50), -1)
    else:
        cv2.circle(img, (hx - I(3.5 * k), hy), max(1, I(1 * k)), (10, 8, 12), -1)
        cv2.line(img, (hx - I(6 * k), hy - I(3 * k)), (hx - I(1 * k), hy - I(2 * k)), (60, 40, 30), max(1, I(1.2 * k)))
        cv2.line(img, (hx - I(5 * k), hy + I(4 * k)), (hx - I(2 * k), hy + I(4 * k)), (120, 70, 60), 1)
    cv2.line(img, (gx, gy + I(2 * k)), (gx - I(9 * k), yb - I(6 * k)), (50, 50, 56), max(1, I(1.3 * k)))       # üçayak
    cv2.line(img, (gx, gy + I(2 * k)), (gx + I(7 * k), yb - I(6 * k)), (50, 50, 56), max(1, I(1.3 * k)))
    cv2.rectangle(img, (gx - I(30 * k), gy - I(3 * k)), (gx + I(6 * k), gy + I(2 * k)), (66, 68, 62), -1)       # soğutma gövdesi
    cv2.line(img, (gx - I(39 * k), gy), (gx - I(30 * k), gy), (40, 40, 44), max(1, I(1.6 * k)))
    cv2.circle(img, (gx - I(6 * k), gy - I(6 * k)), I(5.5 * k), (44, 44, 48), -1)                               # tambur şarjör
    cv2.circle(img, (gx - I(6 * k), gy - I(6 * k)), I(2 * k), (100, 100, 106), -1)
    cv2.line(img, (bx - I(6 * k), by - I(18 * k)), (gx + I(3 * k), gy), KHAKI, max(2, I(3.5 * k)))
    for i in range(4):                                                                    # kum torbaları
        sx = x - I(22 * k) + i * I(13 * k)
        cv2.ellipse(img, (sx, yb - I(4 * k)), (I(7.5 * k), I(4.5 * k)), 0, 0, 360, (176, 156, 104), -1)
        cv2.ellipse(img, (sx, yb - I(4 * k)), (I(7.5 * k), I(4.5 * k)), 0, 0, 360, (120, 104, 70), 1)
    if firing and not jam and I(t * 16) % 2 == 0:
        fx = gx - I(42 * k)
        cv2.circle(img, (fx, gy), I(4 * k), (255, 230, 140), -1); glow(img, fx, gy, I(16 * k), (255, 200, 120), 0.6)
    if jam:
        for i in range(3):
            cv2.circle(img, (gx - I(6 * k), gy - I(14 * k) - i * I(6 * k)), I((3 + i * 2 + (t * 12) % 3) * k * 0.6), (160, 160, 170), -1)
    return gx - I(42 * k), gy                                                             # namlu ucu


def sad_soldier_icon(img, x, y, k=1.0):
    cv2.circle(img, (x, y), I(9 * k), SKIN, -1)
    cv2.ellipse(img, (x, y - I(7 * k)), (I(17 * k), I(4 * k)), 0, 0, 360, (116, 100, 62), -1)
    cv2.ellipse(img, (x, y - I(9 * k)), (I(10 * k), I(8 * k)), 0, 180, 360, (140, 122, 76), -1)
    for sx in (-1, 1):
        cv2.circle(img, (x + sx * I(4 * k), y), max(1, I(1.4 * k)), (10, 8, 12), -1)
        cv2.line(img, (x + sx * I(6 * k), y - I(3 * k)), (x + sx * I(2 * k), y - I(5 * k)), (60, 40, 30), 1)
    cv2.ellipse(img, (x, y + I(6 * k)), (I(3 * k), I(2 * k)), 0, 180, 360, (110, 50, 50), 1)
    cv2.line(img, (x + I(4 * k), y + I(2 * k)), (x + I(5 * k), y + I(7 * k)), (120, 180, 240), 1)


def scoreboard(img, t, u):
    meme_bg(img, BAD, t, 0.35)
    cv2.rectangle(img, (12, 100), (168, 208), (20, 16, 24), -1); cv2.rectangle(img, (12, 100), (168, 208), GOLD, 2)
    press_text(img, "SKOR", 90, 113, 8, GOLD)
    big_emu(img, 40, 178, 0.62, t, 0, d=1)
    sad_soldier_icon(img, 140, 152, 1.1)
    press_text(img, "1", 74, 152, 22, GOLD); press_text(img, "-", 90, 152, 14, CREAM); press_text(img, "0", 108, 152, 22, BAD)
    press_text(img, "EMU", 44, 196, 8, CREAM); press_text(img, "ORDU", 140, 196, 8, CREAM)


def s_emu(t):
    img = np.zeros((CH, CW, 3), np.uint8); outback(img, t)
    if t < TWIST:                                                                         # ilk kare: ordu vs emular
        gunner(img, 142, 208, 1.25, t)
        for k, (ex, ey) in enumerate(((20, 206), (48, 214), (74, 204))):
            big_emu(img, ex, ey, 0.95, t, k, d=1)
        return img
    if t < DROP:                                                                          # ters köşe: düşman = emu (yakın plan)
        u = t - TWIST
        big_emu(img, 128, 204, 1.45, t, 1, d=-1, tilt=I(3 * math.sin(t * 3 + 1)))
        big_emu(img, 50, 216, 1.8, t, 0, d=1, tilt=I(4 * math.sin(t * 2.4)))
        qmark(img, 80, 92, t, WHITE); qmark(img, 104, 100, t, GOLD)
        if u < 0.12:
            flash(img, CREAM, 0.4 * (1 - u / 0.12))
        return img
    if t < JAM:                                                                           # 10.000 mermi, hepsi ıska
        u = t - DROP
        mx, my = gunner(img, 152, 208, 1.15, t, firing=True)
        rng = np.random.default_rng(I(t * 20))
        for k in range(3):
            ex = I(18 + k * 30 + 9 * math.sin(t * 5 + k * 2)); big_emu(img, ex, 208 + (k % 2) * 6, 1.0, t, k * 2, run=True, d=-1)
        for i in range(5):                                                                # mermi izleri
            p = ((t * 6 + i * 0.2) % 1.0); tx = I(mx - p * 100); ty = I(my + p * (10 + i * 5))
            cv2.line(img, (tx, ty), (tx + 8, ty - 1), (255, 230, 120), 1)
        for _ in range(5):                                                                # ıska: toz
            cv2.circle(img, (I(rng.uniform(4, 110)), I(rng.uniform(214, 226))), 3, (230, 200, 150), -1)
        press_text(img, "10.000 MERMİ", 90, 70, 12, CREAM)
        if u > 0.7:
            press_text(img, "İSABET: 0", 90, 90, 9, BAD)
        return np.roll(img, shake(t, DROP, 0.35, 3), 1)
    if t < JAM + 0.8:                                                                     # tüfek tutukluk, emular dağılıyor
        u = t - JAM
        gunner(img, 142, 208, 1.25, t, jam=True, scared=True)
        for k in range(3):
            big_emu(img, I(40 - u * 90 + k * 26), 210 + (k % 2) * 6, 1.0, t, k, run=True, d=-1)
        qmark(img, 150, 120, t, GOLD)
        press_text(img, "İSABET: 0", 90, 80, 10, BAD)
        return img
    if t < RETREAT:
        face_emu(img, t, t - JAM - 0.8); return img
    if t < RETREAT + 1.1:
        scoreboard(img, t, t - RETREAT); return minus_stamp(img, t, RETREAT)
    face_cry(img, t, t - RETREAT); return minus_stamp(img, t, RETREAT)


# --- büyük Napolyon (iki köşeli şapka yana, gri palto, el paltoda)
def big_nap(img, x, yb, k, t, scared=False):
    BOOT, BRE, COAT, COATD, BLUE = (30, 26, 30), (236, 232, 222), (122, 118, 130), (88, 84, 96), (40, 56, 110)
    for sx in (-1, 1):
        lx = x + sx * I(6 * k)
        cv2.rectangle(img, (lx - I(4 * k), yb - I(40 * k)), (lx + I(4 * k), yb - I(20 * k)), BRE, -1)
        cv2.rectangle(img, (lx - I(5 * k), yb - I(22 * k)), (lx + I(5 * k), yb), BOOT, -1)
    top = yb - I(78 * k)
    cv2.fillPoly(img, [np.array([(x - I(14 * k), top), (x + I(14 * k), top), (x + I(21 * k), yb - I(30 * k)), (x - I(21 * k), yb - I(30 * k))])], COAT)
    cv2.fillPoly(img, [np.array([(x - I(5 * k), top), (x + I(5 * k), top), (x + I(7 * k), yb - I(34 * k)), (x - I(7 * k), yb - I(34 * k))])], BLUE)
    cv2.rectangle(img, (x - I(3 * k), top + I(4 * k)), (x + I(3 * k), yb - I(44 * k)), (236, 232, 222), -1)
    for sx in (-1, 1):
        cv2.ellipse(img, (x + sx * I(14 * k), top + I(2 * k)), (I(6 * k), I(2.5 * k)), 0, 0, 360, GOLD, -1)
    hy = top - I(9 * k)
    cv2.rectangle(img, (x - I(3 * k), top - I(4 * k)), (x + I(3 * k), top), SKIN, -1)
    cv2.ellipse(img, (x, hy), (I(8 * k), I(9 * k)), 0, 0, 360, SKIN, -1)
    cv2.ellipse(img, (x - I(1 * k), hy - I(5 * k)), (I(8.5 * k), I(4 * k)), 0, 180, 360, (60, 44, 36), -1)
    if scared:
        for sx in (-1, 1):
            cv2.circle(img, (x + sx * I(3.5 * k), hy), max(2, I(2.6 * k)), WHITE, -1); cv2.circle(img, (x + sx * I(3.5 * k), hy), max(1, I(1 * k)), (10, 8, 12), -1)
        cv2.ellipse(img, (x, hy + I(5 * k)), (I(2.5 * k), I(3 * k)), 0, 0, 360, (90, 30, 34), -1)
        for sx in (-1, 1):
            cv2.line(img, (x + sx * I(14 * k), top + I(5 * k)), (x + sx * I(23 * k), top - I(16 * k)), COATD, max(2, I(5 * k)))
            cv2.circle(img, (x + sx * I(23 * k), top - I(18 * k)), max(2, I(3 * k)), SKIN, -1)
    else:
        for sx in (-1, 1):
            cv2.circle(img, (x + sx * I(3.5 * k), hy), max(1, I(1.1 * k)), (10, 8, 12), -1)
            cv2.line(img, (x + sx * I(6 * k), hy - I(3 * k)), (x + sx * I(1.5 * k), hy - I(2 * k)), (60, 40, 30), max(1, I(1.2 * k)))
        cv2.line(img, (x - I(2 * k), hy + I(5 * k)), (x + I(2 * k), hy + I(5 * k)), (120, 70, 60), 1)
        cv2.line(img, (x + I(14 * k), top + I(5 * k)), (x + I(11 * k), top + I(22 * k)), COATD, max(2, I(5 * k)))   # el paltonun içinde
        cv2.line(img, (x + I(11 * k), top + I(22 * k)), (x + I(3 * k), top + I(16 * k)), COATD, max(2, I(5 * k)))
        cv2.line(img, (x - I(14 * k), top + I(5 * k)), (x - I(18 * k), top + I(34 * k)), COATD, max(2, I(5 * k)))
    by_ = hy - I(8 * k)                                                                   # yana takılı iki köşeli şapka
    cv2.ellipse(img, (x, by_), (I(19 * k), I(8 * k)), 0, 180, 360, (24, 20, 26), -1)
    cv2.rectangle(img, (x - I(19 * k), by_ - I(1 * k)), (x + I(19 * k), by_ + I(2 * k)), (24, 20, 26), -1)
    cv2.line(img, (x - I(19 * k), by_ + I(1 * k)), (x + I(19 * k), by_ + I(1 * k)), GOLD, 1)
    cv2.circle(img, (x + I(4 * k), by_ - I(3 * k)), max(1, I(2.6 * k)), (40, 70, 150), -1)
    cv2.circle(img, (x + I(4 * k), by_ - I(3 * k)), max(1, I(1.2 * k)), RED, -1)
    return hy


def big_rabbit(img, x, yb, s, t, ph=0.0, hop=True, d=1, angry=False):
    y = yb - (I(6 * s * abs(math.sin(t * 10 + ph))) if hop else 0)
    FUR, FURD, PINK = (238, 234, 228), (196, 190, 184), (240, 160, 170)
    cv2.ellipse(img, (x, y - I(5 * s)), (I(7 * s), I(5 * s)), 0, 0, 360, FUR, -1)
    cv2.ellipse(img, (x - d * I(1 * s), y - I(2 * s)), (I(6 * s), I(2 * s)), 0, 0, 360, FURD, -1)
    cv2.circle(img, (x - d * I(7 * s), y - I(6 * s)), max(1, I(2 * s)), WHITE, -1)
    hx, hy = x + d * I(6 * s), y - I(10 * s)
    cv2.circle(img, (hx, hy), max(2, I(3.8 * s)), FUR, -1)
    for o in (-1, 1):
        ex = hx + o * I(1.4 * s) - d * I(1 * s)
        cv2.line(img, (ex, hy - I(2 * s)), (ex - d * I(1 * s) + o * I(1 * s), hy - I(11 * s)), FUR, max(2, I(2.3 * s)))
        cv2.line(img, (ex, hy - I(4 * s)), (ex - d * I(1 * s) + o * I(1 * s), hy - I(9 * s)), PINK, max(1, I(0.8 * s)))
    cv2.circle(img, (hx + d * I(1.5 * s), hy - I(0.5 * s)), max(1, I(1.1 * s)), (210, 30, 40) if angry else (10, 8, 12), -1)
    if angry:
        cv2.line(img, (hx, hy - I(3 * s)), (hx + d * I(3 * s), hy - I(1.5 * s)), (40, 30, 30), max(1, I(0.8 * s)))
    cv2.circle(img, (hx + d * I(3.6 * s), hy + I(1 * s)), max(1, I(0.8 * s)), PINK, -1)


def crate(img, x, yb, w, h, op=0.0):
    W2 = w // 2
    cv2.rectangle(img, (x - W2, yb - h), (x + W2, yb), (156, 104, 58), -1)
    cv2.rectangle(img, (x - W2, yb - h), (x + W2, yb), (90, 60, 30), 1)
    for i in (1, 2):
        cv2.line(img, (x - W2, yb - h * i // 3), (x + W2, yb - h * i // 3), (110, 74, 40), 1)
    cv2.line(img, (x - W2, yb - h), (x + W2, yb), (110, 74, 40), 1)
    a = op * 1.9                                                                          # kapak açılıyor
    lx, ly = x - W2, yb - h
    cv2.line(img, (lx, ly), (I(lx + math.cos(-a) * w), I(ly + math.sin(-a) * w)), (130, 86, 46), 3)
    if op > 0.2:
        cv2.rectangle(img, (x - W2 + 2, yb - h + 1), (x + W2 - 2, yb - h + 4), (30, 20, 16), -1)


def coach(img, x, y, k, t):
    cv2.rectangle(img, (x - I(22 * k), y - I(28 * k)), (x + I(18 * k), y - I(6 * k)), (40, 60, 110), -1)
    cv2.rectangle(img, (x - I(22 * k), y - I(30 * k)), (x + I(18 * k), y - I(27 * k)), GOLD, -1)
    cv2.rectangle(img, (x - I(14 * k), y - I(24 * k)), (x + I(2 * k), y - I(13 * k)), (150, 190, 210), -1)
    cv2.circle(img, (x - I(6 * k), y - I(18 * k)), I(4 * k), SKIN, -1)                     # pencerede korkmuş Napolyon
    cv2.ellipse(img, (x - I(6 * k), y - I(22 * k)), (I(8 * k), I(3 * k)), 0, 180, 360, (24, 20, 26), -1)
    cv2.circle(img, (x - I(7 * k), y - I(17 * k)), max(1, I(1.2 * k)), (90, 30, 34), -1)
    for wx in (x - I(14 * k), x + I(10 * k)):
        cv2.circle(img, (wx, y), I(7 * k), (90, 60, 40), -1); cv2.circle(img, (wx, y), I(7 * k), (40, 30, 24), 1)
        a = t * 20; cv2.line(img, (I(wx - math.cos(a) * 6 * k), I(y - math.sin(a) * 6 * k)), (I(wx + math.cos(a) * 6 * k), I(y + math.sin(a) * 6 * k)), (40, 30, 24), 1)
    for i in range(3):                                                                    # hız çizgileri
        cv2.line(img, (x - I((30 + i * 6) * k), y - I((22 - i * 7) * k)), (x - I((44 + i * 6) * k), y - I((22 - i * 7) * k)), WHITE, 1)


_RAB = [(92 + (k % 4) * 20 + (k // 4) * 8, 204 + (k // 4) * 9) for k in range(12)]


def s_nap(t):
    img = np.zeros((CH, CW, 3), np.uint8); meadow(img, t)
    if t < RELEASE:                                                                       # Napolyon ava hazır, tavşan sandığı
        big_nap(img, 56, 212, 1.0, t)
        crate(img, 140, 212, 46, 34)
        return img
    if t < NOTRUN:                                                                        # tavşanlar salınıyor
        u = t - RELEASE
        big_nap(img, 56, 212, 1.0, t)
        crate(img, 150, 216, 40, 30, min(1.0, u / 0.3))
        for k, (rx, ry) in enumerate(_RAB):
            p = min(1.0, max(0.0, (u - 0.2 - k * 0.1) / 0.5))
            if p > 0:
                big_rabbit(img, I(150 + (rx - 150) * p), I(196 + (ry - 196) * p), 1.25, t, k, d=1 if p < 1 else -1)
        if u < 0.15:
            flash(img, CREAM, 0.3 * (1 - u / 0.15))
        return img
    if t < ATTACK:                                                                        # tavşanlar kaçmıyor: Napolyon'a dönüyor
        u = t - NOTRUN
        hy = big_nap(img, 56, 212, 1.0, t, scared=u > 0.45)
        for k, (rx, ry) in enumerate(_RAB):
            big_rabbit(img, I(rx - u * 14), ry, 1.25, t * 1.6, k, d=-1, angry=True)
        qmark(img, 56, hy - 34, t, GOLD)
        return img
    if t < ATTACK + 0.35:                                                                 # üstüne atlıyorlar
        u = t - ATTACK
        big_nap(img, 56, 212, 1.0, t, scared=True)
        for k, (rx, ry) in enumerate(_RAB):
            p = min(1.0, u / 0.3)
            big_rabbit(img, I(rx - 14 - (rx - 60) * p), I(ry - math.sin(p * 3.14) * 40 - p * (k % 4) * 18), 1.25, t, k, hop=False, d=-1, angry=True)
        flash(img, BAD, 0.45 * (1 - u / 0.35))
        return np.roll(img, shake(t, ATTACK, 0.35, 5), 1)
    if t < FLEE:                                                                          # 16. sn: dehşet yüzü
        face_scream(img, t, t - ATTACK)
        return np.roll(img, shake(t, ATTACK + 0.35, 0.5, 4), 1)
    u = t - FLEE                                                                          # arabasıyla kaçıyor, tavşanlar peşinde
    cx = I(70 + u * 30)
    coach(img, cx, 206, 1.6, t)
    for k in range(9):
        big_rabbit(img, I(cx - 60 - (k % 3) * 18 - (k // 3) * 8 + 4 * math.sin(t * 8 + k)), 214 + (k // 3) * 4, 1.1, t * 1.5, k, d=1, angry=True)
    return minus_stamp(img, t, FLEE)


# --- büyük Avusturya askeri (beyaz üniforma, siyah miğfer)
def big_aus(img, x, yb, k, t, ph=0.0, d=1, mode='stand'):
    WH, WHD = (234, 232, 224), (194, 192, 184)
    x = x + (I(3 * k * math.sin(t * 4 + ph)) if mode == 'drunk' else 0)
    st = I(4 * k * math.sin(t * 10 + ph)) if mode in ('march', 'fight') else 0
    for sx, o in ((-1, -st), (1, st)):
        cv2.line(img, (x + sx * I(3 * k), yb - I(20 * k)), (x + sx * I(3 * k) + o, yb - I(2 * k)), WHD, max(2, I(3.5 * k)))
        cv2.rectangle(img, (x + sx * I(3 * k) + o - I(2 * k), yb - I(3 * k)), (x + sx * I(3 * k) + o + I(2 * k), yb), (30, 26, 30), -1)
    cv2.rectangle(img, (x - I(7 * k), yb - I(42 * k)), (x + I(7 * k), yb - I(20 * k)), WH, -1)
    cv2.line(img, (x - I(7 * k), yb - I(40 * k)), (x + I(7 * k), yb - I(24 * k)), (200, 40, 50), max(1, I(1.5 * k)))
    cv2.rectangle(img, (x - I(7 * k), yb - I(43 * k)), (x + I(7 * k), yb - I(40 * k)), (200, 40, 50), -1)
    hx, hy = x + d * I(1 * k), yb - I(49 * k)
    cv2.circle(img, (hx, hy), I(6.5 * k), SKIN, -1)
    cv2.ellipse(img, (hx, hy - I(4 * k)), (I(7.5 * k), I(6 * k)), 0, 180, 360, (24, 20, 26), -1)
    cv2.rectangle(img, (hx - I(7.5 * k), hy - I(11 * k)), (hx + I(7.5 * k), hy - I(4 * k)), (24, 20, 26), -1)
    cv2.circle(img, (hx, hy - I(8 * k)), max(1, I(1.6 * k)), GOLD, -1)
    cv2.circle(img, (hx + d * I(3 * k), hy), max(1, I(1.1 * k)), (10, 8, 12), -1)
    cv2.line(img, (hx + d * I(1 * k), hy + I(3 * k)), (hx + d * I(5 * k), hy + I(3 * k)), (60, 40, 30), max(1, I(1.2 * k)))
    sh = (x, yb - I(38 * k)); GUN = (104, 70, 42)
    if mode == 'fight':
        mx = x + d * I((8 + 5 * math.sin(t * 14 + ph)) * k)
        cv2.line(img, (x - d * I(8 * k), yb - I(32 * k)), (mx + d * I(14 * k), yb - I(34 * k)), GUN, max(1, I(2.2 * k)))
        cv2.line(img, (mx + d * I(14 * k), yb - I(34 * k)), (mx + d * I(22 * k), yb - I(34 * k)), (220, 220, 230), max(1, I(1 * k)))
        cv2.line(img, sh, (mx, yb - I(33 * k)), WHD, max(2, I(3 * k)))
    elif mode == 'drunk':
        cv2.line(img, sh, (x + d * I(9 * k), yb - I(46 * k)), WHD, max(2, I(3 * k)))
        cv2.rectangle(img, (x + d * I(8 * k) - I(3 * k), yb - I(53 * k)), (x + d * I(8 * k) + I(3 * k), yb - I(46 * k)), (170, 110, 50), -1)
        cv2.rectangle(img, (x + d * I(8 * k) - I(3 * k), yb - I(54 * k)), (x + d * I(8 * k) + I(3 * k), yb - I(52 * k)), WHITE, -1)
        cv2.circle(img, (hx + d * I(4 * k), hy - I(1 * k)), max(1, I(1.4 * k)), (230, 110, 110), -1)    # kızarmış yanak
    elif mode == 'shout':
        for sx in (-1, 1):
            cv2.line(img, (x + sx * I(6 * k), yb - I(40 * k)), (x + sx * I(14 * k), yb - I(60 * k)), WHD, max(2, I(3 * k)))
        cv2.ellipse(img, (hx + d * I(2 * k), hy + I(3 * k)), (I(2.5 * k), I(3 * k)), 0, 0, 360, (90, 30, 34), -1)
    else:
        cv2.line(img, (x + d * I(6 * k), yb - I(22 * k)), (x + d * I(8 * k), yb - I(66 * k)), GUN, max(1, I(2 * k)))
        cv2.line(img, (x + d * I(8 * k), yb - I(66 * k)), (x + d * I(8 * k), yb - I(72 * k)), (220, 220, 230), 1)
        cv2.line(img, sh, (x + d * I(6 * k), yb - I(30 * k)), WHD, max(2, I(3 * k)))


def barrel(img, x, yb, s):
    cv2.ellipse(img, (x, yb - I(12 * s)), (I(10 * s), I(12 * s)), 0, 0, 360, (132, 84, 44), -1)
    cv2.ellipse(img, (x - I(3 * s), yb - I(12 * s)), (I(3 * s), I(10 * s)), 0, 0, 360, (160, 106, 60), -1)
    for dy in (-7, 7):
        cv2.line(img, (x - I(10 * s), yb - I(12 * s) + I(dy * s)), (x + I(10 * s), yb - I(12 * s) + I(dy * s)), (60, 50, 40), max(1, I(1.6 * s)))


def campfire(img, x, y, t):
    fl = 7 + I(2 * math.sin(t * 14))
    cv2.line(img, (x - 9, y + 2), (x + 9, y - 1), (90, 60, 40), 3); cv2.line(img, (x - 9, y - 1), (x + 9, y + 2), (90, 60, 40), 3)
    cv2.ellipse(img, (x, y - fl // 2), (6, fl), 0, 0, 360, (255, 140, 50), -1); cv2.ellipse(img, (x, y - fl // 3), (3, fl // 2), 0, 0, 360, (255, 230, 150), -1)
    glow(img, x, y, 70, (255, 170, 90), 0.35)


def s_kar(t):
    if t >= NOTURK:
        img = np.zeros((CH, CW, 3), np.uint8); night_camp(img, t); face_confused(img, t, t - NOTURK)
        if NOTURK <= t < K_ST:
            press_text(img, "0 TÜRK", 90, 70, 16, CREAM)
        return minus_stamp(img, t, K_ST)
    img = np.zeros((CH, CW, 3), np.uint8); night_camp(img, t)
    if t < DRINK:                                                                         # ordu gece yürüyor
        u = t - KAR
        for i in range(4):
            x = I(-22 + u * 14 + i * 44)
            big_aus(img, x, 214, 1.05, t, i, d=1, mode='march')
        fx = I(-22 + u * 14 + 3 * 44) + 14                                                # Avusturya bayrağı
        cv2.line(img, (fx, 214 - 40), (fx, 214 - 96), (90, 70, 50), 2)
        for j, c in enumerate(((200, 40, 50), (240, 240, 236), (200, 40, 50))):
            cv2.rectangle(img, (fx + 1, 118 + j * 6 + I(math.sin(t * 6 + j))), (fx + 26, 124 + j * 6 + I(math.sin(t * 6 + j))), c, -1)
        return img
    campfire(img, 90, 212, t)
    if t < SHOUT:                                                                         # içki
        barrel(img, 31, 214, 1.4); barrel(img, 149, 214, 1.4)
        big_aus(img, 62, 216, 0.95, t, 0, d=1, mode='drunk'); big_aus(img, 118, 216, 0.95, t, 2, d=-1, mode='drunk')
        return img
    if t < CHAOS:                                                                         # "Türkler geliyor!"
        u = t - SHOUT
        if I(u * 6) % 2 == 0:
            img[:] = np.clip(img.astype(int) + np.array([40, 0, 0]), 0, 255).astype(np.uint8)
        barrel(img, 90, 216, 1.3)
        big_aus(img, 90, 186, 1.15, t, 0, d=1, mode='shout')
        for k, (x, d) in enumerate(((26, 1), (150, -1))):
            big_aus(img, x, 218, 0.95, t, k, d=d, mode='stand')
            qmark(img, x, 140, t, CREAM)
        return img
    u = t - CHAOS                                                                         # ordu kendi kendine savaşıyor
    rng = np.random.default_rng(I(t * 10))
    for i, x in enumerate((22, 46, 70)):
        big_aus(img, x, 214 + (i % 2) * 4, 1.0, t, i, d=1, mode='fight')
    for i, x in enumerate((110, 134, 158)):
        big_aus(img, x, 214 + (i % 2) * 4, 1.0, t, i + 3, d=-1, mode='fight')
    for _ in range(4):
        fx, fy = I(rng.uniform(70, 110)), I(rng.uniform(160, 190))
        cv2.circle(img, (fx, fy), 2, (255, 220, 120), -1); glow(img, fx, fy, 10, (255, 200, 120), 0.5)
    return np.roll(img, shake(t, CHAOS, 0.35, 4), 1)


# --- Maginot: harita
def europe_map(img):
    img[:] = (40, 70, 110)
    BEL, GER, FRA, EDGE = (214, 184, 90), (130, 124, 112), (78, 106, 178), (24, 20, 30)
    bel = np.array([(0, 84), (112, 84), (104, 124), (60, 132), (0, 126)])
    ger = np.array([(112, 84), (CW, 84), (CW, 216), (148, 216), (126, 170), (104, 124)])
    fra = np.array([(0, 126), (60, 132), (104, 124), (126, 170), (148, 216), (0, 216)])
    for poly, c in ((bel, BEL), (ger, GER), (fra, FRA)):
        cv2.fillPoly(img, [poly], c)
    for poly in (bel, ger, fra):
        cv2.polylines(img, [poly], True, EDGE, 1)
    img[216:] = (30, 26, 36)
    cv2.line(img, (0, 84), (CW, 84), EDGE, 1)


WALL = [(104, 124), (126, 170), (148, 216)]
ARROW = [(162, 102), (120, 96), (76, 104), (50, 136), (46, 162)]


def polyline_part(pts, p):
    seg = [math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]; L = sum(seg) * p; out = [pts[0]]
    for i, sl in enumerate(seg):
        if L >= sl:
            out.append(pts[i + 1]); L -= sl
        else:
            a = L / sl; out.append((I(pts[i][0] + (pts[i + 1][0] - pts[i][0]) * a), I(pts[i][1] + (pts[i + 1][1] - pts[i][1]) * a))); break
    return out


def s_mag(t):
    if t >= FALL:
        img = np.zeros((CH, CW, 3), np.uint8); vgrad(img, [(90, 120, 160), (150, 170, 190)], 0, CH)
        face_sideeye(img, t, t - FALL)
        img = np.roll(img, 18, 0); img[:18] = img[18]
        if t < FALL + 0.9:
            press_text(img, "6 HAFTA", 90, 70, 16, CREAM)
        return minus_stamp(img, t, FALL + 0.9)
    img = np.zeros((CH, CW, 3), np.uint8); europe_map(img)
    pw = min(1.0, (t - MAG) / 1.4)
    wl = polyline_part([(x - 4, y) for x, y in WALL], pw)                                 # dev duvar (sınır boyunca)
    cv2.polylines(img, [np.array(wl)], False, (60, 60, 64), 9)
    cv2.polylines(img, [np.array(wl)], False, (176, 176, 168), 6)
    for j in range(0, 12):                                                                # kuleler
        q = j / 11
        if q <= pw:
            px, py = polyline_part([(x - 4, y) for x, y in WALL], q)[-1]
            cv2.circle(img, (px, py), 3, (110, 110, 106), -1); cv2.circle(img, (px, py), 1, (40, 40, 44), -1)
    cv2.drawMarker(img, (46, 168), (255, 230, 120), cv2.MARKER_STAR, 9, 2)              # Paris
    press_text(img, "PARİS", 46, 182, 6, CREAM)
    if BUILD <= t < AROUND:                                                               # yıllar ve paralar
        u = t - BUILD
        press_text(img, str(min(1939, 1930 + I(u * 4.5))), 90, 66, 14, CREAM)
        for k in range(5):
            p = ((u * 0.9 + k * 0.2) % 1.0); sx, sy = 20, 200; ex, ey = 118, 160
            bx, by = I(sx + (ex - sx) * p), I(sy + (ey - sy) * p - math.sin(p * 3.14) * 30)
            cv2.circle(img, (bx, by), 5, (200, 168, 80), -1); press_text(img, "F", bx, by + 1, 6, (90, 70, 30))
    if t >= AROUND:                                                                       # Almanlar etrafından dolaşıyor
        u = t - AROUND; p = min(1.0, u / 1.4)
        pts = polyline_part(ARROW, p)
        if len(pts) > 1:
            cv2.polylines(img, [np.array(pts)], False, WHITE, 7)
            cv2.polylines(img, [np.array(pts)], False, BAD, 4)
            (ax, ay), (bx, by) = pts[-2], pts[-1]
            ang = math.atan2(by - ay, bx - ax)
            tri = np.array([(I(bx + math.cos(ang) * 8), I(by + math.sin(ang) * 8)), (I(bx + math.cos(ang + 2.3) * 7), I(by + math.sin(ang + 2.3) * 7)), (I(bx + math.cos(ang - 2.3) * 7), I(by + math.sin(ang - 2.3) * 7))])
            cv2.fillPoly(img, [tri], BAD)
        if u > 0.6:
            for x, y in ((118, 150), (130, 182)):
                qmark(img, x, y - 14, t, GOLD)
        if p >= 1.0:
            glow(img, 46, 168, 26, BAD, 0.5)
    return img


# ================================================================= SON KART
_THUMBS = {}


def _thumbs():
    if not _THUMBS:
        spec = [(s_emu, 7.5, (10, 40, 170, 280)), (s_nap, 16.5, (10, 40, 170, 280)),
                (s_kar, 28.0, (10, 40, 170, 280)), (s_mag, 38.0, (10, 40, 170, 280))]
        for k, (fn, tt, (x0, y0, x1, y1)) in enumerate(spec):
            _THUMBS[k] = cv2.resize(fn(tt)[y0:y1, x0:x1], (76, 96), interpolation=cv2.INTER_AREA)
    return _THUMBS


def s_end(t):
    img = new(NIGHT + [(90, 30, 40), (180, 50, 50)], 230); stars(img, t, 200)
    img[230:] = (20, 12, 20)
    th = _thumbs()
    for i, (dx, dy) in enumerate([(9, 8), (95, 8), (9, 110), (95, 110)]):
        if t - END - i * 0.12 > 0:
            glow(img, dx + 38, dy + 48, 60, BAD, 0.22 + 0.1 * math.sin(t * 5 + i))
            cv2.rectangle(img, (dx - 3, dy - 3), (dx + 78, dy + 98), (90, 16, 26), -1)
            cv2.rectangle(img, (dx - 2, dy - 2), (dx + 77, dy + 97), BAD, -1)
            img[dy:dy + 96, dx:dx + 76] = th[i]
            cv2.line(img, (dx + 10, dy + 30), (dx + 30, dy + 52), (240, 240, 250), 1)      # kart çatlağı
            cv2.line(img, (dx + 30, dy + 52), (dx + 24, dy + 70), (240, 240, 250), 1)
            cv2.rectangle(img, (dx + 2, dy + 2), (dx + 14, dy + 14), (20, 12, 20), -1)
            cv2.rectangle(img, (dx + 2, dy + 2), (dx + 14, dy + 14), BAD, 1)
            press_text(img, str(i + 1), dx + 8, dy + 8, 8, BAD)
    return img


def frame_at(t):
    if t < NAP:
        img = s_emu(t)
    elif t < KAR:
        img = s_nap(t)
    elif t < MAG:
        img = s_kar(t)
    elif t < END:
        img = s_mag(t)
    else:
        img = s_end(t)
    img = pal8(img)
    fr = np.ascontiguousarray(cv2.resize(img, (1080, 1920), interpolation=cv2.INTER_NEAREST))
    if t > SIG_T - 0.3:
        k = min(1.0, (t - SIG_T + 0.3) / 0.6); yy = np.arange(1920)[:, None, None]
        fr[:] = (fr * (1 - 0.55 * k * np.clip((yy - 1250) / 300, 0, 1))).astype(np.uint8)
    captions(fr, t, CAPS)
    draw_tags(fr, t)
    signature(fr, t, SIG_T)
    return fr
