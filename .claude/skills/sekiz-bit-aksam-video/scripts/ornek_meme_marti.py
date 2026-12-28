"""EŞİK – Meme formatı: "Bir daha martıya simit vermez 💀" (doğal, gündelik an; seslendirmesiz, 15 sn, başa dönen döngü).
Vapurda martıya simit uzatan adam -> bir martı -> yüzlerce martı. Araya siyah-beyaz 'dehşet bakışı' yakın planları."""
import math, sys, importlib.util
import numpy as np, cv2
from PIL import Image, ImageDraw
sys.path.insert(0, '/home/user/Ismailguler0/.claude/skills/sekiz-bit-aksam-video/scripts')
_sp = importlib.util.spec_from_file_location('memenap', '/home/user/esik-araclar/meme/meme_nap.py')
N = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(N)
E = N.E
from ymotor import CW, CH, pal8, flash, shake, glow, vgrad
I = int

DUR, FPS = 15.0, 30
OPEN, ONE, BITE, R1, SWARM, R2, ATTACK, R3, RUN, LOOP = 0.0, 1.6, 3.4, 5.0, 5.7, 7.6, 8.3, 10.0, 10.8, 13.6
MUSIC = dict(style='yok'); CAPS = []
SFX = [(0.0, 'wind'), (ONE, 'flutter'), (R1, 'boom'), (R1 + 0.05, 'glare'), (SWARM, 'flutter'), (SWARM + 0.6, 'flutter'), (R2, 'boom'), (R2 + 0.05, 'glare'),
       (ATTACK, 'crash'), (ATTACK + 0.6, 'flutter'), (R3, 'farboom'), (R3 + 0.05, 'crash'), (RUN, 'whoosh'), (LOOP, 'wind')]
WY0, WY1 = N.WY0, N.WY1
TOP = "Bir daha martıya simit vermez"
SUBS = [(OPEN, ONE, "Gel bakalım, gel..."), (ONE, BITE, "Aferin sana, al bakalım."), (BITE, R1, "Ne tatlı şeysin sen ya."),
        (SWARM, R2, "...bir dakika."), (ATTACK, R3, "SİMİDİMİ BIRAKIN!"), (RUN, LOOP, "Martılar 1 – 0 Simitçi"), (LOOP, DUR, "Gel bakalım, gel...")]
SKIN, WHITE = (236, 188, 150), (246, 242, 232)
JACKET, JACKETD, JEANS, CAP = (190, 56, 48), (140, 36, 32), (60, 80, 130), (150, 146, 138)


def ferry_bg(img, t):
    vgrad(img, [(110, 170, 220), (160, 200, 230), (210, 225, 235)], 0, 150)
    for k, (cx, cy) in enumerate(((40, 86), (140, 100))):
        x = I(cx + (t * 5 + k * 40) % 50) - 20
        cv2.ellipse(img, (x, cy), (20, 5), 0, 0, 360, WHITE, -1)
    SIL = (110, 130, 160)                                                                 # İstanbul silueti: kubbeler, minareler
    cv2.rectangle(img, (0, 140), (CW, 152), SIL, -1)
    for cx, r in ((40, 12), (60, 7), (120, 14), (142, 8)):
        cv2.ellipse(img, (cx, 140), (r, r), 0, 180, 360, SIL, -1)
    for mx in (22, 76, 102, 160):
        cv2.rectangle(img, (mx, 112), (mx + 2, 140), SIL, -1); cv2.fillPoly(img, [np.array([(mx - 1, 112), (mx + 3, 112), (mx + 1, 104)])], SIL)
    img[152:182] = (40, 90, 140)                                                          # deniz
    for y in range(156, 182, 5):
        for x in range(I((t * 12 + y * 3) % 14) - 14, CW, 14):
            cv2.line(img, (x, y), (x + 5, y), (90, 140, 180), 1)
    img[182:] = (196, 176, 140)                                                           # vapur güvertesi
    for y in range(190, CH, 10):
        cv2.line(img, (0, y), (CW, y), (176, 156, 120), 1)
    cv2.rectangle(img, (0, 178), (CW, 181), WHITE, -1)                                    # korkuluk
    for x in range(6, CW, 22):
        cv2.rectangle(img, (x, 178), (x + 2, 200), WHITE, -1)
    cv2.rectangle(img, (0, 196), (CW, 198), WHITE, -1)


