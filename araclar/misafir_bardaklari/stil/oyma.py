"""OYMA BASKI (linol baskı) stili: krem kâğıt, oyulmuş siyah kalıp, kaymış kırmızı/yeşil/mavi baskılar, altın varak."""
import numpy as np, cv2, math, sys
from PIL import Image
from maske import load
from ortak import *
S = 2; W1, H1 = 1080, 1920; W2, H2 = W1 * S, H1 * S
M1 = load()
ORDER = list(M1.keys())
rng = np.random.default_rng(7)

# el oyması titrek kenar: tek yer değiştirme alanı
yy, xx = np.mgrid[0:H2, 0:W2].astype(np.float32)
DX = (fbm(H2, W2, 60, 11) - .5) * 5.0; DY = (fbm(H2, W2, 60, 12) - .5) * 5.0
MX, MY = xx + DX, yy + DY
def up(k):
    m = cv2.resize(M1[k], (W2, H2), interpolation=cv2.INTER_LINEAR)
    m = cv2.remap(m, MX, MY, cv2.INTER_LINEAR)
    return np.clip((m - .5) * 2.2 + .5, 0, 1)

def dist_in(m):
    return cv2.distanceTransform((m > .5).astype(np.uint8), cv2.DIST_L2, 5)

def outline(m, w, seed=0, thick_side=None):
    """değişken kalınlıkta siyah kontur (1x piksel cinsinden w)."""
    d = dist_in(m); wm = S * w * (.75 + .5 * vnoise(H2, W2, 90, seed))
    if thick_side is not None:
        dx, dy = thick_side; sh = np.roll(m, (-dy * S, -dx * S), (0, 1))
        wm = wm * (1 + 1.0 * np.clip(m - sh, 0, 1))
    return np.clip(wm - d + .5, 0, 1) * m, d

def strokes(region1x, field, spacing, length, width, seed, prof='gouge', n=9, jit=.6, lrand=.45):
    """oluk/tarama darbeleri: region1x içinde başlayan, alanı izleyen sivri uçlu çizgiler (2x tuval)."""
    r = np.random.default_rng(seed)
    cv = np.zeros((H2, W2), np.uint8)
    ys, xs = np.nonzero(region1x > .5)
    if len(ys) == 0: return cv.astype(np.float32)
    y0, y1, x0, x1 = ys.min(), ys.max(), xs.min(), xs.max()
    sx, sy = spacing if isinstance(spacing, tuple) else (spacing, spacing)
    polys = []
    for gy in np.arange(y0 - sy, y1 + sy, sy):
        off = r.random() * sx
        for gx in np.arange(x0 - sx + off, x1 + sx, sx):
            x = gx + (r.random() - .5) * sx * jit; y = gy + (r.random() - .5) * sy * jit
            xi, yi = int(x), int(y)
            if not (0 <= xi < W1 and 0 <= yi < H1) or region1x[yi, xi] < .5: continue
            L = length * (1 - lrand + 2 * lrand * r.random()); wd = width * (.7 + .6 * r.random())
            pts = []; px, py = x, y
            for i in range(n):
                th = field(px, py); pts.append((px, py, th))
                px += math.cos(th) * L / (n - 1); py += math.sin(th) * L / (n - 1)
            Lp, Rp = [], []
            for i, (px, py, th) in enumerate(pts):
                t = i / (n - 1)
                pr = (min(1, t * 6) ** .5) * ((1 - t) ** .7) if prof == 'gouge' else math.sin(math.pi * t) ** .6
                hw = wd * pr / 2; nx, ny = -math.sin(th), math.cos(th)
                Lp.append((px + nx * hw, py + ny * hw)); Rp.append((px - nx * hw, py - ny * hw))
            poly = np.array(Lp + Rp[::-1]) * S * 4
            polys.append(poly.astype(np.int32))
    cv2.fillPoly(cv, polys, 255, cv2.LINE_AA, shift=2)
    return cv.astype(np.float32) / 255

def shade_band(m, dx, dy, soft=14, seed=0):
    """ışık sol üstten: sağ-alt kenardaki gölge bandı (2x)."""
    sh = np.roll(m, (-dy * S, -dx * S), (0, 1))
    b = np.clip(m - sh, 0, 1)
    b = cv2.GaussianBlur(b, (0, 0), soft * S)
    b = b + (vnoise(H2, W2, 40, seed) - .5) * .5
    return np.clip((b - .35) * 6, 0, 1) * m

