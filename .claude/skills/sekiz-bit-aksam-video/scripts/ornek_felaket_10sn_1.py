"""EŞİK – Felaketten 10 Saniye Önce #1: Titanik'in son uyarısı. 8-bit gece (Aura Bölüm 1 görsel dili), seslendirmesiz,
kendi gerilim müziğimiz (chipaudio style='gerilim', yükselen). Üstte sabit sayaç: "ÇARPMAYA 40:00" → "BATMAYA 2:40:00".
Gerçekler (14-15 Nisan 1912): ~23:00 Californian "etrafımız buzla çevrili" der, Phillips "Sus, sus, meşgulüm" cevabını verir;
23:30 Californian telsizcisi telsizi kapatıp yatar; gözcü buzdağını ~37 sn önce görür; 23:40 çarpışma; imdat çağrıları;
Californian roketleri görür ama gelmez; 02:20 batış; Phillips son ana kadar telsiz başında kalır."""
import math, sys, importlib.util
import os as _os
import numpy as np, cv2
sys.path.insert(0, '/home/user/Ismailguler0/.claude/skills/sekiz-bit-aksam-video/scripts')
_sp = importlib.util.spec_from_file_location('aura8m_f1', '/home/user/esik-araclar/aura/aura8.py')
P = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(P)
A, Mz = P.A, P.M
from pix8 import signature, captions
from ymotor import CW, CH, BAY, pal8, glow, press_text, vgrad, flash, shake

new, stars, sea, figure, ss, zoom = A.new, A.stars, A.sea, A.figure, A.ss, Mz.zoom
SKIN, SKIN_D, OUT, GOLD, CREAM, RED = A.SKIN, A.SKIN_D, A.OUT, A.GOLD, A.CREAM, A.RED
NIGHT = A.NIGHT
ok, ease, portrait = P.ok, P.ease, P.portrait
TW, GREY, GREYD, GREYL = (246, 242, 232), (150, 156, 168), (100, 106, 118), (210, 214, 222)
BROWN, BROWND, DARK = (110, 70, 50), (70, 46, 34), (40, 28, 24)
NAVY, NAVYD = (36, 28, 66), (20, 16, 40)
ICE1, ICE2, ICE3, ICE4 = (230, 246, 250), (120, 180, 210), (60, 120, 160), (30, 78, 118)
SIL = (20, 16, 40)
FIRE = (255, 120, 40)
HAIR = (40, 28, 24)

# ---------------------------------------------------------------- zamanlama
MSG, SUS, CAL, LOOK, ICE, TURN, HIT = 1.6, 3.4, 5.4, 7.6, 9.2, 11.0, 13.0
SOS, NOHEAR, WHY, ROCK, SINK, STAY, END = 14.6, 16.0, 18.0, 20.0, 22.4, 24.6, 27.0
DUR, FPS, SIG_T = 31.0, 30, 28.6
SLAM = 0.8                                                                     # Phillips tuşa vuruyor, mesaj kesiliyor
HEAD_Y = 330                                                                    # TikTok/Instagram üst çubuğunun altında (kullanıcı kuralı)
CY1, CY2 = 1390, 1478

MUSIC = dict(style='gerilim', bpm=96, root=110.0,
             parts=[(0, 1), (MSG, 2), (CAL, 1), (LOOK, 2), (ICE - 0.25, -1), (ICE, 3), (HIT - 0.25, -1), (HIT, 3),
                    (SOS, 2), (NOHEAR - 0.25, -1), (NOHEAR, 3), (ROCK, 2), (SINK, 3), (END, 1), (DUR - 1.2, 0)],
             hits=[SLAM, ICE, HIT, NOHEAR, WHY])

if _os.environ.get('MUZIKSIZ'):                                                        # müziği kullanıcı uygulamada ekler: yalnız efektler
    MUSIC = dict(style='yok')

