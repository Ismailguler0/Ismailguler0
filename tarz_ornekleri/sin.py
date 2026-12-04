"""EŞİK – Tarihin En Aura Anları #1 · SİNEMATİK AURA EDIT tarzı (1080x1920).
Zamanlama, yazılar ve efektler aura.py ile aynı (şarkı: Aura Farming 1:14.5)."""
import math, sys, importlib.util
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, '/home/user/Ismailguler0/.claude/skills/sekiz-bit-aksam-video/scripts')
sys.path.insert(0, '/home/user/esik-araclar/aura')
_sp = importlib.util.spec_from_file_location('aura8', '/home/user/esik-araclar/aura/aura.py')
A = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(A)
from pix8 import signature, blit
import tarz_ornek as TZ

DUR, FPS, SIG_T = A.DUR, A.FPS, A.SIG_T
SFX, MUSIC = A.SFX, A.MUSIC
CAPS = A.CAPS
W, H = 1080, 1920
YY, XX = np.mgrid[0:H, 0:W].astype(np.float32)
FD = TZ.FD
F_CIN, F_POP, F_POPB = TZ.F_CINZEL, TZ.F_POP, TZ.F_POPB
GOLDF = np.array([1.0, 0.72, 0.36], np.float32)
WARM = np.array([1.0, 0.82, 0.55], np.float32)
COLD = np.array([0.55, 0.7, 1.0], np.float32)
BLK = (3, 2, 4)


def ss(e):
    e = min(1.0, max(0.0, e)); return e * e * (3 - 2 * e)


def g2(cx, cy, sx, sy=None):
    sy = sy or sx
    x0, x1 = int(max(0, cx - 3 * sx)), int(min(W, cx + 3 * sx)); y0, y1 = int(max(0, cy - 3 * sy)), int(min(H, cy + 3 * sy))
    out = np.zeros((H, W), np.float32)
    if x0 < x1 and y0 < y1:
        out[y0:y1, x0:x1] = np.exp(-(((XX[y0:y1, x0:x1] - cx) / sx) ** 2 + ((YY[y0:y1, x0:x1] - cy) / sy) ** 2) / 2)
    return out


def light(img, cx, cy, sx, col, k, sy=None):
    if k <= 0.003:
        return
    x0, x1 = int(max(0, cx - 3 * sx)), int(min(W, cx + 3 * sx)); sy = sy or sx
    y0, y1 = int(max(0, cy - 3 * sy)), int(min(H, cy + 3 * sy))
    if x0 >= x1 or y0 >= y1:
        return
    g = np.exp(-(((XX[y0:y1, x0:x1] - cx) / sx) ** 2 + ((YY[y0:y1, x0:x1] - cy) / sy) ** 2) / 2)
    img[y0:y1, x0:x1] += np.asarray(col, np.float32) * (g * k)[..., None]


def vgrad(stops):
    """stops: [(y, (r,g,b)), ...] 0-255 → float görüntü."""
    ys = np.array([s[0] for s in stops], np.float32); cs = np.array([s[1] for s in stops], np.float32) / 255
    col = np.stack([np.interp(np.arange(H), ys, cs[:, c]) for c in range(3)], -1).astype(np.float32)
    return np.repeat(col[:, None, :], W, 1).copy()


def zoom(img, z, cx=540, cy=960, dx=0, dy=0, rot=0.0):
    M = cv2.getRotationMatrix2D((cx, cy), rot, z); M[0, 2] += dx; M[1, 2] += dy
    return cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)


