"""EŞİK – Tarihin En Aura Anları #1. 8-bit, seslendirmesiz, müzikli (Aura Farming 1:14.5–1:56).
Kesmeler şarkının vuruşlarına oturur: drop 4.0 sn, ara 22.4 sn, ikinci drop 30.12 sn, ölçü 2.176 sn."""
import math, sys
import numpy as np, cv2
sys.path.insert(0, '/home/user/Ismailguler0/.claude/skills/sekiz-bit-aksam-video/scripts')
from pix8 import signature, captions
from ymotor import CW, CH, BAY, XX, YY, set_palette, pal8, glow, press_text, vgrad, flash, shake

SONG_START = 74.5
DUR, FPS, SIG_T = 41.5, 30, 39.1
SHOT, DROP, PAPERS, NINETY = 1.0, 4.0, 6.18, 8.35
FATIH, CHAIN, LAND, F_ST = 10.53, 12.7, 14.88, 17.06
TITANIC, BOATS, BAND, BAND2, DEEP, T_ST = 19.23, 21.41, 22.4, 25.0, 27.4, 28.5
SEYIT, LIFT, FIRE, END = 30.12, 32.3, 34.47, 36.65
MUSIC = dict(style='yok')
CY1, CY2 = 1390, 1478
CAPS = [(0.0, END, "Tarihin En [Aura] Anları #1", 230),
        (0.0, SHOT, "[1912]. Bir başkan adayı...", CY1),
        (SHOT, DROP, "...göğsünden [VURULUYOR]!", CY1),
        (DROP, PAPERS, "Ama kürsüden [inmiyor]", CY1),
        (DROP + 0.5, PAPERS, "\"Beni öldürmeye [bu yetmez!]\"", CY2),
        (PAPERS, NINETY, "Kurşun, cebindeki [konuşma]", CY1),
        (PAPERS, NINETY, "[kağıtlarına] saplanmış", CY2),
        (NINETY, FATIH, "Ve tam [90 dakika] konuşuyor", CY1),
        (FATIH, CHAIN, "[1453]. Haliç zincirle kapalı", CY1),
        (CHAIN, LAND, "Gemiler [geçemiyor]...", CY1),
        (LAND, F_ST, "Fatih gemileri [KARADAN] yürütüyor!", CY1),
        (F_ST, TITANIC, "Bir gecede [70 gemi]", CY1),
        (TITANIC, BOATS, "[1912]. Titanik batıyor", CY1),
        (BOATS, BAND, "Herkes [kaçıyor]...", CY1),
        (BAND, BAND2, "Ama orkestra...", CY1),
        (BAND2, DEEP, "...[çalmaya devam] ediyor", CY1),
        (DEEP, SEYIT, "[Son ana] kadar", CY1),
        (SEYIT, LIFT, "[1915]. Çanakkale. Vinç [vuruldu]!", CY1),
        (LIFT, FIRE, "Anlatılır ki [Seyit Onbaşı]", CY1),
        (LIFT, FIRE, "mermiyi [sırtında] taşıyor", CY2),
        (FIRE, END, "[ATEŞ!]", CY1),
        (END, SIG_T, "Sence en [aura] hangisi?", 1250),
        (END + 0.4, SIG_T, "[1-2-3-4] yorumlara yaz", 1340)]
SFX = [(0.0, 'whoosh'), (SHOT, 'crash'), (SHOT, 'boom'), (DROP, 'glare'), (PAPERS, 'whoosh'), (NINETY, 'boom'), (NINETY + 0.05, 'sparkle'),
       (FATIH, 'whoosh'), (FATIH + 0.2, 'wind'), (CHAIN, 'crash'), (LAND, 'boom'), (LAND + 0.1, 'rumble'), (F_ST, 'boom'), (F_ST + 0.05, 'sparkle'),
       (TITANIC, 'whoosh'), (TITANIC + 0.2, 'wind'), (BAND, 'bell'), (T_ST, 'chime'), (SEYIT, 'boom'), (SEYIT, 'crash'),
       (LIFT, 'rumble'), (FIRE, 'boom'), (FIRE + 0.4, 'farboom'), (FIRE + 0.05, 'sparkle'), (END, 'whoosh'), (SIG_T + 0.05, 'chime')]

set_palette([
    (10, 8, 20), (20, 16, 40), (36, 28, 66), (60, 42, 96), (100, 60, 120), (160, 80, 130), (220, 110, 120), (250, 150, 110),
    (255, 200, 130), (255, 236, 190), (12, 30, 54), (18, 50, 84), (30, 78, 118), (60, 120, 160), (120, 180, 210), (230, 246, 250),
    (236, 188, 150), (200, 140, 104), (150, 96, 70), (110, 70, 50), (70, 46, 34), (40, 28, 24),
    (60, 64, 76), (100, 106, 118), (150, 156, 168), (210, 214, 222), (246, 242, 232),
    (226, 52, 44), (150, 26, 30), (90, 16, 26), (255, 120, 40), (255, 214, 60), (120, 130, 70), (80, 88, 50), (44, 40, 60)])

