"""EŞİK – Felaketten 10 Saniye Önce #3: Pompeii. 8-bit, seslendirmesiz (müziği kullanıcı ekler).
Yapı Çernobil v2 ile aynı: 0-3,4 sn kanca (ileri sarma: alçı kalıp), 3 sn'lik merdiven, SON 10 SANİYE GERÇEK ZAMANLI,
16. sn ikinci kanca, ~27. sn üçüncü perde (1863 alçı kalıplar), son kart + döngü.
Gerçekler: MS 79, öğlen civarı patlama; sütun 30 km'yi aştı (27-33 km); gece boyunca süngertaşı yağdı;
ertesi sabah ~07:00 piroklastik akıntı Pompeii'ye ulaştı (2010 çalışması: ~300 °C); şehir metrelerce külle örtüldü;
1863'te Fiorelli küldeki boşluklara alçı döktü; zincirli köpek kalıbı 1874 (Vesonius Primus evi)."""
import math, sys, importlib.util
import os as _os
import numpy as np, cv2
sys.path.insert(0, '/home/user/Ismailguler0/.claude/skills/sekiz-bit-aksam-video/scripts')
_sp = importlib.util.spec_from_file_location('cernobil_p3', '/home/user/esik-araclar/cernobil/cernobil1.py')
C = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(C)
P, A = C.P, C.A
from pix8 import signature, captions
from ymotor import CW, CH, BAY, pal8, glow, press_text, vgrad, flash, shake, set_palette

stars, figure, ss, zoom = A.stars, A.figure, A.ss, C.zoom
SKIN, SKIN_D, OUT, GOLD, CREAM, RED = A.SKIN, A.SKIN_D, A.OUT, A.GOLD, A.CREAM, A.RED
ok, ease, portrait, big_text = P.ok, P.ease, P.portrait, C.big_text
TW, GREY, GREYD, GREYL = C.TW, C.GREY, C.GREYD, C.GREYL
BROWN, BROWND, DARK = C.BROWN, C.BROWND, C.DARK
FIRE, FIRE2 = C.FIRE, C.FIRE2
OCHRE, OCHRED, POMR, POMRD = (214, 166, 96), (160, 114, 62), (164, 54, 42), (110, 34, 28)
TUNIC, TUNICD = (150, 70, 44), (100, 44, 30)
GRN, GRND, GRNL = (84, 122, 62), (54, 84, 44), (120, 156, 84)
ASH, ASHD, ASHL, ASHW = (122, 116, 110), (74, 70, 68), (170, 164, 154), (210, 204, 192)
PLAST, PLASTD, PLASTL = (196, 190, 176), (140, 134, 122), (228, 224, 212)
SKYD = [(230, 200, 150), (200, 170, 140), (150, 140, 150)]
SKYA = [(60, 50, 52), (90, 70, 60), (130, 90, 64)]                               # kül altında kızıl gökyüzü
HAIR = (50, 34, 26)

set_palette([(10, 8, 20), (20, 16, 40), (36, 28, 66), (60, 42, 96), (255, 236, 190), (246, 242, 232),
             (236, 188, 150), (200, 140, 104), (150, 96, 70), (110, 70, 50), (70, 46, 34), (40, 28, 24),
             (60, 64, 76), (100, 106, 118), (150, 156, 168), (210, 214, 222), (226, 52, 44), (150, 26, 30),
             (255, 120, 40), (255, 214, 60), (232, 120, 30), OCHRE, OCHRED, POMR, POMRD, TUNIC, TUNICD,
             GRN, GRND, GRNL, ASH, ASHD, ASHL, ASHW, PLAST, PLASTD, PLASTL, (230, 200, 150), (200, 170, 140),
             (150, 140, 150), (60, 50, 52), (90, 70, 60), (130, 90, 64), (120, 180, 210), (60, 120, 160),
             (30, 78, 118), (180, 220, 240)])

# ---------------------------------------------------------------- zamanlama (Çernobil v2 ile aynı iskelet)
PRESS0, BOOM0, REW, TEST = 0.7, 1.2, 2.8, 3.4
ERUPT, NIGHT_, T10 = 6.4, 9.4, 12.4
SLOPE, FACE, DOG = T10, T10 + 1.6, T10 + 3.0
HEAT, RUN, FREEZE, HIT, BURIED = 16.0, 17.6, 20.0, 22.4, 25.0
YEARS, POUR, CAST, DOGC, TODAY, END = 26.8, 29.2, 31.8, 33.4, 35.2, 37.6
DUR, FPS, SIG_T = 40.8, 30, 38.4
HEAD_Y, CY1 = 330, 1390
TIKTOK = bool(_os.environ.get('TIKTOK'))
MUSIC = dict(style='yok')