def layer(draw, S=2):
    """PIL ile 2x çizilen RGBA katman → float (H,W,4)."""
    im = Image.new('RGBA', (W * S, H * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    draw(d, S)
    return np.array(im.resize((W, H), Image.LANCZOS)).astype(np.float32) / 255


def rim_of(a, dx, dy, blur=2.5):
    r = np.clip(a - np.roll(np.roll(a, dy, 0), dx, 1), 0, 1)
    return cv2.GaussianBlur(r, (0, 0), blur)


def comp_sil(img, lay, rimcol, rk=1.3, fill=(0.012, 0.01, 0.014), dx=8, dy=6, key=None):
    a = lay[..., 3]
    if key is None:
        img[:] = img * (1 - a[..., None]) + np.asarray(fill, np.float32) * a[..., None]
    else:
        img[:] = img * (1 - a[..., None]) + lay[..., :3] * key[..., None] * a[..., None]
    img += np.asarray(rimcol, np.float32) * (rim_of(a, dx, dy) * rk)[..., None]


_C = {}


def cache(key, fn):
    if key not in _C:
        _C[key] = fn()
    return _C[key]


# ================================================================= çizim parçaları (PIL, 2x)
def P(S, pts):
    return [(x * S, y * S) for x, y in pts]


def man_sil(d, S, x, yb, h, pose='stand', ph=0.0, hat=None, inst=None):
    """Siluet insan (önden/yan), ayak tabanı yb, boy h."""
    k = h / 400; f = (0, 0, 0, 255)
    def E(cx, cy, rx, ry): d.ellipse([(cx - rx) * S, (cy - ry) * S, (cx + rx) * S, (cy + ry) * S], fill=f)
    hy = yb - h + 36 * k
    E(x, hy, 30 * k, 36 * k)                                                                         # baş
    if hat == 'cap':
        d.polygon(P(S, [(x - 34 * k, hy - 18 * k), (x + 34 * k, hy - 18 * k), (x + 26 * k, hy - 44 * k), (x - 26 * k, hy - 44 * k)]), fill=f)
        d.rectangle([(x - 40 * k) * S, (hy - 20 * k) * S, (x + 40 * k) * S, (hy - 14 * k) * S], fill=f)
    elif hat == 'kabalak':
        d.ellipse([(x - 38 * k) * S, (hy - 46 * k) * S, (x + 38 * k) * S, (hy + 2 * k) * S], fill=f)
        d.rectangle([(x - 42 * k) * S, (hy - 14 * k) * S, (x + 42 * k) * S, (hy - 6 * k) * S], fill=f)
    elif hat == 'fez':
        d.polygon(P(S, [(x - 24 * k, hy - 26 * k), (x + 24 * k, hy - 26 * k), (x + 20 * k, hy - 66 * k), (x - 20 * k, hy - 66 * k)]), fill=f)
    d.rectangle([(x - 14 * k) * S, (hy + 30 * k) * S, (x + 14 * k) * S, (hy + 56 * k) * S], fill=f)   # boyun
    sh = hy + 60 * k
    d.polygon(P(S, [(x - 62 * k, sh), (x + 62 * k, sh), (x + 74 * k, sh + 40 * k), (x + 52 * k, yb - 230 * k), (x + 66 * k, yb - 165 * k),
                    (x - 66 * k, yb - 165 * k), (x - 52 * k, yb - 230 * k), (x - 74 * k, sh + 40 * k)]), fill=f)
    for sx in (-1, 1):
        E(x + sx * 58 * k, sh + 22 * k, 24 * k, 24 * k)
    d.polygon(P(S, [(x - 56 * k, yb - 175 * k), (x - 6 * k, yb - 175 * k), (x - 14 * k, yb), (x - 50 * k, yb)]), fill=f)
    d.polygon(P(S, [(x + 6 * k, yb - 175 * k), (x + 56 * k, yb - 175 * k), (x + 50 * k, yb), (x + 14 * k, yb)]), fill=f)
    lw = int(30 * k * S)
    if pose == 'stand':
        d.line(P(S, [(x - 66 * k, sh + 10 * k), (x - 80 * k, sh + 120 * k), (x - 74 * k, sh + 210 * k)]), fill=f, width=lw)
        d.line(P(S, [(x + 66 * k, sh + 10 * k), (x + 80 * k, sh + 120 * k), (x + 74 * k, sh + 210 * k)]), fill=f, width=lw)
    elif pose == 'pull':
        sw = 14 * k * math.sin(ph)
        d.line(P(S, [(x - 60 * k, sh + 10 * k), (x - 150 * k, sh + 60 * k + sw)]), fill=f, width=lw)
        d.line(P(S, [(x + 60 * k, sh + 10 * k), (x - 130 * k, sh + 80 * k + sw)]), fill=f, width=lw)
    elif pose == 'violin':
        d.line(P(S, [(x - 66 * k, sh + 16 * k), (x - 120 * k, sh + 70 * k), (x - 175 * k, sh - 10 * k)]), fill=f, width=lw, joint='curve')
        d.line(P(S, [(x + 66 * k, sh + 16 * k), (x + 90 * k, sh + 110 * k), (x + 30 * k, sh + 120 * k)]), fill=f, width=lw, joint='curve')
        d.polygon(P(S, [(x - 20 * k, sh - 6 * k), (x - 70 * k, sh - 30 * k), (x - 80 * k, sh + 10 * k), (x - 30 * k, sh + 30 * k)]), fill=f)
        d.line(P(S, [(x - 70 * k, sh - 10 * k), (x - 190 * k, sh - 20 * k)]), fill=f, width=int(10 * k * S))
    elif pose == 'cello':
        d.line(P(S, [(x - 66 * k, sh + 16 * k), (x - 70 * k, sh + 130 * k), (x - 10 * k, sh + 110 * k)]), fill=f, width=lw, joint='curve')
        d.line(P(S, [(x + 66 * k, sh + 16 * k), (x + 100 * k, sh + 150 * k), (x + 60 * k, sh + 210 * k)]), fill=f, width=lw, joint='curve')
    elif pose == 'cheer':
        d.line(P(S, [(x - 66 * k, sh + 10 * k), (x - 110 * k, sh - 140 * k + 20 * k * math.sin(ph))]), fill=f, width=lw)
        d.line(P(S, [(x + 66 * k, sh + 10 * k), (x + 80 * k, sh + 200 * k)]), fill=f, width=lw)
    if inst == 'violin':
        d.ellipse([(x - 80 * k) * S, (sh - 10 * k) * S, (x - 10 * k) * S, (sh + 34 * k) * S], fill=f)
        d.line(P(S, [(x - 60 * k, sh + 10 * k), (x - 60 * k, sh + 100 * k)]), fill=f, width=lw)
    elif inst == 'cello':
        d.ellipse([(x - 50 * k) * S, (yb - 260 * k) * S, (x + 50 * k) * S, (yb - 60 * k) * S], fill=f)
        d.line(P(S, [(x, yb - 260 * k), (x, yb - 420 * k)]), fill=f, width=int(10 * k * S))


def galley_sil(d, S, x, y, s=1.0, tilt=0.0, sail=True):
    c, sn = math.cos(tilt), math.sin(tilt); f = (0, 0, 0, 255)
    def R(px, py): return ((x + px * c - py * sn) * S, (y + px * sn + py * c) * S)
    L = 230 * s
    d.polygon([R(-L, -20 * s), R(-L + 30 * s, -6 * s), R(L - 30 * s, -6 * s), R(L, -30 * s), R(L - 40 * s, 34 * s), R(-L + 40 * s, 34 * s)], fill=f)
    for k in range(12):
        ox = -L + 60 * s + k * 34 * s
        d.line([R(ox, 20 * s), R(ox - 26 * s, 74 * s)], fill=f, width=int(5 * s * S))
    d.line([R(-10 * s, -6 * s), R(-10 * s, -300 * s)], fill=f, width=int(9 * s * S))
    if sail:
        d.polygon([R(-14 * s, -290 * s), R(150 * s, -60 * s), R(-120 * s, -40 * s)], fill=f)
    d.polygon([R(-10 * s, -300 * s), R(50 * s, -286 * s), R(-10 * s, -272 * s)], fill=f)


def C4(c):
    return tuple(int(v) for v in c) + (255,)


def man_col(d, S, x, yb, h, pal, pose='stand', ph=0.0, hat=None, inst=None, back=False):
    """Renkli düz vektör insan (önden). pal: coat, pants, skin, hat, shirt, boots, hair, must, inst."""
    k = h / 400
    sk, coat, pants = C4(pal['skin']), C4(pal['coat']), C4(pal.get('pants', pal['coat']))
    boots, hair, line = C4(pal.get('boots', (40, 30, 26))), C4(pal.get('hair', (50, 36, 28))), C4(pal.get('line', (30, 22, 20)))
    coat_d = C4(tuple(v * 0.78 for v in pal['coat']))
    def E(cx, cy, rx, ry, c): d.ellipse([(cx - rx) * S, (cy - ry) * S, (cx + rx) * S, (cy + ry) * S], fill=c)
    hy = yb - h + 36 * k; sh = hy + 60 * k; lw = int(30 * k * S)
    # bacaklar
    d.polygon(P(S, [(x - 56 * k, yb - 175 * k), (x - 4 * k, yb - 175 * k), (x - 14 * k, yb - 24 * k), (x - 50 * k, yb - 24 * k)]), fill=pants)
    d.polygon(P(S, [(x + 4 * k, yb - 175 * k), (x + 56 * k, yb - 175 * k), (x + 50 * k, yb - 24 * k), (x + 14 * k, yb - 24 * k)]), fill=pants)
    if pal.get('puttee'):
        for sx in (-1, 1):
            d.polygon(P(S, [(x + sx * 12 * k, yb - 110 * k), (x + sx * 52 * k, yb - 110 * k), (x + sx * 50 * k, yb - 24 * k), (x + sx * 14 * k, yb - 24 * k)]), fill=C4(pal['puttee']))
            for j in range(4):
                yy = yb - 100 * k + j * 20 * k
                d.line(P(S, [(x + sx * 14 * k, yy + 8 * k), (x + sx * 50 * k, yy)]), fill=C4(tuple(v * 0.8 for v in pal['puttee'])), width=max(1, int(3 * k * S)))
    for sx in (-1, 1):
        d.polygon(P(S, [(x + sx * 10 * k, yb - 28 * k), (x + sx * 58 * k, yb - 28 * k), (x + sx * 62 * k, yb), (x + sx * 8 * k, yb)]), fill=boots)
    # gövde
    body = [(x - 62 * k, sh), (x + 62 * k, sh), (x + 74 * k, sh + 40 * k), (x + 54 * k, yb - 230 * k), (x + 68 * k, yb - 160 * k),
            (x - 68 * k, yb - 160 * k), (x - 54 * k, yb - 230 * k), (x - 74 * k, sh + 40 * k)]
    d.polygon(P(S, body), fill=coat)
    if not back:
        if pal.get('shirt'):
            d.polygon(P(S, [(x - 26 * k, sh), (x + 26 * k, sh), (x, sh + 90 * k)]), fill=C4(pal['shirt']))
            if pal.get('tie'):
                d.polygon(P(S, [(x - 12 * k, sh + 4 * k), (x + 12 * k, sh + 4 * k), (x + 4 * k, sh + 14 * k), (x - 4 * k, sh + 14 * k)]), fill=C4(pal['tie']))
                d.polygon(P(S, [(x - 12 * k, sh + 4 * k), (x - 2 * k, sh + 9 * k), (x - 12 * k, sh + 14 * k)]), fill=C4(pal['tie']))
                d.polygon(P(S, [(x + 12 * k, sh + 4 * k), (x + 2 * k, sh + 9 * k), (x + 12 * k, sh + 14 * k)]), fill=C4(pal['tie']))
        d.line(P(S, [(x, sh + 90 * k), (x, yb - 165 * k)]), fill=coat_d, width=max(1, int(4 * k * S)))
        for j in range(3):
            E(x + 8 * k, sh + 110 * k + j * 40 * k, 4 * k, 4 * k, C4(pal.get('btn', (200, 170, 90))))
        if pal.get('belt'):
            d.rectangle(P(S, [(x - 60 * k, yb - 240 * k), (x + 60 * k, yb - 222 * k)]), fill=C4(pal['belt']))
            d.rectangle(P(S, [(x - 10 * k, yb - 243 * k), (x + 10 * k, yb - 219 * k)]), fill=C4((200, 170, 90)))
    for sx in (-1, 1):
        E(x + sx * 58 * k, sh + 22 * k, 24 * k, 24 * k, coat)
    # kollar
    def arm(pts):
        d.line(P(S, pts), fill=coat, width=lw, joint='curve')
        for px, py in pts[1:-1]:
            E(px, py, 15 * k, 15 * k, coat)
        E(pts[-1][0], pts[-1][1], 16 * k, 16 * k, sk)
    if pose == 'stand':
        arm([(x - 66 * k, sh + 10 * k), (x - 82 * k, sh + 120 * k), (x - 76 * k, sh + 205 * k)])
        arm([(x + 66 * k, sh + 10 * k), (x + 82 * k, sh + 120 * k), (x + 76 * k, sh + 205 * k)])
    elif pose == 'pull':
        sw = 14 * k * math.sin(ph)
        arm([(x - 60 * k, sh + 10 * k), (x - 110 * k, sh + 50 * k), (x - 160 * k, sh + 60 * k + sw)])
        arm([(x + 60 * k, sh + 10 * k), (x - 40 * k, sh + 80 * k), (x - 140 * k, sh + 80 * k + sw)])
    elif pose == 'violin':
        arm([(x - 66 * k, sh + 16 * k), (x - 120 * k, sh + 70 * k), (x - 175 * k, sh - 10 * k)])
        arm([(x + 66 * k, sh + 16 * k), (x + 92 * k, sh + 110 * k), (x + 30 * k, sh + 120 * k)])
    elif pose == 'cello':
        arm([(x - 66 * k, sh + 16 * k), (x - 72 * k, sh + 130 * k), (x - 10 * k, sh + 110 * k)])
        arm([(x + 66 * k, sh + 16 * k), (x + 100 * k, sh + 150 * k), (x + 60 * k, sh + 210 * k)])
    elif pose == 'cheer':
        arm([(x - 66 * k, sh + 10 * k), (x - 96 * k, sh - 60 * k), (x - 110 * k, sh - 140 * k + 20 * k * math.sin(ph))])
        arm([(x + 66 * k, sh + 10 * k), (x + 82 * k, sh + 120 * k), (x + 76 * k, sh + 205 * k)])
    elif pose == 'salute':
        arm([(x - 66 * k, sh + 10 * k), (x - 82 * k, sh + 120 * k), (x - 76 * k, sh + 205 * k)])
        arm([(x + 66 * k, sh + 10 * k), (x + 70 * k, sh - 50 * k), (x + 20 * k, hy - 18 * k)])
    # boyun + baş
    d.rectangle(P(S, [(x - 14 * k, hy + 26 * k), (x + 14 * k, hy + 58 * k)]), fill=C4(tuple(v * 0.85 for v in pal['skin'])))
    E(x - 30 * k, hy + 4 * k, 7 * k, 11 * k, sk); E(x + 30 * k, hy + 4 * k, 7 * k, 11 * k, sk)
    E(x, hy, 30 * k, 36 * k, sk)
    if back:
        E(x, hy - 6 * k, 31 * k, 32 * k, hair)
    else:
        d.chord(P(S, [(x - 31 * k, hy - 38 * k), (x + 31 * k, hy + 6 * k)]), 180, 360, fill=hair)
        if h >= 200:
            for sx in (-1, 1):
                E(x + sx * 11 * k, hy + 2 * k, 4 * k, 4.6 * k, line)
                E(x + sx * 10 * k, hy + 0.5 * k, 1.4 * k, 1.4 * k, C4((255, 250, 240)))
                d.line(P(S, [(x + sx * 4 * k, hy - 9 * k), (x + sx * 19 * k, hy - 11 * k)]), fill=hair, width=max(1, int(4 * k * S)))
            d.line(P(S, [(x, hy + 4 * k), (x - 3 * k, hy + 14 * k), (x + 2 * k, hy + 15 * k)]), fill=C4(tuple(v * 0.8 for v in pal['skin'])), width=max(1, int(2.5 * k * S)))
            if pal.get('must'):
                d.chord(P(S, [(x - 17 * k, hy + 14 * k), (x + 17 * k, hy + 28 * k)]), 180, 360, fill=hair)
                d.pieslice(P(S, [(x - 18 * k, hy + 17 * k), (x - 4 * k, hy + 26 * k)]), 90, 270, fill=hair)
                d.pieslice(P(S, [(x + 4 * k, hy + 17 * k), (x + 18 * k, hy + 26 * k)]), 270, 90, fill=hair)
            d.line(P(S, [(x - 7 * k, hy + 26 * k), (x + 7 * k, hy + 26 * k)]), fill=C4((150, 80, 70)), width=max(1, int(2.5 * k * S)))
            E(x - 19 * k, hy + 14 * k, 5 * k, 3 * k, C4((230, 140, 120)))
            E(x + 19 * k, hy + 14 * k, 5 * k, 3 * k, C4((230, 140, 120)))
    hc = C4(pal.get('hat', (40, 36, 46)))
    if hat == 'cap':
        d.polygon(P(S, [(x - 32 * k, hy - 16 * k), (x + 32 * k, hy - 16 * k), (x + 28 * k, hy - 42 * k), (x - 28 * k, hy - 42 * k)]), fill=hc)
        d.rectangle(P(S, [(x - 32 * k, hy - 22 * k), (x + 32 * k, hy - 16 * k)]), fill=C4((200, 170, 90)))
        d.chord(P(S, [(x - 36 * k, hy - 22 * k), (x + 36 * k, hy - 6 * k)]), 0, 180, fill=C4((20, 18, 22)))
    elif hat == 'kabalak':
        d.ellipse(P(S, [(x - 36 * k, hy - 50 * k), (x + 36 * k, hy - 4 * k)]), fill=hc)
        for j in range(3):
            d.arc(P(S, [(x - 34 * k, hy - 46 * k + j * 10 * k), (x + 34 * k, hy - 18 * k + j * 10 * k)]), 200, 340, fill=C4(tuple(v * 0.8 for v in pal['hat'])), width=max(1, int(3 * k * S)))
        d.rectangle(P(S, [(x - 38 * k, hy - 16 * k), (x + 38 * k, hy - 8 * k)]), fill=C4(tuple(v * 0.85 for v in pal['hat'])))
    elif hat == 'fez':
        d.polygon(P(S, [(x - 24 * k, hy - 24 * k), (x + 24 * k, hy - 24 * k), (x + 20 * k, hy - 64 * k), (x - 20 * k, hy - 64 * k)]), fill=hc)
        d.line(P(S, [(x, hy - 64 * k), (x + 22 * k, hy - 40 * k)]), fill=C4((30, 20, 20)), width=max(1, int(4 * k * S)))
    elif hat == 'bowler':
        d.chord(P(S, [(x - 28 * k, hy - 60 * k), (x + 28 * k, hy - 4 * k)]), 180, 360, fill=hc)
        d.rectangle(P(S, [(x - 40 * k, hy - 34 * k), (x + 40 * k, hy - 26 * k)]), fill=hc)
    # çalgılar
    if inst == 'violin':
        d.polygon(P(S, [(x - 18 * k, sh - 4 * k), (x - 64 * k, sh - 26 * k), (x - 82 * k, sh + 8 * k), (x - 34 * k, sh + 30 * k)]), fill=C4((160, 82, 40)))
        d.line(P(S, [(x - 70 * k, sh - 8 * k), (x - 190 * k, sh - 18 * k)]), fill=C4((40, 24, 18)), width=max(1, int(8 * k * S)))
    elif inst == 'cello':
        E(x, yb - 160 * k, 52 * k, 100 * k, C4((150, 76, 36)))
        E(x, yb - 210 * k, 40 * k, 50 * k, C4((150, 76, 36)))
        d.line(P(S, [(x, yb - 250 * k), (x, yb - 430 * k)]), fill=C4((40, 24, 18)), width=max(1, int(10 * k * S)))
        d.line(P(S, [(x - 12 * k, yb - 200 * k), (x - 12 * k, yb - 120 * k)]), fill=C4((40, 24, 18)), width=max(1, int(4 * k * S)))
        d.line(P(S, [(x + 12 * k, yb - 200 * k), (x + 12 * k, yb - 120 * k)]), fill=C4((40, 24, 18)), width=max(1, int(4 * k * S)))


def galley_col(d, S, x, y, s=1.0, tilt=0.0, sail=(236, 226, 200), stripe=(190, 40, 36)):
    c, sn = math.cos(tilt), math.sin(tilt)
    def R(px, py): return ((x + px * c - py * sn) * S, (y + px * sn + py * c) * S)
    L = 230 * s; wood, wood_l, wood_d = C4((120, 74, 44)), C4((170, 112, 66)), C4((70, 42, 28))
    for k in range(12):
        ox = -L + 60 * s + k * 34 * s
        d.line([R(ox, 20 * s), R(ox - 26 * s, 74 * s)], fill=wood_l, width=max(1, int(5 * s * S)))
    d.polygon([R(-L, -20 * s), R(-L + 30 * s, -6 * s), R(L - 30 * s, -6 * s), R(L, -30 * s), R(L - 40 * s, 34 * s), R(-L + 40 * s, 34 * s)], fill=wood)
    d.polygon([R(-L + 30 * s, -6 * s), R(L - 30 * s, -6 * s), R(L - 34 * s, 4 * s), R(-L + 34 * s, 4 * s)], fill=wood_l)
    d.polygon([R(-L + 40 * s, 26 * s), R(L - 40 * s, 26 * s), R(L - 40 * s, 34 * s), R(-L + 40 * s, 34 * s)], fill=wood_d)
    for k in range(10):
        cx = -L + 70 * s + k * 38 * s
        d.ellipse([R(cx - 6 * s, 10 * s)[0] - 6 * s * S, R(cx, 10 * s)[1] - 6 * s * S, R(cx, 10 * s)[0] + 6 * s * S, R(cx, 10 * s)[1] + 6 * s * S], fill=C4((200, 170, 90)))
    d.line([R(-10 * s, -6 * s), R(-10 * s, -300 * s)], fill=wood_d, width=max(1, int(9 * s * S)))
    if sail:
        d.polygon([R(-14 * s, -290 * s), R(150 * s, -60 * s), R(-120 * s, -40 * s)], fill=C4(sail))
        d.polygon([R(-30 * s, -230 * s), R(100 * s, -110 * s), R(80 * s, -90 * s), R(-50 * s, -200 * s)], fill=C4(stripe))
    d.polygon([R(-10 * s, -300 * s), R(56 * s, -288 * s), R(-10 * s, -270 * s)], fill=C4((200, 30, 30)))


def comp_lit(img, lay, key, rimcol, rk=1.0, dx=8, dy=6, rim2=None):
    """Renkli katmanı sahne ışığıyla birleştir: renk × ışık haritası + kenar ışığı."""
    a = lay[..., 3]
    kk = key if np.ndim(key) else np.float32(key)
    col = lay[..., :3] * (kk[..., None] if np.ndim(key) else kk)
    img[:] = img * (1 - a[..., None]) + col * a[..., None]
    img += np.asarray(rimcol, np.float32) * (rim_of(a, dx, dy) * rk)[..., None]
    if rim2 is not None:
        img += np.asarray(rim2[0], np.float32) * (rim_of(a, rim2[1], rim2[2]) * rim2[3])[..., None]


def glitter(img, cx, y0, t, col, n=90, spread=1.6, base=14, y1=None):
    """Su yüzeyinde kırık ışık yansıması."""
    for k in range(n):
        y = y0 + int(k * 8.5)
        if y >= H: break
        w = base + k * spread
        for j in range(3):
            c = cx + w * (j - 1) * 0.9 + 18 * math.sin(t * 2.6 + k * 1.7 + j)
            ln = 6 + 10 * (0.5 + 0.5 * math.sin(t * 4 + k * 0.9 + j * 2)); fd = 0.9 * (1 - k / n)
            cv2.line(img, (int(c - ln), y), (int(c + ln), y), (col[0] * fd, col[1] * fd, col[2] * fd), 2, cv2.LINE_AA)


# ================================================================= 1) ROOSEVELT
def r_plate(on):
    def mk():
        img = np.zeros((H, W, 3), np.float32) + np.array([10, 7, 8], np.float32) / 255
        folds = 0.5 + 0.5 * np.sin(XX / 38 + np.sin(XX / 170) * 2)
        img += (np.array([60, 10, 14]) / 255 * (0.25 + 0.75 * folds[..., None])) * (0.25 + 0.75 * g2(540, 700, 520, 900)[..., None]) * (0.6 + 0.6 * on)
        light(img, 540, 760, 260, GOLDF, 0.35 + 0.8 * on, 300)
        cone = np.clip(1 - np.abs(XX - 540) / (120 + (YY / H) * 520), 0, 1) * np.clip(1 - YY / 1500, 0, 1)
        img += WARM * ((0.06 + 0.18 * on) * cone ** 1.5)[..., None]
        R = TZ.roosevelt_layer(hand_chest=False)
        a = R[..., 3]; key = 0.08 + (0.25 + 0.2 * on) * g2(400, 720, 300, 360)
        img = img * (1 - a[..., None]) + R[..., :3] * key[..., None] * np.array([1, 0.9, 0.8]) * a[..., None]
        img += GOLDF * (rim_of(a, 6, 10) * (0.6 + 0.9 * on))[..., None]
        img += GOLDF * (rim_of(a, -10, 0) * (0.4 + 0.6 * on))[..., None]
        pod = np.array([[300, 1580], [780, 1580], [820, 1920], [260, 1920]], np.int32)
        m = np.zeros((H, W), np.float32); cv2.fillPoly(m, [pod], 1)
        img = img * (1 - m[..., None]) + (np.array([26, 16, 12]) / 255 * (0.5 + 0.8 * g2(540, 1580, 300, 120))[..., None]) * m[..., None]
        cv2.line(img, (300, 1580), (780, 1580), (0.9, 0.62, 0.3), 3, cv2.LINE_AA)
        cv2.ellipse(img, (540, 1720), (70, 52), 0, 0, 360, (0.75, 0.52, 0.24), 3, cv2.LINE_AA)
        return img.astype(np.float32)
    return cache(('rp', on), mk)


def arm_layer(kind):
    def mk():
        suit = (54, 58, 80, 255); skin = (226, 176, 138, 255)
        def dr(d, S):
            cx = 540
            def limb(pts, w):
                d.line(P(S, pts), fill=suit, width=w * S, joint='curve')
                for x, y in pts:
                    d.ellipse(P(S, [(x - w / 2, y - w / 2), (x + w / 2, y + w / 2)]), fill=suit)
            if kind == 'chest':
                limb([(cx - 250, 1100), (cx - 275, 1380), (cx - 175, 1215)], 92)
                d.ellipse(P(S, [(cx - 205, 1140), (cx - 105, 1235)]), fill=skin)
                for k in range(3):
                    d.line(P(S, [(cx - 190, 1165 + k * 20), (cx - 125, 1160 + k * 20)]), fill=(190, 136, 104, 255), width=3 * S)
            else:
                limb([(cx + 235, 1100), (cx + 330, 900), (cx + 310, 690)], 96)
                d.ellipse(P(S, [(cx + 250, 580), (cx + 370, 700)]), fill=skin)
                for k in range(3):
                    d.line(P(S, [(cx + 266, 612 + k * 24), (cx + 352, 612 + k * 24)]), fill=(190, 136, 104, 255), width=4 * S)
        return layer(dr)
    return cache(('arm', kind), mk)


CROWD_P = [dict(coat=(70, 52, 44), hat=(40, 34, 30), skin=(226, 176, 138), hair=(60, 42, 30)), dict(coat=(54, 58, 76), hat=(30, 30, 36), skin=(210, 160, 120), hair=(40, 30, 24)),
           dict(coat=(96, 84, 64), hat=(70, 56, 40), skin=(230, 186, 150), hair=(110, 80, 50)), dict(coat=(44, 44, 50), hat=(80, 30, 30), skin=(200, 150, 112), hair=(30, 24, 20))]


def crowd(img, t, cheer):
    def dr(d, S):
        for i in range(12):
            hx = 40 + i * 92 + (i % 2) * 20; bob = 10 * abs(math.sin(t * 7 + i)) if cheer else 0
            yb = 1920 + 260 + (i % 3) * 30 - bob
            man_col(d, S, hx, yb, 560, CROWD_P[i % 4], 'cheer' if (cheer and i % 2) else 'stand', t * 7 + i, 'bowler' if i % 3 == 0 else None, back=True)
    L = layer(dr, 1)
    key = cache('crowdkey', lambda: (0.18 + 0.55 * g2(540, 1500, 520, 260)).astype(np.float32))
    comp_lit(img, L, key, GOLDF, 0.9, dx=0, dy=10)


def s_roosevelt(t):
    if PAPERS <= t < NINETY:
        return s_papers(t)
    on = 1 if t >= DROP else 0
    img = r_plate(on).copy()
    u = t - DROP
    if t >= SHOT:
        lay = arm_layer('fist') if t >= DROP else arm_layer('chest')
        if t >= DROP and u < 0.4:                                                     # kol kalkıyor: kayarak gelir
            lay = lay.copy(); sh = int((1 - ss(u / 0.4)) * 380); lay = np.roll(lay, sh, 0)
        a = lay[..., 3]; key = 0.12 + 0.5 * g2(400, 720, 340, 400) + (0.3 if on else 0)
        img = img * (1 - a[..., None]) + lay[..., :3] * key[..., None] * a[..., None]
        img += GOLDF * (rim_of(a, -8, 6) * (0.5 + 0.8 * on))[..., None]
        k = 1.4 + 0.5 * math.sin(t * 9)                                               # kurşun izi
        light(img, 380, 1170, 26 + 10 * min(1, (t - SHOT) * 3), (1.0, 0.12, 0.08), k)
        cv2.circle(img, (380, 1170), 9, (0.45, 0.02, 0.02), -1, cv2.LINE_AA)
    crowd(img, t, t >= NINETY)
    if SHOT <= t < SHOT + 0.14:                                                       # namlu ateşi
        light(img, 120, 1660, 60, (1.0, 0.9, 0.6), 4.0); light(img, 540, 960, 900, WARM, 0.5)
    z = 1.0 + 0.02 * (t if t < DROP else (t - DROP) * 0.6)
    if t >= NINETY:
        z = 1.06 + 0.02 * (t - NINETY)
    img = zoom(img, z, 540, 900, A.shake(t, SHOT, 0.5, 16), 0)
    if t >= DROP and u < 0.25:
        img += WARM * (0.8 * (1 - u / 0.25))
    return img


def s_papers(t):
    u = t - PAPERS
    def mk():
        img = vgrad([(0, (16, 10, 8)), (1920, (34, 22, 16))])
        for k in range(14):                                                            # ahşap damar
            y = 120 + k * 130; cv2.line(img, (0, y), (W, y + 30), (0.06, 0.035, 0.025), 3, cv2.LINE_AA)
        light(img, 560, 900, 520, (1.0, 0.75, 0.45), 0.55, 600)
        def dr(d, S):
            for k in range(5, -1, -1):
                o = k * 10
                d.polygon(P(S, [(250 + o, 420 + o), (830 + o, 380 + o), (870 + o, 1340 + o), (290 + o, 1380 + o)]),
                          fill=(244, 238, 222, 255) if k == 0 else (214, 206, 188, 255), outline=(150, 140, 120, 255))
            for j in range(18):
                y = 520 + j * 44
                d.line(P(S, [(320, y + 4), (780 - (j * 37) % 90, y - 22)]), fill=(120, 116, 110, 255), width=4 * S)
            d.polygon(P(S, [(260, 1480), (720, 1450), (730, 1560), (270, 1590)]), fill=(40, 40, 52, 255))
        L = layer(dr); a = L[..., 3]
        img = img * (1 - a[..., None]) + L[..., :3] * (0.5 + 0.7 * g2(560, 860, 420, 500))[..., None] * a[..., None]
        return img.astype(np.float32)
    img = cache('papers', mk).copy()
    hx, hy = 600, 880                                                                  # kurşun deliği
    cv2.circle(img, (hx, hy), 34, (0.35, 0.24, 0.16), -1, cv2.LINE_AA); cv2.circle(img, (hx, hy), 24, (0.06, 0.04, 0.03), -1, cv2.LINE_AA)
    for a in range(0, 360, 30):
        r = math.radians(a + 7)
        cv2.line(img, (int(hx + 26 * math.cos(r)), int(hy + 26 * math.sin(r))), (int(hx + (50 + a % 40) * math.cos(r)), int(hy + (50 + a % 40) * math.sin(r))), (0.3, 0.28, 0.25), 2, cv2.LINE_AA)
    light(img, hx, hy, 60, (1.0, 0.15, 0.08), 0.6 + 0.4 * math.sin(t * 8))
    rng = np.random.default_rng(int(t * 3))
    for _ in range(30):
        x, y = rng.uniform(200, 900), rng.uniform(300, 1500)
        cv2.circle(img, (int(x + 20 * math.sin(t + x)), int(y - u * 30)), 2, (0.9, 0.75, 0.5), -1, cv2.LINE_AA)
    img = zoom(img, 1.0 + 0.07 * u, hx, hy)
    if u < 0.12:
        img += WARM * 0.6 * (1 - u / 0.12)
    return img


# ================================================================= 2) FATİH
def f_plate():
    def mk():
        img = vgrad([(0, (26, 18, 46)), (500, (88, 44, 86)), (900, (200, 92, 70)), (1060, (255, 170, 90)), (1100, (255, 200, 120))])
        light(img, 300, 1050, 260, (1.0, 0.7, 0.35), 0.9, 180)
        cv2.circle(img, (300, 1040), 95, (1.25, 1.0, 0.7), -1, cv2.LINE_AA)
        def city(d, S):                                                                # İstanbul siluet (1453)
            f = (0, 0, 0, 255)
            d.rectangle(P(S, [(560, 1010), (1080, 1100)]), fill=f)
            for x in range(560, 1080, 26):
                d.rectangle(P(S, [(x, 996), (x + 14, 1012)]), fill=f)
            for x, w, h in [(600, 60, 120), (720, 44, 170), (980, 70, 110), (1040, 40, 150)]:
                d.rectangle(P(S, [(x, 1010 - h), (x + w, 1010)]), fill=f)
                for xx in range(x, x + w, 14):
                    d.rectangle(P(S, [(xx, 1010 - h - 12), (xx + 8, 1010 - h)]), fill=f)
            d.chord(P(S, [(790, 830), (950, 990)]), 180, 360, fill=f); d.rectangle(P(S, [(790, 910), (950, 1010)]), fill=f)
            d.chord(P(S, [(760, 900), (830, 970)]), 180, 360, fill=f); d.chord(P(S, [(910, 900), (980, 970)]), 180, 360, fill=f)
        L = layer(city); comp_sil(img, L, (1.0, 0.6, 0.3), 0.7, fill=(0.07, 0.04, 0.08), dx=-6, dy=4)
        sea = vgrad([(0, (0, 0, 0)), (1100, (70, 40, 60)), (1920, (12, 10, 26))])
        img[1100:] = sea[1100:]
        return img.astype(np.float32)
    return cache('fp', mk)


def s_fatih(t):
    if t >= LAND:
        return s_land(t)
    img = f_plate().copy()
    for k in range(90):                                                                # güneş yansıması (kırık parıltılar)
        y = 1108 + int(k * 8.5); w = 14 + k * 1.6
        for j in range(3):
            c = 300 + w * (j - 1) * 0.9 + 18 * math.sin(t * 2.6 + k * 1.7 + j)
            ln = 6 + 10 * (0.5 + 0.5 * math.sin(t * 4 + k * 0.9 + j * 2))
            fade = 0.9 * (1 - k / 90)
            cv2.line(img, (int(c - ln), y), (int(c + ln), y), (1.0 * fade, 0.62 * fade, 0.32 * fade), 2, cv2.LINE_AA)
    for k in range(30):
        y = 1120 + (k * 37) % 780; x = int((k * 151 + t * 20) % 1180) - 50
        cv2.line(img, (x, y), (x + 40, y), (0.35, 0.22, 0.3), 2, cv2.LINE_AA)
    sx = A.shake(t, CHAIN, 0.4, 14)
    gx = -260 + min(t - FATIH, CHAIN - FATIH) / (CHAIN - FATIH) * 520 - (30 * math.exp(-(t - CHAIN) * 5) if t > CHAIN else 0)
    def dr(d, S):
        galley_col(d, S, 880, 1130, 0.55, 0, (200, 180, 160), (110, 30, 40))
        galley_col(d, S, 700, 1150, 0.45, 0, (200, 180, 160), (110, 30, 40))
        galley_col(d, S, gx, 1330, 1.0, 0.02 * math.sin(t * 2))
    L = layer(dr, 1)
    key = cache('fkey', lambda: (0.32 + 0.6 * g2(300, 1050, 700, 500)).astype(np.float32) * np.float32(1.0))
    comp_lit(img, L, key * np.float32(1.0), (1.0, 0.65, 0.35), 1.0, dx=-7, dy=5)
    for x in range(260 + sx, W, 22):                                                   # zincir
        y = int(1255 + 8 * math.sin(x * 0.02 + t))
        cv2.ellipse(img, (x, y), (11, 6), 0, 0, 360, (0.02, 0.02, 0.03), 3, cv2.LINE_AA)
    for x in range(280 + sx, W, 150):
        cv2.rectangle(img, (x - 14, 1240), (x + 14, 1266), (0.03, 0.02, 0.02), -1)
    img = zoom(img, 1.0 + 0.015 * (t - FATIH), 540, 1100, sx)
    if t >= CHAIN and t < CHAIN + 0.15:
        img += WARM * 0.25
    return img


def s_land(t):
    u = t - LAND
    def mk():
        img = vgrad([(0, (6, 6, 18)), (900, (24, 22, 54)), (1300, (60, 40, 70))])
        rng = np.random.default_rng(8)
        for _ in range(220):
            x, y = rng.uniform(0, W), rng.uniform(0, 1100); b = rng.uniform(0.3, 1)
            cv2.circle(img, (int(x), int(y)), 1 + int(b > 0.9), (b, b, b * 0.9), -1, cv2.LINE_AA)
        light(img, 540, 760, 300, (0.85, 0.85, 1.0), 0.55)
        cv2.circle(img, (540, 760), 230, (1.1, 1.05, 0.95), -1, cv2.LINE_AA)
        for k in range(6):
            cv2.circle(img, (470 + k * 30, 700 + (k % 3) * 40), 22 + k * 3, (0.95, 0.92, 0.85), -1, cv2.LINE_AA)
        return img.astype(np.float32)
    img = cache('land', mk).copy()
    hill = lambda x: 1260 - 330 * math.exp(-((x - 540) / 330) ** 2)
    def dr(d, S):
        pts = [(x, hill(x)) for x in range(-20, W + 40, 20)] + [(W + 40, H), (-20, H)]
        d.polygon(P(S, pts), fill=(60, 80, 46, 255))
        for x in range(-20, W + 40, 34):                                                  # yağlı kızak kütükleri
            d.ellipse(P(S, [(x - 12, hill(x) - 6), (x + 12, hill(x) + 10)]), fill=(150, 100, 60, 255))
        for j in range(3):
            p = (u * 0.11 + j * 0.34) % 1.0; x = -300 + p * 1700
            dy = 660 * (x - 540) / 330 ** 2 * math.exp(-((x - 540) / 330) ** 2)
            galley_col(d, S, x, hill(x) - 40, 0.75, math.atan(dy))
            for m in range(4):
                fx = x + 220 + m * 46
                man_col(d, S, fx, hill(fx) + 4, 150, dict(coat=(176, 40, 36), pants=(220, 214, 200), skin=(214, 160, 118), hat=(190, 30, 34), boots=(70, 46, 30), belt=(40, 30, 26)), 'pull', t * 6 + m, 'fez')
    L = layer(dr, 1)
    key = np.float32(0.3) + g2(540, 700, 600, 500) * np.float32(0.35)
    for j in range(3):
        p = (u * 0.11 + j * 0.34) % 1.0; xx = -300 + p * 1700 + 400
        key = key + g2(xx, hill(xx) - 130, 170) * np.float32(0.9 + 0.2 * math.sin(t * 13 + j))
    comp_lit(img, L, key, (0.75, 0.8, 1.0), 1.0, dx=6, dy=8)
    for j in range(3):                                                                 # meşaleler
        p = (u * 0.11 + j * 0.34) % 1.0; x = -300 + p * 1700 + 400
        y = hill(x) - 130
        light(img, x, y, 40, (1.0, 0.55, 0.2), 1.6 + 0.4 * math.sin(t * 13 + j)); light(img, x, y, 140, (1.0, 0.5, 0.2), 0.25)
    fog = np.clip(1 - np.abs(YY - 1300) / 220, 0, 1) * 0.12
    img += (np.array([0.5, 0.45, 0.6]) * fog[..., None]).astype(np.float32)
    img = zoom(img, 1.04 + 0.02 * u, 540, 1000, A.shake(t, LAND, 0.4, 14))
    if u < 0.2:
        img += WARM * 1.2 * (1 - u / 0.2)
    return img


# ================================================================= 3) TİTANİK
def ship_layer():
    def mk():
        def dr(d, S):
            x0, y0, L = 140, 1000, 800
            d.polygon(P(S, [(x0, y0), (x0 + L, y0 - 10), (x0 + L - 40, y0 + 120), (x0 + 30, y0 + 120)]), fill=(28, 28, 34, 255))
            d.polygon(P(S, [(x0 + 22, y0 + 90), (x0 + L - 34, y0 + 88), (x0 + L - 40, y0 + 120), (x0 + 30, y0 + 120)]), fill=(150, 36, 30, 255))
            d.line(P(S, [(x0, y0 + 4), (x0 + L, y0 - 6)]), fill=(200, 170, 90, 255), width=3 * S)
            d.rectangle(P(S, [(x0 + 100, y0 - 60), (x0 + L - 120, y0)]), fill=(236, 232, 222, 255))
            d.rectangle(P(S, [(x0 + 170, y0 - 96), (x0 + L - 220, y0 - 60)]), fill=(222, 218, 208, 255))
            for k in range(4):
                fx = x0 + 210 + k * 115
                d.polygon(P(S, [(fx, y0 - 96), (fx + 50, y0 - 96), (fx + 60, y0 - 230), (fx + 10, y0 - 230)]), fill=(214, 150, 70, 255))
                d.polygon(P(S, [(fx + 8, y0 - 210), (fx + 58, y0 - 210), (fx + 60, y0 - 230), (fx + 10, y0 - 230)]), fill=(20, 20, 24, 255))
            for k in range(3):
                d.line(P(S, [(x0 + 60 + k * 350, y0 - 10), (x0 + 120 + k * 350, y0 - 290)]), fill=(60, 50, 40, 255), width=4 * S)
            for k in range(6):
                bx = x0 + 150 + k * 90
                d.rectangle(P(S, [(bx, y0 - 72), (bx + 46, y0 - 60)]), fill=(240, 240, 236, 255))
        L = layer(dr)
        lights = np.zeros((H, W), np.float32)
        rng = np.random.default_rng(3)
        for row, (y, a, b) in enumerate([(985, 160, 900), (1030, 175, 900), (1065, 190, 880), (960, 260, 680)]):
            for x in range(a, b, 14):
                if rng.random() < 0.8:
                    cv2.circle(lights, (x, y), 3, 1.0, -1, cv2.LINE_AA)
        return L, lights
    return cache('ship', mk)


def night_sea():
    def mk():
        img = vgrad([(0, (4, 5, 14)), (900, (14, 18, 40)), (1080, (30, 34, 60)), (1100, (8, 12, 26)), (1920, (2, 3, 8))])
        rng = np.random.default_rng(12)
        for _ in range(260):
            x, y = rng.uniform(0, W), rng.uniform(0, 1050); b = rng.uniform(0.3, 1)
            cv2.circle(img, (int(x), int(y)), 1 + int(b > 0.93), (b, b, b), -1, cv2.LINE_AA)
        light(img, 860, 300, 120, (0.8, 0.85, 1.0), 0.4)
        cv2.circle(img, (860, 300), 50, (1.1, 1.1, 1.05), -1, cv2.LINE_AA)
        return img.astype(np.float32)
    return cache('nsea', mk)


def s_titanic(t):
    if BAND <= t < DEEP:
        return s_band(t)
    img = night_sea().copy()
    ang, sink = (4 + (t - TITANIC) * 1.0, 20 + (t - TITANIC) * 10) if t < BAND else (13 + (t - DEEP) * 3, 90 + (t - DEEP) * 30)
    L, lights = ship_layer()
    M = cv2.getRotationMatrix2D((560, 1000), -ang, 1.0); M[1, 2] += sink
    Lw = cv2.warpAffine(L, M, (W, H)); lw = cv2.warpAffine(lights, M, (W, H))
    flick = 1.0 if (int(t * 9) % 11) else 0.3
    wl = 1100
    Lw[wl + 8:, :, 3] *= 0.15; lw[wl + 4:] = 0
    a = Lw[..., 3]
    key = cache('tkey', lambda: (0.28 + 0.4 * g2(860, 300, 900, 900)).astype(np.float32))
    img[:] = img * (1 - a[..., None]) + Lw[..., :3] * key[..., None] * np.array([0.8, 0.85, 1.0], np.float32) * a[..., None]
    img += np.array([1.4, 1.0, 0.55], np.float32) * (lw * flick)[..., None]
    img += np.array([0.7, 0.75, 0.9], np.float32) * (rim_of(a, -5, 6) * 0.5)[..., None]
    glitter(img, 860, wl + 6, t, (0.45, 0.5, 0.65))
    for k in range(50):
        y = wl + (k * 29) % 800; x = int((k * 97 + t * 15) % 1200) - 60
        cv2.line(img, (x, y), (x + 50, y), (0.12, 0.15, 0.25), 2, cv2.LINE_AA)
    if t >= BOATS:
        for k, bx in enumerate((200, 820)):
            x = int(bx + (k * 2 - 1) * (t - BOATS) * 40); y = 1480 + k * 120
            for j in range(5):
                cc = [(0.25, 0.2, 0.3), (0.3, 0.12, 0.1), (0.15, 0.18, 0.28), (0.28, 0.24, 0.18), (0.2, 0.2, 0.22)][j]
                cv2.ellipse(img, (x - 70 + j * 35, y - 6), (14, 22), 0, 0, 360, cc, -1, cv2.LINE_AA)
                cv2.circle(img, (x - 70 + j * 35, y - 34), 10, (0.42, 0.32, 0.26), -1, cv2.LINE_AA)
            cv2.ellipse(img, (x, y), (110, 26), 0, 0, 180, (0.42, 0.42, 0.44), -1, cv2.LINE_AA)
            cv2.line(img, (x - 110, y), (x + 110, y), (0.55, 0.55, 0.58), 3, cv2.LINE_AA)
            light(img, x + 80, y - 40, 22, (1.0, 0.7, 0.35), 1.6)
    img = zoom(img, 1.0 + 0.01 * (t - TITANIC), 540, 1000)
    return img


def band_layer():
    def mk():
        def dr(d, S):
            for i, (x, inst) in enumerate([(230, 'violin'), (430, 'cello'), (650, 'violin'), (860, 'violin')]):
                pal = dict(coat=(30, 30, 40), pants=(26, 26, 34), shirt=(240, 236, 228), tie=(20, 20, 24), skin=[(232, 186, 150), (214, 166, 126), (236, 196, 160), (220, 172, 132)][i],
                           hair=[(70, 48, 30), (40, 30, 24), (120, 90, 56), (60, 40, 28)][i], hat=(28, 30, 50), boots=(16, 14, 16), must=i in (1, 3))
                man_col(d, S, x, 1400, 520 if inst != 'cello' else 470, pal, inst, 0, 'cap', inst)
        return layer(dr)
    return cache('band', mk)


def s_band(t):
    u = t - BAND
    def mk():
        img = vgrad([(0, (4, 5, 14)), (800, (16, 20, 44)), (960, (30, 34, 60)), (980, (8, 12, 26)), (1920, (2, 3, 8))])
        rng = np.random.default_rng(14)
        for _ in range(200):
            x, y = rng.uniform(0, W), rng.uniform(0, 940); b = rng.uniform(0.3, 1)
            cv2.circle(img, (int(x), int(y)), 1, (b, b, b), -1, cv2.LINE_AA)
        deck = np.array([[-200, 1160], [1280, 1160], [1280, 1920], [-200, 1920]], np.int32)
        cv2.fillPoly(img, [deck], (0.16, 0.1, 0.07))
        for k in range(12):
            y = 1170 + k * 64; cv2.line(img, (-200, y), (1280, y), (0.09, 0.055, 0.04), 3, cv2.LINE_AA)
        cv2.rectangle(img, (-200, 1060), (1280, 1074), (0.6, 0.58, 0.55), -1)
        for x in range(-200, 1280, 40):
            cv2.line(img, (x, 1074), (x, 1160), (0.5, 0.48, 0.45), 4, cv2.LINE_AA)
        for lx in (90, 990):
            cv2.line(img, (lx, 1160), (lx, 760), (0.05, 0.05, 0.06), 10, cv2.LINE_AA)
        return img.astype(np.float32)
    img = cache('bandp', mk).copy()
    flick = 1.0 if (int(t * 8) % 13) else 0.35
    for lx in (90, 990):
        light(img, lx, 750, 260, (1.0, 0.7, 0.35), 0.55 * flick); cv2.circle(img, (lx, 750), 22, (1.6 * flick, 1.2 * flick, 0.6 * flick), -1, cv2.LINE_AA)
    light(img, 540, 1200, 600, (1.0, 0.65, 0.35), 0.18 * flick, 300)
    Ly = band_layer()
    key = cache('bkey', lambda: (0.1 + 0.45 * g2(540, 1000, 560, 420) + 0.35 * g2(90, 760, 300) + 0.35 * g2(990, 760, 300)).astype(np.float32))
    comp_lit(img, Ly, key * np.float32(flick) * np.array(1.0, np.float32), (1.0, 0.68, 0.35), 1.0 * flick, dx=7, dy=4, rim2=((1.0, 0.68, 0.35), -7, 4, 0.8 * flick))
    for i, x in enumerate((230, 650, 860)):                                            # yaylar
        k = 1.3; b = math.sin(t * 6 + i) * 40; sh = 1400 - 520 + 36 * k + 60 * k
        hx, hy = x + 30 * k + b * 0.6, sh + 120 * k
        cv2.line(img, (int(hx - 170), int(hy - 150)), (int(hx + 40), int(hy + 20)), (0.85, 0.8, 0.7), 3, cv2.LINE_AA)
    b = math.sin(t * 4) * 50
    cv2.line(img, (int(430 - 110 + b), 1270), (int(430 + 110 + b), 1300), (0.85, 0.8, 0.7), 3, cv2.LINE_AA)
    for k in range(8):                                                                 # notalar
        p = (u * 0.35 + k / 8) % 1.0; nx = int(150 + k * 110 + 40 * math.sin(p * 6 + k)); ny = int(1000 - p * 800)
        al = math.sin(p * math.pi)
        cv2.circle(img, (nx, ny), 13, (1.3 * al, 1.0 * al, 0.5 * al), -1, cv2.LINE_AA)
        cv2.line(img, (nx + 11, ny), (nx + 11, ny - 50), (1.3 * al, 1.0 * al, 0.5 * al), 4, cv2.LINE_AA)
    img = zoom(img, 1.12, 540, 1150, 3 * math.sin(t * 1.7), 2 * math.sin(t * 2.3), -(3 + u * 0.9))
    return img


# ================================================================= 4) SEYİT ONBAŞI
def c_plate():
    def mk():
        img = vgrad([(0, (40, 18, 30)), (500, (120, 40, 40)), (900, (230, 100, 50)), (1020, (255, 170, 80)), (1040, (255, 200, 120))])
        light(img, 760, 1010, 240, (1.0, 0.7, 0.35), 0.9, 120)
        cv2.circle(img, (760, 1010), 80, (1.3, 1.05, 0.7), -1, cv2.LINE_AA)
        sea = vgrad([(1040, (90, 40, 40)), (1300, (40, 18, 24)), (1920, (20, 8, 12))]); img[1040:] = sea[1040:]
        def ships(d, S):
            f = (0, 0, 0, 255)
            for x, s in ((170, 0.7), (520, 0.55), (960, 0.8)):
                d.polygon(P(S, [(x - 120 * s, 1040), (x + 130 * s, 1040), (x + 110 * s, 1020), (x - 100 * s, 1020)]), fill=f)
                d.rectangle(P(S, [(x - 40 * s, 990), (x + 50 * s, 1020)]), fill=f)
                for k in (-20, 10):
                    d.rectangle(P(S, [(x + k * s, 950), (x + (k + 14) * s, 990)]), fill=f)
        L = layer(ships); comp_sil(img, L, (1.0, 0.6, 0.3), 0.5, fill=(0.06, 0.03, 0.04))
        def fort(d, S):
            st, st_l, st_d = (150, 128, 106, 255), (178, 156, 128, 255), (96, 80, 66, 255)
            d.polygon(P(S, [(-20, 1380), (1100, 1380), (1100, 1920), (-20, 1920)]), fill=st)
            for row in range(9):
                y = 1380 + row * 62; off = 0 if row % 2 else 60
                d.line(P(S, [(-20, y), (1100, y)]), fill=st_d, width=3 * S)
                for x in range(-20 + off, 1100, 120):
                    d.line(P(S, [(x, y), (x, y + 62)]), fill=st_d, width=3 * S)
            for x in range(-20, 1100, 90):
                d.rectangle(P(S, [(x, 1330), (x + 55, 1385)]), fill=st_l)
                d.rectangle(P(S, [(x, 1330), (x + 55, 1385)]), outline=st_d, width=3 * S)
            d.line(P(S, [(930, 1340), (1010, 900), (850, 1000)]), fill=(50, 46, 44, 255), width=14 * S)          # kırık vinç
        L = layer(fort)
        comp_lit(img, L, (0.2 + 0.45 * g2(760, 1010, 800, 500)).astype(np.float32), (1.0, 0.55, 0.25), 1.0, dx=-6, dy=8)
        return img.astype(np.float32)
    return cache('cp', mk)


SEYIT_P = dict(coat=(150, 138, 84), pants=(128, 118, 72), puttee=(176, 164, 112), skin=(206, 150, 106), hat=(150, 138, 84), boots=(70, 46, 30),
               hair=(30, 22, 18), must=True, belt=(80, 56, 36), btn=(190, 160, 80))


def cannon_draw(d, S):
    d.line(P(S, [(20, 1390), (330, 1200)]), fill=(46, 48, 54, 255), width=60 * S)
    d.line(P(S, [(30, 1370), (330, 1184)]), fill=(96, 100, 108, 255), width=8 * S)
    d.ellipse(P(S, [(300, 1180), (350, 1222)]), fill=(30, 30, 34, 255))
    d.ellipse(P(S, [(0, 1310), (160, 1470)]), fill=(100, 66, 40, 255)); d.ellipse(P(S, [(60, 1370), (100, 1410)]), fill=(60, 40, 26, 255))
    for a in range(0, 360, 45):
        r = math.radians(a); d.line(P(S, [(80, 1390), (80 + 76 * math.cos(r), 1390 + 76 * math.sin(r))]), fill=(70, 46, 28, 255), width=6 * S)


def seyit_layer(lift, fired):
    def dr(d, S):
        f = (0, 0, 0, 255); e = ss(lift)
        x, yb, h = 600, 1385, 600
        if fired:
            man_col(d, S, x, yb, h, SEYIT_P, 'salute', 0, 'kabalak')
            cannon_draw(d, S)
            return
        crouch = 70 * (1 - e) if lift < 1 else 0
        man_col(d, S, x, yb + crouch * 0.3, h - crouch, SEYIT_P, 'none', 0, 'kabalak')
        k = (h - crouch) / 400; hy = yb + crouch * 0.3 - (h - crouch) + 36 * k
        sy = yb - 140 + (hy + 30 - (yb - 140)) * e
        c, sn = math.cos(-0.25 * e), math.sin(-0.25 * e)
        def R(px, py): return ((x - 20 + px * c - py * sn) * S, (sy + px * sn + py * c) * S)
        d.polygon([R(-170, -50), R(80, -50), R(170, 0), R(80, 50), R(-170, 50)], fill=(150, 156, 168, 255))
        d.polygon([R(-170, -50), R(80, -50), R(100, -34), R(-170, -34)], fill=(200, 206, 214, 255))
        d.polygon([R(-130, -50), R(-104, -50), R(-104, 50), R(-130, 50)], fill=(200, 160, 80, 255))
        coat = C4(SEYIT_P['coat']); sk = C4(SEYIT_P['skin'])
        for p0, p1 in (((x - 60 * k, hy + 70 * k), (x - 150, sy + 10)), ((x + 60 * k, hy + 70 * k), (x + 120, sy + 20))):
            d.line(P(S, [p0, p1]), fill=coat, width=int(32 * k * S))
            d.ellipse(P(S, [(p1[0] - 18 * k, p1[1] - 18 * k), (p1[0] + 18 * k, p1[1] + 18 * k)]), fill=sk)
        cannon_draw(d, S)
    return layer(dr, 1)


def s_seyit(t):
    img = c_plate().copy()
    glitter(img, 760, 1046, t, (1.0, 0.6, 0.3), n=40, spread=2.4)
    u = t - SEYIT
    if u < 0.9:                                                                        # vinç patlaması
        r = 30 + u * 500
        light(img, 990, 1000, r, (1.0, 0.55, 0.2), 2.4 * (1 - u / 0.9)); light(img, 990, 1000, r * 0.4, (1.0, 0.95, 0.7), 2.0 * (1 - u / 0.9))
    for k in range(5):
        sy = int(980 - ((u * 60 + k * 60) % 400)); cv2.circle(img, (990 + k * 14, sy), 50 + k * 6, (0.12, 0.07, 0.07), -1, cv2.LINE_AA)
    for i, (x, ph) in enumerate(((170, 0.0), (520, 0.7), (960, 1.3))):
        if (t * 1.1 + ph) % 2.0 < 0.08:
            light(img, x + 60, 980, 30, (1.0, 0.85, 0.5), 2.0)
    lift = 0 if t < LIFT else (t - LIFT) / 1.3
    L = seyit_layer(min(1.0, lift), t >= FIRE)
    key = cache('skey', lambda: (0.2 + 0.3 * g2(760, 1010, 700, 600) + 0.18 * g2(450, 900, 300, 400)).astype(np.float32))
    if t >= FIRE and t - FIRE < 0.3:
        key = key + g2(360, 1185, 260) * np.float32(2.0 * (1 - (t - FIRE) / 0.3))
    if u < 0.6:
        key = key + g2(990, 1000, 500) * np.float32(1.2 * (1 - u / 0.6))
    comp_lit(img, L, key, (1.0, 0.6, 0.3), 1.0, dx=-8, dy=6)
    if t >= FIRE:
        v = t - FIRE
        if v < 0.3:
            light(img, 360, 1185, 70, (1.0, 0.9, 0.6), 4 * (1 - v / 0.3)); light(img, 540, 960, 900, WARM, 0.45 * (1 - v / 0.3))
        for k in range(6):
            sm = img.copy(); cv2.circle(sm, (int(320 - v * 140 - k * 34), int(1170 - v * 120 - k * 26)), int(30 + v * 50), (0.45, 0.4, 0.38), -1, cv2.LINE_AA)
            img[:] = img * 0.55 + sm * 0.45
        if 0.4 < v < 1.4:
            light(img, 200, 1000, 20 + (v - 0.4) * 50, (1.0, 0.6, 0.25), 2.2)
    z = 1.0 + 0.02 * u if t < LIFT else 1.05 + 0.015 * (t - LIFT)
    img = zoom(img, z, 600, 1100, A.shake(t, SEYIT, 0.5, 18) + A.shake(t, FIRE, 0.4, 16))
    if u < 0.15:
        img += WARM * 0.9 * (1 - u / 0.15)
    return img


# ================================================================= SON
def s_end(t):
    def mk():
        img = vgrad([(0, (8, 6, 10)), (1920, (16, 10, 12))])
        light(img, 540, 760, 420, GOLDF, 0.35, 520)
        return img.astype(np.float32)
    return cache('end', mk).copy()


# ================================================================= yazılar
_T = {}


def txt_img(key, fn):
    if key not in _T:
        _T[key] = fn()
    return _T[key]


def cap_rgba(text, size=56):
    f = ImageFont.truetype(F_POPB, size); segs, cur, k = [], '', False
    for ch in text:
        if ch in '[]':
            if cur: segs.append((cur, k))
            cur, k = '', ch == '['
        else:
            cur += ch
    if cur: segs.append((cur, k))
    full = ''.join(s for s, _ in segs); w = int(f.getlength(full)) + 40; h = size + 50
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    sh = Image.new('RGBA', (w, h), (0, 0, 0, 0)); sd = ImageDraw.Draw(sh)
    sd.text((20, 18), full, font=f, fill=(0, 0, 0, 200)); sh = sh.filter(ImageFilter.GaussianBlur(8))
    im.alpha_composite(sh); x = 20
    for s, kk in segs:
        d.text((x, 14), s, font=f, fill=(255, 196, 96, 255) if kk else (246, 240, 230, 255), stroke_width=3, stroke_fill=(10, 6, 6, 255)); x += f.getlength(s)
    return np.array(im)


def cap_block(text, size=80, maxw=1000):
    """Büyük altyazı; sığmazsa iki satıra böler. [kelime] = altın."""
    f = ImageFont.truetype(F_POPB, size)
    words = text.split(' ')
    plain = lambda w: w.replace('[', '').replace(']', '')
    lines, cur = [], []
    for w in words:
        trial = ' '.join(plain(x) for x in cur + [w])
        if cur and f.getlength(trial) > maxw:
            lines.append(cur); cur = [w]
        else:
            cur.append(w)
    lines.append(cur)
    lh = int(size * 1.22); W2 = 1080; H2 = lh * len(lines) + 40
    im = Image.new('RGBA', (W2, H2), (0, 0, 0, 0))
    sh = Image.new('RGBA', (W2, H2), (0, 0, 0, 0)); sd = ImageDraw.Draw(sh); d = ImageDraw.Draw(im)
    gold = False
    for li, ws in enumerate(lines):
        segs = []; line_txt = ' '.join(ws)
        cur, k = '', gold
        for ch in line_txt:
            if ch in '[]':
                if cur: segs.append((cur, k))
                cur, k = '', ch == '['
            else:
                cur += ch
        if cur: segs.append((cur, k))
        gold = k
        full = ''.join(x for x, _ in segs); x = (W2 - f.getlength(full)) / 2; y = 16 + li * lh
        sd.text((x + 4, y + 6), full, font=f, fill=(0, 0, 0, 210))
        for seg, kk in segs:
            d.text((x, y), seg, font=f, fill=(255, 196, 96, 255) if kk else (248, 242, 232, 255), stroke_width=5, stroke_fill=(10, 6, 6, 255)); x += f.getlength(seg)
    sh = sh.filter(ImageFilter.GaussianBlur(10)); sh.alpha_composite(im)
    return np.array(sh)


def aura_rgba(col=(255, 226, 160)):
    w, h = 1080, 560
    f1, f2 = ImageFont.truetype(F_CIN, 250), ImageFont.truetype(F_CIN, 150)
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    dk = Image.new('RGBA', (w, h), (0, 0, 0, 0)); dd = ImageDraw.Draw(dk)
    dd.ellipse([140, 90, 940, 500], fill=(0, 0, 0, 150)); dk = dk.filter(ImageFilter.GaussianBlur(60)); im.alpha_composite(dk)
    gl = Image.new('RGBA', (w, h), (0, 0, 0, 0)); gd = ImageDraw.Draw(gl)
    TZ.ctext(gd, "+1000", 540, 40, f1, (255, 160, 50, 255), spacing=6); TZ.ctext(gd, "AURA", 540, 330, f2, (255, 160, 50, 255), spacing=40)
    gl = gl.filter(ImageFilter.GaussianBlur(26)); im.alpha_composite(gl); im.alpha_composite(gl)
    d = ImageDraw.Draw(im)
    TZ.ctext(d, "+1000", 540, 40, f1, col + (255,), spacing=6, stroke=3, sfill=(60, 30, 10, 255))
    TZ.ctext(d, "AURA", 540, 330, f2, col + (255,), spacing=40, stroke=2, sfill=(60, 30, 10, 255))
    return np.array(im)


def _old_aura_rgba(col=(255, 226, 160)):
    f = ImageFont.truetype(F_CIN, 124); w, h = 1080, 260
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); gl = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    TZ.ctext(ImageDraw.Draw(gl), "AURA +1000", 540, 50, f, (255, 170, 60, 255), spacing=8)
    gl = gl.filter(ImageFilter.GaussianBlur(22)); im.alpha_composite(gl); im.alpha_composite(gl)
    TZ.ctext(ImageDraw.Draw(im), "AURA +1000", 540, 50, f, col + (255,), spacing=8)
    return np.array(im)


def header_rgba():
    im = Image.new('RGBA', (1080, 80), (0, 0, 0, 0))
    TZ.ctext(ImageDraw.Draw(im), "TARİHİN EN AURA ANLARI  ·  #1", 540, 20, ImageFont.truetype(F_POP, 32), (236, 216, 186, 235), spacing=5)
    return np.array(im)


def end_rgba():
    im = Image.new('RGBA', (1080, 900), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    TZ.ctext(d, "SENCE EN AURA", 540, 30, ImageFont.truetype(F_CIN, 84), (255, 226, 160, 255), spacing=6)
    TZ.ctext(d, "HANGİSİ?", 540, 130, ImageFont.truetype(F_CIN, 84), (255, 226, 160, 255), spacing=6)
    return np.array(im)


def end_item(i, txt):
    im = Image.new('RGBA', (1080, 110), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((150, 10), str(i), font=ImageFont.truetype(F_CIN, 84), fill=(255, 196, 96, 255))
    d.text((250, 18), txt, font=ImageFont.truetype(F_POPB, 64), fill=(246, 240, 230, 255), stroke_width=3, stroke_fill=(10, 6, 6, 255))
    return np.array(im)


SHOT, DROP, PAPERS, NINETY = A.SHOT, A.DROP, A.PAPERS, A.NINETY
FATIH, CHAIN, LAND, F_ST = A.FATIH, A.CHAIN, A.LAND, A.F_ST
TITANIC, BOATS, BAND, BAND2, DEEP, T_ST = A.TITANIC, A.BOATS, A.BAND, A.BAND2, A.DEEP, A.T_ST
SEYIT, LIFT, FIRE, END = A.SEYIT, A.LIFT, A.FIRE, A.END
STAMPS = [(NINETY, FATIH), (F_ST, TITANIC), (T_ST, SEYIT), (FIRE, END)]
VIG = np.clip(1 - 0.5 * (((XX - 540) / 540) ** 2 + ((YY - 900) / 960) ** 2), 0.25, 1)[..., None].astype(np.float32)
_rng = np.random.default_rng(1)
GRAIN = [cv2.GaussianBlur(_rng.normal(0, 0.045, (H, W)).astype(np.float32), (0, 0), 0.7)[..., None] for _ in range(8)]
TONE_K = 1 / (1 - math.exp(-1.35 * 1.25))


def post(img, t):
    small = cv2.resize(img, (W // 4, H // 4), interpolation=cv2.INTER_AREA); br = np.clip(small - 0.7, 0, None)
    bloom = cv2.GaussianBlur(br, (0, 0), 2.5) * 0.6 + cv2.GaussianBlur(br, (0, 0), 7.5) * 0.9
    img = img + cv2.resize(bloom, (W, H)) * np.array([1, 0.82, 0.62], np.float32)
    img = (1 - np.exp(-1.35 * img)) * TONE_K
    lum = img.mean(-1, keepdims=True)
    img = img + (1 - lum) * np.array([-0.016, 0.008, 0.024], np.float32) + lum * np.array([0.03, 0.0, -0.03], np.float32)
    img = lum + (img - lum) * 0.9
    img = np.clip(img, 0, 1); img = img * 0.8 + img * img * (3 - 2 * img) * 0.2
    img = img * VIG + GRAIN[int(t * FPS) % 8]
    return np.clip(img, 0, 1)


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
    bt = A.beat(t)
    if bt > 0.02:                                                                       # vuruşta zum darbesi
        img = zoom(img, 1.0 + 0.025 * bt)
    img = post(img.astype(np.float32), t)
    fr = np.ascontiguousarray((img * 255).astype(np.uint8))
    if t > SIG_T - 0.3:
        k = min(1.0, (t - SIG_T + 0.3) / 0.6); yy = np.arange(1920)[:, None, None]
        fr[:] = (fr * (1 - 0.55 * k * np.clip((yy - 1250) / 300, 0, 1))).astype(np.uint8)
    if t < END:
        blit(fr, txt_img('hdr', header_rgba), 540, 215)
    ytop = 1330
    for a0, b0, text, y in CAPS[1:]:
        if a0 <= t < b0 and not text.startswith('Sence'):
            im = txt_img(('cb', text), lambda: cap_block(text))
            blit(fr, im, 540, ytop + im.shape[0] / 2, min(1.0, (t - a0) / 0.1, (b0 - t) / 0.1))
            ytop += im.shape[0] - 24
    for a0, b0 in STAMPS:
        if a0 <= t < b0:
            u = t - a0; im = txt_img(('aura2', a0 == T_ST), lambda: aura_rgba((246, 240, 230) if a0 == T_ST else (255, 226, 160)))
            sc = 1.0 + 0.35 * (1 - u / 0.22) ** 2 if u < 0.22 else 1.0 + 0.035 * bt
            if abs(sc - 1.0) > 0.003:
                im = cv2.resize(im, (int(im.shape[1] * sc), int(im.shape[0] * sc)), interpolation=cv2.INTER_LINEAR)
            blit(fr, im, 540, 560, min(1.0, u / 0.1))
    if t >= END:
        blit(fr, txt_img('end', end_rgba), 540, 700, min(1.0, (t - END) / 0.3))
        for i, s in enumerate(("Roosevelt", "Fatih'in gemileri", "Titanik orkestrası", "Seyit Onbaşı")):
            ti = END + 0.3 + i * 0.25
            if t >= ti:
                blit(fr, txt_img(('ei', i), lambda: end_item(i + 1, s)), 540, 850 + i * 112, min(1.0, (t - ti) / 0.15))
    signature(fr, t, SIG_T, (232, 160, 80))
    return fr