SKIN, SKIN_D = (236, 188, 150), (200, 140, 104)
OUT = (10, 8, 20)
GOLD, CREAM, RED = (255, 214, 60), (255, 236, 190), (226, 52, 44)
DUSK = [(36, 28, 66), (60, 42, 96), (100, 60, 120), (160, 80, 130), (220, 110, 120), (250, 150, 110)]
NIGHT = [(10, 8, 20), (20, 16, 40), (36, 28, 66), (60, 42, 96)]
_r = np.random.default_rng(3)
STARS = [(int(_r.uniform(0, CW)), int(_r.uniform(0, 150)), _r.random()) for _ in range(60)]


BEAT0, BEAT = 3.99, 0.5442          # şarkı vuruşları (video zamanı)


def beat(t, after=0.0):
    """Vuruştan hemen sonra 1'den 0'a sönen nabız (drop'tan önce ve aradaki sakin kısımda 0)."""
    if t < BEAT0 or 22.4 <= t < 30.12 or t >= END:
        return 0.0
    u = ((t - BEAT0) % BEAT) / BEAT
    return math.exp(-u * 6)


def ss(e):
    e = min(1.0, max(0.0, e)); return e * e * (3 - 2 * e)


def new(stops, y1=CH):
    img = np.zeros((CH, CW, 3), np.uint8); vgrad(img, stops, 0, y1); return img


def stars(img, t, ymax=150):
    for x, y, p in STARS:
        if y < ymax and math.sin(t * 3 + p * 20) > -0.3:
            img[y, x] = CREAM if p > 0.6 else (150, 156, 168)


def sea(img, y0, t, top=(30, 78, 118), bot=(12, 30, 54), hl=(120, 180, 210)):
    vgrad(img, [top, bot], y0, CH)
    for k in range(40):
        y = y0 + 2 + (k * 7) % (CH - y0 - 2)
        x = int((k * 53 + t * (8 + k % 5)) % (CW + 20)) - 10
        cv2.line(img, (x, y), (x + 4 + k % 5, y), hl if k % 3 else top, 1)


def stamp(img, t, t0, txt="AURA +1000", y=72, col=GOLD):
    u = t - t0
    if u < 0:
        return
    bt = beat(t)
    sz = 16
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
    press_text(img, txt, 90 + shake(t, t0, 0.3, 3), y, sz, col)
    for k in range(int(6 * bt)):                                         # vuruşta kıvılcım
        a = k * 1.05 + t; px, py = int(90 + math.cos(a) * (40 + 30 * (1 - bt))), int(y + math.sin(a) * 18)
        if 0 <= px < CW and 0 <= py < CH:
            img[py, px] = GOLD


