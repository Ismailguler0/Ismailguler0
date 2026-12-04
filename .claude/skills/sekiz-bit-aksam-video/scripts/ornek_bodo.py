"""EŞİK – Brabus Bodo (katman yığma, iri 8-bit piksel, sabit palet). Marka logosu çizilmez; yalnızca yazı."""
import math, sys
import numpy as np, cv2
sys.path.insert(0, '/home/user/Ismailguler0/.claude/skills/sekiz-bit-aksam-video/scripts')
sys.path.insert(0, '/home/user/esik-araclar/ortak')
from pix8 import signature, captions
from ymotor import *
import ymotor
ymotor.SQ, ymotor.ZS = 0.55, 0.95          # daha alçak kamera: araba yandan, ızgara ve stoplar görünsün
SQ, ZS = ymotor.SQ, ymotor.ZS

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
    (30, 40, 60), (50, 70, 100), (100, 130, 170), (170, 200, 230), (90, 70, 50),
    (120, 120, 132), (180, 180, 190), (196, 196, 204), (226, 226, 232), (34, 34, 42)])

BLK, BLK2, GLASS, GOLD = (24, 24, 32), (64, 64, 80), (30, 40, 60), (240, 196, 90)


def car_model(hood_open=False):
    """Brabus Bodo: uzun kaput, dev dikey ızgara, fastback tavan, ördek kuyruk, basamaklı kırmızı stoplar."""
    V = Vox(86, 36, 36); x, y, zr = V.x, V.y, V.z
    z = zr / 1.6                                                        # gövde 1.6 kat daha yüksek (gerçek oran)
    cx, cy = 42.5, 17.5
    u = (x - cx) / 41                                                    # -1 arka, +1 ön
    ay = np.abs(y - cy)
    plan = 15.5 * np.clip(1 - np.where(u > 0, np.abs(u) ** 6, np.abs(u) ** 3.2), 0, 1) ** 0.32
    plan = plan + 1.2 * np.exp(-((u + 0.52) / 0.18) ** 2) + 0.6 * np.exp(-((u - 0.55) / 0.15) ** 2) - 0.8 * np.exp(-(u / 0.2) ** 2)
    hood = 5.6 + 2.0 * np.clip((0.95 - u) / 0.7, 0, 1)                   # burun alçak, cama doğru yükselir
    deck = 7.4 + 1.1 * np.clip((-u - 0.82) / 0.15, 0, 1)                 # arka güverte + ördek kuyruk
    top = np.where(u > 0.25, hood, np.where(u < -0.55, deck, 7.6))
    zz = np.clip((z - 1.5) / np.maximum(top - 1.5, 1), 0, 1)
    half = plan * np.sqrt(np.clip(1 - 0.32 * zz ** 5, 0, 1))
    body = (ay <= half) & (z >= 1.5) & (z < top)
    cab = np.clip(4.8 * np.exp(-((u + 0.12) / 0.33) ** 2) - 0.6, 0, 9)    # fastback kabin
    rw = plan - 5 - (z - top) * 1.1
    roof = (ay <= rw) & (z >= top) & (z < top + cab) & (cab > 0.8)
    BODY, HI, SPEC = (34, 34, 42), (64, 64, 80), (150, 150, 168)
    V.put(body, BODY); V.put(body & (z >= top - 1), HI)
    V.put(roof, GLASS); V.put(roof & (z >= top + cab - 1.3), BODY); V.put(roof & (z >= top + cab - 1.3) & (ay < 1), HI)
    V.put(roof & (z < top + cab - 1.3) & (((x + y * 0.6).astype(int)) % 8 == 0), (100, 130, 170))
    # kaput: karbon panel + orta çizgi
    hp = body & (z >= top - 1) & (u > 0.28) & (u < 0.86) & (ay < 5)
    V.put(hp & (((x + y).astype(int)) % 2 == 0), (24, 24, 32)); V.put(hp & (((x + y).astype(int)) % 2 == 1), (40, 40, 52))
    V.put(body & (z >= top - 1) & (u > 0.25) & (u < 0.95) & (ay < 0.6), (100, 100, 118))
    # dev dikey ızgara
    fr = body & (u > 0.9) & (ay < 9.5) & (z >= 1.5) & (z < 5.6)
    V.put(fr, (14, 14, 20)); V.put(fr & (y.astype(int) % 2 == 0), (120, 120, 132))
    V.put(body & (u > 0.9) & (ay >= 9.5) & (ay < 10.5) & (z < 5.6), (150, 150, 168))
    V.put(body & (u > 0.84) & (ay > 10) & (z >= 4.5) & (z < 5.4), (250, 250, 252))   # ince LED far
    V.put(body & (u > 0.92) & (z < 1.8), (14, 14, 20))                                 # alt splitter
    # arka: basamaklı kırmızı stoplar + nokta sırası + köşeli egzozlar
    rr = body & (u < -0.9)
    for k in range(4):
        for s_ in (-1, 1):
            yc = cy + s_ * (6 + k * 2.2)
            V.put(rr & (np.abs(y - yc) < 1.0) & (np.abs(z - (5.0 + k * 0.6)) < 0.5), (226, 50, 40))
    V.put(rr & (z.astype(int) == 6) & (ay < 4.5) & (y.astype(int) % 2 == 0), (255, 110, 40))
    V.put(body & (u < -0.92) & (ay < 4) & (z < 3.2), (14, 14, 20))
    for s_ in (-2, 2):
        V.put((u < -0.94) & (np.abs(y - cy - s_) < 1) & (np.abs(z - 2) < 0.8) & (u > -1.02), (120, 120, 132))
    # kapıdaki altın imza
    side = body & (ay > half - 1.2)
    V.put(side & (z >= 4.2) & (z < 5.2) & (x > 38) & (x < 50) & (((x * 2).astype(int) % 3) != 0), GOLD)
    V.put(side & (z.astype(int) == 2) & (u > -0.6) & (u < 0.6), (14, 14, 20))      # yan marşpiyel
    # büyük türbin jantlar
    for wx in (cx - 25, cx + 25):
        for sy in (cy - 14.2, cy + 14.2):
            r = np.hypot(x - wx, zr - 6.6); a = np.arctan2(zr - 6.6, x - wx)
            w = (r <= 6.6) & (np.abs(y - sy) < 2.6)
            V.put(w, (14, 14, 20))
            V.put(w & (r <= 5.3) & (np.cos(a * 11 + r * 0.5) > 0.5), (100, 100, 118))
            V.put(w & (r <= 1.5), (64, 64, 80))
    if hood_open:
        V.clear((u > 0.3) & (u < 0.88) & (ay < plan - 2) & (z >= 4))
        V.put((u > 0.26) & (u < 0.34) & (ay < plan - 3) & (z >= 6) & (z < 15), HI)
        for k in range(6):
            for s_ in (-1, 1):
                V.put((np.abs(x - (cx + 16 + k * 3)) < 1.2) & (np.abs(y - cy - s_ * 4) < 1.8) & (z >= 3) & (z < 5), (226, 50, 40))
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
    """Beyaz-gri fotoğraf stüdyosu (sonsuz fon), tavanda ışık bandı."""
    img = np.zeros((CH, CW, 3), np.uint8)
    vgrad(img, [(120, 120, 132), (150, 150, 168), (180, 180, 190), (196, 196, 204)], 0, HZ)
    img[0:14] = (24, 24, 32)
    cv2.fillPoly(img, [np.array([(0, 18), (CW, 6), (CW, 14), (0, 30)], np.int32)], (250, 250, 252))   # ışık bandı
    for k in range(9):
        x0 = k * 22
        cv2.line(img, (x0, 14 - k), (x0 + 11, 4), (14, 14, 20), 1); cv2.line(img, (x0 + 11, 4), (x0 + 22, 13 - k), (14, 14, 20), 1)
    flo = np.zeros((32, 32, 3), np.uint8); flo[:] = (226, 226, 232)
    draw_plane(img, flo, cam, K, y0=HZ)
    k = np.clip((YY - HZ) / 140, 0, 1)[..., None]
    img[HZ:] = (img[HZ:] * (1 - 0.25 * k[HZ:]) + np.array((196, 196, 204)) * 0.25 * k[HZ:]).astype(np.uint8)
    fog(img, HZ, 24, (196, 196, 204))
    if red:
        img[:] = (img * (1 - red) + np.array((150, 30, 30)) * red).astype(np.uint8)
    return img


def car(img, cam, K, S=CAR, wx=0, wy=0, own=0.0, zoff=0.0, glint=True, t=0):
    obj = np.zeros((CH, CW), bool)
    shadow(img, cam, K, wx, wy, 34, 34, 0, 0.7, HZ)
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