BIG = [(0.0, BOOM0, ["POMPEİ", "KAÇMADI...", "[EVDE BEKLEDİ]"]),
       (BOOM0, REW, ["...VE O ANDA", "[DONUP KALDI!]"]),
       (REW, TEST, ["[18 SAAT]", "ÖNCE..."]),
       (YEARS, YEARS + 2.4, ["1.784 YIL SONRA...", "KÜLDE [İNSAN ŞEKLİNDE]", "BOŞLUKLAR!"])]

CAPS = [(TEST, ERUPT, "Herkes onu [sıradan bir dağ] sanıyor", CY1),
        (ERUPT, NIGHT_, "Öğlen dağ [PATLIYOR!]", CY1),
        (NIGHT_, T10, "Bütün gece [gökten taş] yağıyor", CY1),
        (SLOPE, FACE, "Sabah. [Son 10 saniye.] Dağdan bulut iniyor", CY1),
        (FACE, DOG, "Saatte [100 km'den] hızlı geliyor", CY1),
        (DOG, HEAT, "Zincirli köpek [kaçamıyor]", CY1),
        (HEAT, RUN, "Sıcaklık [300 derece!]", CY1),
        (RUN, FREEZE, "Kaçanlar [yetişemiyor]", CY1),
        (FREEZE, HIT, "Herkes [olduğu yerde] kalıyor...", CY1),
        (HIT, BURIED, "Pompeii bir anda [SUSUYOR]", CY1),
        (BURIED, YEARS - 0.25, "Şehir [metrelerce kül] altında kalıyor", CY1),
        (POUR, CAST, "1863: boşluklara [alçı] dökülüyor", CY1),
        (CAST, DOGC, "Ve son anları [ortaya çıkıyor]", CY1),
        (DOGC, TODAY, "Zincirli köpek bile [hâlâ orada]", CY1),
        (TODAY, END, "Bugün [milyonlarca] kişi onları görüyor", CY1),
        (END + 0.1, DUR - 1.0, "Sen olsan [kaçar mıydın, kalır mıydın?]", 1312),
        (DUR - 1.0, DUR + 0.5, "Ve hepsi bir dağı [hafife aldı]...", 1312),
        (END + 0.4, DUR, "Bölüm 4: [Hiroşima]. Takip et", 1398)]
SFX = []


def _hms(s):
    s = max(0, int(math.ceil(s - 1e-6))); return f"{s // 3600:02d}:{s % 3600 // 60:02d}:{s % 60:02d}"


def head_text(t):
    if t < BOOM0:
        return "BULUTA [00:00:0" + str(max(0, int(4 - 4 * t / BOOM0))) + "]"
    if t < TEST:
        return "POMPEİ [SUSTU]"
    if t < HIT:
        if t < T10:
            s = 18 * 3600 * (1 - (t - TEST) / (T10 - TEST)) ** 2.2 + 10
        else:
            s = HIT - t
        return "BULUTA [" + _hms(s) + "]"
    if t < YEARS:
        return "POMPEİ [SUSTU]"
    if t < TODAY:
        return "YIL [1863]"
    return "YIL [BUGÜN]"


# ---------------------------------------------------------------- dağ, şehir, bulut
def vesuvius(img, t, base=150, erupt=0.0, night=False, glowk=0.0):
    pts = np.array([(-10, base), (30, 92), (52, 70), (66, 64), (78, 74), (92, 62), (108, 58), (126, 80), (190, base)])
    col = (70, 80, 60) if night else GRN
    cv2.fillPoly(img, [pts], col)
    cv2.fillPoly(img, [np.array([(92, 62), (108, 58), (126, 80), (190, base), (120, base)])], (50, 58, 44) if night else GRND)
    if not night and erupt == 0:
        for k in range(40):                                                    # bağlar
            x = 20 + (k * 37) % 150; y = 100 + (k * 13) % 46
            if cv2.pointPolygonTest(pts, (x, y), False) > 0:
                ok(img, x, y, GRNL); ok(img, x + 1, y, GRNL)
    cv2.polylines(img, [pts[1:-1]], False, OUT, 1)
    if glowk > 0:
        glow(img, 100, 62, 30, (255, 120, 40), 0.5 * glowk)
        for k in range(6):
            y = 64 + k * 10 + int(t * 20) % 10
            ok(img, 100 + int(4 * math.sin(k + t * 3)), y, FIRE)


