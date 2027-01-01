"""Ortak araçlar: çizim tuvali (2x örnekleme), maskeler, kamera, film efekti, altyazı."""
import math
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
YY, XX = np.mgrid[0:H, 0:W].astype(np.float32)
FD = '/home/user/esik-araclar/fontlar/node_modules/@expo-google-fonts/'


def font(rel, size):
    return ImageFont.truetype(FD + rel, size)


def sm(e):
    e = min(1.0, max(0.0, float(e))); return e * e * (3 - 2 * e)


def ssa(e):
    e = np.clip(e, 0, 1); return e * e * (3 - 2 * e)


def C(*c):
    return np.array(c, np.float32) / 255.0


def gauss(cx, cy, sx, sy=None, ang=0.0, h=H, w=W):
    sy = sx if sy is None else sy
    if h == H and w == W:
        X, Y = XX - cx, YY - cy
    else:
        Yg, Xg = np.mgrid[0:h, 0:w].astype(np.float32); X, Y = Xg - cx, Yg - cy
    if ang:
        ca, sa = math.cos(ang), math.sin(ang); X, Y = X * ca + Y * sa, -X * sa + Y * ca
    return np.exp(-(X / sx) ** 2 - (Y / sy) ** 2).astype(np.float32)


def vgrad(c0, c1, y0=0, y1=H, h=H, w=W):
    t = np.clip((np.arange(h, dtype=np.float32) - y0) / max(1, y1 - y0), 0, 1)[:, None, None]
    return np.broadcast_to(c0 * (1 - t) + c1 * t, (h, w, 3)).copy()


def lay(base, rgba):
    """RGBA (float, düz) katmanı tabanın üstüne koy."""
    a = rgba[..., 3:4]
    return base * (1 - a) + rgba[..., :3] * a


def add_glow(img, g, color, k=1.0):
    return img + g[..., None] * color * k


class Cv:
    """2x örneklemeli PIL tuvali; koordinatlar 1x birimde."""

    def __init__(self, w, h, bg=(0, 0, 0, 0), k=2):
        self.k, self.w, self.h = k, w, h
        self.im = Image.new('RGBA', (w * k, h * k), bg)

    def _dr(self, fill):
        if fill is not None and len(fill) == 4 and fill[3] < 255:
            l = Image.new('RGBA', self.im.size, (0, 0, 0, 0)); return l, ImageDraw.Draw(l)
        return None, ImageDraw.Draw(self.im)

    def _ok(self, l):
        if l is not None:
            self.im = Image.alpha_composite(self.im, l)

    def P(self, pts):
        return [(x * self.k, y * self.k) for x, y in pts]

    def poly(self, pts, fill):
        l, d = self._dr(fill); d.polygon(self.P(pts), fill=fill); self._ok(l)

    def ell(self, cx, cy, rx, ry, fill=None, outline=None, width=0):
        l, d = self._dr(fill or outline); k = self.k
        d.ellipse([(cx - rx) * k, (cy - ry) * k, (cx + rx) * k, (cy + ry) * k], fill=fill, outline=outline, width=int(width * k)); self._ok(l)

    def rect(self, x0, y0, x1, y1, fill, r=0):
        if x1 <= x0 or y1 <= y0:
            return
        fill = tuple(int(v) for v in fill)
        l, d = self._dr(fill); k = self.k
        if r:
            d.rounded_rectangle([x0 * k, y0 * k, x1 * k, y1 * k], r * k, fill=fill)
        else:
            d.rectangle([x0 * k, y0 * k, x1 * k, y1 * k], fill=fill)
        self._ok(l)

    def line(self, pts, fill, width):
        l, d = self._dr(fill); d.line(self.P(pts), fill=fill, width=max(1, int(width * self.k)), joint='curve'); self._ok(l)

    def arc(self, cx, cy, rx, ry, a0, a1, fill, width):
        l, d = self._dr(fill); k = self.k
        d.arc([(cx - rx) * k, (cy - ry) * k, (cx + rx) * k, (cy + ry) * k], a0, a1, fill=fill, width=max(1, int(width * k))); self._ok(l)

    def text(self, x, y, s, fnt, fill, anchor='mm'):
        l, d = self._dr(fill)
        f2 = ImageFont.truetype(fnt.path, int(fnt.size * self.k))
        d.text((x * self.k, y * self.k), s, font=f2, fill=fill, anchor=anchor); self._ok(l)

    def paste(self, other, blur=0.0):
        im = other.im
        if blur:
            im = im.filter(ImageFilter.GaussianBlur(blur * self.k))
        self.im = Image.alpha_composite(self.im, im)

    def sub(self):
        return Cv(self.w, self.h, (0, 0, 0, 0), self.k)

    def arr(self):
        return np.asarray(self.im.resize((self.w, self.h), Image.LANCZOS)).astype(np.float32) / 255.0


def spline(pts, n=16, closed=True):
    """Catmull-Rom yumuşak eğri."""
    P = list(pts); out = []
    m = len(P)
    rng = range(m) if closed else range(m - 1)
    for i in rng:
        p0 = P[(i - 1) % m] if closed or i > 0 else P[0]
        p1 = P[i]; p2 = P[(i + 1) % m]
        p3 = P[(i + 2) % m] if closed or i + 2 < m else P[-1]
        for j in range(n):
            t = j / n; t2, t3 = t * t, t * t * t
            out.append(tuple(0.5 * ((2 * p1[k]) + (-p0[k] + p2[k]) * t + (2 * p0[k] - 5 * p1[k] + 4 * p2[k] - p3[k]) * t2 + (-p0[k] + 3 * p1[k] - 3 * p2[k] + p3[k]) * t3) for k in range(2)))
    if not closed:
        out.append(P[-1])
    return out


