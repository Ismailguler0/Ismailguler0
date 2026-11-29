"""EŞİK – Brabus Bodo (katman yığma, iri 8-bit piksel, sabit palet). Marka logosu çizilmez; yalnızca yazı."""
import math, sys
import numpy as np, cv2
sys.path.insert(0, '/home/user/Ismailguler0/.claude/skills/sekiz-bit-aksam-video/scripts')
sys.path.insert(0, '/home/user/esik-araclar/ortak')
from pix8 import signature, captions
from ymotor import *

DUR, FPS, SIG_T = 46.8, 30, 44.4
A_, B_, C_, D_, E_, F_, G_, H_ = 0.0, 4.58, 10.66, 15.28, 21.48, 28.98, 37.92, 40.74
HOOK2 = 15.28
MUSIC = dict(bpm=96, root=146.8)
CAPS = [(0.0, 4.4, "Kapısında [ölmüş bir adamın] imzası", 1608), (4.58, 7.4, "Adı: [BODO] · [1000 beygir]", 1608),
        (7.4, 10.5, "Sadece [77 tane] yapılacak", 1608), (10.66, 12.6, "Neden [77]?", 1608), (12.6, 15.2, "Brabus [1977]'de kuruldu", 1608),
        (15.28, 17.0, "Ama asıl [sürpriz]...", 1608), (17.04, 21.3, "Bir [Mercedes] değil!", 1608),
        (21.48, 25.3, "Altında [Aston Martin V12]", 1608), (25.44, 28.9, "[835] beygirden [1000]'e", 1608),
        (28.98, 33.7, "Kurucusu Bodo Buschmann [2018]'de öldü", 1608), (33.9, 37.8, "İmzası [kapılara] işlendi", 1608),
        (37.92, 40.6, "Fiyatı: [1 milyon €]'dan fazla", 1608), (40.74, 44.4, "Sence [bu kadar para] verilir mi?", 1608)]
SFX = ([(0.0, 'boom'), (0.05, 'glare'), (0.6, 'sparkle'), (B_, 'whoosh'), (5.0, 'rumble'), (C_, 'whoosh'), (12.6, 'bell'),
        (HOOK2, 'boom'), (HOOK2 + 0.05, 'crash'), (18.6, 'glare'), (E_, 'whoosh'), (E_ + 0.1, 'rumble'), (28.9, 'boom'),
        (F_, 'whoosh'), (G_, 'whoosh'), (H_, 'whoosh'), (SIG_T + 0.05, 'chime')]
       + [(7.6 + k * 0.04, 'tick') for k in range(0)] + [(25.6 + k * 0.25, 'tick') for k in range(13)]
       + [(38.1 + k * 0.18, 'blip') for k in range(12)])

set_palette([
    (6, 6, 10), (14, 14, 20), (24, 24, 32), (40, 40, 52), (64, 64, 80), (100, 100, 118), (150, 150, 168), (210, 210, 222),
    (250, 250, 252), (30, 22, 44), (54, 36, 70), (90, 56, 100),
    (120, 80, 30), (190, 140, 50), (240, 196, 90), (255, 236, 170),
    (150, 30, 30), (226, 50, 40), (255, 110, 40), (255, 170, 80),
    (30, 40, 60), (50, 70, 100), (100, 130, 170), (170, 200, 230), (90, 70, 50)])

BLK, BLK2, GLASS, GOLD = (24, 24, 32), (64, 64, 80), (30, 40, 60), (240, 196, 90)