def column(img, t, h=1.0, x=100, y=60):
    """Pinus biçimli patlama sütunu (Plinius'un tarifi): yükselen gövde + şemsiye tepe."""
    rng = np.random.default_rng(3)
    top = int(y - 52 * h)
    for i in range(60):
        v = rng.random(); yy = int(y - (y - top) * v)
        r = int(7 + 12 * v + 3 * math.sin(t * 2 + i))
        xx = x + int(rng.uniform(-5, 5) * (1 + v))
        cv2.circle(img, (xx, yy), r, ASH if i % 3 else ASHL, -1)
    if h > 0.6:
        w = int(80 * (h - 0.6) / 0.4 + 16)
        for i in range(24):
            xx = x + int(rng.uniform(-w, w)); yy = top + int(rng.uniform(-6, 10))
            cv2.circle(img, (xx, yy), int(rng.uniform(8, 16)), ASHL if i % 2 else ASH, -1)
    glow(img, x, y, 20, (255, 120, 40), 0.5)


def surge(img, t, front, y0=150, y1=240, glowb=True):
    """Piroklastik bulut: x=front'a kadar ilerleyen kıvrımlı gri-kahve dalga, tabanda kızıl ışık."""
    rng = np.random.default_rng(7)
    tmp = img.copy()
    for i in range(120):
        xx = rng.uniform(-20, front); yy = rng.uniform(y0, y1)
        r = rng.uniform(8, 20) * (0.6 + 0.4 * (yy - y0) / (y1 - y0 + 1))
        xx += 4 * math.sin(t * 3 + i)
        cv2.circle(tmp, (int(xx), int(yy - 6 * math.sin(t * 2 + i * 0.7))), int(r), ASH if i % 3 else (ASHD if i % 2 else ASHL), -1)
    m = (tmp != img).any(-1); img[m] = tmp[m]
    edge = (tmp != img).any(-1)
    if glowb:
        glow(img, int(front * 0.6), y1 - 6, 70, (255, 110, 50), 0.35)


