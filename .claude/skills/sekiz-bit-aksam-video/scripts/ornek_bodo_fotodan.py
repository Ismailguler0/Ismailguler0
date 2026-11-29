"""EŞİK – Brabus Bodo, yakın çekim sürümü: kullanıcının fotoğrafları 8-bit piksele çevrilir (sabit palet + Bayer dither),
üzerine kamera kayması, yanıp sönen stoplar, altın imza ve efektler eklenir. V12 sahnesi voksel modelden gelir."""
import math, sys, importlib.util
import numpy as np, cv2
sys.path.insert(0, '/home/user/Ismailguler0/.claude/skills/sekiz-bit-aksam-video/scripts')
sys.path.insert(0, '/home/user/esik-araclar/ortak')
from pix8 import signature, captions
import ymotor
from ymotor import CW, CH, BAY, XX, YY, press_text, flash, shake, glow, set_palette, pal8

_sp = importlib.util.spec_from_file_location('bodo_vox', '/home/user/esik-araclar/bodo/bodo.py')
BV = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(BV)       # zamanlama, yazılar, sesler, V12 sahnesi

DUR, FPS, SIG_T, MUSIC, CAPS, SFX = BV.DUR, BV.FPS, BV.SIG_T, BV.MUSIC, BV.CAPS, BV.SFX
A_, B_, C_, D_, E_, F_, G_, H_ = BV.A_, BV.B_, BV.C_, BV.D_, BV.E_, BV.F_, BV.G_, BV.H_
HOOK2 = BV.HOOK2

grays = [(v, v, min(255, v + 6)) for v in (6, 14, 24, 36, 50, 66, 84, 104, 126, 150, 174, 198, 220, 236, 248)] + [(255, 255, 255)]
set_palette(grays + [(70, 80, 100), (120, 134, 156), (90, 12, 12), (160, 24, 24), (230, 50, 36), (255, 120, 90), (255, 200, 180),
                     (240, 196, 90), (190, 140, 50), (255, 236, 170), (255, 110, 40), (120, 80, 30), (150, 30, 30), (210, 210, 222)])

F = {k: cv2.cvtColor(cv2.imread(f'/home/user/esik-araclar/bodo/foto/{k}.png'), cv2.COLOR_BGR2RGB)
     for k in ('arka_34', 'arka_34b', 'izgara_ust', 'izgara_yakin', 'jant', 'on_34', 'on_34_isik', 'stop_yakin')}