def simit(img, x, y, k=1.0, bitten=0):
    cv2.circle(img, (x, y), I(6 * k), (176, 110, 50), max(2, I(3 * k)))
    for a in range(0, 360, 40):
        if bitten and 300 < a + 30 < 300 + bitten * 60:
            continue
        cv2.circle(img, (I(x + math.cos(math.radians(a)) * 6 * k), I(y + math.sin(math.radians(a)) * 6 * k)), 0, (250, 230, 180), -1)
    if bitten:
        cv2.circle(img, (I(x + 6 * k), I(y - 4 * k)), I(3 * k), (0, 0, 0), -1)


def man(img, x, yb, k, t, pose='hold', bitten=0, simit_on=True):
    run = pose == 'run'; st = I(5 * k * math.sin(t * 18)) if run else 0
    for sx, o in ((-1, st), (1, -st)):
        cv2.rectangle(img, (x + sx * I(6 * k) - I(4 * k) + o, yb - I(40 * k)), (x + sx * I(6 * k) + I(4 * k) + o, yb - I(3 * k)), JEANS, -1)
        cv2.rectangle(img, (x + sx * I(6 * k) - I(5 * k) + o, yb - I(4 * k)), (x + sx * I(6 * k) + I(6 * k) + o, yb), (40, 34, 30), -1)
    top = yb - I(76 * k)
    cv2.rectangle(img, (x - I(13 * k), top), (x + I(13 * k), yb - I(38 * k)), JACKET, -1)
    cv2.line(img, (x, top + I(3 * k)), (x, yb - I(39 * k)), JACKETD, max(1, I(1.5 * k)))
    cv2.rectangle(img, (x - I(3 * k), top - I(4 * k)), (x + I(3 * k), top), SKIN, -1)
    hy = top - I(10 * k)
    cv2.ellipse(img, (x, hy), (I(8.5 * k), I(10 * k)), 0, 0, 360, SKIN, -1)
    cv2.ellipse(img, (x, hy - I(6 * k)), (I(10 * k), I(5 * k)), 0, 180, 360, CAP, -1)       # kasket
    cv2.rectangle(img, (x - I(10 * k), hy - I(7 * k)), (x + I(14 * k), hy - I(5 * k)), CAP, -1)
    cv2.line(img, (x - I(5 * k), hy + I(4 * k)), (x + I(5 * k), hy + I(4 * k)), (70, 50, 40), max(2, I(2.5 * k)))   # bıyık
    scared = pose in ('scared', 'run')
    if scared:
        for sx in (-1, 1):
            cv2.circle(img, (x + sx * I(3.5 * k), hy - I(1 * k)), max(2, I(2.4 * k)), WHITE, -1); cv2.circle(img, (x + sx * I(3.5 * k), hy - I(1 * k)), max(1, I(0.9 * k)), (10, 8, 12), -1)
        cv2.ellipse(img, (x, hy + I(7 * k)), (I(2.5 * k), I(2.5 * k)), 0, 0, 360, (90, 30, 34), -1)
        for sx in (-1, 1):
            cv2.line(img, (x + sx * I(12 * k), top + I(4 * k)), (x + sx * I(21 * k), top - I(16 * k)), JACKET, max(2, I(5 * k)))
            cv2.circle(img, (x + sx * I(21 * k), top - I(18 * k)), max(2, I(3 * k)), SKIN, -1)
    else:
        for sx in (-1, 1):
            cv2.circle(img, (x + sx * I(3.5 * k), hy - I(1 * k)), max(1, I(1.1 * k)), (10, 8, 12), -1)
        cv2.ellipse(img, (x, hy + I(6 * k)), (I(3 * k), I(1.5 * k)), 0, 0, 180, (120, 60, 50), max(1, I(1 * k)))   # gülümseme
        cv2.line(img, (x - I(12 * k), top + I(4 * k)), (x - I(15 * k), top + I(32 * k)), JACKETD, max(2, I(5 * k)))
        hx, hy2 = x + I(24 * k), top - I(22 * k)                                          # simidi havaya uzatan kol
        cv2.line(img, (x + I(12 * k), top + I(4 * k)), (hx, hy2), JACKET, max(2, I(5 * k)))
        cv2.circle(img, (hx, hy2), max(2, I(3 * k)), SKIN, -1)
        if simit_on:
            simit(img, hx, hy2 - I(6 * k), k, bitten)
    return hy