def mask_poly(pts, blur=0.0, h=H, w=W):
    m = np.zeros((h, w), np.uint8)
    cv2.fillPoly(m, [np.round(np.array(pts) * 4).astype(np.int32)], 255, cv2.LINE_AA, shift=2)
    m = m.astype(np.float32) / 255
    return cv2.GaussianBlur(m, (0, 0), blur) if blur else m


def cam(img, z=1.0, cx=W / 2, cy=H / 2, dx=0.0, dy=0.0, rot=0.0):
    M = cv2.getRotationMatrix2D((cx, cy), rot, z); M[0, 2] += dx; M[1, 2] += dy
    return cv2.warpAffine(img, M, (img.shape[1], img.shape[0]), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)


def noise_tex(w, h, cell, seed, oct=4):
    rng = np.random.default_rng(seed); out = np.zeros((h, w), np.float32); amp = 1.0; tot = 0
    for o in range(oct):
        c = max(2, int(cell / 2 ** o))
        g = rng.random((h // c + 3, w // c + 3)).astype(np.float32)
        out += amp * cv2.resize(g, (w + 3 * c, h + 3 * c), interpolation=cv2.INTER_CUBIC)[:h, :w]; tot += amp; amp *= 0.5
    out /= tot
    return (out - out.min()) / (out.max() - out.min() + 1e-6)


_FOG = None


def fog(t, speed=30.0, seed=7):
    global _FOG
    if _FOG is None:
        _FOG = noise_tex(W * 2, H, 260, seed)
    ox = int((t * speed) % W)
    return _FOG[:, ox:ox + W]


def bottom_dark(img, k=0.33):
    return img * (1 - k * ssa((YY - 1150) / 500))[..., None]


def bokeh(base, spots, seed=3):
    """Bulanık oda arka planı üzerine yumuşak ışık diskleri."""
    img = base.copy()
    rng = np.random.default_rng(seed)
    for (cx, cy, r, c, a) in spots:
        img += gauss(cx, cy, r)[..., None] * c * a
    return img


# ---------------------------------------------------------------- film efekti
VIG = np.clip(1 - 0.5 * (((XX - W / 2) / (W / 2)) ** 2 * 0.55 + ((YY - H / 2) / (H / 2)) ** 2 * 0.45) * 1.25, 0.25, 1)[..., None].astype(np.float32)
_rg = np.random.default_rng(11)
GRAIN = [cv2.GaussianBlur(_rg.normal(0, 0.05, (H, W)).astype(np.float32), (0, 0), 0.7)[..., None] for _ in range(8)]
TINT = np.array([1.0, 0.82, 0.62], np.float32)
LUMW = np.array([0.299, 0.587, 0.114], np.float32)
BARS = 118


def post(img, fi):
    img = np.maximum(img, 0).astype(np.float32)
    q = cv2.resize(img, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
    br = np.clip(q - 0.7, 0, None)
    b = cv2.GaussianBlur(br, (0, 0), 2.5) * 0.6 + cv2.GaussianBlur(br, (0, 0), 7.5) * 0.9
    x = img + cv2.resize(b, (W, H), interpolation=cv2.INTER_LINEAR) * TINT
    x = (1 - np.exp(-1.35 * x)) / (1 - math.exp(-1.35 * 1.25))
    x = np.clip(x, 0, 1)
    lum = (x * LUMW).sum(2, keepdims=True)
    x = x + (1 - lum) ** 2 * np.array([-0.025, 0.008, 0.03], np.float32) + lum ** 2 * np.array([0.03, 0.01, -0.03], np.float32)
    x = lum + (x - lum) * 0.88
    x = np.clip(x, 0, 1)
    x = x * 0.8 + (x * x * (3 - 2 * x)) * 0.2
    x = x * VIG + GRAIN[fi % 8]
    x = np.clip(x, 0, 1)
    x[:BARS] = 0; x[H - BARS:] = 0
    return x


# ---------------------------------------------------------------- altyazı (film görünümü)
F_SUB = font('poppins/500Medium/Poppins_500Medium.ttf', 58)
_SUBC = {}


def sub_sprite(txt):
    if txt in _SUBC:
        return _SUBC[txt]
    w = int(F_SUB.getlength(txt)) + 60; h = 110
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((w / 2, h / 2), txt, font=F_SUB, fill=(0, 0, 0, 200), anchor='mm', stroke_width=2, stroke_fill=(0, 0, 0, 200))
    sh = im.filter(ImageFilter.GaussianBlur(7))
    im2 = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d2 = ImageDraw.Draw(im2)
    d2.text((w / 2, h / 2), txt, font=F_SUB, fill=(246, 240, 230, 255), anchor='mm', stroke_width=2, stroke_fill=(20, 16, 14, 255))
    out = Image.alpha_composite(sh, im2)
    a = np.asarray(out).astype(np.float32) / 255
    _SUBC[txt] = a
    return a


def draw_sub(fr, txt, alpha, y=1300):
    s = sub_sprite(txt); h, w = s.shape[:2]
    x0 = W // 2 - w // 2; y0 = y - h // 2
    a = s[..., 3:4] * alpha
    fr[y0:y0 + h, x0:x0 + w] = fr[y0:y0 + h, x0:x0 + w] * (1 - a) + s[..., :3] * a
    return fr
