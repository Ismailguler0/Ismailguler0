"""EŞİK – Brabus Bodo, gerçekçi stüdyo sürümü: kullanıcının ChatGPT ile ürettiği görseller.
Her sahnede yavaş kamera yaklaşması/kayması, stop ve imza parlaması, ışık süpürmesi, flaş ve sarsıntı kancaları."""
import math, sys, importlib.util, os
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, '/home/user/Ismailguler0/.claude/skills/sekiz-bit-aksam-video/scripts')
from pix8 import signature, captions, F_BOLD, F_MED

_sp = importlib.util.spec_from_file_location('bodo_vox', '/home/user/esik-araclar/bodo/bodo.py')
BV = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(BV)
DUR, FPS, SIG_T, MUSIC, CAPS, SFX = BV.DUR, BV.FPS, BV.SIG_T, BV.MUSIC, BV.CAPS, BV.SFX
A_, B_, C_, D_, E_, F_, G_, H_ = BV.A_, BV.B_, BV.C_, BV.D_, BV.E_, BV.F_, BV.G_, BV.H_
HOOK2 = BV.HOOK2
W, H = 1080, 1920
D = '/home/user/esik-araclar/bodo/gpt/'
IMG = {k: cv2.cvtColor(cv2.imread(D + k + '.png'), cv2.COLOR_BGR2RGB).astype(np.float32) / 255
       for k in ('jant', 'izgara', 'stop', 'motor', 'arka', 'on_tam', 'jant2') if os.path.exists(D + k + '.png')}
if 'on_tam' in IMG:                                                   # tüm araba: alttan zemin yansımasıyla 9:16'ya tamamla
    _im = IMG['on_tam']; _h, _w = _im.shape[:2]; _need = int(_w * 16 / 9) - _h
    _row = cv2.GaussianBlur(_im[-40:].mean(0, keepdims=True), (0, 0), 25)
    _pad = np.repeat(_row, max(0, _need), axis=0) * np.linspace(1.0, 0.85, max(1, _need))[:, None, None]
    IMG['on_tam'] = np.concatenate([_im, _pad.astype(np.float32)], 0)
ON = 'on_tam' if 'on_tam' in IMG else 'izgara'
JANT = 'jant2' if 'jant2' in IMG else 'jant'

# maskeler (kaynak görsel üzerinde bir kez): kırmızı ışıklar, altın imza
MASK = {}
for k, im in IMG.items():
    r, g, b = im[..., 0], im[..., 1], im[..., 2]
    MASK[(k, 'red')] = ((r > 0.45) & (r > g * 2.0) & (r > b * 2.0)).astype(np.float32)
    MASK[(k, 'gold')] = ((r > 0.42) & (g > 0.28) & (b < g * 0.7) & (r > b * 1.8)).astype(np.float32)


YYF, XXF = np.mgrid[0:H, 0:W].astype(np.float32)
VIG = (1 - 0.28 * np.clip(np.hypot((XXF - W / 2) / (W * 0.8), (YYF - H / 2) / (H * 0.8)), 0, 1) ** 2)[..., None]
SWD = (XXF + YYF * 0.45) / (W + H * 0.45)
ENG_G = np.exp(-(((XXF - 540) / 520) ** 2 + ((YYF - 1050) / 520) ** 2))[..., None] * np.array((1.0, 0.45, 0.1), np.float32)