def gull(img, x, y, s, t, ph=0.0, d=1, dive=False):
    flap = math.sin(t * 14 + ph)
    W, G, Y = (248, 248, 246), (150, 156, 166), (240, 200, 60)
    cv2.ellipse(img, (x, y), (I(8 * s), I(4 * s)), I(20 * d if dive else 0), 0, 360, W, -1)
    cv2.fillPoly(img, [np.array([(x - d * I(7 * s), y - I(1 * s)), (x - d * I(12 * s), y - I(3 * s)), (x - d * I(11 * s), y + I(2 * s))])], (40, 40, 44))
    wy = I(-9 * s * flap)
    cv2.fillPoly(img, [np.array([(x - d * I(3 * s), y - I(1 * s)), (x + d * I(4 * s), y - I(1 * s)), (x - d * I(4 * s), y + wy - I(3 * s))])], G)
    cv2.line(img, (x - d * I(4 * s), y + wy - I(3 * s)), (x - d * I(6 * s), y + wy - I(4 * s)), (40, 40, 44), max(1, I(1 * s)))
    hx, hy = x + d * I(8 * s), y - I(3 * s)
    cv2.circle(img, (hx, hy), max(1, I(3.2 * s)), W, -1)
    cv2.line(img, (hx + d * I(2 * s), hy + I(1 * s)), (hx + d * I(6 * s), hy + I(1 * s)), Y, max(1, I(1.4 * s)))
    cv2.circle(img, (hx + d * I(1 * s), hy - I(1 * s)), max(1, I(0.7 * s)), (10, 8, 12), -1)