def figure(img, x, yb, h, coat, hat=None, must=False, arms='down', ph=0.0, skin=SKIN, legs=None):
    """Önden küçük piksel insan, ayak tabanı yb, boy h."""
    k = h / 40; hr = max(2, int(5 * k)); hy = int(yb - h + hr)
    lg = legs or tuple(int(c * 0.6) for c in coat)
    sw = int(2 * k * math.sin(ph))
    cv2.rectangle(img, (int(x - 4 * k), int(yb - 16 * k)), (int(x - 1 * k), yb), lg, -1)
    cv2.rectangle(img, (int(x + 1 * k), int(yb - 16 * k)), (int(x + 4 * k), yb), lg, -1)
    cv2.rectangle(img, (int(x - 6 * k), hy + hr), (int(x + 6 * k), int(yb - 15 * k)), coat, -1)
    if arms == 'down':
        cv2.line(img, (int(x - 7 * k), hy + hr + 1), (int(x - 8 * k), int(yb - 18 * k) + sw), coat, max(1, int(2 * k)))
        cv2.line(img, (int(x + 7 * k), hy + hr + 1), (int(x + 8 * k), int(yb - 18 * k) - sw), coat, max(1, int(2 * k)))
    elif arms == 'pull':
        cv2.line(img, (int(x - 6 * k), hy + hr + 2), (int(x - 14 * k), int(hy + hr + 6 * k) + sw), coat, max(1, int(2 * k)))
        cv2.line(img, (int(x + 6 * k), hy + hr + 2), (int(x - 12 * k), int(hy + hr + 8 * k) + sw), coat, max(1, int(2 * k)))
    cv2.circle(img, (x, hy), hr, skin, -1)
    if must:
        cv2.line(img, (x - max(1, hr // 2), hy + hr // 2), (x + max(1, hr // 2), hy + hr // 2), (40, 28, 24), 1)
    if hat == 'fez':
        cv2.rectangle(img, (x - hr + 1, hy - hr - int(3 * k)), (x + hr - 1, hy - hr + 1), RED, -1)
    elif hat == 'kabalak':
        cv2.ellipse(img, (x, hy - hr + 1), (hr + 1, int(hr * 0.8)), 0, 180, 360, (120, 130, 70), -1)
    elif hat == 'cap':
        cv2.rectangle(img, (x - hr, hy - hr - 1), (x + hr, hy - hr + 1), (44, 40, 60), -1)


# ================================================================ 1) ROOSEVELT
def stage_bg(img, t, bright):
    for x in range(0, CW, 6):                                     # perde
        c = (90, 16, 26) if (x // 6) % 2 else (150, 26, 30)
        cv2.rectangle(img, (x, 0), (x + 5, 200), c, -1)
    img[:200] = (img[:200] * (0.45 + 0.35 * bright)).astype(np.uint8)
    pts = np.array([[60, 0], [120, 0], [150, 200], [30, 200]])
    m = np.zeros((CH, CW), np.uint8); cv2.fillPoly(m, [pts], 1)
    m = (m > 0) & (BAY < 0.25 + 0.35 * bright)
    img[m] = (img[m] * 0.4 + np.array(CREAM) * 0.6).astype(np.uint8)
    cv2.rectangle(img, (0, 200), (CW, CH), (40, 28, 24), -1)
    for i in range(0, CW, 20):                                    # bayrak süsü (kırmızı-beyaz yarım daire)
        for j, c in enumerate((RED, (246, 242, 232), RED)):
            cv2.ellipse(img, (i + 10, 6), (10 - j * 3, 9 - j * 3), 0, 0, 180, c, -1)


def roosevelt(img, x, y, fist=0.0, hurt=0.0):
    suit = (44, 40, 60)
    cv2.ellipse(img, (x, y + 66), (34, 30), 0, 180, 360, suit, -1)                       # omuzlar
    cv2.rectangle(img, (x - 34, y + 66), (x + 34, y + 110), suit, -1)
    cv2.fillPoly(img, [np.array([[x - 8, y + 36], [x + 8, y + 36], [x, y + 62]])], (246, 242, 232))
    cv2.line(img, (x, y + 40), (x, y + 60), RED, 2)
    cv2.rectangle(img, (x - 6, y + 28), (x + 6, y + 38), SKIN_D, -1)                    # boyun
    cv2.ellipse(img, (x, y + 14), (13, 16), 0, 0, 360, SKIN, -1)                         # kafa
    cv2.ellipse(img, (x + 4, y + 16), (8, 12), 0, -60, 60, SKIN_D, 1)
    cv2.ellipse(img, (x, y + 2), (13, 7), 0, 180, 360, (70, 46, 34), -1)                 # saç
    cv2.circle(img, (x - 13, y + 16), 3, SKIN_D, -1); cv2.circle(img, (x + 13, y + 16), 3, SKIN_D, -1)
    for gx in (x - 5, x + 5):                                                             # gözlük
        cv2.circle(img, (gx, y + 13), 3, OUT, 1); img[y + 13, gx] = OUT
    cv2.line(img, (x - 2, y + 13), (x + 2, y + 13), OUT, 1)
    cv2.ellipse(img, (x, y + 23), (8, 3), 0, 0, 360, (110, 70, 50), -1)                  # bıyık
    cv2.line(img, (x - 3, y + 7), (x - 7, y + 6 + int(2 * fist)), (70, 46, 34), 1)
    cv2.line(img, (x + 3, y + 7), (x + 7, y + 6 + int(2 * fist)), (70, 46, 34), 1)
    if hurt > 0:                                                                          # göğüste delik
        cv2.circle(img, (x - 18, y + 58), 2 + int(2 * min(1, hurt)), RED, -1)
        cv2.circle(img, (x - 18, y + 58), 1, (90, 16, 26), -1)
    if hurt > 0 and fist <= 0:                                                            # el göğüste
        cv2.line(img, (x - 30, y + 90), (x - 20, y + 62), suit, 6); cv2.circle(img, (x - 19, y + 60), 4, SKIN, -1)
    if fist > 0:                                                                          # yumruk havada
        e = ss(fist); fx, fy = int(x + 30 + 8 * e), int(y + 70 - 60 * e)
        cv2.line(img, (x + 28, y + 70), (fx, fy), suit, 8); cv2.circle(img, (fx, fy - 2), 5, SKIN, -1)


def s_roosevelt(t):
    bright = 0.35 if t < DROP else 1.0
    img = np.zeros((CH, CW, 3), np.uint8); stage_bg(img, t, bright)
    if t >= PAPERS and t < NINETY:
        return s_papers(t)
    sx = shake(t, SHOT, 0.5, 5)
    stag = int(6 * math.exp(-(t - SHOT) * 2)) if SHOT <= t < DROP else 0
    fist = (t - DROP) / 0.5 if t >= DROP else 0
    hurt = (t - SHOT) / 0.3 if t >= SHOT else 0
    if t >= NINETY:
        fist = 1.0 + 0.0 * t
    roosevelt(img, 90 + sx - stag, 92 + stag // 2 + int(math.sin(t * 2) * 1), fist, hurt)
    cv2.rectangle(img, (58, 160), (122, 206), (110, 70, 50), -1)                           # kürsü
    cv2.rectangle(img, (58, 160), (122, 166), (150, 96, 70), -1)
    cv2.rectangle(img, (58, 160), (122, 206), OUT, 1)
    cv2.ellipse(img, (90, 182), (12, 9), 0, 0, 360, GOLD, 1)
    if bright > 0.5:
        glow(img, 90, 110, 60, CREAM, 0.15)
    img[226:] = (20, 16, 40)
    for i in range(14):                                                                    # kalabalık
        hx = 6 + i * 13; bob = int(2 * abs(math.sin(t * 6 + i))) if t >= NINETY else 0
        cv2.circle(img, (hx, 214 - bob), 7, (20, 16, 40), -1)
        cv2.ellipse(img, (hx, 232 - bob), (9, 12), 0, 180, 360, (20, 16, 40), -1)
        if t >= NINETY and i % 3 == 0:
            cv2.line(img, (hx + 5, 222 - bob), (hx + 8, 200 - bob), (20, 16, 40), 2)
    for i in range(9):                                                                     # ön sıra (büyük siluetler)
        hx = 10 + i * 21; bob = int(3 * abs(math.sin(t * 6 + i * 1.7))) if t >= NINETY else 0
        cv2.circle(img, (hx, 262 - bob), 11, (10, 8, 20), -1)
        cv2.ellipse(img, (hx, 300 - bob), (15, 30), 0, 0, 360, (10, 8, 20), -1)
        if t >= NINETY and i % 2:
            cv2.line(img, (hx + 9, 280 - bob), (hx + 14, 240 - bob), (10, 8, 20), 4)
    if SHOT <= t < SHOT + 0.12:                                                           # namlu ateşi
        cv2.circle(img, (20, 200), 8, CREAM, -1); cv2.circle(img, (20, 200), 4, (246, 242, 232), -1)
        flash(img, CREAM, 0.55)
    if t >= NINETY:
        cx, cy = 150, 150                                                                  # saat: 90 dk
        cv2.circle(img, (cx, cy), 14, (246, 242, 232), -1); cv2.circle(img, (cx, cy), 14, OUT, 1)
        a = (t - NINETY) * 6
        cv2.line(img, (cx, cy), (int(cx + 10 * math.sin(a)), int(cy - 10 * math.cos(a))), OUT, 1)
        cv2.line(img, (cx, cy), (int(cx + 6 * math.sin(a / 12)), int(cy - 6 * math.cos(a / 12))), RED, 2)
        stamp(img, t, NINETY)
    return img


def s_papers(t):
    img = new([(40, 28, 24), (70, 46, 34)])
    u = t - PAPERS; z = 1.0 + 0.06 * u
    cx, cy = 90, 135
    for k in range(4, -1, -1):                                                             # katlanmış kağıt destesi
        w, h = int(62 * z), int(84 * z); ox, oy = k * 2, k * 2
        cv2.rectangle(img, (cx - w // 2 + ox, cy - h // 2 + oy), (cx + w // 2 + ox, cy + h // 2 + oy), (246, 242, 232) if k == 0 else (210, 214, 222), -1)
        cv2.rectangle(img, (cx - w // 2 + ox, cy - h // 2 + oy), (cx + w // 2 + ox, cy + h // 2 + oy), (100, 106, 118), 1)
    w, h = int(62 * z), int(84 * z)
    for j in range(9):
        yy = cy - h // 2 + 10 + j * int(8 * z)
        cv2.line(img, (cx - w // 2 + 6, yy), (cx + w // 2 - 6 - (j * 9) % 18, yy), (100, 106, 118), 1)
    press_text(img, "KONUŞMA", cx, cy - h // 2 - 8, 8, CREAM)
    hx, hy = cx + 6, cy + 4                                                                # kurşun deliği
    cv2.circle(img, (hx, hy), 7, (150, 96, 70), -1); cv2.circle(img, (hx, hy), 5, (40, 28, 24), -1); cv2.circle(img, (hx, hy), 2, OUT, -1)
    for a in range(0, 360, 45):
        r = math.radians(a); cv2.line(img, (hx + int(5 * math.cos(r)), hy + int(5 * math.sin(r))), (hx + int(10 * math.cos(r)), hy + int(10 * math.sin(r))), (100, 106, 118), 1)
    cv2.rectangle(img, (cx - 40, cy + 54), (cx + 10, cy + 66), (60, 64, 76), -1)          # gözlük kutusu
    cv2.rectangle(img, (cx - 40, cy + 54), (cx + 10, cy + 66), OUT, 1)
    k = 0.5 + 0.5 * math.sin(t * 6)
    cv2.circle(img, (hx, hy), int(16 + 4 * k), RED, 1)
    if u < 0.12:
        flash(img, CREAM, 0.4)
    return img


# ================================================================ 2) FATİH
def galley(img, x, y, s=1.0, sail=(246, 242, 232), flag=RED, oar_ph=0.0, tilt=0.0):
    L = int(40 * s)
    def R(px, py):
        c, sn = math.cos(tilt), math.sin(tilt)
        return (int(x + px * c - py * sn), int(y + px * sn + py * c))
    hull = np.array([R(-L, -3), R(L, -3), R(L - 6 * s, 6 * s), R(-L + 6 * s, 6 * s)], np.int32)
    cv2.fillPoly(img, [hull], (110, 70, 50)); cv2.polylines(img, [hull], True, OUT, 1)
    cv2.line(img, R(-L, -3), R(L, -3), (200, 140, 104), 1)
    for k in range(7):
        ox = -L + 10 * s + k * 10 * s; a = 0.5 * math.sin(oar_ph + k * 0.3)
        p0 = R(ox, 2 * s); p1 = R(ox - 4 * s + a * 4, 12 * s)
        cv2.line(img, p0, p1, (200, 140, 104), 1)
    cv2.line(img, R(0, -3), R(0, -34 * s), (70, 46, 34), 1)
    sp = np.array([R(-2, -32 * s), R(20 * s, -10 * s), R(-14 * s, -8 * s)], np.int32)
    cv2.fillPoly(img, [sp], sail); cv2.polylines(img, [sp], True, OUT, 1)
    fp = np.array([R(0, -34 * s), R(8 * s, -32 * s), R(0, -30 * s)], np.int32); cv2.fillPoly(img, [fp], flag)


def city_far(img, base):
    for i, (x, w, h) in enumerate([(100, 20, 26), (122, 12, 40), (136, 26, 30), (160, 22, 22)]):
        cv2.rectangle(img, (x, base - h), (x + w, base), (60, 42, 96), -1)
    cv2.ellipse(img, (148, base - 30), (13, 12), 0, 180, 360, (60, 42, 96), -1)          # kubbe
    cv2.rectangle(img, (90, base - 14), (CW, base), (100, 60, 120), -1)                  # sur
    for x in range(90, CW, 6):
        cv2.rectangle(img, (x, base - 17), (x + 3, base - 14), (100, 60, 120), -1)
    for x in (104, 126, 140, 164):
        img[base - 8, x] = (255, 200, 130)


def s_fatih(t):
    if t >= LAND:
        return s_land(t)
    img = new(DUSK, 150); stars(img, t, 40)
    cv2.circle(img, (40, 132), 12, (255, 200, 130), -1); glow(img, 40, 132, 50, (255, 200, 130), 0.3)
    city_far(img, 150)
    sea(img, 150, t)
    sx = shake(t, CHAIN, 0.4, 4)
    for i in range(40, CW, 6):                                                            # zincir
        yy = 196 + int(2 * math.sin(i * 0.3 + t))
        cv2.ellipse(img, (i + sx, yy), (3, 2), 0, 0, 360, (150, 156, 168), 1)
    for i in range(40, CW, 30):
        cv2.rectangle(img, (i - 3 + sx, 192), (i + 3 + sx, 198), (110, 70, 50), -1)
    galley(img, 140, 175, 0.7, (150, 26, 30), GOLD, t * 2)                                # Bizans gemisi
    gx = -30 + min(t - FATIH, CHAIN - FATIH) / (CHAIN - FATIH) * 72 - (3 * math.exp(-(t - CHAIN) * 4) if t > CHAIN else 0)
    galley(img, int(gx + sx), 210, 1.0, (246, 242, 232), RED, t * 4)
    if t >= CHAIN:
        press_text(img, "!", int(gx) + 18, 150, 16, RED)
    return img


def s_land(t):
    u = t - LAND
    img = new(NIGHT + [(100, 60, 120)], 250); stars(img, t, 120)
    cv2.circle(img, (150, 40), 9, (255, 236, 190), -1); glow(img, 150, 40, 30, CREAM, 0.25)
    hill = [(x, int(200 - 70 * math.exp(-((x - 90) / 55) ** 2))) for x in range(0, CW + 1, 4)]
    poly = np.array(hill + [(CW, CH), (0, CH)], np.int32)
    cv2.fillPoly(img, [poly], (40, 28, 24))
    cv2.polylines(img, [np.array(hill, np.int32)], False, (110, 70, 50), 1)
    for x in range(4, CW, 9):                                                             # yağlı kütükler
        y = int(200 - 70 * math.exp(-((x - 90) / 55) ** 2))
        cv2.circle(img, (x, y + 2), 2, (150, 96, 70), -1)
    for k in range(3):                                                                    # tepeden geçen gemiler
        p = (u * 0.13 + k * 0.33) % 1.0; x = -20 + p * 220
        y = 200 - 70 * math.exp(-((x - 90) / 55) ** 2)
        dy = 140 * (x - 90) / 55 ** 2 * math.exp(-((x - 90) / 55) ** 2)
        galley(img, int(x), int(y - 7), 0.8, (246, 242, 232), RED, 0, math.atan(dy))
        for j in range(3):                                                                # çeken askerler + meşale
            fx = int(x + 34 + j * 7); fy = int(200 - 70 * math.exp(-((fx - 90) / 55) ** 2))
            figure(img, fx, fy, 12, (150, 26, 30), 'fez', arms='pull', ph=t * 8 + j)
        tx = int(x + 56); ty = int(200 - 70 * math.exp(-((tx - 90) / 55) ** 2)) - 14
        cv2.circle(img, (tx, ty), 2, (255, 120, 40), -1); glow(img, tx, ty, 16, (255, 200, 130), 0.3)
    sea_y = 250
    sea(img, sea_y, t)
    press_text(img, "HALİÇ", 150, 262, 8, CREAM)
    if u < 0.15:
        flash(img, CREAM, 0.6 * (1 - u / 0.15))
    if t >= F_ST:
        stamp(img, t, F_ST)
    return img


# ================================================================ 3) TİTANİK
def titanic_layer(L=150):
    lay = np.zeros((CH, CW, 3), np.uint8); x0, y0 = (CW - L) // 2, 160
    hull = np.array([[x0, y0], [x0 + L, y0], [x0 + L - 8, y0 + 22], [x0 + 6, y0 + 22]], np.int32)
    cv2.fillPoly(lay, [hull], (20, 16, 40))
    cv2.rectangle(lay, (x0 + 6, y0 + 18), (x0 + L - 8, y0 + 22), (150, 26, 30), -1)
    cv2.rectangle(lay, (x0 + 18, y0 - 10), (x0 + L - 22, y0), (246, 242, 232), -1)
    cv2.rectangle(lay, (x0 + 30, y0 - 16), (x0 + L - 40, y0 - 10), (210, 214, 222), -1)
    for k in range(4):                                                                    # bacalar
        fx = x0 + 36 + k * 22
        cv2.rectangle(lay, (fx, y0 - 34), (fx + 8, y0 - 16), (250, 150, 110), -1)
        cv2.rectangle(lay, (fx, y0 - 34), (fx + 8, y0 - 30), (20, 16, 40), -1)
    for r in (y0 - 6, y0 + 6, y0 + 12):
        for x in range(x0 + 12, x0 + L - 12, 5):
            lay[r, x] = (255, 214, 60) if r > y0 else (255, 200, 130)
    return lay, (x0 + L // 2, y0 + 10)


_TL = titanic_layer()


def draw_titanic(img, ang, sink, scale=1.0):
    lay, (cx, cy) = _TL
    M = cv2.getRotationMatrix2D((cx, cy), -ang, scale); M[1, 2] += sink
    w = cv2.warpAffine(lay, M, (CW, CH), flags=cv2.INTER_NEAREST)
    m = w.sum(-1) > 0; img[m] = w[m]


def s_titanic(t):
    if BAND <= t < DEEP:
        return s_band(t)
    img = new(NIGHT, 180); stars(img, t, 160)
    if t < BAND:
        ang, sink = 4 + (t - TITANIC) * 1.2, 4 + (t - TITANIC) * 2
    else:
        ang, sink = 14 + (t - DEEP) * 3, 14 + (t - DEEP) * 4
    draw_titanic(img, ang, sink)
    wl = 180
    sub = img[wl:].copy(); sea(img, wl, t, (18, 50, 84), (10, 8, 20), (60, 120, 160))
    m = (sub.sum(-1) > 0) & (BAY[wl:] < 0.3)
    img[wl:][m] = (sub[m] * 0.5).astype(np.uint8)
    for k in range(int(ang * 2)):
        x = 30 + (k * 23) % 120; img[wl + (k % 3), x] = (230, 246, 250)
    if t >= BOATS:                                                                         # filikalar
        for k, bx in enumerate((30, 120)):
            x = int(bx + (k * 2 - 1) * (t - BOATS) * 6); y = 256 + k * 14
            cv2.ellipse(img, (x, y), (16, 4), 0, 0, 180, (246, 242, 232), -1)
            for j in range(4):
                figure(img, x - 9 + j * 6, y, 8, (60, 64, 76))
    if t >= T_ST:
        stamp(img, t, T_ST, col=CREAM)
    return img


def musician(img, x, yb, inst, t, ph, H=46):
    figure(img, x, yb, H, (20, 16, 40), 'cap', arms='none', legs=(20, 16, 40))
    k = H / 40; hy = int(yb - H + 5 * k)
    if inst == 'violin':
        cv2.ellipse(img, (x - 6, hy + 9), (5, 3), -30, 0, 360, (150, 96, 70), -1)
        cv2.line(img, (x - 2, hy + 7), (x + 6, hy + 3), (40, 28, 24), 1)
        b = math.sin(t * 6 + ph) * 5
        cv2.line(img, (int(x - 14 + b), hy + 4), (int(x + 2 + b), hy + 14), (246, 242, 232), 1)
        cv2.line(img, (x + 5, hy + 8), (int(x - 4 + b), hy + 11), (20, 16, 40), 2)
    else:
        cv2.ellipse(img, (x + 2, yb - 12), (6, 10), 0, 0, 360, (150, 96, 70), -1)
        cv2.line(img, (x + 2, yb - 22), (x + 2, yb - 34), (40, 28, 24), 1)
        b = math.sin(t * 4 + ph) * 6
        cv2.line(img, (int(x - 8 + b), yb - 14), (int(x + 12 + b), yb - 10), (246, 242, 232), 1)


def s_band(t):
    lay = new(NIGHT, 140); stars(lay, t, 130)
    sea(lay, 140, t, (18, 50, 84), (10, 8, 20), (60, 120, 160))
    cv2.rectangle(lay, (-40, 170), (CW + 40, CH), (110, 70, 50), -1)                      # güverte
    for y in range(174, CH, 7):
        cv2.line(lay, (-40, y), (CW + 40, y), (70, 46, 34), 1)
    cv2.rectangle(lay, (-40, 154), (CW + 40, 158), (246, 242, 232), -1)                   # parmaklık
    for x in range(-40, CW + 40, 10):
        cv2.line(lay, (x, 158), (x, 170), (246, 242, 232), 1)
    flick = 1.0 if (int(t * 7) % 9) else 0.4
    for lx in (20, 160):
        cv2.line(lay, (lx, 170), (lx, 112), (60, 64, 76), 2)
        cv2.circle(lay, (lx, 110), 4, (255, 214, 60), -1)
        glow(lay, lx, 112, 40, (255, 200, 130), 0.3 * flick)
    for i, (x, inst) in enumerate([(46, 'violin'), (76, 'cello'), (106, 'violin'), (136, 'violin')]):
        musician(lay, x, 208, inst, t, i)
    for k in range(6):                                                                    # notalar
        p = ((t - BAND) * 0.5 + k / 6) % 1.0
        nx, ny = int(30 + k * 24 + 8 * math.sin(p * 6 + k)), int(150 - p * 120)
        cv2.circle(lay, (nx, ny), 2, CREAM, -1); cv2.line(lay, (nx + 2, ny), (nx + 2, ny - 7), CREAM, 1)
    ang = 3 + (t - BAND) * 0.8
    M = cv2.getRotationMatrix2D((90, 180), -ang, 1.1)
    img = cv2.warpAffine(lay, M, (CW, CH), flags=cv2.INTER_NEAREST, borderMode=cv2.BORDER_REPLICATE)
    img = (img * flick if flick < 1 else img).astype(np.uint8)
    return img


# ================================================================ 4) SEYİT ONBAŞI
def battleship(img, x, y, s=1.0):
    cv2.fillPoly(img, [np.array([[x - 30 * s, y], [x + 30 * s, y], [x + 24 * s, y + 6 * s], [x - 26 * s, y + 6 * s]], np.int32)], (60, 64, 76))
    cv2.rectangle(img, (int(x - 10 * s), int(y - 8 * s)), (int(x + 12 * s), y), (60, 64, 76), -1)
    for k in (-4, 4):
        cv2.rectangle(img, (int(x + k * s), int(y - 16 * s)), (int(x + (k + 3) * s), int(y - 8 * s)), (60, 64, 76), -1)
    cv2.line(img, (int(x + 12 * s), int(y - 4 * s)), (int(x + 22 * s), int(y - 6 * s)), (60, 64, 76), 1)


def fort_bg(img, t):
    vgrad(img, DUSK, 0, 160); stars(img, t, 30)
    sea(img, 160, t)
    for i, bx in enumerate((40, 100, 150)):
        battleship(img, bx, 158 - i, 0.6 + 0.1 * i)
        if (t * 1.3 + i * 0.7) % 2.0 < 0.1:
            cv2.circle(img, (int(bx + 14), 152), 3, CREAM, -1)
    cv2.rectangle(img, (0, 196), (CW, CH), (110, 106, 100), -1)                          # tabya taşları
    for y in range(196, CH, 8):
        off = 0 if (y // 8) % 2 else 6
        for x in range(-6 + off, CW, 12):
            cv2.rectangle(img, (x, y), (x + 11, y + 7), (100, 106, 118), -1)
            cv2.rectangle(img, (x, y), (x + 11, y + 7), (60, 64, 76), 1)
    cv2.rectangle(img, (0, 188), (CW, 196), (150, 156, 168), -1)


def cannon(img, x, y, recoil=0):
    x -= recoil
    cv2.line(img, (x, y), (x + 50, y - 16), (44, 40, 60), 9)
    cv2.line(img, (x, y), (x + 50, y - 16), (100, 106, 118), 1)
    cv2.circle(img, (x + 4, y + 6), 9, (70, 46, 34), -1); cv2.circle(img, (x + 4, y + 6), 9, OUT, 1)
    cv2.circle(img, (x + 4, y + 6), 2, (150, 96, 70), -1)


def shell(img, x, y, ang=0.0, s=1.0):
    c, sn = math.cos(ang), math.sin(ang)
    def R(px, py): return (int(x + px * c - py * sn), int(y + px * sn + py * c))
    body = np.array([R(-12 * s, -5 * s), R(6 * s, -5 * s), R(12 * s, 0), R(6 * s, 5 * s), R(-12 * s, 5 * s)], np.int32)
    cv2.fillPoly(img, [body], (150, 156, 168)); cv2.polylines(img, [body], True, OUT, 1)
    cv2.line(img, R(-9 * s, -5 * s), R(-9 * s, 5 * s), (255, 200, 130), 2)


def seyit(img, x, yb, lift, t):
    """Seyit Onbaşı: güçlü, bıyıklı, kabalaklı. lift 0..1 (mermiyi sırtlama)."""
    e = ss(lift); crouch = int(8 * (1 - e)) if lift < 1 else 0
    figure(img, x, yb + crouch // 2, 46 - crouch, (120, 130, 70), 'kabalak', must=True, arms='none', legs=(80, 88, 50))
    k = (46 - crouch) / 40; hy = int(yb + crouch // 2 - (46 - crouch) + 5 * k)
    sy = int(yb - 14 + (hy + 8 - yb + 14) * e)
    shell(img, x - 4, sy, -0.15 * e, 1.3)
    cv2.line(img, (x - 6, hy + 10), (x - 14, sy), (120, 130, 70), 3)
    cv2.line(img, (x + 6, hy + 10), (x + 12, sy + 2), (120, 130, 70), 3)
    cv2.circle(img, (x - 14, sy), 2, SKIN, -1); cv2.circle(img, (x + 12, sy + 2), 2, SKIN, -1)


def s_seyit(t):
    img = np.zeros((CH, CW, 3), np.uint8); fort_bg(img, t)
    sx = shake(t, SEYIT, 0.5, 5)
    cv2.line(img, (150 + sx, 188), (166 + sx, 120), (60, 64, 76), 3)                      # kırık vinç
    cv2.line(img, (166 + sx, 120), (140 + sx, 140), (60, 64, 76), 2)
    if t < SEYIT + 0.6:
        r = int(4 + (t - SEYIT) * 50)
        cv2.circle(img, (158, 150), r, (255, 120, 40), -1); cv2.circle(img, (158, 150), max(1, r - 6), CREAM, -1)
        if t < SEYIT + 0.15:
            flash(img, CREAM, 0.6)
    for k in range(3):                                                                     # duman
        sy = int(150 - ((t - SEYIT) * 12 + k * 12) % 60)
        cv2.circle(img, (160 + k * 4, sy), 6, (100, 106, 118), -1)
    rec = int(8 * math.exp(-(t - FIRE) * 6)) if t >= FIRE else 0
    cannon(img, 20, 196, rec)
    if t < LIFT:
        shell(img, 104, 200, 0, 1.3)
        figure(img, 80, 210, 46, (120, 130, 70), 'kabalak', must=True, legs=(80, 88, 50))
    elif t < FIRE:
        seyit(img, 96, 212, (t - LIFT) / 1.2, t)
        if t > LIFT + 0.6:
            press_text(img, "215 KG", 96 + shake(t, LIFT + 0.6, 0.3, 2), 140, 10, RED)
    else:
        figure(img, 96, 212, 46, (120, 130, 70), 'kabalak', must=True, legs=(80, 88, 50))
        u = t - FIRE
        if u < 0.25:
            cv2.circle(img, (72, 176), 10, CREAM, -1); cv2.circle(img, (72, 176), 16, (255, 120, 40), 2)
            flash(img, CREAM, 0.5 * (1 - u / 0.25))
        if 0.4 < u < 1.2:                                                                  # uzak gemide patlama
            r = int((u - 0.4) * 16); cv2.circle(img, (150, 152), r, (255, 120, 40), -1); cv2.circle(img, (150, 152), max(1, r - 4), CREAM, -1)
        stamp(img, t, FIRE)
    return img


# ================================================================ SON
def icon_box(img, x, y, n, draw):
    cv2.rectangle(img, (x, y), (x + 70, y + 60), (20, 16, 40), -1); cv2.rectangle(img, (x, y), (x + 70, y + 60), (255, 200, 130), 1)
    sub = np.zeros((60, 70, 3), np.uint8); draw(sub); img[y:y + 60, x:x + 70][sub.sum(-1) > 0] = sub[sub.sum(-1) > 0]
    press_text(img, str(n), x + 8, y + 9, 8, GOLD)


def ic1(s):
    cv2.rectangle(s, (22, 34), (48, 56), (110, 70, 50), -1); cv2.circle(s, (35, 22), 8, SKIN, -1)
    cv2.ellipse(s, (35, 26), (5, 2), 0, 0, 360, (110, 70, 50), -1); cv2.rectangle(s, (24, 30), (46, 36), (44, 40, 60), -1)


def ic2(s):
    pts = [(x, int(50 - 26 * math.exp(-((x - 35) / 22) ** 2))) for x in range(0, 71, 3)]
    cv2.fillPoly(s, [np.array(pts + [(70, 60), (0, 60)], np.int32)], (70, 46, 34))
    cv2.fillPoly(s, [np.array([[24, 22], [46, 22], [42, 28], [28, 28]], np.int32)], (110, 70, 50))
    cv2.fillPoly(s, [np.array([[35, 6], [48, 20], [26, 20]], np.int32)], (246, 242, 232))


def ic3(s):
    cv2.fillPoly(s, [np.array([[6, 30], [62, 40], [58, 48], [6, 38]], np.int32)], (20, 16, 40))
    for k in range(4):
        cv2.rectangle(s, (16 + k * 10, 20 + k * 2), (21 + k * 10, 32 + k * 2), (250, 150, 110), -1)
    cv2.rectangle(s, (0, 44), (70, 60), (18, 50, 84), -1)


def ic4(s):
    cv2.fillPoly(s, [np.array([[14, 24], [44, 24], [56, 30], [44, 36], [14, 36]], np.int32)], (150, 156, 168))
    cv2.line(s, (20, 24), (20, 36), (255, 200, 130), 2)


def s_end(t):
    img = new(NIGHT + [(100, 60, 120), (220, 110, 120)], 230); stars(img, t, 200)
    img[230:] = (20, 16, 40)
    press_text(img, "SENCE?", 90, 34, 12, GOLD)
    a = min(1.0, (t - END) / 0.4)
    for i, (dx, dy, fn) in enumerate([(14, 56, ic1), (96, 56, ic2), (14, 126, ic3), (96, 126, ic4)]):
        if t - END > i * 0.18:
            icon_box(img, dx, dy, i + 1, fn)
    return img


def frame_at(t):
    if t < FATIH:
        img = s_roosevelt(t)
    elif t < TITANIC:
        img = s_fatih(t)
    elif t < SEYIT:
        img = s_titanic(t)
    elif t < END:
        img = s_seyit(t)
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