def shot(name, z=1.0, cx=0.5, cy=0.5, dark=0.0, red_pulse=None, sh=0):
    """Fotoğraftan kare: yakınlaştır/kaydır -> 180x320 -> dither. red_pulse: stopları parlat (0..1)."""
    src = F[name]; H, W = src.shape[:2]
    cw, ch = W / z, H / z
    x0 = int(np.clip(cx * W - cw / 2, 0, W - cw)); y0 = int(np.clip(cy * H - ch / 2, 0, H - ch))
    crop = src[y0:y0 + int(ch), x0:x0 + int(cw)]
    img = cv2.resize(crop, (CW, CH), interpolation=cv2.INTER_AREA).astype(np.float32)
    if red_pulse is not None:
        r, g, b = img[..., 0], img[..., 1], img[..., 2]
        m = (r > 110) & (r > g * 1.7) & (r > b * 1.7)
        img[m] = np.clip(img[m] * (0.75 + 0.7 * red_pulse), 0, 255)
        if m.any():
            ys, xs = np.nonzero(m)
            for k in range(0, len(xs), max(1, len(xs) // 6)):
                glow_f(img, xs[k], ys[k], 10, (230, 50, 36), 0.18 * red_pulse)
    if dark:
        img *= (1 - dark)
    img = img + (BAY[..., None] - 0.5) * 22                              # 8-bit nokta doku
    img = np.clip(img, 0, 255).astype(np.uint8)
    if sh:
        img = np.roll(img, sh, axis=1)
    return img


def glow_f(img, x, y, r, col, a):
    d = np.hypot(XX - x, (YY - y) / 0.8) / max(1, r)
    m = (d < 1) & (BAY < (1 - d) * 0.9)
    img[m] = img[m] * (1 - a) + np.array(col, np.float32) * a


def gold_signature(img, t, x0=26, y0=86, w=58, k=1.0):
    """Kapıdaki altın imza (piksel çizgi, el yazısı dalgası)."""
    pts = []
    for i in range(int(w * min(1.0, k))):
        x = x0 + i; y = y0 + 4 * math.sin(i * 0.45) + 2 * math.sin(i * 0.17)
        pts.append((x, y))
    for (x, y) in pts:
        xi, yi = int(x), int(y)
        if 0 <= xi < CW and 0 <= yi < CH - 1:
            img[yi, xi] = (240, 196, 90); img[yi + 1, xi] = (190, 140, 50)
    if pts:
        glow(img, x0 + w / 2, y0, 34 + 4 * math.sin(t * 4), (240, 196, 90), 0.3)


def ease(u):
    u = min(1.0, max(0.0, u)); return u * u * (3 - 2 * u)


# ---------------------------------------------------------------- sahneler
def sA(t):                                                               # kanca: jant + kapıdaki imza
    k = ease(t / 4.5)
    img = shot('jant', 1.45 - 0.35 * k, 0.32 + 0.12 * k, 0.28 + 0.12 * k)
    gold_signature(img, t, 22 + int(20 * k), 70 + int(18 * k), 70, t / 1.2)
    if t < 0.25:
        flash(img, (255, 236, 170), 0.6 * (1 - t / 0.25))
    return img


def sB(t):
    tl = t - B_
    if t < 7.4:                                                          # ön 3/4, ışık bandı
        img = shot('on_34_isik', 1.0 + 0.25 * ease(tl / 2.8), 0.5, 0.62)
        press_text(img, "1000 HP", 90, 54, 18, (255, 110, 40))
    else:                                                                # arka 3/4, stoplar yanıp söner
        u = t - 7.4
        img = shot('arka_34', 1.15 + 0.15 * ease(u / 3.2), 0.58, 0.58, red_pulse=0.5 + 0.5 * math.sin(t * 5))
        press_text(img, "77", 90, 54, 30, (240, 196, 90))
    return img


TILE = None


def sC(t):                                                               # 77 piksel araba ve 1977
    global TILE
    tl = t - C_
    if TILE is None:
        car = F['on_34'][380:700, 60:520]
        TILE = cv2.resize(car, (22, 15), interpolation=cv2.INTER_AREA)
    img = np.zeros((CH, CW, 3), np.uint8); img[:] = (220, 220, 226)
    img[:] = np.clip(img + (BAY[..., None] - 0.5) * 14, 0, 255)
    lit = min(77, int(tl / 1.6 * 77) + 1)
    z = 1.0 + 0.35 * ease(tl / 4.6)
    for n in range(77):
        i, j = n % 7, n // 7
        x = int(90 + (i - 3) * 24 * z - 11); y = int(150 + (j - 5) * 17 * z - 7)
        if n < lit and 0 <= x < CW - 22 and 0 <= y < CH - 15:
            img[y:y + 15, x:x + 22] = TILE
    if t >= 12.6:
        press_text(img, "1977", 90, 46, 24, (240, 196, 90))
    else:
        press_text(img, str(lit), 90, 46, 22, (50, 50, 56))
    return img


def sD(t):                                                               # 16. sn kancası: ızgara, kırmızı flaş
    tl = t - D_
    s_ = shake(t, HOOK2, 0.5, 7)
    if t < 17.04:
        img = shot('izgara_yakin', 1.0 + 0.5 * ease(tl / 1.7), 0.6, 0.62, sh=s_)
        if HOOK2 <= t < HOOK2 + 0.3:
            flash(img, (230, 50, 36), 0.6 * (1 - (t - HOOK2) / 0.3))
        press_text(img, "?", 90 + s_, 60, 28 + int(4 * math.sin(t * 8)), (230, 50, 36))
    else:
        img = shot('izgara_ust', 1.1 + 0.25 * ease((t - 17.04) / 4.4), 0.62, 0.55)
        BV.star_x(img, 90, 60, 18, (t - 18.6) / 0.25 if t >= 18.6 else 0)
    return img


def sE(t):                                                               # V12: kaput üstü sıcaklık, sonra voksel motor
    tl = t - E_
    if tl < 2.0:
        img = shot('izgara_ust', 1.35 + 0.3 * ease(tl / 2), 0.4, 0.3)
        glow(img, 70, 90, 60, (255, 110, 40), 0.35 + 0.1 * math.sin(t * 9))
        return img
    return BV.sE(t)


def sF(t):                                                               # anma: karanlık, stoplar ağır ağır nefes alır
    tl = t - F_
    if t < 33.9:
        img = shot('stop_yakin', 1.0 + 0.2 * ease(tl / 4.9), 0.62, 0.5, dark=0.35, red_pulse=0.5 + 0.5 * math.sin(t * 1.6))
        press_text(img, "2018", 90, 54, 18, (210, 210, 222))
    else:
        u = t - 33.9
        img = shot('jant', 1.2 + 0.1 * ease(u / 4), 0.4, 0.36, dark=0.25)
        gold_signature(img, t, 34, 84, 70, 1.0)
        press_text(img, "BODO", 90, 54, 22, (240, 196, 90))
    return img


def sG(t):                                                               # fiyat: altın yağmuru
    tl = t - G_
    img = shot('on_34', 1.05 + 0.2 * ease(tl / 2.8), 0.5, 0.56)
    rng = np.random.default_rng(3)
    for k in range(70):
        X = rng.uniform(0, CW); sp = rng.uniform(60, 120)
        Y = rng.uniform(-300, 0) + tl * sp
        if 0 <= Y < CH:
            cv2.ellipse(img, (int(X), int(Y)), (3, 1 + int(abs(math.sin(t * 6 + k)) * 2)), 0, 0, 360, (240, 196, 90), -1)
            img[int(Y), int(X)] = (255, 236, 170)
    n = int(1_000_000 * min(1.0, tl / 1.6))
    press_text(img, f"{n:,}".replace(',', '.') + "€", 90, 54, 13, (240, 196, 90))
    return img


def sH(t):
    tl = t - H_
    return shot('arka_34b', 1.0 + 0.2 * ease(tl / 5), 0.55, 0.6, red_pulse=0.5 + 0.5 * math.sin(t * 3))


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
