"""EŞİK – Brabus Bodo, yakın çekim: tamamen elle (kodla) çizilmiş özgün piksel sahneler.
Fotoğraflar yalnızca referans; hiçbir piksel kopyalanmaz. Çizim 360x640'ta yapılır, 180x320'ye indirilip
Bayer dither + sabit paletle 8-bit'e çevrilir. 77'li dizilim ve V12 sahnesi voksel modelden gelir."""
import math, sys, importlib.util
import numpy as np, cv2
sys.path.insert(0, '/home/user/Ismailguler0/.claude/skills/sekiz-bit-aksam-video/scripts')
sys.path.insert(0, '/home/user/esik-araclar/ortak')
from pix8 import signature, captions
from ymotor import CW, CH, BAY, XX, YY, press_text, flash, shake, glow, set_palette, pal8

_sp = importlib.util.spec_from_file_location('bodo_vox', '/home/user/esik-araclar/bodo/bodo.py')
BV = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(BV)

DUR, FPS, SIG_T, MUSIC, CAPS, SFX = BV.DUR, BV.FPS, BV.SIG_T, BV.MUSIC, BV.CAPS, BV.SFX
A_, B_, C_, D_, E_, F_, G_, H_ = BV.A_, BV.B_, BV.C_, BV.D_, BV.E_, BV.F_, BV.G_, BV.H_
HOOK2 = BV.HOOK2

grays = [(v, v, min(255, v + 6)) for v in (6, 14, 24, 36, 50, 66, 84, 104, 126, 150, 174, 198, 220, 236, 248)] + [(255, 255, 255)]
set_palette(grays + [(70, 80, 100), (120, 134, 156), (90, 12, 12), (160, 24, 24), (230, 50, 36), (255, 120, 90), (255, 200, 180),
                     (240, 196, 90), (190, 140, 50), (255, 236, 170), (255, 110, 40), (120, 80, 30), (150, 30, 30), (210, 210, 222)])