def car_model(hood_open=False):
    V = Vox(74, 32, 22); x, y, z = V.x, V.y, V.z
    cx, cy = 36.5, 15.5
    u = (x - cx) / 35                                                   # -1 arka, +1 ön
    half0 = 13.5 * np.clip(1 - np.abs(u) ** 5, 0, 1) ** 0.35
    top = 7.2 - 1.6 * np.clip(u, 0, 1) - 0.8 * np.clip(-u - 0.7, 0, 1) / 0.3    # uzun, alçalan kaput
    zz = np.clip((z - 2) / np.maximum(top - 1.5, 1), 0, 1)
    half = half0 * np.sqrt(np.clip(1 - 0.35 * zz ** 6, 0, 1))               # yuvarlak kesit
    cab = 4.6 * np.exp(-((u + 0.12) / 0.27) ** 2)                            # küçük, alçak kabin
    body = (np.abs(y - cy) <= half) & (z >= 2) & (z < top)
    rw = half0 - 3.5 - (z - top) * 1.3
    roof = (np.abs(y - cy) <= rw) & (z >= top) & (z < top + cab) & (cab > 1.0)
    V.put(body, BLK); V.put(body & (z >= top - 1), BLK2)
    V.put(roof, GLASS); V.put(roof & (z >= top + cab - 1.5), BLK)
    V.put(roof & (z < top + cab - 1.5) & (((x + y * 0.5).astype(int)) % 7 == 0), (100, 130, 170))
    side = body & (np.abs(y - cy) > half - 1.2)
    V.put(side & (z.astype(int) == 4), (100, 100, 118))                  # yan çizgi
    sig = side & (z >= 4.5) & (z < 5.5) & (x > 30) & (x < 42) & (((x * 2).astype(int) % 3) != 0)
    V.put(sig, GOLD)                                                     # kapıdaki altın imza
    V.put(body & (u > 0.93) & (z >= 4) & (z < 6), (250, 250, 252))       # far
    V.put(body & (u < -0.93) & (z >= 4) & (z < 6), (226, 50, 40))        # stop
    V.put(body & (u > 0.9) & (z < 4) & (np.abs(y - cy) < 8), (6, 6, 10))  # ızgara
    for wx in (cx - 22, cx + 21):                                        # tekerlekler
        for sy in (cy - 13, cy + 13):
            w = (np.hypot(x - wx, z - 4) <= 4.2) & (np.abs(y - sy) < 2.2)
            V.put(w, (14, 14, 20)); V.put(w & (np.hypot(x - wx, z - 4) <= 2.6), (100, 100, 118))
            V.put(w & (np.hypot(x - wx, z - 4) <= 1.0), (226, 50, 40))
    if hood_open:
        V.clear((u > 0.25) & (u < 0.9) & (np.abs(y - cy) < half - 1.5) & (z >= top - 2))
        hood = (u > 0.2) & (u < 0.32) & (np.abs(y - cy) < half - 2) & (z >= top) & (z < top + 9)
        V.put(hood, BLK2)
        for k in range(6):                                               # V12 silindir kapakları
            for s in (-1, 1):
                V.put((np.abs(x - (cx + 12 + k * 3)) < 1.2) & (np.abs(y - cy - s * 4) < 1.8) & (z >= top - 3) & (z < top - 1), (226, 50, 40))
    return V.bake()


def v12_model():
    V = Vox(44, 30, 22); x, y, z = V.x, V.y, V.z
    V.put((np.abs(x - 22) < 18) & (np.abs(y - 15) < 6) & (z < 8), (100, 100, 118))           # blok
    for s in (-1, 1):                                                                       # V şeklinde iki sıra
        yc = 15 + s * (6 + (z - 8) * 0.6)
        bank = (np.abs(x - 22) < 17) & (np.abs(y - yc) < 3.5) & (z >= 8) & (z < 15)
        V.put(bank, (150, 150, 168))
        V.put(bank & (z >= 13), (226, 50, 40))
        for k in range(6):
            V.put((np.abs(x - (8 + k * 5.5)) < 1.2) & (np.abs(y - (15 + s * 10)) < 1.2) & (z >= 15) & (z < 17), (24, 24, 32))
        V.ball(5, 15 + s * 11, 9, 3.6, GOLD)                                                 # turbolar
        V.put((np.hypot(y - (15 + s * 11), z - 9) < 1.6) & (x > 0) & (x < 5), (120, 80, 30))
    V.put((np.abs(x - 22) < 15) & (np.abs(y - 15) < 3) & (z >= 12) & (z < 18), (40, 40, 52))  # emme manifoldu
    V.put((np.abs(x - 22) < 15) & (np.abs(y - 15) < 3) & (z == 17) & (x.astype(int) % 4 == 0), (210, 210, 222))
    return V.bake()


CAR, CAR_H, V12 = car_model(), car_model(True), v12_model()
FLOOR = np.zeros((32, 32, 3), np.uint8); FLOOR[:] = (24, 24, 32); FLOOR[::16] = (40, 40, 52); FLOOR[:, ::16] = (40, 40, 52)
HZ = 110