def scene(t):
    img = np.zeros((CH, CW, 3), np.uint8); ferry_bg(img, t)
    if t < ONE or t >= LOOP:                                                              # simidi uzatıyor
        man(img, 66, 228, 1.0, t)
        gull(img, I(150 + 6 * math.sin(t * 2)), 96, 1.2, t, 0, d=-1)
        return img
    if t < BITE:                                                                          # bir martı gelip ısırıyor
        u = t - ONE; p = min(1.0, u / 0.9)
        man(img, 66, 228, 1.0, t, bitten=1 if u > 1.0 else 0)
        gull(img, I(150 - (150 - 104) * p), I(96 + (104 - 96) * p), 1.2, t, 0, d=-1)
        return img
    if t < SWARM:                                                                         # adam mutlu, martı uçup gidiyor
        u = t - BITE
        man(img, 66, 228, 1.0, t, bitten=1)
        gull(img, I(104 + u * 40), I(104 - u * 20), 1.2, t, 0, d=1)
        return img
    if t < ATTACK:                                                                        # gökyüzü martı doluyor
        u = t - SWARM
        hy = man(img, 66, 228, 1.0, t, pose='hold' if u < 0.9 else 'scared', bitten=1)
        n = min(40, I(u * 22))
        for k in range(n):
            gx = I(CW + 10 - (u * 40 + k * 23) % 200); gy = I(70 + (k * 37) % 70 + 4 * math.sin(t * 3 + k))
            gull(img, gx, gy, 0.8 + 0.3 * (k % 3), t, k, d=-1)
        if u > 0.9:
            E.qmark(img, 66, hy - 30, t, E.GOLD)
        return img
    if t < RUN:                                                                           # saldırı
        u = t - ATTACK
        man(img, I(66 + 3 * math.sin(t * 30)), 228, 1.0, t, pose='scared', simit_on=False)
        for k in range(26):
            a = k / 26 * 6.28 + t * 3; r = 26 + (k % 4) * 9
            gull(img, I(66 + math.cos(a) * r * 1.3), I(130 + math.sin(a) * r * 0.7), 1.0, t, k, d=1 if math.sin(a) > 0 else -1, dive=True)
        rng = np.random.default_rng(I(t * 15))
        for _ in range(10):                                                               # tüyler ve simit kırıntıları
            fx, fy = I(rng.uniform(20, 120)), I(rng.uniform(90, 220))
            cv2.line(img, (fx, fy), (fx + 3, fy + 1), WHITE if _ % 2 else (176, 110, 50), 1)
        if u % 0.6 < 0.1:
            flash(img, (255, 255, 255), 0.3)
        return np.roll(img, shake(t, ATTACK, 0.4, 4), 1)
    u = t - RUN                                                                           # içeri kaçış, martılar peşinde
    mx = I(66 + u * 42)
    man(img, mx, 228, 1.0, t, pose='run', simit_on=False)
    for k in range(10):
        gull(img, I(mx - 30 - (k % 4) * 16 + 4 * math.sin(t * 6 + k)), I(120 + (k // 4) * 18 + 5 * math.sin(t * 5 + k)), 1.1, t, k, d=1)
    simit(img, 22, 120, 1.4, 1); gull(img, 34, 116, 1.2, t, 3, d=-1)                       # simit martıda
    return img


def stare_gull(t, u):
    img = np.zeros((CH, CW, 3), np.uint8); img[:] = (60, 64, 72)
    cv2.ellipse(img, (40, 230), (90, 70), 0, 0, 360, (240, 240, 238), -1)                 # gövde
    cv2.ellipse(img, (40, 240), (80, 50), 0, 180, 270, (150, 156, 166), -1)
    cv2.circle(img, (96, 150), 46, (246, 246, 244), -1)                                   # kafa
    cv2.fillPoly(img, [np.array([(130, 150), (178, 160), (176, 170), (130, 172)])], (240, 200, 60))   # gaga
    cv2.circle(img, (166, 168), 4, (220, 40, 40), -1)
    cv2.line(img, (92, 128), (124, 138), (30, 30, 34), 5)                                 # çatık kaş
    cv2.circle(img, (110, 146), 9, (240, 200, 60), -1); cv2.circle(img, (110, 146), 9, (200, 60, 50), 2)   # sarı göz
    cv2.circle(img, (111, 146), 3, (10, 8, 12), -1)
    m = (img[:, :, 0] > 200) & (img[:, :, 1] > 160) & (img[:, :, 2] < 120)
    out = N.grain_bw(img, t); out[m] = (240, 200, 60)
    return N.zoom(out, u, 1.0, 1.35, 110, 148)


def stare_man(t, u):
    img = np.zeros((CH, CW, 3), np.uint8); img[:] = (34, 34, 38)
    k = 4.0; x = 90
    cv2.rectangle(img, (x - 52, 214), (x + 52, CH), JACKET, -1)
    hy = 150
    cv2.ellipse(img, (x, hy), (34, 42), 0, 0, 360, SKIN, -1)
    cv2.ellipse(img, (x, hy - 24), (42, 22), 0, 180, 360, CAP, -1); cv2.rectangle(img, (x - 42, hy - 28), (x + 56, hy - 20), CAP, -1)
    for sx in (-1, 1):
        cv2.circle(img, (x + sx * 14, hy - 2), 10, (250, 250, 250), -1); cv2.circle(img, (x + sx * 14, hy - 2), 3, (10, 8, 12), -1)
        cv2.line(img, (x + sx * 26, hy - 12), (x + sx * 6, hy - 19), (50, 36, 30), 4)
    cv2.rectangle(img, (x - 20, hy + 14), (x + 20, hy + 20), (70, 50, 40), -1)            # bıyık
    cv2.line(img, (x - 6, hy + 28), (x + 6, hy + 28), (90, 50, 50), 2)
    dy = I((u * 30) % 24); cv2.ellipse(img, (x + 32, hy - 10 + dy), (4, 7), 0, 0, 360, (200, 220, 240), -1)
    return N.zoom(N.grain_bw(img, t), u, 1.0, 1.35, 90, hy)


def scream_man(t, u):
    img = np.zeros((CH, CW, 3), np.uint8); ferry_bg(img, t); E.meme_bg(img, E.BAD, t, 0.45)
    x, hy = 90, 160
    cv2.rectangle(img, (x - 52, 220), (x + 52, CH), JACKET, -1)
    cv2.ellipse(img, (x, hy), (36, 44), 0, 0, 360, SKIN, -1)
    cv2.ellipse(img, (x, hy - 26), (44, 22), 0, 180, 360, CAP, -1); cv2.rectangle(img, (x - 44, hy - 30), (x + 58, hy - 22), CAP, -1)
    for sx in (-1, 1):
        cv2.circle(img, (x + sx * 15, hy - 6), 12, WHITE, -1); cv2.circle(img, (x + sx * 15, hy - 6), 3, (10, 8, 12), -1)
        cv2.line(img, (x + sx * 28, hy - 18), (x + sx * 6, hy - 26), (50, 36, 30), 4)
    cv2.rectangle(img, (x - 22, hy + 10), (x + 22, hy + 16), (70, 50, 40), -1)
    cv2.ellipse(img, (x, hy + 30), (13, 14), 0, 0, 360, (70, 20, 24), -1); cv2.ellipse(img, (x, hy + 38), (7, 5), 0, 0, 360, (200, 80, 90), -1)
    gull(img, x + 6, hy - 52, 2.0, t, 0, d=-1)                                            # kasketin üstünde martı
    for k in range(5):
        a = k / 5 * 6.28 + t * 2
        gull(img, I(x + math.cos(a) * 70), I(hy + math.sin(a) * 60), 1.3, t, k, d=1 if math.cos(a) < 0 else -1)
    return np.roll(img, shake(t, R3, 0.7, 5), 1)


def frame_at(t):
    if R1 <= t < SWARM:
        img = stare_gull(t, t - R1)
    elif R2 <= t < ATTACK:
        img = stare_man(t, t - R2)
    elif R3 <= t < RUN:
        img = pal8(scream_man(t, t - R3))
    else:
        img = pal8(scene(t))
    img = img.copy(); img[:WY0] = 0; img[WY1:] = 0
    fr = np.ascontiguousarray(cv2.resize(img, (1080, 1920), interpolation=cv2.INTER_NEAREST))
    im = Image.fromarray(fr); d = ImageDraw.Draw(im)
    d.text((34, WY0 * 6 - 96), TOP, font=N.F_TOP, fill=(255, 255, 255))
    im.paste(N.SKULL, (34 + I(N.F_TOP.getlength(TOP)) + 14, WY0 * 6 - 92), N.SKULL)
    for a, b, txt in SUBS:
        if a <= t < b and not (R1 <= t < SWARM or R2 <= t < ATTACK):
            w = N.F_SUB.getlength(txt)
            d.text((540 - w / 2, WY1 * 6 - 130), txt, font=N.F_SUB, fill=(255, 255, 255), stroke_width=4, stroke_fill=(0, 0, 0))
    return np.array(im)