W2, H2 = 360, 640
Y2, X2 = np.mgrid[0:H2, 0:W2]
BAY2 = BAY[np.arange(H2)[:, None] // 2 % CH, np.arange(W2)[None, :] // 2 % CW]


def studio_bg():
    img = np.zeros((H2, W2, 3), np.float32)
    k = np.clip(Y2 / H2, 0, 1)[..., None]
    img[:] = np.array((130, 130, 140)) * (1 - k) + np.array((232, 232, 238)) * k
    return img


def poly(img, pts, col):
    cv2.fillPoly(img, [np.array(pts, np.int32)], col)


def band(img, pts, col, width, soft=10, a=1.0, clip=None):
    """Parlak yansıma şeridi: bulanık çizgi -> Bayer dither ile 8-bit yumuşama."""
    L = np.zeros((H2, W2), np.float32)
    cv2.polylines(L, [np.array(pts, np.int32)], False, 1.0, max(1, width))
    f = cv2.GaussianBlur(L, (0, 0), max(1, soft / 2))
    f = np.clip(f / max(1e-6, f.max()) * 1.6, 0, 1)
    m = (f > BAY2 * 0.95 + 0.04)
    if clip is not None:
        m &= clip
    img[m] = img[m] * (1 - a) + np.array(col, np.float32) * a


def body_mask(pts):
    m = np.zeros((H2, W2), np.uint8); cv2.fillPoly(m, [np.array(pts, np.int32)], 1); return m > 0


# ---------------------------------------------------------------- 1) türbin jant + kapı
def draw_wheel(spin=0.0, dark=0.0):
    img = studio_bg()
    body = [(0, 0), (360, 0), (360, 520), (300, 560), (0, 470)]
    bm = body_mask(body)
    k = np.clip(Y2 / 520, 0, 1)[..., None]
    shade = np.array((44, 44, 52)) * (1 - k) + np.array((22, 22, 28)) * k
    img[bm] = shade[bm]
    band(img, [(0, 150), (120, 110), (250, 70), (360, 30)], (210, 210, 220), 5, 26, 0.9, bm)  # omuz yansıması
    band(img, [(0, 190), (140, 150), (360, 90)], (110, 110, 122), 2, 14, 0.8, bm)
    band(img, [(0, 330), (60, 340), (120, 372)], (130, 130, 142), 3, 16, 0.8, bm)              # alt kıvrım
    cv2.polylines(img, [np.array([(70, 0), (78, 140), (86, 300), (98, 470)], np.int32)], False, (8, 8, 12), 3)   # kapı çizgisi
    cv2.polylines(img, [np.array([(73, 0), (81, 140), (89, 300), (101, 470)], np.int32)], False, (84, 84, 96), 1)
    cv2.rectangle(img, (110, 236), (168, 250), (60, 60, 70), -1); cv2.line(img, (112, 236), (166, 236), (170, 170, 180), 2)  # kapı kolu
    cx, cy = 236, 470
    cv2.circle(img, (cx, cy), 178, (100, 100, 112), -1); cv2.circle(img, (cx, cy), 172, (8, 8, 12), -1)      # çamurluk dudağı
    cv2.ellipse(img, (cx, cy + 150), (190, 26), 0, 0, 360, (90, 90, 98), -1)                                   # temas gölgesi
    cv2.circle(img, (cx, cy), 160, (18, 18, 22), -1); cv2.circle(img, (cx, cy), 146, (28, 28, 34), 3)        # lastik
    for a in np.linspace(0, 2 * math.pi, 60, endpoint=False):                                                 # lastik yazısı/diş
        p = (int(cx + 153 * math.cos(a)), int(cy + 153 * math.sin(a)))
        cv2.circle(img, p, 1, (40, 40, 48), -1)
    cv2.circle(img, (cx, cy), 134, (110, 110, 122), -1); cv2.circle(img, (cx, cy), 126, (10, 10, 14), -1)    # jant dudağı
    cv2.ellipse(img, (cx, cy), (131, 131), 0, 200, 320, (210, 210, 220), 3)
    n = 22
    for i in range(n):                                                                                        # kıvrık türbin kolları
        a0 = 2 * math.pi * i / n + spin
        pts = [(cx + r * math.cos(a0 + 0.6 * (r - 26) / 98), cy + r * math.sin(a0 + 0.6 * (r - 26) / 98)) for r in range(26, 125, 3)]
        cv2.polylines(img, [np.array(pts, np.int32)], False, (64, 64, 74), 8)
        hl = [(x + 2.5 * math.cos(a0 + 1.6), y + 2.5 * math.sin(a0 + 1.6)) for x, y in pts]
        cv2.polylines(img, [np.array(hl, np.int32)], False, (150, 150, 162), 2)
    cv2.circle(img, (cx, cy), 30, (44, 44, 52), -1); cv2.circle(img, (cx, cy), 22, (100, 100, 112), 2); cv2.circle(img, (cx, cy), 8, (24, 24, 30), -1)
    if dark:
        img *= (1 - dark)
    return img


# ---------------------------------------------------------------- 2) dev ızgara + karbon kaput
def grille_edges(x):
    top = 360 - 0.32 * (x - 40) + 0.0009 * (x - 200) ** 2
    bot = 600 - 0.25 * (x - 40) + 0.0006 * (x - 200) ** 2
    return top, bot


def draw_grille(led=1.0, dark=0.0):
    img = studio_bg()
    hood = [(0, 0), (360, 0), (360, 230), (200, 300), (0, 360)]
    bm = body_mask(hood)
    k = np.clip(Y2 / 360, 0, 1)[..., None]
    img[bm] = (np.array((40, 40, 48)) * (1 - k) + np.array((26, 26, 32)) * k)[bm]
    cp = body_mask([(120, 0), (250, 0), (232, 262), (150, 290)])                                     # karbon panel
    chk = ((X2 // 4 + Y2 // 4) % 2 == 0)
    img[cp & chk] = (26, 26, 32); img[cp & ~chk] = (40, 40, 50)
    band(img, [(0, 80), (70, 60), (130, 40), (160, 0)], (220, 220, 230), 8, 30, 0.9, bm)            # kaput yansıması
    band(img, [(260, 0), (300, 120), (360, 170)], (150, 150, 162), 4, 22, 0.8, bm)
    band(img, [(10, 330), (120, 300), (200, 286)], (170, 170, 182), 3, 12, 0.9, bm)
    cv2.line(img, (186, 0), (190, 292), (160, 160, 172), 2)                                            # orta çizgi
    bump = body_mask([(0, 360), (200, 300), (360, 230), (360, 640), (0, 640)])
    img[bump] = (20, 20, 26)
    xs = np.linspace(-10, 380, 400)
    tops = [grille_edges(x) for x in xs]
    cv2.polylines(img, [np.array([(x, t) for x, (t, b) in zip(xs, tops)], np.int32)], False, (170, 170, 182), 4)   # çerçeve
    cv2.polylines(img, [np.array([(x, b) for x, (t, b) in zip(xs, tops)], np.int32)], False, (90, 90, 100), 3)
    for x0 in np.arange(-10, 380, 1):                                                                  # ızgara içi siyah
        t, b = grille_edges(x0)
        cv2.line(img, (int(x0), int(t + 3)), (int(x0), int(b - 2)), (6, 6, 10), 1)
    x = 360.0; i = 0
    while x > -20:                                                                                     # dikey parlak çubuklar
        w = 9 + 0.03 * (360 - x)
        t, b = grille_edges(x); t2, b2 = grille_edges(x - w * 0.6)
        q = [(x, t + 4), (x - w * 0.6, t2 + 4), (x - w * 0.6, b2 - 3), (x, b - 3)]
        poly(img, q, (52, 52, 62))
        cv2.line(img, (int(x - w * 0.6), int(t2 + 4)), (int(x - w * 0.6), int(b2 - 3)), (226, 226, 236), 2)
        cv2.line(img, (int(x - 1), int(t + 4)), (int(x - 1), int(b - 3)), (24, 24, 30), 1)
        x -= w * 1.45; i += 1
    bx = 190; t, _ = grille_edges(bx)                                                                  # yazısız amblem plakası
    cv2.rectangle(img, (bx - 34, int(t - 8)), (bx + 34, int(t + 8)), (60, 60, 70), -1)
    cv2.rectangle(img, (bx - 34, int(t - 8)), (bx + 34, int(t + 8)), (170, 170, 182), 1)
    if led > 0:                                                                                        # ince LED far
        c = tuple(int(v) for v in np.array((255, 255, 255)) * led + np.array((40, 40, 48)) * (1 - led))
        cv2.line(img, (300, 236), (360, 214), c, 4)
    cv2.line(img, (0, 620), (360, 560), (110, 110, 122), 2)                                            # splitter
    if dark:
        img *= (1 - dark)
    return img


# ---------------------------------------------------------------- 3) basamaklı stoplar
def draw_tail(on=(1, 1, 1, 1), pulse=1.0, dark=0.0):
    img = studio_bg()
    body = [(0, 40), (120, 30), (260, 120), (340, 250), (360, 330), (360, 520), (300, 600), (0, 640)]
    bm = body_mask(body)
    k = np.clip(Y2 / 640, 0, 1)[..., None]
    img[bm] = (np.array((40, 40, 48)) * (1 - k) + np.array((18, 18, 24)) * k)[bm]
    band(img, [(0, 120), (90, 100), (180, 140), (250, 200)], (214, 214, 224), 6, 30, 0.9, bm)        # kalça yansıması
    band(img, [(0, 220), (120, 200), (260, 240)], (120, 120, 132), 3, 18, 0.8, bm)
    band(img, [(0, 470), (150, 470), (300, 520)], (100, 100, 112), 3, 16, 0.8, bm)
    cv2.polylines(img, [np.array([(10, 300), (150, 290), (290, 320), (350, 360)], np.int32)], False, (190, 190, 200), 3)  # ördek kuyruk
    cv2.polylines(img, [np.array([(10, 306), (150, 297), (290, 327), (350, 367)], np.int32)], False, (8, 8, 12), 3)
    for kk in range(4):                                                                                # stop şeritleri
        x0, y0 = 70 + kk * 62, 340 + kk * 34
        lvl = on[kk] * pulse
        core = np.array((255, 130, 100)) * lvl + np.array((70, 10, 10)) * (1 - lvl)
        mid = np.array((230, 50, 36)) * lvl + np.array((50, 8, 8)) * (1 - lvl)
        if lvl > 0.1:
            gm = np.zeros((H2, W2), np.uint8); d = np.hypot((X2 - x0 - 50) / 80, (Y2 - y0 - 10) / 30)
            g = (d < 1) & (BAY2 < (1 - d) * 0.7 * lvl)
            img[g] = img[g] * 0.4 + np.array((230, 50, 36)) * 0.6
        cv2.rectangle(img, (x0, y0), (x0 + 100, y0 + 20), tuple(int(v) for v in mid), -1)
        cv2.rectangle(img, (x0 + 5, y0 + 6), (x0 + 95, y0 + 13), tuple(int(v) for v in core), -1)
        cv2.rectangle(img, (x0, y0), (x0 + 100, y0 + 20), (14, 14, 20), 2)
    cv2.circle(img, (40, 470), 6, (255, 110, 40) if pulse > 0.3 else (90, 40, 10), -1)                # yan ikaz
    cv2.rectangle(img, (150, 540), (214, 584), (14, 14, 20), -1); cv2.rectangle(img, (150, 540), (214, 584), (150, 150, 162), 2)   # köşeli egzoz
    cv2.rectangle(img, (160, 550), (204, 574), (40, 40, 48), -1)
    if dark:
        img *= (1 - dark)
    return img


def to8(img2, z=1.0, cx=0.5, cy=0.5, sh=0):
    cw, ch = W2 / z, H2 / z
    x0 = int(np.clip(cx * W2 - cw / 2, 0, W2 - cw)); y0 = int(np.clip(cy * H2 - ch / 2, 0, H2 - ch))
    crop = img2[y0:y0 + int(ch), x0:x0 + int(cw)]
    img = cv2.resize(crop, (CW, CH), interpolation=cv2.INTER_AREA)
    img = np.clip(img + (BAY[..., None] - 0.5) * 18, 0, 255).astype(np.uint8)
    if sh:
        img = np.roll(img, sh, axis=1)
    return img


def gold_signature(img, t, x0, y0, w=60, k=1.0):
    n = int(w * min(1.0, max(0.0, k)))
    for i in range(n):
        x = x0 + i; y = y0 + 4 * math.sin(i * 0.45) + 2 * math.sin(i * 0.17)
        if 0 <= int(x) < CW and 0 <= int(y) < CH - 1:
            img[int(y), int(x)] = (240, 196, 90); img[int(y) + 1, int(x)] = (190, 140, 50)
    if n:
        glow(img, x0 + w / 2, y0, 30 + 4 * math.sin(t * 4), (240, 196, 90), 0.3)


def ease(u):
    u = min(1.0, max(0.0, u)); return u * u * (3 - 2 * u)


# ---------------------------------------------------------------- sahneler
def sA(t):                                                       # kanca: jant + kapıya yazılan altın imza
    k = ease(t / 4.5)
    img = to8(draw_wheel(spin=t * 0.15), 1.4 - 0.4 * k, 0.4, 0.45)
    gold_signature(img, t, 18 + int(12 * k), 102 + int(10 * k), 62, t / 1.3)
    if t < 0.25:
        flash(img, (255, 236, 170), 0.6 * (1 - t / 0.25))
    return img


def sB(t):
    tl = t - B_
    if t < 7.4:                                                  # ızgara, LED far yanar
        img = to8(draw_grille(led=ease(tl / 0.6)), 1.0 + 0.2 * ease(tl / 2.8), 0.55, 0.55)
        press_text(img, "1000 HP", 90, 50, 18, (255, 110, 40))
    else:                                                        # stoplar sırayla yanar
        u = t - 7.4
        on = tuple(1.0 if u > 0.15 * i else 0.0 for i in range(4))
        img = to8(draw_tail(on, 0.7 + 0.3 * math.sin(t * 6)), 1.05 + 0.15 * ease(u / 3.2), 0.5, 0.55)
        press_text(img, "77", 90, 50, 30, (240, 196, 90))
    return img


def sD(t):                                                       # 16. sn kancası
    tl = t - D_
    s_ = shake(t, HOOK2, 0.5, 7)
    if t < 17.04:
        img = to8(draw_grille(), 1.0 + 0.6 * ease(tl / 1.7), 0.5, 0.62, sh=s_)
        if HOOK2 <= t < HOOK2 + 0.3:
            flash(img, (230, 50, 36), 0.6 * (1 - (t - HOOK2) / 0.3))
        press_text(img, "?", 90 + s_, 56, 28 + int(4 * math.sin(t * 8)), (230, 50, 36))
    else:
        img = to8(draw_grille(), 1.3 - 0.2 * ease((t - 17.04) / 4.4), 0.35, 0.4)
        BV.star_x(img, 90, 56, 18, (t - 18.6) / 0.25 if t >= 18.6 else 0)
    return img


def sE(t):
    tl = t - E_
    if tl < 2.0:                                                 # kaput üstü: motor ısısı parlıyor
        img = to8(draw_grille(), 1.6 + 0.3 * ease(tl / 2), 0.5, 0.2)
        glow(img, 90, 120, 70, (255, 110, 40), 0.35 + 0.1 * math.sin(t * 9))
        return img
    return BV.sE(t)


def sF(t):
    tl = t - F_
    if t < 33.9:
        img = to8(draw_tail(pulse=0.55 + 0.45 * math.sin(t * 1.6), dark=0.4), 1.0 + 0.2 * ease(tl / 4.9), 0.55, 0.55)
        press_text(img, "2018", 90, 50, 18, (210, 210, 222))
    else:
        u = t - 33.9
        img = to8(draw_wheel(spin=t * 0.05, dark=0.3), 1.15 + 0.1 * ease(u / 4), 0.35, 0.42)
        gold_signature(img, t, 30, 106, 62, 1.0)
        press_text(img, "BODO", 90, 50, 22, (240, 196, 90))
    return img


def sG(t):
    tl = t - G_
    img = to8(draw_grille(), 1.05 + 0.15 * ease(tl / 2.8), 0.5, 0.58)
    rng = np.random.default_rng(3)
    for k in range(70):
        X = rng.uniform(0, CW); sp = rng.uniform(60, 120)
        Y = rng.uniform(-300, 0) + tl * sp
        if 0 <= Y < CH:
            cv2.ellipse(img, (int(X), int(Y)), (3, 1 + int(abs(math.sin(t * 6 + k)) * 2)), 0, 0, 360, (240, 196, 90), -1)
            img[int(Y), int(X)] = (255, 236, 170)
    n = int(1_000_000 * min(1.0, tl / 1.6))
    press_text(img, f"{n:,}".replace(',', '.') + "€", 90, 50, 13, (240, 196, 90))
    return img


def sH(t):
    tl = t - H_
    return to8(draw_tail(pulse=0.6 + 0.4 * math.sin(t * 3)), 1.0 + 0.2 * ease(tl / 5), 0.5, 0.55)


def frame_at(t):
    for t0, fn in ((H_, sH), (G_, sG), (F_, sF), (E_, sE), (D_, sD), (C_, BV.sC), (B_, sB), (A_, sA)):
        if t >= t0:
            img = fn(t); break
    img = pal8(img)
    fr = np.ascontiguousarray(cv2.resize(img, (1080, 1920), interpolation=cv2.INTER_NEAREST))
    if t > SIG_T - 0.3:
        k = min(1.0, (t - SIG_T + 0.3) / 0.6); yy = np.arange(1920)[:, None, None]
        fr[:] = (fr * (1 - 0.55 * k * np.clip((yy - 1250) / 300, 0, 1))).astype(np.uint8)
    captions(fr, t, CAPS)
    signature(fr, t, SIG_T)
    return fr