def d1(m2):  # 2x maskeyi 1x'e (darbe başlangıç testleri için)
    return cv2.resize(m2, (W1, H1), interpolation=cv2.INTER_AREA)

# ---------------------------------------------------------------- baskı kalıpları
PL = {k: np.zeros((H2, W2), np.float32) for k in ('black', 'red', 'green', 'blue', 'gold')}
covered = np.zeros((H2, W2), np.float32)
keep = {}
NEED = {'m_cuff', 'k_hair', 'k_face', 'm_sleeve', 'k_hood', 'pane_L', 'pane_R', 'bufe', 'doors', 'k_arm', 'nz_blue'}

FIELD_H = lambda x, y: .06 * math.sin(y / 37 + x / 300)
def hair_field(x, y): return math.atan2(y - 520, x - 330) + .25 * math.sin(x / 40)

def treat(k, m, v):
    P = PL
    if k == 'wall':
        # oyulmuş zemin: seyrek kalıntı çizgiler (oyma izi)
        r1 = (d1(v) > .5).astype(np.float32)
        ch = strokes(r1, lambda x, y: .1 * math.sin(y / 90), (150, 46), 70, 3.2, 21, prof='lens', jit=1.0)
        P['black'] += ch * v * (vnoise(H2, W2, 300, 5) > .55)
        return
    if k == 'bufe':
        o, d = outline(m, 6, 1)
        g = strokes(d1(v), FIELD_H, (38, 15), 120, 5.5, 31)
        P['black'] += v * (1 - g * (d > 9 * S))
        return
    if k in ('pane_L', 'pane_R'):
        # koyu vitrin içi + çapraz cam yansıması oyukları
        refl = strokes(d1(v), lambda x, y: -1.05, (60, 120), 230, 9, 41 + len(k), prof='lens', jit=.8)
        band = np.clip(np.sin((xx / S * .7 + yy / S * .45) / 38) * 3 - 1.9, 0, 1)
        P['black'] += v * (1 - np.clip(refl * .9 + band * .0, 0, 1))
        return
    if k == 'doors':
        o, d = outline(m, 5, 2)
        g = strokes(d1(v), lambda x, y: math.pi / 2 + .05 * math.sin(x / 30), (16, 44), 110, 5, 51)
        inner = (d > 16 * S) & (d < 22 * S)
        P['black'] += v * (1 - np.clip(g * (d > 26 * S) + inner, 0, 1))
        return
    if k == 'knobs': P['gold'] += v; return
    if k == 'shelves': return                                   # oyulmuş beyaz raf çizgisi
    if k in ('glasses', 'g_hand'):
        o, d = outline(m, 3.4 if k == 'glasses' else 5, 3, (14, 6))
        hat = strokes(d1(shade_band(m, 10, 4, 6, 4)), lambda x, y: -.9, (7, 7), 26, 2.2, 61, prof='lens')
        P['black'] += np.clip(o + hat * shade_band(m, 10, 4, 6, 4) * (d > 3 * S), 0, 1) * v
        P['blue'] += v * .35 * (d > 4 * S)
        return
    if k in ('glasses_gold', 'g_hand_gold', 'm_bangles'):
        o, d = outline(m, 1.6 if k != 'm_bangles' else 2.4, 4)
        P['gold'] += v; P['black'] += o * v; return
    if k == 'g_tea_rest': P['red'] += v; return
    if k == 'note':
        o, d = outline(m, 3.5, 5, (10, 6)); P['black'] += o * v; return
    if k in ('note_text', 'm_nails'): P['red'] += v; return
    if k == 'tape': P['blue'] += v * .55; o, _ = outline(m, 1.5, 6); P['black'] += o * v; return
    if k == 'nz_string': P['black'] += v; return
    if k == 'nz_blue': P['blue'] += v; o, _ = outline(m, 3, 7); P['black'] += o * v; return
    if k == 'nz_white': return
    if k == 'nz_light':
        P['blue'] += v * strokes(d1(v), lambda x, y: .3, (6, 6), 30, 3.5, 71, prof='lens'); return
    if k == 'nz_dark': P['black'] += v; return
    if k == 'k_hood':
        o, d = outline(m, 5, 8, (16, 0))
        sb = shade_band(m, 60, 10, 26, 9)
        hat = strokes(d1(sb), lambda x, y: -.75, (10, 10), 44, 3, 81, prof='lens')
        tex = strokes(d1(v), lambda x, y: math.pi / 2 + .12 * math.sin(x / 50), (46, 110), 70, 4.0, 82)
        P['green'] += v * (1 - tex * (d > 10 * S) * .9)
        P['black'] += np.clip(o + hat * sb, 0, 1) * v
        return
    if k in ('k_hood_lines', 'k_hand_lines', 'k_bags', 'k_nose', 'k_brows', 'k_hair_lines', 'k_mouth', 'k_pupils'):
        if k == 'k_hair_lines': return
        P['black'] += v; return
    if k == 'k_strings':
        o, _ = outline(m, 2.5, 10); P['black'] += o * v; return
    if k in ('k_neck', 'k_ears', 'k_face', 'k_hand', 'm_hand'):
        o, d = outline(m, 5 if k != 'k_neck' else 4, 12 + len(k), (12, 4))
        ink = o
        if k == 'k_face':
            sb = shade_band(m, 30, 8, 12, 13)
            hs = np.clip(np.roll(keep['k_hair'], (22 * S, 0), (0, 1)) - keep['k_hair'], 0, 1) * m   # saçın alnına düşen gölgesi
            reg = np.clip(sb + cv2.GaussianBlur(hs, (0, 0), 4), 0, 1)
            hat = strokes(d1(reg), lambda x, y: -.8, (12, 12), 30, 1.9, 91, prof='lens')
            hat2 = strokes(d1(np.clip(reg * 1.6 - 1.1, 0, 1)), lambda x, y: .7, (12, 12), 22, 1.6, 92, prof='lens')
            ink = np.clip(ink + (hat + hat2) * reg * (d > 4 * S), 0, 1)
        if k == 'k_neck':
            top = v * (yy < 1075 * S)
            hat = strokes(d1(top), lambda x, y: -.8, (11, 11), 26, 2.0, 93, prof='lens'); ink = np.clip(ink + hat * top, 0, 1)
        if k in ('k_hand', 'm_hand'):
            sb = shade_band(m, 18, 14, 8, 14)
            hat = strokes(d1(sb), lambda x, y: -.8, (7, 7), 22, 2.0, 94 + len(k), prof='lens'); ink = np.clip(ink + hat * sb, 0, 1)
        P['black'] += ink * v
        return
    if k == 'k_hair':
        d = dist_in(m)
        g = strokes(d1(v), hair_field, (13, 17), 58, 4.2, 101, lrand=.3)
        P['black'] += v * (1 - g * (d > 6 * S))
        return
    if k == 'k_eyes':
        o, _ = outline(m, 4, 15); P['black'] += o * v; return
    if k == 'k_catch': return
    if k == 'k_blush':
        P['red'] += v * strokes(d1(v), lambda x, y: -.9, (7, 7), 18, 3.4, 111, prof='lens'); return
    if k in ('k_arm', 'k_cuff'):
        o, d = outline(m, 5, 16, (0, 14))
        sb = shade_band(m, 10, 40, 18, 17)
        hat = strokes(d1(sb), lambda x, y: -.2, (9, 9), 34, 2.6, 121 + len(k), prof='lens')
        tex = strokes(d1(v), lambda x, y: -.65, (40, 40), 50, 3.8, 123)
        P['green'] += v * (1 - tex * (d > 10 * S) * .9) * (1 if k == 'k_arm' else .0)
        if k == 'k_cuff':
            rib = strokes(d1(v), lambda x, y: -2.35, (9, 60), 110, 3.2, 125, prof='lens', lrand=.1)
            P['green'] += v; P['black'] += rib * v * .9
        P['black'] += np.clip(o + hat * sb, 0, 1) * v
        return
    if k == 'm_sleeve':
        o, d = outline(m, 5, 18, (0, 14))
        sb = shade_band(m, 0, 40, 18, 19)
        hat = strokes(d1(sb), lambda x, y: .1, (9, 9), 30, 2.6, 131, prof='lens')
        P['red'] += v; P['black'] += np.clip(o + hat * sb, 0, 1) * v
        return
    if k == 'm_dots':
        sl = keep['m_sleeve'] * (1 - keep['m_cuff']); P['red'] -= v * sl; return      # kırmızı kalıpta oyulmuş benekler
    if k == 'm_cuff':
        o, d = outline(m, 4, 20)
        zz = strokes(d1(v), lambda x, y: 2.05, (12, 40), 80, 4, 141, prof='lens', lrand=.1)
        P['black'] += v * (1 - zz * (d > 7 * S)); return
    print('işlenmedi:', k)

