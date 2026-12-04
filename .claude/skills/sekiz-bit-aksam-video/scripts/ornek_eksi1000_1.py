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
        (JAM, RETREAT, "Emular [dağılıp] kaçıyor...", CY1),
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
    if t < FLEE:                                                                          # 16. sn: tavşan istilası, kırmızı flaş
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


# ================================================================= SON KART
_THUMBS = {}


def _thumbs():
    if not _THUMBS:
        spec = [(s_emu, 5.0, (0, 40, 180, 280)), (s_nap, 16.5, (10, 60, 170, 300)),
                (s_kar, 26.0, (0, 60, 160, 300)), (s_mag, 36.0, (0, 30, 180, 270))]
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
    signature(fr, t, SIG_T)
    return fr