CAPS = [(-0.3, MSG, "Bu adam bir uyarıyı [SUSTURDU].", CY1),
        (MSG, SUS, "Gelen mesaj: \"[Etrafımız buz!]\"", CY1),
        (SUS, CAL, "Cevabı: \"[Sus! Meşgulüm!]\"", CY1),
        (CAL, LOOK, "Uyaran gemi telsizi [kapatıp yatıyor]", CY1),
        (LOOK, ICE, "Gözcü karanlıkta [bir şey] görüyor...", CY1),
        (ICE, TURN, "[BUZDAĞI!] Çarpmaya 37 saniye!", CY1),
        (TURN, HIT, "Gemi dönüyor... [yetişmiyor]", CY1),
        (HIT, SOS, "[23:40]. Buzdağına sürtüyor!", CY1),
        (SOS, NOHEAR, "Phillips [İMDAT] çağrısı yolluyor...", CY1),
        (NOHEAR, WHY, "Yakındaki gemi... [DUYMUYOR!]", CY1),
        (WHY, ROCK, "Çünkü az önce [SUSTURDUĞU] gemi!", CY1),
        (ROCK, SINK, "Roketleri görüyorlar... [gelmiyorlar]", CY1),
        (SINK, STAY, "[02:20]. Titanik batıyor...", CY1),
        (STAY, END, "Phillips telsizi [son ana kadar] bırakmıyor", CY1),
        (END + 0.1, DUR - 1.0, "Suçlu kim? [Phillips] mi, [diğer gemi] mi?", 1312),
        (DUR - 1.0, DUR + 0.5, "Ve her şey tek bir [\"SUS!\"] ile başladı...", 1312),   # döngü: ilk cümleye bağlanır
        (END + 0.4, DUR, "Bölüm 2: [Çernobil]. Takip et", 1398)]

SFX = [(0.0, 'blip'), (0.15, 'tick'), (0.45, 'tick'), (SLAM, 'crash'), (MSG, 'tick'), (MSG + 0.3, 'tick'), (MSG + 0.6, 'tick'),
       (SUS, 'boom'), (SUS + 0.02, 'glare'), (CAL, 'whoosh'), (CAL + 0.2, 'wind'), (CAL + 1.0, 'tick'),
       (LOOK, 'whoosh'), (LOOK + 0.1, 'wind'), (ICE, 'boom'), (ICE + 0.02, 'glare'), (ICE + 0.3, 'bell'),
       (TURN, 'rumble'), (HIT, 'crash'), (HIT + 0.05, 'boom'), (HIT + 0.3, 'rumble'),
       (SOS, 'tick'), (SOS + 0.25, 'tick'), (SOS + 0.5, 'tick'), (SOS + 0.9, 'tick'),
       (NOHEAR, 'boom'), (NOHEAR + 0.02, 'glare'), (WHY, 'crash'), (WHY + 0.05, 'boom'),
       (ROCK + 0.3, 'farboom'), (ROCK + 1.2, 'farboom'), (SINK, 'rumble'), (SINK + 0.1, 'crash'),
       (STAY, 'wind'), (END, 'whoosh'), (SIG_T + 0.05, 'chime')]


# ---------------------------------------------------------------- sayaç (sabit merak başlığı)
def _fmt(s, hours=False):
    s = max(0, int(s))
    if hours:
        return f"{s // 3600}:{s % 3600 // 60:02d}:{s % 60:02d}"
    return f"{s // 60:02d}:{s % 60:02d}"


def head_text(t):
    if t < CAL:
        return "ÇARPMAYA [" + _fmt(2400 - t) + "]"
    if t < LOOK:
        return "ÇARPMAYA [" + _fmt(600 - (t - CAL)) + "]"
    if t < ICE:
        return "ÇARPMAYA [" + _fmt(45 - (t - LOOK)) + "]"
    if t < HIT:
        u = (t - ICE) / (HIT - ICE)
        return "ÇARPMAYA [" + _fmt(37 * (1 - u) ** 1.6) + "]"
    keys = [(HIT, 9600), (SOS, 7500), (NOHEAR, 7200), (ROCK, 4200), (SINK, 600), (END, 0)]
    for (a, va), (b, vb) in zip(keys, keys[1:]):
        if t < b:
            return "BATMAYA [" + _fmt(va + (vb - va) * (t - a) / (b - a), True) + "]"
    return "BATTI [0:00:00]"