for k in reversed(ORDER):
    m = up(k)
    v = m * (1 - covered)
    covered = np.maximum(covered, m)
    if k in NEED: keep[k] = m
for k in ORDER:                         # alttan üste işle (keep sözlüğü dolu)
    pass
# ikinci geçiş: görünürlükleri yeniden hesapla ve işle (keep artık tam)
covered[:] = 0
VIS = []
for k in reversed(ORDER):
    m = up(k); v = m * (1 - covered); covered = np.maximum(covered, m)
    treat(k, m, v)
for p in PL: PL[p] = np.clip(PL[p], 0, 1)

# ---------------------------------------------------------------- kalıp sınırı + başlık + mühür
blk = np.zeros((H2, W2), np.float32); cv2.rectangle(blk, (40 * S, 470 * S), (1040 * S, 1770 * S), 1.0, -1)
blk = cv2.remap(blk, xx + DX * 3, yy + DY * 3, cv2.INTER_LINEAR)
dblk = dist_in(blk)
frame = np.clip(8 * S * (.8 + .4 * vnoise(H2, W2, 120, 201)) - dblk + .5, 0, 1) * blk
for p in PL: PL[p] *= blk
PL['black'] = np.clip(PL['black'] + frame, 0, 1)

tw = text_width('MİSAFİR BARDAKLARI', LORAB, 64, 2); assert tw <= 780, tw
T1 = text_mask(W2, H2, [('ANNEMİN', LORA, 40 * S, (540 * S, 330 * S), 18 * S)])
T2 = text_mask(W2, H2, [('MİSAFİR BARDAKLARI', LORAB, 64 * S, (540 * S, 404 * S), 2 * S)])
PL['black'] = np.maximum(PL['black'], cv2.remap(T1, MX, MY, cv2.INTER_LINEAR))
PL['red'] = np.maximum(PL['red'], cv2.remap(T2, MX, MY, cv2.INTER_LINEAR))
# mühür: kırmızı dörtgen, içinde oyulmuş EŞİK
seal = np.zeros((H2, W2), np.float32); cv2.rectangle(seal, (478 * S, 1808 * S), (602 * S, 1868 * S), 1.0, -1)
seal = cv2.remap(seal, xx + DX * 2, yy + DY * 2, cv2.INTER_LINEAR)
seal = seal * (1 - text_mask(W2, H2, [('EŞİK', LORAB, 34 * S, (540 * S, 1840 * S), 6 * S)]))
PL['red'] = np.maximum(PL['red'], seal)