def studio(t, cam, K, spot=True, red=0.0):
    img = np.zeros((CH, CW, 3), np.uint8)
    vgrad(img, [(6, 6, 10), (14, 14, 20), (30, 22, 44), (54, 36, 70)], 0, HZ)
    for k in range(5):                                                   # duvar ışık şeritleri
        x0 = 18 + k * 36
        img[30:HZ - 6, x0:x0 + 2] = (64, 64, 80) if k % 2 else (90, 56, 100)
    draw_plane(img, FLOOR, cam, K, y0=HZ)
    fog(img, HZ, 30, (30, 22, 44))
    if spot:
        X, Y = to_screen(0, 0, cam, K)
        m = np.zeros((CH, CW), np.uint8)
        cv2.ellipse(m, (int(X), int(Y)), (int(48 * K), int(48 * K * SQ)), 0, 0, 360, 1, -1)
        mm = (m > 0)
        img[mm] = np.clip(img[mm].astype(int) + 26, 0, 255).astype(np.uint8)
        cv2.ellipse(img, (int(X), int(Y)), (int(48 * K), int(48 * K * SQ)), 0, 0, 360, (100, 100, 118), 1)
        cone = np.zeros((CH, CW), np.uint8)
        cv2.fillPoly(cone, [np.array([(int(X) - 6, 0), (int(X) + 6, 0), (int(X + 48 * K), int(Y)), (int(X - 48 * K), int(Y))], np.int32)], 1)
        img[(cone > 0) & (BAY < 0.12)] = (100, 100, 118)
    if red:
        img[:] = (img * (1 - red) + np.array((150, 30, 30)) * red).astype(np.uint8)
    return img


def car(img, cam, K, S=CAR, wx=0, wy=0, own=0.0, zoff=0.0, glint=True, t=0):
    obj = np.zeros((CH, CW), bool)
    shadow(img, cam, K, wx, wy, 34, 14, own, 0.55, HZ)
    draw_stack(img, obj, S, wx, wy, own, cam, K, zoff=zoff)
    add_outline(img, obj)
    if glint:                                                            # kayan parlama
        a = (t * 0.6) % 1.6
        X, Y = to_screen(wx - 30 + a * 40, wy, cam, K, 9)
        if 0 <= X < CW and 0 <= Y < CH:
            for k in range(-4, 5):
                px, py = int(X + k), int(Y - k)
                if 0 <= px < CW and 0 <= py < CH and obj[py, px]:
                    img[py, px] = (250, 250, 252)
    return obj


# ---------------------------------------------------------------- sahneler
def sA(t):                                                               # kanca: kapıdaki imza
    K = 4.6 - 1.4 * min(1.0, t / 4.3)
    cam = (2, 6, -1.57 + 0.25 * t, CW / 2, 210)
    img = studio(t, cam, K)
    car(img, cam, K, t=t)
    X, Y = to_screen(0, 14, cam, K, 5)
    glow(img, X, Y, 22 + 3 * math.sin(t * 5), (240, 196, 90), 0.35)
    if t < 0.25:
        flash(img, (255, 236, 170), 0.6 * (1 - t / 0.25))
    return img


def sB(t):                                                               # dönen platform, 1000 beygir, 77 adet
    tl = t - B_; K = 2.1
    cam = (0, 0, 0.6 + tl * 0.7, CW / 2, 230)
    img = studio(t, cam, K)
    car(img, cam, K, own=0, t=t)
    if t < 7.4:
        press_text(img, "1000 HP", 90, 64, 18, (255, 110, 40))
    else:
        press_text(img, "77", 90, 64, 30, (240, 196, 90))
    return img


def sC(t):                                                               # 77 araba ve 1977
    tl = t - C_; K = 0.42 + 0.25 * min(1.0, tl / 4.5)
    cam = (0, 40, 0.7, CW / 2, 200)
    img = studio(t, cam, K, spot=False)
    obj = np.zeros((CH, CW), bool)
    cells = [(i, j) for j in range(11) for i in range(7)]
    lit = min(77, int(tl / 1.6 * 77) + 1)
    items = []
    for n, (i, j) in enumerate(cells):
        wx, wy = (i - 3) * 40, j * 26 - 90
        items.append((to_screen(wx, wy, cam, K)[1], wx, wy, n))
    for _, wx, wy, n in sorted(items):
        draw_stack(img, obj, CAR, wx, wy, 0, cam, K)
    add_outline(img, obj)
    if t >= 12.6:
        press_text(img, "1977", 90, 66, 24, (240, 196, 90))
    else:
        press_text(img, str(lit), 90, 66, 22, (255, 236, 170))
    return img


def star_x(img, cx, cy, r, k):
    """Genel 'Mercedes değil' işareti: üç kollu yıldız yerine nötr bir daire + çarpı (logo çizilmez)."""
    cv2.circle(img, (cx, cy), r, (210, 210, 222), 2)
    cv2.putText(img, "M", (cx - 7, cy + 6), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (210, 210, 222), 2, cv2.LINE_8)
    if k > 0:
        d = int(r * 1.3 * min(1.0, k))
        cv2.line(img, (cx - d, cy - d), (cx + d, cy + d), (226, 50, 40), 3)
        cv2.line(img, (cx + d, cy - d), (cx - d, cy + d), (226, 50, 40), 3)