def town(img, t, base=200, night=False, ash=0.0):
    """Pompeii sokağı: okra/kırmızı duvarlar, sütunlar, kiremit çatılar."""
    cols = [OCHRE, POMR, (220, 200, 160), OCHRE, POMR]
    x = -6
    for k, c in enumerate(cols):
        w = 34 + (k * 7) % 12; h = 44 + (k * 11) % 20
        cc = tuple(int(v * (0.55 if night else 1)) for v in c)
        cv2.rectangle(img, (x, base - h), (x + w, base), cc, -1)
        cv2.fillPoly(img, [np.array([(x - 3, base - h), (x + w + 3, base - h), (x + w // 2, base - h - 10)])], POMRD if not night else (60, 24, 20))
        cv2.rectangle(img, (x + w // 2 - 5, base - 20), (x + w // 2 + 5, base), (40, 28, 24), -1)   # kapı
        if night and (k + int(t * 2)) % 3:
            cv2.rectangle(img, (x + 5, base - h + 8), (x + 10, base - h + 14), (255, 200, 120), -1)
            glow(img, x + 8, base - h + 11, 12, (255, 200, 130), 0.3)
        cv2.rectangle(img, (x, base - h), (x + w, base), OUT, 1)
        x += w + 2
    for cx in (20, 70, 130):                                                    # sütunlar
        cv2.rectangle(img, (cx - 3, base - 34), (cx + 3, base), (230, 224, 210) if not night else (120, 116, 108), -1)
        cv2.rectangle(img, (cx - 5, base - 36), (cx + 5, base - 33), (230, 224, 210) if not night else (120, 116, 108), -1)
    cv2.rectangle(img, (0, base), (CW, 232), (150, 140, 120) if not night else (70, 64, 60), -1)
    for k in range(12):                                                         # taş döşeme
        cv2.line(img, (k * 16, base + 4), (k * 16 + 10, base + 4), (120, 110, 96), 1)
    if ash > 0:
        cv2.rectangle(img, (0, int(232 - 30 * ash)), (CW, 232), ASHL, -1)


def roman(img, x, y, t, look_up=0.0, brow='calm', mouth=False, ash=0.0):
    portrait(img, x, y, TUNIC, None, hair=HAIR, brow=brow, mouth=mouth)
    cv2.ellipse(img, (x, y + 5), (14, 9), 0, 180, 360, HAIR, -1)               # kısa kıvırcık saç
    for k in range(6):
        ok(img, x - 11 + k * 4, y + 2, (80, 56, 40))
    cv2.line(img, (x - 30, y + 74), (x + 6, y + 50), TUNICD, 3)                 # pelerin kıvrımı
    if ash > 0:
        m = np.zeros((CH, CW), bool); m[max(0, y - 10):, max(0, x - 40):x + 40] = True
        k = BAY < ash
        img[m & k & (img.sum(-1) > 90)] = ASHL


def falling(img, t, n=60, col=ASH, big=False):
    rng = np.random.default_rng(int(t * 20))
    for _ in range(n):
        x = int(rng.uniform(0, CW)); y = int(rng.uniform(0, 232))
        cv2.line(img, (x, y), (x - 1, y + 3), col, 1)
        if big and rng.random() > 0.7:
            cv2.circle(img, (x, y), 1, ASHL, -1)


def cast_person(img, x, y, s=1.0, col=PLAST, dark=None, tex=True):
    """Alçı kalıp: oturmuş, dizlerini kollarıyla saran, başını dizlerine gömmüş insan (en bilinen Pompeii kalıbı)."""
    def P_(px, py):
        return (int(x + px * s), int(y + py * s))
    H, S_, K, F, E, Hd = (0, 0), (-5, -22), (-19, -14), (-24, 4), (-15, -13), (-15, -25)
    parts = [(H, S_, 12), (H, K, 9), (K, F, 7), (S_, E, 5), (E, (-20, -20), 5)]
    edge = dark if dark is not None else OUT
    for pass_, c, add_ in ((0, edge, 2), (1, col, 0)):
        for a_, b_, w in parts:
            cv2.line(img, P_(*a_), P_(*b_), c, max(1, int((w + add_) * s)))
        cv2.circle(img, P_(*Hd), max(1, int((7 + add_ / 2) * s)), c, -1)
        cv2.ellipse(img, P_(2, 2), (max(1, int((9 + add_ / 2) * s)), max(1, int((5 + add_ / 2) * s))), 0, 0, 360, c, -1)   # kalça
        cv2.ellipse(img, P_(-26, 6), (max(1, int((5 + add_ / 2) * s)), max(1, int((2 + add_ / 2) * s))), 0, 0, 360, c, -1)  # ayak
    if dark is None:
        cv2.line(img, P_(1, -3), P_(-3, -20), PLASTL, max(1, int(3 * s)))            # sırta vuran ışık
        cv2.line(img, P_(-16, -16), P_(-20, -21), PLASTD, max(1, int(2 * s)))         # yüzü kapatan el
        if tex:
            rng = np.random.default_rng(1)
            for _ in range(int(40 * s)):
                px, py = rng.uniform(-24, 6), rng.uniform(-30, 6)
                q = P_(px, py)
                if 0 <= q[1] < CH and 0 <= q[0] < CW and tuple(img[q[1], q[0]]) == col:
                    ok(img, q[0], q[1], PLASTD)


def cast_dog(img, x, y, s=1.0):
    cv2.ellipse(img, (x, y), (int(16 * s), int(9 * s)), 0, 0, 360, PLAST, -1)
    cv2.circle(img, (int(x - 14 * s), int(y - 6 * s)), int(6 * s), PLAST, -1)
    for k in range(4):                                                         # havada kıvrılmış bacaklar
        a = k * 0.6 - 0.9
        cv2.line(img, (int(x + (k - 1.5) * 7 * s), int(y - 4 * s)), (int(x + (k - 1.5) * 7 * s + 6 * s * math.cos(a)), int(y - 16 * s)), PLAST, max(1, int(2 * s)))
    cv2.ellipse(img, (x, y), (int(16 * s), int(9 * s)), 0, 0, 360, OUT, 1)
    cv2.line(img, (int(x - 10 * s), int(y - 4 * s)), (int(x - 30 * s), int(y + 8 * s)), GREYD, 1)  # zincir
    for k in range(5):
        ok(img, int(x - 12 * s - k * 4 * s), int(y - 3 * s + k * 2.4 * s), GREYL)


# ---------------------------------------------------------------- sahneler
def ground(img):
    cv2.rectangle(img, (0, 232), (CW, CH), DARK, -1)


def s_hook(t):
    img = np.zeros((CH, CW, 3), np.uint8)
    vgrad(img, SKYA, 0, 200)
    vesuvius(img, t, 150, night=True, glowk=1.0)
    front = 80 + 110 * ss(ease(t - PRESS0 + 0.3, 0.8)) if t > PRESS0 - 0.3 else 80
    surge(img, t, front, 100, 200)
    glow(img, 60, 170, 90, (255, 110, 50), 0.4)
    town(img, t, 200, night=True)
    roman(img, 84, 130, t, brow='angry', mouth=t > PRESS0)
    ground(img)
    if t > PRESS0:
        img[:] = (img * 0.85 + np.array((120, 60, 30)) * 0.15).astype(np.uint8)
    dx = shake(t, PRESS0, 0.5, 2); return np.roll(img, dx, axis=1) if dx else img


def s_cast_hook(t, mode='hook'):
    img = np.zeros((CH, CW, 3), np.uint8)
    vgrad(img, [(40, 36, 40), (70, 64, 60)], 0, 232)
    cv2.rectangle(img, (0, 170), (CW, 232), ASHD, -1)
    m = BAY < 0.3; img[170:232][m[170:232]] = ASH
    u = t - BOOM0
    cast_person(img, 104, 176, 2.6)
    if mode == 'hook' and u < 0.2:
        flash(img, ASHW, 0.8 * (1 - u / 0.2))
    if mode == 'rew':
        g = img.mean(-1, keepdims=True); img = (img * 0.4 + g * 0.6).astype(np.uint8)
        rng = np.random.default_rng(int(t * 30))
        for _ in range(5):
            y = int(rng.uniform(0, 232)); img[y:y + 2] = np.roll(img[y:y + 2], int(rng.uniform(-12, 12)), axis=1)
        for k in range(2):
            x = 150 + k * 12; cv2.fillPoly(img, [np.array([(x, 20), (x + 11, 12), (x + 11, 28)])], TW)
    ground(img)
    return zoom(img, 90, 150, 1.0 + 0.08 * ss(ease(u, 1.5)))


def s_day(t):
    img = np.zeros((CH, CW, 3), np.uint8)
    vgrad(img, SKYD, 0, 150); vesuvius(img, t, 150)
    cv2.circle(img, (30, 30), 9, (255, 236, 190), -1); glow(img, 30, 30, 30, (255, 220, 160), 0.4)
    town(img, t, 200)
    for k, x in enumerate((30, 60, 120, 150)):                                  # sokakta insanlar
        figure(img, x + int(6 * math.sin(t + k)), 214, 34, (TUNIC, (230, 220, 200), POMR, OCHRED)[k], None)
    ground(img)
    return zoom(img, 90, 150, 1.0 + 0.05 * ss(ease(t - TEST, 3)))


def s_erupt(t):
    img = np.zeros((CH, CW, 3), np.uint8)
    u = t - ERUPT
    vgrad(img, SKYD if u < 0.3 else [(200, 160, 130), (170, 130, 110), (130, 110, 110)], 0, 150)
    vesuvius(img, t, 150, erupt=1.0, glowk=1.0)
    town(img, t, 200)
    for k, x in enumerate((30, 60, 120, 150)):
        figure(img, x, 214, 34, (TUNIC, (230, 220, 200), POMR, OCHRED)[k], None, arms='up' if u > 0.4 else 'down')
    img[24:232] = img[0:208].copy()                                             # sahneyi aşağı kaydır: sütun sayacın altında kalmasın
    vgrad(img[:24], [(150, 120, 110), (180, 140, 120)], 0, 24)
    column(img, t, 0.4 + 0.6 * ss(ease(u, 1.2)), 100, 84)
    rng = np.random.default_rng(int(t * 10))
    for _ in range(14):                                                        # fırlayan lav bombaları
        a = rng.uniform(-2.6, -0.5); r = rng.uniform(10, 50) * ((t * 2) % 1)
        ok(img, int(100 + math.cos(a) * r), int(84 + math.sin(a) * r), FIRE2)
    if u < 0.15:
        flash(img, CREAM, 0.5 * (1 - u / 0.15))
    ground(img)
    dx = shake(t, ERUPT, 0.8, 4); return np.roll(img, dx, axis=1) if dx else img


def s_night(t):
    img = np.zeros((CH, CW, 3), np.uint8)
    vgrad(img, [(30, 20, 24), (60, 30, 26), (90, 40, 30)], 0, 150)
    vesuvius(img, t, 150, night=True, glowk=1.0)
    for k in range(4):                                                         # şimşekler sütunda
        if int(t * 5 + k) % 9 == 0:
            cv2.line(img, (90 + k * 6, 20), (96 + k * 4, 50), CREAM, 1)
    town(img, t, 200, night=True, ash=ss(ease(t - NIGHT_, 3)))
    falling(img, t, 90, ASHL, big=True)
    cv2.line(img, (60, 160), (80, 150), OUT, 1)                                 # çökmüş çatı çatlağı
    ground(img)
    return img


def s_slope(t):
    """Son 10 sn – 1: dağın yamacından aşağı akan bulut."""
    img = np.zeros((CH, CW, 3), np.uint8)
    vgrad(img, SKYA, 0, 200)
    vesuvius(img, t, 170, night=True, glowk=1.0)
    u = t - SLOPE
    surge(img, t, 30 + 70 * ss(ease(u, 1.6)), 70 + int(30 * u), 170)
    town(img, t, 214, night=True)
    ground(img)
    return zoom(img, 80, 130, 1.3)


def s_face(t):
    img = np.zeros((CH, CW, 3), np.uint8)
    vgrad(img, SKYA, 0, 200)
    surge(img, t, 200, 60, 200)
    roman(img, 84, 104, t, brow='angry', mouth=True)
    v = ((t - FACE) * 0.7) % 1.0
    cv2.circle(img, (75, int(112 + 14 * v)), 1, (180, 220, 240), -1)
    glow(img, 30, 160, 60, (255, 110, 50), 0.3)
    ground(img)
    img = zoom(img, 84, 124, 2.0 + 0.15 * (t - FACE))
    return img


def s_dog(t):
    img = np.zeros((CH, CW, 3), np.uint8)
    vgrad(img, [(120, 80, 60), (170, 110, 70)], 0, 232)                         # kızıl kül ışığı
    cv2.rectangle(img, (0, 196), (CW, 232), (110, 96, 84), -1)
    cv2.rectangle(img, (14, 60), (34, 196), POMR, -1); cv2.rectangle(img, (14, 60), (34, 196), OUT, 1)  # kapı kenarı
    cv2.circle(img, (34, 150), 3, GREYL, -1)                                     # zincir halkası
    x = 112 + int(4 * math.sin(t * 28)); y = 172
    col, cold = (176, 130, 84), (130, 92, 58)
    cv2.ellipse(img, (x, y), (28, 13), 0, 0, 360, col, -1)                      # gövde
    cv2.ellipse(img, (x + 6, y + 4), (20, 8), 0, 0, 180, cold, -1)
    cv2.circle(img, (x - 28, y - 12), 11, col, -1)                              # baş
    cv2.ellipse(img, (x - 38, y - 8), (7, 5), 0, 0, 360, col, -1)               # burun
    ok(img, x - 44, y - 9, OUT); ok(img, x - 30, y - 16, OUT)
    cv2.fillPoly(img, [np.array([(x - 30, y - 22), (x - 24, y - 34), (x - 20, y - 20)])], cold)
    if int(t * 6) % 2:
        cv2.line(img, (x - 44, y - 5), (x - 36, y - 3), RED, 2)                 # açık ağız
        press_text(img, "HAV!", 52, 120, 12, CREAM)
    cv2.line(img, (x + 26, y - 6), (x + 38, y - 18 + int(4 * math.sin(t * 20))), col, 3)   # kuyruk
    for k in range(4):
        lx = x - 18 + k * 12
        cv2.line(img, (lx, y + 10), (lx - 2 + int(3 * math.sin(t * 25 + k)), y + 24), cold, 3)
    cv2.line(img, (x - 22, y - 2), (34, 150), OUT, 2)                           # gergin zincir
    for k in range(8):
        px = int(34 + (x - 22 - 34) * k / 8); py = int(150 + (y - 2 - 150) * k / 8)
        ok(img, px, py, GREYL)
    falling(img, t, 60, ASHL)
    ground(img)
    return zoom(img, 90, 160, 1.25)


def s_heat(t):
    """16. sn: bulut sur duvarlarını aşıyor."""
    img = np.zeros((CH, CW, 3), np.uint8)
    u = t - HEAT
    vgrad(img, [(90, 50, 40), (150, 80, 50), (200, 120, 60)], 0, 200)
    town(img, t, 200, night=True)
    surge(img, t, 60 + 160 * ss(ease(u, 1.4)), 70, 200)
    glow(img, 90, 180, 120, (255, 140, 60), 0.35)
    if u < 0.15:
        flash(img, (255, 200, 140), 0.6 * (1 - u / 0.15))
    ground(img)
    dx = shake(t, HEAT, 0.6, 4); return np.roll(img, dx, axis=1) if dx else img


def s_run(t):
    img = np.zeros((CH, CW, 3), np.uint8)
    u = t - RUN
    vgrad(img, [(70, 50, 44), (110, 70, 50)], 0, 200)
    town(img, t, 200, night=True, ash=0.5)
    for k in range(5):                                                         # kaçanlar sağa koşuyor
        x = int(20 + k * 26 + 40 * u)
        figure(img, x, 214, 34, (TUNIC, (230, 220, 200), POMR, OCHRED, TUNICD)[k], None, arms='up', ph=t * 8 + k)
    surge(img, t, 30 + 50 * u, 90, 232)
    falling(img, t, 50, ASHL)
    ground(img)
    return img


def s_freeze(t):
    img = np.zeros((CH, CW, 3), np.uint8)
    u = t - FREEZE
    vgrad(img, [(70, 60, 58), (110, 96, 86)], 0, 232)
    roman(img, 84, 112, t, brow='calm', ash=0.15 + 0.6 * ss(ease(u, 2.2)))
    m = (BAY < 0.25 + 0.5 * ss(ease(u, 2.2))); img[m & (np.arange(CH)[:, None] < 232)] = (img[m & (np.arange(CH)[:, None] < 232)] * 0.4 + np.array(ASH) * 0.6).astype(np.uint8)
    ground(img)
    return zoom(img, 84, 140, 1.4 + 0.2 * u)


def s_hit(t):
    img = np.zeros((CH, CW, 3), np.uint8)
    u = t - HIT
    vgrad(img, [ASHD, ASH], 0, 232)
    town(img, t, 200, night=True, ash=1.0)
    img[:232] = (img[:232] * 0.3 + np.array(ASH) * 0.7).astype(np.uint8)
    if u < 0.3:
        flash(img, ASHW, 0.9 * (1 - u / 0.3))
    ground(img)
    return img


def s_buried(t):
    img = np.zeros((CH, CW, 3), np.uint8)
    u = t - BURIED
    vgrad(img, [(150, 150, 160), (190, 190, 190)], 0, 90)
    vesuvius(img, t, 90, erupt=1.0)
    for k in range(6):                                                         # kül katmanları
        y0 = 90 + k * 22
        cv2.rectangle(img, (0, y0), (CW, y0 + 22), (ASHL, ASH, ASHW, ASHD, ASH, ASHL)[k], -1)
        m = BAY[y0:y0 + 22] < 0.2; img[y0:y0 + 22][m] = ASHD
    cut = int(150 - 40 * ss(ease(u, 1.5)))
    town_img = np.zeros_like(img); town(town_img, t, 220, night=True)
    img[cut + 40:232] = (img[cut + 40:232] * 0.6 + town_img[cut + 40:232] * 0.4).astype(np.uint8)
    ground(img)
    return img


def s_years(t):
    img = np.zeros((CH, CW, 3), np.uint8)
    vgrad(img, [(90, 84, 80), (60, 56, 54)], 0, 232)
    for k in range(5):
        cv2.line(img, (0, 60 + k * 34), (CW, 64 + k * 34), ASHD, 1)
    cast_person(img, 104, 190, 2.2, col=(24, 20, 20), dark=(44, 40, 40))       # insan biçimli boşluk
    u = t - YEARS
    if u < 0.15:
        flash(img, CREAM, 0.6 * (1 - u / 0.15))
    ground(img)
    return img


def s_pour(t):
    img = np.zeros((CH, CW, 3), np.uint8)
    vgrad(img, [(200, 190, 170), (170, 160, 140)], 0, 120)
    cv2.rectangle(img, (0, 120), (CW, 232), ASH, -1)
    cv2.ellipse(img, (90, 190), (36, 14), 0, 0, 360, (30, 26, 24), -1)
    u = t - POUR
    figure(img, 120, 182, 56, (40, 40, 50), 'top' if False else None)          # kazıcı
    cv2.rectangle(img, (102, 130), (118, 146), GREYD, -1); cv2.rectangle(img, (102, 130), (118, 146), OUT, 1)  # kova
    k = ss(ease(u, 0.6))
    if k > 0:
        cv2.line(img, (104, 146), (96, 186), PLASTL, 3)
        cv2.ellipse(img, (90, 190), (int(36 * min(1, u / 2.2)), int(14 * min(1, u / 2.2))), 0, 0, 360, PLASTL, -1)
    press_text(img, "1863", 30, 30, 10, CREAM)
    ground(img)
    return zoom(img, 100, 160, 1.3)


def s_cast(t):
    img = np.zeros((CH, CW, 3), np.uint8)
    vgrad(img, [(200, 190, 170), (170, 160, 140)], 0, 120)
    cv2.rectangle(img, (0, 120), (CW, 232), ASH, -1)
    u = t - CAST
    cast_person(img, 106, 204, 2.2)
    for k in range(int(20 * (1 - ss(ease(u, 1.2))))):                           # üstünden kül dökülüyor
        ok(img, 60 + (k * 13) % 70, 160 + (k * 7) % 36, ASHD)
    glow(img, 92, 180, 60, (255, 230, 190), 0.2)
    ground(img)
    return zoom(img, 92, 170, 1.4 + 0.08 * u)


def s_dogc(t):
    img = np.zeros((CH, CW, 3), np.uint8)
    vgrad(img, [(40, 36, 44), (24, 22, 28)], 0, 232)
    cv2.rectangle(img, (24, 110), (156, 210), (120, 160, 180), 1)               # vitrin camı
    cv2.rectangle(img, (30, 190), (150, 210), (90, 84, 80), -1)
    cast_dog(img, 92, 176, 2.0)
    glow(img, 92, 140, 70, (255, 230, 190), 0.25)
    cv2.line(img, (40, 120), (60, 140), (200, 230, 240), 1)
    ground(img)
    return zoom(img, 92, 160, 1.3)


def s_today(t):
    img = np.zeros((CH, CW, 3), np.uint8)
    vgrad(img, SKYD, 0, 150); vesuvius(img, t, 150)
    cv2.rectangle(img, (0, 150), (CW, 232), (150, 140, 120), -1)
    for x in (30, 60, 130):                                                    # harabe sütunlar
        cv2.rectangle(img, (x - 3, 110), (x + 3, 190), (226, 220, 206), -1)
    cast_person(img, 100, 206, 1.1)
    for k, x in enumerate((20, 46, 150, 168)):                                  # turistler (telefonlu)
        figure(img, x, 226, 40, ((60, 120, 160), (226, 52, 44), (255, 214, 60), (46, 118, 74))[k], None)
        cv2.rectangle(img, (x + 6, 196), (x + 9, 201), OUT, -1)
        if int(t * 3 + k) % 4 == 0:
            glow(img, x + 7, 198, 8, (255, 255, 255), 0.6)
    ground(img)
    return img


def s_end(t):
    img = s_cast(CAST + 1.5)
    return (img * 0.6).astype(np.uint8)


def frame_at(t):
    P.t_glob[0] = t
    if t < BOOM0:
        img = s_hook(t)
    elif t < REW:
        img = s_cast_hook(t)
    elif t < TEST:
        img = s_cast_hook(t, 'rew')
    elif t < ERUPT:
        img = s_day(t)
    elif t < NIGHT_:
        img = s_erupt(t)
    elif t < T10:
        img = s_night(t)
    elif t < FACE:
        img = s_slope(t)
    elif t < DOG:
        img = s_face(t)
    elif t < HEAT:
        img = s_dog(t)
    elif t < RUN:
        img = s_heat(t)
    elif t < FREEZE:
        img = s_run(t)
    elif t < HIT:
        img = s_freeze(t)
    elif t < BURIED:
        img = s_hit(t)
    elif t < YEARS:
        img = s_buried(t)
    elif t < POUR:
        img = s_years(t)
    elif t < CAST:
        img = s_pour(t)
    elif t < DOGC:
        img = s_cast(t)
    elif t < TODAY:
        img = s_dogc(t)
    elif t < END:
        img = s_today(t)
    else:
        img = s_end(t)
    if YEARS - 0.25 <= t < YEARS or HEAT - 0.2 <= t < HEAT:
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