# ---------------------------------------------------------------- baskı
def density(seed, speck=.86):
    low = .9 + .12 * fbm(H2, W2, 220, seed)
    fine = vnoise(H2, W2, 2.2, seed + 1)
    return np.clip(low - .75 * (fine > speck), 0, 1)
def shift(a, dx, dy): return np.roll(a, (dy * S, dx * S), (0, 1))
paper = np.array([.937, .902, .823], np.float32)
fib = fbm(H2, W2, 8, 301) - .5
img = np.ones((H2, W2, 3), np.float32) * paper * (1 + .04 * fib[..., None]) * (1 - .06 * (fbm(H2, W2, 500, 302)[..., None] - .5))
INK = {'blue': np.array([.18, .36, .62]), 'green': np.array([.22, .52, .36]), 'red': np.array([.78, .16, .12])}
SH = {'blue': (4, -4), 'green': (-4, 3), 'red': (5, 3)}
for p, col in INK.items():
    a = shift(PL[p], *SH[p]) * density(400 + len(p), .88)
    img = img * (1 - a[..., None] * (1 - col.astype(np.float32)))
a = PL['black'] * density(500, .9) * .96
img = img * (1 - a[..., None]) + np.array([.12, .10, .10], np.float32) * a[..., None]
gold = PL['gold']
gsh = .78 + .3 * fbm(H2, W2, 30, 601) + .25 * (vnoise(H2, W2, 3, 602) > .8)
gcol = np.stack([.86 * gsh, .66 * gsh, .26 * gsh], -1)
img = img * (1 - gold[..., None] * .95) + gcol * gold[..., None] * .95
out = cv2.resize(np.clip(img, 0, 1), (W1, H1), interpolation=cv2.INTER_AREA)
Image.fromarray((out * 255).astype(np.uint8)).save(sys.argv[1] if len(sys.argv) > 1 else 'oyma.jpg', quality=92)
print('ok')