def blur_half(x, s):
    sm = cv2.resize(x, (W // 2, H // 2), interpolation=cv2.INTER_AREA)
    return cv2.resize(cv2.GaussianBlur(sm, (0, 0), s / 2), (W, H), interpolation=cv2.INTER_LINEAR)


def ease(u):
    u = min(1.0, max(0.0, u)); return u * u * (3 - 2 * u)


def shot(name, z=1.0, cx=0.5, cy=0.5, red=None, gold=None, dark=0.0, sweep=None, sh=0):
    """Görselden 9:16 kare: kapla (cover) -> yakınlaştır/kaydır -> efektler."""
    src = IMG[name]; h, w = src.shape[:2]
    base = min(w / (W / H), h)                                        # 9:16 kapsama yüksekliği
    ch = base / z; cw = ch * W / H
    x0 = np.clip(cx * w - cw / 2, 0, w - cw); y0 = np.clip(cy * h - ch / 2, 0, h - ch)
    M = np.array([[W / cw, 0, -x0 * W / cw], [0, H / ch, -y0 * H / ch]], np.float32)
    img = cv2.warpAffine(src, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
    glow = np.zeros_like(img)
    if red is not None:
        m = cv2.warpAffine(MASK[(name, 'red')], M, (W, H))
        img = img * (1 - m[..., None]) + np.clip(img * (0.55 + 0.9 * red), 0, 1) * m[..., None]
        glow += m[..., None] * np.array((1.0, 0.12, 0.06)) * red
    if gold is not None:
        m = cv2.warpAffine(MASK[(name, 'gold')], M, (W, H))
        img = img * (1 - m[..., None]) + np.clip(img * (0.8 + 0.8 * gold) + 0.15 * gold, 0, 1) * m[..., None]
        glow += m[..., None] * np.array((1.0, 0.75, 0.3)) * gold
    if glow.any():
        img = img + blur_half(glow, 10) * 0.9 + blur_half(glow, 40) * 0.7
    if sweep is not None:                                              # çapraz ışık süpürmesi
        img = img + (np.exp(-((SWD - sweep) / 0.035) ** 2) * 0.16)[..., None]
    if dark:
        img = img * (1 - dark)
    img = img * VIG
    img = np.clip(img, 0, 1)
    if sh:
        img = np.roll(img, sh, axis=1)
    return img


_fc = {}


def font(p, s):
    if (p, s) not in _fc:
        _fc[(p, s)] = ImageFont.truetype(p, s)
    return _fc[(p, s)]


def title(fr, text, y=230, size=110, col=(255, 255, 255), sub=None, a=1.0, spacing=True):
    im = Image.fromarray(fr); d = ImageDraw.Draw(im, 'RGBA')
    t = " ".join(text) if spacing else text
    f = font(F_BOLD, size); w = d.textlength(t, font=f)
    d.text(((W - w) / 2 + 4, y + 4), t, font=f, fill=(0, 0, 0, int(120 * a)))
    d.text(((W - w) / 2, y), t, font=f, fill=col + (int(255 * a),))
    if sub:
        f2 = font(F_MED, 40); w2 = d.textlength(sub, font=f2)
        d.text(((W - w2) / 2, y + size + 22), sub, font=f2, fill=(255, 150, 60, int(255 * a)))
    fr[:] = np.array(im)


def flash(img, col, k):
    return img * (1 - k) + np.array(col) * k


def xmark(fr, cx, cy, r, k):
    """'Mercedes değil': nötr daire + 'M' + kırmızı çarpı (logo çizilmez)."""
    cv2.circle(fr, (cx, cy), r, (235, 235, 240), 8, cv2.LINE_AA)
    im = Image.fromarray(fr); d = ImageDraw.Draw(im); f = font(F_BOLD, int(r * 1.1))
    w = d.textlength("M", font=f); d.text((cx - w / 2, cy - r * 0.72), "M", font=f, fill=(235, 235, 240)); fr[:] = np.array(im)
    if k > 0:
        dd = int(r * 1.35 * min(1.0, k))
        cv2.line(fr, (cx - dd, cy - dd), (cx + dd, cy + dd), (230, 40, 36), 16, cv2.LINE_AA)
        cv2.line(fr, (cx + dd, cy - dd), (cx - dd, cy + dd), (230, 40, 36), 16, cv2.LINE_AA)


TILE = None


def grid77(t):
    global TILE
    tl = t - C_
    if TILE is None:
        car = IMG['arka'][810:1190, 0:941]
        TILE = cv2.resize(car, (120, 54), interpolation=cv2.INTER_AREA)
    img = np.ones((H, W, 3), np.float32) * 0.9
    yy = np.mgrid[0:H, 0:W][0]
    img = img - (yy / H * 0.18)[..., None]
    lit = min(77, int(tl / 1.6 * 77) + 1)
    z = 1.0 + 0.25 * ease(tl / 4.6)
    for n in range(lit):
        i, j = n % 7, n // 7
        x = int(W / 2 + (i - 3) * 140 * z - 60); y = int(900 + (j - 5) * 80 * z - 27)
        if 0 <= x < W - 120 and 0 <= y < H - 54:
            img[y:y + 54, x:x + 120] = TILE
    return np.clip(img, 0, 1)


# ---------------------------------------------------------------- sahneler: (görüntü, yazılar)
def frame_img(t):
    over = []
    if t < B_:                                                         # kanca: jant + altın imza
        k = ease(t / 4.5)
        img = shot(JANT, 1.0 + 0.55 * k, 0.5 + 0.22 * k, 0.5 - 0.02 * k, gold=0.4 + 0.6 * min(1.0, t / 1.0) * (0.75 + 0.25 * math.sin(t * 5)))
        if t < 0.25:
            img = flash(img, (1, 0.95, 0.85), 0.6 * (1 - t / 0.25))
    elif t < 7.4:                                                      # ön, LED + ışık süpürmesi
        tl = t - B_
        img = shot(ON, 1.0 + 0.08 * ease(tl / 2.8), 0.5, 0.55, sweep=-0.2 + tl / 2.2)
        over.append(('title', "1000 HP", (255, 150, 60)))
    elif t < C_:                                                       # arka 3/4, stoplar yanıp söner
        u = t - 7.4
        img = shot('arka', 1.05 + 0.2 * ease(u / 3.2), 0.58, 0.6, red=0.55 + 0.45 * math.sin(t * 6))
        over.append(('title', "77", (240, 196, 90)))
    elif t < D_:                                                       # 77 araba, 1977
        img = grid77(t)
        tl = t - C_
        over.append(('title', "1977" if t >= 12.6 else str(min(77, int(tl / 1.6 * 77) + 1)), (240, 196, 90) if t >= 12.6 else (40, 40, 46)))
    elif t < E_:                                                       # 16. sn kancası
        tl = t - D_
        sh = BV.shake(t, HOOK2, 0.5, 7) * 6
        if t < 17.04:
            img = shot('izgara', 1.0 + 0.7 * ease(tl / 1.7), 0.5, 0.62, sh=sh)
            if HOOK2 <= t < HOOK2 + 0.3:
                img = flash(img, (0.9, 0.12, 0.08), 0.55 * (1 - (t - HOOK2) / 0.3))
            over.append(('q',))
        else:
            img = shot('izgara', 1.35 - 0.15 * ease((t - 17.04) / 4.4), 0.5, 0.62)
            over.append(('x', (t - 18.6) / 0.25 if t >= 18.6 else 0))
    elif t < F_:                                                       # V12
        tl = t - E_
        img = shot('motor', 1.0 + 0.25 * ease(tl / 7.5), 0.5, 0.48)
        img = np.clip(img + ENG_G * (0.10 + 0.06 * math.sin(t * 9)), 0, 1)
        if t >= 25.44:
            n = int(835 + 165 * min(1.0, (t - 25.6) / 3.2)) if t > 25.6 else 835
            over.append(('title', f"{n} HP", (255, 150, 60) if n < 1000 else (240, 196, 90)))
            if 28.9 <= t < 29.05:
                img = flash(img, (1, 0.95, 0.85), 0.5)
        else:
            over.append(('title', "V12", (230, 50, 40)))
    elif t < 33.9:                                                     # anma: karanlık, stoplar nefes alır
        tl = t - F_
        img = shot('stop', 1.0 + 0.15 * ease(tl / 4.9), 0.45, 0.42, red=0.5 + 0.5 * math.sin(t * 1.6), dark=0.35)
        over.append(('title', "2018", (235, 235, 240)))
    elif t < G_:
        u = t - 33.9
        img = shot(JANT, 1.6 + 0.15 * ease(u / 4), 0.78, 0.48, gold=0.85 + 0.15 * math.sin(t * 4), dark=0.25)
        over.append(('title', "BODO", (240, 196, 90)))
    elif t < H_:                                                       # fiyat: altın yağmuru
        tl = t - G_
        img = shot(ON, 1.0 + 0.06 * ease(tl / 2.8), 0.5, 0.55)
        rng = np.random.default_rng(3); E = np.zeros_like(img)
        for k in range(60):
            X = rng.uniform(0, W); sp = rng.uniform(500, 900); Y = rng.uniform(-2000, 0) + tl * sp
            if 0 <= Y < H:
                cv2.ellipse(E, (int(X), int(Y)), (16, 4 + int(abs(math.sin(t * 6 + k)) * 10)), 0, 0, 360, (1.0, 0.78, 0.3), -1, cv2.LINE_AA)
        img = np.clip(img + E + blur_half(E, 14) * 0.6, 0, 1)
        n = int(1_000_000 * min(1.0, tl / 1.6))
        over.append(('title', f"{n:,}".replace(',', '.') + " €", (240, 196, 90)))
    else:                                                              # final: arka 3/4, stoplar
        tl = t - H_
        img = shot('arka', 1.0 + 0.15 * ease(tl / 5), 0.55, 0.6, red=0.6 + 0.4 * math.sin(t * 3))
    return img, over


def frame_at(t):
    img, over = frame_img(t)
    fr = np.ascontiguousarray((img * 255).astype(np.uint8))
    for o in over:
        if o[0] == 'title':
            sz = 120 if len(o[1]) <= 6 else 96
            title(fr, o[1], 220, sz, o[2], spacing=len(o[1]) <= 6)
        elif o[0] == 'q':
            title(fr, "?", 200, 200, (230, 50, 40), spacing=False)
        elif o[0] == 'x':
            xmark(fr, 540, 330, 110, o[1])
    if t > SIG_T - 0.3:
        k = min(1.0, (t - SIG_T + 0.3) / 0.6); yy = np.arange(1920)[:, None, None]
        fr[:] = (fr * (1 - 0.55 * k * np.clip((yy - 1250) / 300, 0, 1))).astype(np.uint8)
    captions(fr, t, CAPS)
    signature(fr, t, SIG_T)
    return fr