def sD(t):                                                               # 16. sn kancası: sürpriz!
    tl = t - D_; K = 2.3
    sh = shake(t, HOOK2, 0.5, 7)
    spin = 0.6 + 1.0 * tl + 2.5 * max(0.0, 1 - tl / 1.2) * tl
    cam = (0, 0, spin, CW / 2 + sh, 232)
    img = studio(t, cam, K, red=0.25 if tl < 1.7 else 0.0)
    car(img, cam, K, t=t)
    if HOOK2 <= t < HOOK2 + 0.3:
        flash(img, (226, 50, 40), 0.6 * (1 - (t - HOOK2) / 0.3))
    if t < 17.04:
        press_text(img, "?", 90 + sh, 70, 28 + int(4 * math.sin(t * 8)), (226, 50, 40))
    else:
        star_x(img, 90, 70, 18, (t - 18.6) / 0.25 if t >= 18.6 else 0)
    return img


def sE(t):                                                               # V12 motor
    tl = t - E_
    if tl < 2.0:                                                         # kaput açılır
        K = 2.6; cam = (14, 0, 0.9 + tl * 0.3, CW / 2, 238)
        img = studio(t, cam, K)
        car(img, cam, K, CAR_H if tl > 0.3 else CAR, t=t)
        X, Y = to_screen(22, 0, cam, K, 8)
        glow(img, X, Y, 30, (255, 110, 40), 0.4)
        return img
    K = 3.0; cam = (0, 0, 0.5 + tl * 0.45, CW / 2, 230)
    img = studio(t, cam, K, spot=True)
    obj = np.zeros((CH, CW), bool)
    shadow(img, cam, K, 0, 0, 22, 14, 0, 0.6, HZ)
    draw_stack(img, obj, V12, 0, 0, 0, cam, K, zoff=2)
    add_outline(img, obj)
    glow(img, 90, 200, 70, (255, 110, 40), 0.25 + 0.1 * math.sin(t * 8))
    if t >= 25.44:
        n = int(835 + 165 * min(1.0, (t - 25.6) / 3.2)) if t > 25.6 else 835
        press_text(img, f"{n} HP", 90, 66, 18, (255, 110, 40) if n < 1000 else (240, 196, 90))
        if 28.9 <= t < 29.0:
            flash(img, (255, 236, 170), 0.5)
    else:
        press_text(img, "V12", 90, 66, 22, (226, 50, 40))
    return img


def sF(t):                                                               # anma: tek spot, imza parlar
    tl = t - F_; K = 2.4
    cam = (0, 4, -1.4 + tl * 0.12, CW / 2, 225)
    img = studio(t, cam, K)
    img[:] = (img * 0.7).astype(np.uint8)
    car(img, cam, K, t=t, glint=False)
    X, Y = to_screen(0, 14, cam, K, 5)
    glow(img, X, Y, 26 + 3 * math.sin(t * 3), (240, 196, 90), 0.45)
    if t < 33.9:
        press_text(img, "2018", 90, 66, 18, (210, 210, 222))
    else:
        press_text(img, "BODO", 90, 66, 22, (240, 196, 90))
    return img


def sG(t):                                                               # fiyat: yağan altın
    tl = t - G_; K = 2.1
    cam = (0, 0, 2.2 + tl * 0.5, CW / 2, 235)
    img = studio(t, cam, K)
    car(img, cam, K, t=t)
    rng = np.random.default_rng(3)
    for k in range(70):
        X = rng.uniform(0, CW); sp = rng.uniform(60, 120)
        Y = (rng.uniform(-300, 0) + tl * sp)
        if 0 <= Y < CH:
            cv2.ellipse(img, (int(X), int(Y)), (3, 1 + int(abs(math.sin(t * 6 + k)) * 2)), 0, 0, 360, (240, 196, 90), -1)
            img[int(Y), int(X)] = (255, 236, 170)
    n = int(1_000_000 * min(1.0, tl / 1.8))
    press_text(img, f"{n:,}".replace(',', '.') + "€", 90, 66, 13, (240, 196, 90))
    return img


def sH(t):
    tl = t - H_; K = 2.2
    cam = (0, 0, 4.0 + tl * 0.4, CW / 2, 232)
    img = studio(t, cam, K)
    car(img, cam, K, t=t)
    return img


def frame_at(t):
    for t0, fn in ((H_, sH), (G_, sG), (F_, sF), (E_, sE), (D_, sD), (C_, sC), (B_, sB), (A_, sA)):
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