# ---------------------------------------------------------------- telsiz odası + Phillips
def morse(img, p0, p1, t, speed=1.0, col=CREAM, cut=None, n=7):
    """p0 → p1 akan nokta-çizgi (Mors). cut: akış kesildiyse dağılan noktalar için kesilme zamanı."""
    for k in range(n):
        u = ((t * 0.9 * speed) + k / n) % 1.0
        x, y = p0[0] + (p1[0] - p0[0]) * u, p0[1] + (p1[1] - p0[1]) * u + 3 * math.sin(u * 9 + k)
        if cut is not None and t > cut:
            d = t - cut; y += 60 * d * d * (1 + k % 3); x += (k - 3) * 6 * d
            if d > 0.9:
                continue
        L = 3 if k % 3 else 1
        cv2.line(img, (int(x), int(y)), (int(x + L), int(y)), col, 1)


def radio_room(img, t, dark=0.0, water=0.0):
    vgrad(img, [(60, 42, 50), (40, 28, 24)], 0, 200)
    for x in range(0, CW, 22):                                                    # ahşap panel
        cv2.line(img, (x, 0), (x, 200), (30, 22, 20), 1)
    cv2.circle(img, (28, 62), 17, GREYD, -1); cv2.circle(img, (28, 62), 14, NAVYD, -1)      # lomboz
    for sx, sy in ((22, 56), (33, 66), (26, 70), (35, 54)):
        if math.sin(t * 3 + sx) > -0.4:
            ok(img, sx, sy, CREAM)
    cv2.circle(img, (28, 62), 14, GREY, 1)
    for bx, by, w, h in ((128, 30, 40, 26), (132, 62, 34, 22), (6, 100, 30, 34)):       # telsiz cihazları
        cv2.rectangle(img, (bx, by), (bx + w, by + h), GREYD, -1)
        cv2.rectangle(img, (bx, by), (bx + w, by + h), OUT, 1)
        for j in range(3):
            cv2.circle(img, (bx + 7 + j * 10, by + h // 2), 3, (60, 64, 76), -1)
            ok(img, bx + 7 + j * 10, by + h // 2 - 2, GREYL)
        on = int(t * 6 + bx) % 3 == 0
        ok(img, bx + w - 4, by + 3, (255, 120, 40) if on else (90, 16, 26))
    if dark < 1:
        cv2.circle(img, (150, 104), 4, (255, 214, 60), -1)                        # lamba
        glow(img, 150, 104, 46, (255, 200, 130), 0.35 * (1 - dark))
        glow(img, 90, 120, 70, (255, 200, 130), 0.10 * (1 - dark))


def phillips(img, t, y=92, mood='calm', mouth=False, tap=0.0):
    x = 90
    portrait(img, x, y, NAVY, None, hair=HAIR, brow=mood, mouth=mouth)
    cv2.ellipse(img, (x, y + 6), (14, 10), 0, 180, 360, HAIR, -1)                 # saç
    cv2.line(img, (x - 6, y - 2), (x + 8, y + 2), (70, 46, 34), 1)
    cv2.ellipse(img, (x, y + 10), (16, 15), 0, 190, 350, (30, 30, 40), 2)         # kulaklık bandı
    for ex in (x - 15, x + 15):
        cv2.rectangle(img, (ex - 3, y + 10), (ex + 3, y + 22), (30, 30, 40), -1)
        cv2.line(img, (ex - 2, y + 11), (ex - 2, y + 20), GREYD, 1)
    cv2.line(img, (x - 4, y + 44), (x, y + 50), TW, 2); cv2.line(img, (x + 4, y + 44), (x, y + 50), TW, 2)   # yaka
    for k in range(3):
        ok(img, x, y + 56 + k * 8, GOLD)                                           # düğmeler
    # masa + telgraf anahtarı + el
    cv2.rectangle(img, (0, 196), (CW, 232), BROWN, -1)
    cv2.line(img, (0, 196), (CW, 196), (200, 140, 104), 1)
    cv2.rectangle(img, (0, 232), (CW, CH), DARK, -1)
    cv2.rectangle(img, (116, 190), (140, 196), (60, 64, 76), -1)
    lev = int(3 * tap)
    cv2.line(img, (118, 188 + lev), (138, 186), (190, 130, 40), 2)
    cv2.line(img, (x + 26, y + 74), (124, 182 + lev), NAVY, 7)
    cv2.circle(img, (124, 184 + lev), 5, SKIN, -1); cv2.circle(img, (126, 186 + lev), 2, SKIN_D, -1)


def s_room(t):
    img = new([(60, 42, 50)], 200); radio_room(img, t)
    if t < SLAM:                                                                   # mesaj geliyor, o sabırsız
        morse(img, (40, 62), (74, 104), t, 1.2)
        phillips(img, t, mood='angry', tap=0.0)
    elif t < MSG:
        morse(img, (40, 62), (74, 104), t, 1.2, cut=SLAM)
        u = t - SLAM
        phillips(img, t, mood='angry', tap=1.0 if u < 0.25 else 0.4)
        if u < 0.3:                                                                # tuşa sert vuruş: kıvılcım
            rng = np.random.default_rng(int(t * 30))
            for _ in range(16):
                a = rng.uniform(3.4, 6.0); r = rng.uniform(4, 18) * (0.5 + u * 3)
                ok(img, int(126 + math.cos(a) * r), int(184 + math.sin(a) * r), GOLD if rng.random() > .4 else CREAM)
            flash(img, CREAM, 0.25 * (1 - u / 0.3))
    elif t < SUS:                                                                  # mesaj ısrarla tekrar geliyor
        morse(img, (40, 62), (74, 104), t, 1.6, col=ICE1, n=9)
        phillips(img, t, mood='calm')
        bx, by = 104, 74                                                            # gelen mesaj balonu: buz
        cv2.rectangle(img, (bx, by), (bx + 52, by + 26), TW, -1); cv2.rectangle(img, (bx, by), (bx + 52, by + 26), OUT, 1)
        cv2.fillPoly(img, [np.array([(bx + 4, by + 26), (bx + 14, by + 26), (bx - 2, by + 44)])], TW)
        for k, ix in enumerate((bx + 10, bx + 26, bx + 42)):
            h = 10 + 4 * (k % 2)
            cv2.fillPoly(img, [np.array([(ix - 7, by + 21), (ix + 7, by + 21), (ix + 2, by + 21 - h), (ix - 2, by + 21 - h + 2)])], ICE2)
            cv2.fillPoly(img, [np.array([(ix - 7, by + 21), (ix, by + 21), (ix - 2, by + 21 - h + 2)])], ICE3)
        press_text(img, "!", bx + 47, by + 7, 8, RED)
    else:                                                                          # "SUS! MEŞGULÜM!"
        u = t - SUS
        phillips(img, t, mood='angry', mouth=True, tap=1.0 if int(t * 8) % 2 else 0.0)
        morse(img, (74, 104), (40, 62), t, 2.2, col=RED, n=9)
        sx = 128 + shake(t, SUS, 0.4, 3)
        press_text(img, "SUS!", sx, 86 - int(10 * (1 - ease(u, 0.15))), 16, RED)
        img = zoom(img, 90, 120, 1.0 + 0.18 * ss(ease(u, 0.3)))
    return img


# ---------------------------------------------------------------- gemiler, buz, deniz
def steamer(img, x, y, s=1.0, lights=1.0, radio_on=True, t=0.0):
    """Küçük buharlı gemi (Californian)."""
    h = np.array([[x - 40 * s, y], [x + 40 * s, y], [x + 34 * s, y + 9 * s], [x - 36 * s, y + 9 * s]], np.int32)
    cv2.fillPoly(img, [h], SIL)
    cv2.rectangle(img, (int(x - 18 * s), int(y - 9 * s)), (int(x + 16 * s), y), TW, -1)
    cv2.rectangle(img, (int(x - 2 * s), int(y - 24 * s)), (int(x + 5 * s), int(y - 9 * s)), (60, 64, 76), -1)
    cv2.rectangle(img, (int(x - 2 * s), int(y - 24 * s)), (int(x + 5 * s), int(y - 20 * s)), OUT, -1)
    cv2.line(img, (int(x - 30 * s), y), (int(x - 30 * s), int(y - 30 * s)), GREYD, 1)
    cv2.line(img, (int(x + 28 * s), y), (int(x + 28 * s), int(y - 26 * s)), GREYD, 1)
    cv2.line(img, (int(x - 30 * s), int(y - 30 * s)), (int(x + 28 * s), int(y - 26 * s)), GREYD, 1)   # anten teli
    for k in range(6):
        px = int(x - 30 * s + k * 11 * s)
        if lights > k / 6:
            ok(img, px, int(y + 4 * s), (255, 214, 60))
    rx, ry = int(x + 10 * s), int(y - 5 * s)                                        # telsiz odası penceresi
    if radio_on:
        cv2.rectangle(img, (rx - 2, ry - 2), (rx + 2, ry + 1), (255, 214, 60), -1)
        glow(img, rx, ry, 12, (255, 200, 130), 0.4)
    else:
        cv2.rectangle(img, (rx - 2, ry - 2), (rx + 2, ry + 1), (36, 28, 66), -1)


def floes(img, t, y0=170):
    rng = np.random.default_rng(5)
    for _ in range(22):
        x, y = rng.uniform(-10, CW + 10), rng.uniform(y0 + 4, 230)
        w = int(3 + (y - y0) * 0.12)
        xx = int((x + t * 2) % (CW + 20)) - 10
        cv2.ellipse(img, (xx, int(y)), (w, max(1, w // 3)), 0, 0, 360, ICE2, -1)
        cv2.ellipse(img, (xx - 1, int(y) - 1), (max(1, w - 2), max(1, w // 4)), 0, 0, 360, ICE1, -1)


def tiny_titanic(img, x, y, t, lit=True):
    cv2.rectangle(img, (x - 10, y - 1), (x + 10, y + 1), SIL, -1)
    for k in range(-8, 9, 3):
        if lit:
            ok(img, x + k, y, (255, 214, 60) if (k + int(t * 3)) % 7 else (255, 200, 130))
    glow(img, x, y, 10, (255, 200, 130), 0.25 if lit else 0.0)


def iceberg(img, x, y, s=1.0, wl=None):
    pts = np.array([(-30, 0), (-22, -20), (-12, -26), (-4, -44), (6, -38), (14, -30), (24, -14), (32, 0)], float) * s
    poly = (pts + (x, y)).astype(np.int32)
    cv2.fillPoly(img, [poly], ICE2)
    left = np.array([(-30, 0), (-22, -20), (-12, -26), (-4, -44), (2, -10), (-6, 0)], float) * s
    cv2.fillPoly(img, [(left + (x, y)).astype(np.int32)], ICE1)
    right = np.array([(6, -38), (14, -30), (24, -14), (32, 0), (18, 0)], float) * s
    cv2.fillPoly(img, [(right + (x, y)).astype(np.int32)], ICE3)
    cv2.polylines(img, [poly], True, OUT, 1)
    m = (BAY > 0.55)
    if wl is not None:                                                             # su altı kısmı (koyu, noktalı)
        under = np.array([(-34, 0), (36, 0), (26, 18), (-26, 22)], float) * s
        tmp = img.copy(); cv2.fillPoly(tmp, [(under + (x, y)).astype(np.int32)], ICE4)
        mm = (tmp != img).any(-1) & m; img[mm] = tmp[mm]


def night_sea(img, t, wl=170):
    vgrad(img, NIGHT, 0, wl); stars(img, t, wl - 10)
    sea(img, wl, t, (18, 50, 84), (10, 8, 20), (60, 120, 160))


def s_cal(t):
    """Californian: buzlar arasında duruyor; telsiz odasının ışığı sönüyor. Ufukta Titanik'in ışıkları."""
    img = np.zeros((CH, CW, 3), np.uint8); night_sea(img, t, 160); floes(img, t, 160)
    tiny_titanic(img, 150, 158, t)
    u = t - CAL
    steamer(img, 74, 188, 1.25, radio_on=u < 1.0, t=t)
    if u >= 1.0:                                                                   # ışık söndü, uyuyor
        for k in range(3):
            v = (u - 1.0 - k * 0.3)
            if v > 0:
                press_text(img, "Z", 94 + k * 9 + int(4 * math.sin(v * 4)), 160 - int(v * 18) - k * 8, 6 + k * 2, CREAM)
    return img


def s_look(t):
    """Gözcü direğin tepesinde; karanlıktan buzdağı çıkıyor."""
    u = t - LOOK
    img = np.zeros((CH, CW, 3), np.uint8); night_sea(img, t, 176)
    big = ease(t - ICE, 0.5) if t >= ICE else 0.0
    if t < ICE:                                                                    # ufukta belli belirsiz gölge
        a = 0.25 + 0.5 * ease(u, 1.5)
        tmp = img.copy(); iceberg(tmp, 120, 176, 0.5)
        mm = (tmp != img).any(-1) & (BAY < a * 0.7)
        img[mm] = (np.array(NAVY) * 0.6 + tmp[mm] * 0.4).astype(np.uint8)
    else:
        iceberg(img, 120 - int(10 * big), 176, 0.5 + 1.2 * ss(big), wl=176)
    cv2.line(img, (46, CH), (46, 70), BROWND, 4)                                    # direk
    cv2.rectangle(img, (30, 104), (62, 122), BROWN, -1); cv2.rectangle(img, (30, 104), (62, 122), OUT, 1)   # gözcü sepeti
    for k in range(4):
        cv2.line(img, (32 + k * 9, 104), (32 + k * 9, 122), BROWND, 1)
    figure(img, 46, 106, 26, NAVY, 'cap', arms='none' if t >= ICE else 'down')
    if t >= ICE:                                                                   # kollar havada, buzdağını gösteriyor
        cv2.line(img, (50, 92), (60, 80), NAVY, 2); cv2.line(img, (42, 92), (36, 80), NAVY, 2)
        ok(img, 60, 79, SKIN); ok(img, 36, 79, SKIN)
    cv2.circle(img, (60, 92), 4, GOLD, -1); cv2.line(img, (56, 92), (46, 98), GREYD, 1)   # çan
    if t >= ICE:
        cv2.line(img, (58, 96 + int(2 * math.sin(t * 30))), (61, 99), OUT, 1)
        if t - ICE < 0.15:
            flash(img, ICE1, 0.45 * (1 - (t - ICE) / 0.15))
        img = zoom(img, 110, 160, 1.0 + 0.22 * ss(ease(t - ICE, 0.4)))
    return img


def s_hit(t):
    """Titanik dönüyor, buzdağına sürtüyor."""
    img = np.zeros((CH, CW, 3), np.uint8); vgrad(img, NIGHT, 0, 182); stars(img, t, 160)
    u = t - TURN
    ang = -2 - 4 * ss(ease(u, 2.0))
    ix = int(212 - 52 * ss(ease(u, 2.0)))
    A.draw_titanic(img, ang, 0)
    wl = 182
    sub = img[wl:].copy(); sea(img, wl, t, (18, 50, 84), (10, 8, 20), (60, 120, 160))
    mm = (sub.sum(-1) > 0) & (BAY[wl:] < 0.3); img[wl:][mm] = (sub[mm] * 0.5).astype(np.uint8)
    iceberg(img, ix, wl, 1.1, wl=wl)
    if t >= HIT:
        v = t - HIT
        rng = np.random.default_rng(int(t * 24))
        for _ in range(26):                                                       # sürtünme kıvılcımı + buz parçaları
            px = int(rng.uniform(120, 170)); py = int(rng.uniform(168, 186) - 30 * rng.random() * min(1, v * 3))
            ok(img, px, py, ICE1 if rng.random() > .5 else GOLD)
        if v < 0.18:
            flash(img, CREAM, 0.5 * (1 - v / 0.18))
        dx = int(shake(t, HIT, 0.8, 4))
        img = np.roll(img, dx, axis=1)
    return img


def s_sos(t):
    img = new([(60, 42, 50)], 200); radio_room(img, t)
    phillips(img, t, mood='calm', tap=1.0 if int(t * 10) % 2 else 0.0)
    morse(img, (74, 104), (40, 62), t, 2.5, col=GOLD, n=10)
    if int(t * 4) % 2:
        press_text(img, "SOS", 150, 18, 8, RED)
    return img


def s_sleep(t):
    """Californian telsiz odası: cihaz kapalı, telsizci uyuyor. Gelen imdat noktaları kapalı cihaza çarpıp sönüyor."""
    img = new([(36, 28, 66), (20, 16, 40)], 232)
    img[232:] = DARK
    cv2.circle(img, (150, 50), 13, GREYD, -1); cv2.circle(img, (150, 50), 10, NAVYD, -1)    # lomboz
    cv2.rectangle(img, (10, 120), (70, 150), GREYD, -1); cv2.rectangle(img, (10, 120), (70, 150), OUT, 1)   # kapalı telsiz
    for j in range(3):
        cv2.circle(img, (22 + j * 16, 135), 4, (60, 64, 76), -1)
    ok(img, 64, 124, (90, 16, 26))
    cv2.ellipse(img, (40, 160), (10, 6), 0, 180, 360, (30, 30, 40), 2)                   # asılı kulaklık
    cv2.rectangle(img, (0, 150), (80, 232), BROWND, -1)
    for k in range(10):                                                                # gelen imdat: cihaza çarpıp sönüyor
        u = ((t * 0.8) + k / 10) % 1.0
        x = int(170 - 100 * u); y = int(40 + 90 * u)
        if x > 72:
            cv2.line(img, (x, y), (x + (3 if k % 3 else 1), y), GOLD, 1)
    cv2.rectangle(img, (86, 180), (178, 200), BROWN, -1)                               # ranza
    cv2.ellipse(img, (140, 176), (36, 10), 0, 180, 360, (100, 60, 120), -1)          # battaniye
    cv2.ellipse(img, (100, 174), (8, 6), 0, 0, 360, TW, -1)                          # yastık
    cv2.circle(img, (102, 170), 6, SKIN, -1); cv2.ellipse(img, (102, 166), (6, 3), 0, 180, 360, HAIR, -1)
    cv2.line(img, (99, 171), (102, 171), OUT, 1)
    for k in range(3):
        v = (t * 0.9 + k * 0.33) % 1.0
        press_text(img, "Z", 112 + k * 8, int(156 - v * 30 - k * 6), 6 + k * 2, CREAM)
    if t >= WHY:                                                                       # ironi: "susturduğu gemi" → kırmızı X ve SUS!
        v = t - WHY
        press_text(img, "SUS!", 40 + shake(t, WHY, 0.4, 3), 100 - int(8 * (1 - ease(v, 0.15))), 14, RED)
        if v < 0.15:
            flash(img, (226, 52, 44), 0.35 * (1 - v / 0.15))
        img = zoom(img, 60, 140, 1.0 + 0.2 * ss(ease(v, 0.35)))
    elif t - NOHEAR < 0.15:
        flash(img, CREAM, 0.45 * (1 - (t - NOHEAR) / 0.15))
    return img


def s_rock(t):
    """Californian güvertesi: iki subay uzaktaki roketlere bakıyor."""
    img = np.zeros((CH, CW, 3), np.uint8); night_sea(img, t, 150)
    tiny_titanic(img, 120, 148, t)
    u = t - ROCK
    for k, t0 in enumerate((0.0, 0.9, 1.6)):
        v = u - t0
        if 0 < v < 1.6:
            top = 148 - int(80 * ss(ease(v, 0.5)))
            if v < 0.5:
                cv2.line(img, (120, 146), (120, top), TW, 1)
            else:
                r = int(4 + 14 * ease(v - 0.5, 0.6))
                for j in range(12):
                    a = j / 12 * 6.28
                    ok(img, int(120 + math.cos(a) * r), int(top + math.sin(a) * r + 6 * (v - 0.5)), TW if v < 1.2 else GREY)
                glow(img, 120, top, 26, TW, 0.25 * (1 - ease(v - 0.5, 1.0)))
    cv2.rectangle(img, (0, 196), (CW, CH), (44, 40, 60), -1)                             # güverte
    cv2.line(img, (0, 196), (CW, 196), GREY, 1)
    for x in range(0, CW, 10):
        cv2.line(img, (x, 182), (x, 196), GREY, 1)
    cv2.line(img, (0, 182), (CW, 182), GREY, 1)
    for x, h in ((44, 52), (70, 48)):                                                  # sırtı dönük subaylar
        figure(img, x, 214, h, NAVYD, 'cap', arms='down', legs=OUT)
    return img


def s_sink(t):
    img = np.zeros((CH, CW, 3), np.uint8); vgrad(img, NIGHT, 0, 180); stars(img, t, 160)
    u = t - SINK
    if t >= STAY and t < END:
        return s_stay(t)
    if t >= END:
        u = (STAY - SINK) + (t - END) * 0.6
    ang, sink = 10 + u * 4.5, 10 + u * 5
    A.draw_titanic(img, ang, sink)
    wl = 180
    sub = img[wl:].copy(); sea(img, wl, t, (18, 50, 84), (10, 8, 20), (60, 120, 160))
    mm = (sub.sum(-1) > 0) & (BAY[wl:] < 0.3); img[wl:][mm] = (sub[mm] * 0.5).astype(np.uint8)
    for k, bx in enumerate((26, 140)):                                                   # filikalar
        x = int(bx + (k * 2 - 1) * u * 4); y = 198 + k * 12
        cv2.ellipse(img, (x, y), (16, 4), 0, 0, 180, TW, -1)
        for j in range(4):
            figure(img, x - 9 + j * 6, y, 8, (60, 64, 76))
    return img


def s_stay(t):
    """Su telsiz odasına doluyor; Phillips hâlâ tuşa basıyor."""
    u = t - STAY
    img = new([(60, 42, 50)], 200)
    flick = 0.0 if int(t * 7) % 5 else 0.7
    radio_room(img, t, dark=flick)
    phillips(img, t, mood='calm', tap=1.0 if int(t * 10) % 2 else 0.0)
    morse(img, (74, 104), (40, 62), t, 2.5, col=GOLD, n=10)
    wy = int(236 - 62 * ss(ease(u, 2.2)))                                               # yükselen su
    for y in range(wy, CH):
        img[y] = (img[y] * 0.25 + np.array((60, 120, 160)) * 0.75).astype(np.uint8)
    for k in range(10):
        x = int((k * 19 + t * 14) % (CW + 10)) - 5
        cv2.line(img, (x, wy + (k % 3)), (x + 5, wy + (k % 3)), ICE2, 1)
    if flick:
        img = (img * 0.55).astype(np.uint8)
    return img


def frame_at(t):
    P.t_glob[0] = t
    if t < CAL:
        img = s_room(t)
    elif t < LOOK:
        img = s_cal(t)
    elif t < TURN:
        img = s_look(t)
    elif t < SOS:
        img = s_hit(t)
    elif t < NOHEAR:
        img = s_sos(t)
    elif t < ROCK:
        img = s_sleep(t)
    elif t < SINK:
        img = s_rock(t)
    else:
        img = s_sink(t)
    img = pal8(img)
    fr = np.ascontiguousarray(cv2.resize(img, (1080, 1920), interpolation=cv2.INTER_NEAREST))
    if t > END - 0.3:
        k = min(1.0, (t - END + 0.3) / 0.6); yy = np.arange(1920)[:, None, None]
        fr[:] = (fr * (1 - 0.55 * k * np.clip((yy - 1150) / 300, 0, 1))).astype(np.uint8)
    captions(fr, t, CAPS + [(-1.0, DUR + 1, head_text(t), HEAD_Y)])
    signature(fr, t, SIG_T)
    return fr


if _os.environ.get('TIKTOK'):                                                          # TikTok: yazılar güvenli alana (daha yukarı)
    _MAP = {CY1: 1170, CY2: 1258, 1312: 1100, 1398: 1186}
    CAPS[:] = [(a, b, txt, _MAP.get(y, y)) for a, b, txt, y in CAPS]
