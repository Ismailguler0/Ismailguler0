"""EŞİK – Lagari Hasan Çelebi, 16-bit sürüm denemesi (açılış sahnesi).
Tuval 360x640 (x3 büyütme), 2 kat çözünürlüklü yumuşatılmış voksel modeller, 5-6 tonlu gölge + kenar ışığı,
64 renklik palet + ince Bayer dither, daha çok duraklı gökyüzü."""
import math, sys, importlib.util
import numpy as np, cv2
from scipy.ndimage import gaussian_filter
sys.path.insert(0, '/home/user/Ismailguler0/.claude/skills/sekiz-bit-aksam-video/scripts')
from pix8 import signature, captions

_sp = importlib.util.spec_from_file_location('lag8', '/home/user/esik-araclar/lagari/lagari.py')
L = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(L)
KK = L.KK
DUR, FPS, SIG_T, CAPS, SFX, MUSIC = L.DUR, L.FPS, L.SIG_T, L.CAPS, L.SFX, L.MUSIC

W2, H2 = 360, 640
HZ2 = 184
SQ, ZS = KK.SQ, KK.ZS
B4 = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16
YY2, XX2 = np.mgrid[0:H2, 0:W2]
BAY2 = B4[YY2 % 4, XX2 % 4]


# ---------------------------------------------------------------- 2x yumuşak modeller + 6 tonlu gölge
def up2(S):
    """Voksel modeli 2 kat büyüt, kenarları yuvarlat (alfa bulanıklaştır + eşikle), rengi komşulardan doldur."""
    S2 = np.repeat(np.repeat(np.repeat(S, 2, 0), 2, 1), 2, 2).astype(np.float32)
    a = (S2[..., 3] > 0).astype(np.float32)
    sa = gaussian_filter(a, 0.9)
    m = sa > 0.5
    col = np.stack([gaussian_filter(S2[..., c] * a, 0.9) for c in range(3)], -1) / np.maximum(sa[..., None], 1e-4)
    out = np.zeros(S2.shape, np.float32)
    out[..., :3] = np.where(a[..., None] > 0, S2[..., :3], col)
    out[..., 3] = m * 255
    return out, gaussian_filter(m.astype(np.float32), 1.2)


def shade16(S, field, light=(-0.55, -0.6, 0.6)):
    gz, gy, gx = np.gradient(field)
    n = -np.stack([gx, gy, gz * 1.0], -1); n /= np.linalg.norm(n, axis=-1, keepdims=True) + 1e-6
    L_ = np.array(light); L_ /= np.linalg.norm(L_)
    d = np.clip(n @ L_, -1, 1)
    lum = 0.55 + 0.6 * np.clip(d, 0, 1) + 0.08 * np.clip(n[..., 2], 0, 1)
    lum = np.round(lum * 6) / 6                                        # 6 ton (8-bit'te 3)
    rim = np.clip(-(n @ np.array([0.7, 0.5, 0.2])), 0, 1)              # arka kenar ışığı
    c = S[..., :3] * lum[..., None] + (rim[..., None] > 0.82) * np.array((60, 40, 30))
    S = S.copy(); S[..., :3] = np.clip(c, 0, 255)
    return S.astype(np.uint8)


L.shade_bake = lambda S: S                                            # modelleri gölgesiz yeniden üret
def hi(fn, *a, **k):
    S = fn(*a, **k); S2, f = up2(S); return shade16(S2, f)


ROCKET, PLAT, KOSK = hi(L.rocket_model), hi(L.platform_model), hi(L.kosk_model)


def draw_stack(img, obj, S, wx, wy, own, cam, K=1.0, zoff=0.0):
    ccx, ccy, th, sx0, sy0 = cam
    nz, ny, nx = S.shape[:3]
    dx, dy = wx - ccx, wy - ccy; c0, s0 = math.cos(-th), math.sin(-th)
    rx, ry = dx * c0 - dy * s0, dx * s0 + dy * c0
    px, py = sx0 + rx * K, sy0 + ry * K * SQ
    phi = own - th; c, s = math.cos(phi), math.sin(phi)
    A = np.array([[K * c, -K * s, 0], [K * s * SQ, K * c * SQ, 0]], np.float64)
    R = math.hypot(nx, ny) * K / 2 + 2; top = (nz + abs(zoff)) * K * ZS
    x0, y0 = int(px - R) - 1, int(py - R - top) - 1; w, h = int(2 * R) + 3, int(2 * R + top) + 3
    for zz in range(nz):
        sl = S[zz]
        if not sl[..., 3].any():
            continue
        A2 = A.copy()
        A2[0, 2] = px - x0 - (A[0, 0] * (nx - 1) / 2 + A[0, 1] * (ny - 1) / 2)
        A2[1, 2] = py - y0 - (zz + zoff) * K * ZS - (A[1, 0] * (nx - 1) / 2 + A[1, 1] * (ny - 1) / 2)
        out = cv2.warpAffine(sl, A2, (w, h), flags=cv2.INTER_NEAREST, borderValue=(0, 0, 0, 0))
        xa, ya, xb, yb = max(0, x0), max(0, y0), min(W2, x0 + w), min(H2, y0 + h)
        if xa >= xb or ya >= yb:
            continue
        o = out[ya - y0:yb - y0, xa - x0:xb - x0]; m = o[..., 3] > 0
        img[ya:yb, xa:xb][m] = o[..., :3][m]; obj[ya:yb, xa:xb][m] = True


def outline(img, obj):
    d = cv2.dilate(obj.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
    img[d & ~obj] = (18, 14, 30)


def to_screen(wx, wy, cam, K):
    ccx, ccy, th, sx0, sy0 = cam
    dx, dy = wx - ccx, wy - ccy; c0, s0 = math.cos(-th), math.sin(-th)
    return sx0 + (dx * c0 - dy * s0) * K, sy0 + (dx * s0 + dy * c0) * K * SQ


def glow(img, x, y, r, col, a):
    d = np.hypot(XX2 - x, (YY2 - y) / 0.8) / max(1, r)
    m = (d < 1) & (BAY2 < (1 - d) * 0.9)
    img[m] = (img[m] * (1 - a) + np.array(col) * a).astype(np.uint8)


# ---------------------------------------------------------------- 16-bit gökyüzü + deniz
SKY = [(30, 24, 70), (52, 38, 104), (92, 62, 140), (150, 86, 150), (214, 108, 132), (240, 138, 118), (252, 172, 116), (255, 210, 140)]
_r = np.random.default_rng(4)
STARS = [(_r.uniform(0, W2), _r.uniform(0, HZ2 * 0.4), _r.random()) for _ in range(90)]


def sky(img, t, shift):
    for y in range(HZ2):
        u = y / HZ2 * (len(SKY) - 1); i = min(len(SKY) - 2, int(u)); f = u - i
        lvl = B4[y % 4, np.arange(W2) % 4] < f
        img[y] = np.where(lvl[:, None], SKY[i + 1], SKY[i])
    for x, y, d in STARS:
        if math.sin(t * (1 + 3 * d) + x) > -0.2:
            img[int(y), int(x)] = (255, 236, 200) if d > 0.6 else (170, 130, 190)
    cv2.circle(img, (284, HZ2 - 14), 24, (255, 222, 160), -1); cv2.circle(img, (284, HZ2 - 14), 18, (255, 240, 200), -1)
    glow(img, 284, HZ2 - 14, 70, (255, 200, 140), 0.25)
    for j in range(5):                                                 # ince bulut şeritleri
        cy = 40 + j * 22; cx = int((j * 97 + t * (4 + j)) % (W2 + 120)) - 60
        cv2.ellipse(img, (cx, cy), (50 + j * 8, 3), 0, 0, 360, (214, 108, 132) if j % 2 else (240, 138, 118), -1)
        cv2.ellipse(img, (cx + 10, cy - 1), (30, 2), 0, 0, 360, (255, 210, 140), -1)
    for (M, lights, chim), par, col, sc in ((KK.SKY_FAR, 0.5, (124, 80, 140), 1), (KK.SKY_NEAR, 1.0, (54, 38, 92), 2)):
        off = int(shift * 30 * par) % M.shape[1]
        Mr = np.roll(M, -off, axis=1)
        Mb = cv2.resize(Mr.astype(np.uint8), (Mr.shape[1] * 2, 40 * sc), interpolation=cv2.INTER_NEAREST)[:, :W2] > 0
        h = Mb.shape[0]
        reg = img[HZ2 - h:HZ2]; reg[Mb] = col
        if par == 1.0:
            for (lx, ly, ph) in lights:
                X = ((lx - off) % M.shape[1]) * 2; Y = ly * sc
                if X < W2 - 1 and math.sin(t * 3 + ph * 7) > 0.2:
                    reg[min(h - 1, Y), X:X + 2] = (255, 210, 140)


def make_sea():
    T = 128; yy, xx = np.mgrid[0:T, 0:T]
    b = B4[yy % 4, xx % 4]
    w = np.sin(xx / T * 2 * np.pi * 3 + np.sin(yy / T * 2 * np.pi * 2) * 1.5) * np.cos(yy / T * 2 * np.pi * 4)
    tile = np.zeros((T, T, 3), np.uint8); tile[:] = (20, 44, 92)
    for th, col in ((-0.2, (26, 60, 112)), (0.25, (36, 82, 136)), (0.6, (60, 116, 168)), (0.85, (120, 170, 210))):
        tile[(w > th) & (b < 0.6)] = col
    return tile


SEA = make_sea()


def sea(img, cam, K, t):
    ccx, ccy, th, sx0, sy0 = cam
    c, s = math.cos(-th), math.sin(-th)
    A = np.array([[K * c, -K * s, 0], [K * s * SQ, K * c * SQ, 0]], np.float64)
    ox, oy = ccx, ccy - 3 * t
    A[0, 2] = sx0 - (A[0, 0] * ox + A[0, 1] * oy); A[1, 2] = sy0 - (A[1, 0] * ox + A[1, 1] * oy)
    pl = cv2.warpAffine(SEA, A, (W2, H2), flags=cv2.INTER_NEAREST, borderMode=cv2.BORDER_WRAP)
    img[HZ2:] = pl[HZ2:]
    k = np.clip(1 - (np.arange(H2) - HZ2) / 40, 0, 1)[:, None]
    fogm = (BAY2 < k * 0.85) & (YY2 >= HZ2)
    img[fogm] = (214, 108, 132)
    sx = 284; ref = (YY2 >= HZ2) & (YY2 < HZ2 + 160) & (np.abs(XX2 - sx) < 10 + (YY2 - HZ2) * 0.05) & (BAY2 < 0.22 * (1 - (YY2 - HZ2) / 160)) & ((YY2 // 3) % 2 == 0)
    img[ref] = (255, 210, 140)                                         # güneş yansıması


# ---------------------------------------------------------------- 64 renk palet
PAL = None


def build_palette(sample):
    global PAL, LUT
    Z = sample.reshape(-1, 3).astype(np.float32)
    _, _, cent = cv2.kmeans(Z, 64, None, (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 20, 1.0), 3, cv2.KMEANS_PP_CENTERS)
    PAL = np.clip(cent, 0, 255)
    g = (np.arange(32) * 8 + 4).astype(np.float32)
    cube = np.stack(np.meshgrid(g, g, g, indexing='ij'), -1).reshape(-1, 3)
    LUT = PAL.astype(np.uint8)[np.argmin(((cube[:, None, :] - PAL[None]) ** 2).sum(-1), 1)].reshape(32, 32, 32, 3)


def pal16(img):
    img = np.clip(img.astype(np.int16) + ((BAY2[..., None] - 0.5) * 10).astype(np.int16), 0, 255).astype(np.uint8)
    q = img >> 3
    return LUT[q[..., 0], q[..., 1], q[..., 2]]


def flame(img, X, Y, t, L_=50):
    for k in range(36):
        a = k / 36
        jx = int(X + 5 * math.sin(t * 40 + k)); jy = int(Y + a * L_)
        c = (255, 246, 210) if a < 0.2 else (255, 214, 140) if a < 0.45 else (250, 120, 60) if a < 0.7 else (200, 50, 50)
        if 0 <= jx < W2 and 0 <= jy < H2:
            cv2.circle(img, (jx, jy), max(1, int(8 * (1 - a))), c, -1)
    glow(img, X, Y + 10, 60, (255, 210, 140), 0.45)


def smoke(img, X, Y, t, n=30):
    rng = np.random.default_rng(int(t * 8))
    for k in range(n):
        a = (t * 0.9 + k / n) % 1
        px = int(X + rng.uniform(-40, 40) * (0.4 + a)); py = int(Y + 50 * a)
        if 0 <= px < W2 and 0 <= py < H2:
            r = int(3 + 10 * a)
            cv2.circle(img, (px, py), r, (176, 168, 176), -1); cv2.circle(img, (px - r // 3, py - r // 3), max(1, r // 2), (226, 218, 214), -1)


def launch(t):
    K = 2.4 * 2 if t < 2.62 else 2.9 * 2
    rise = max(0.0, t - L.LIFT); alt = 34 * rise * rise + 40 * rise
    cam = (0, 4, 0.7 + t * 0.22, W2 / 2, 472 + min(280, alt * 2 * (K / 2) * ZS * 0.55))
    img = np.zeros((H2, W2, 3), np.uint8)
    sky(img, t, cam[2]); sea(img, cam, K / 2 * 1.0, t)
    obj = np.zeros((H2, W2), bool)
    draw_stack(img, obj, PLAT, 0, 0, 0, cam, K / 2)
    draw_stack(img, obj, KOSK, -68, -68, 0.4, cam, K / 2 * 0.9)
    draw_stack(img, obj, ROCKET, 0, 0, 0, cam, K / 2, zoff=(4 + alt) * 2)
    outline(img, obj)
    X, Y = to_screen(0, 0, cam, K / 2); Yb = Y - (4 + alt) * 2 * (K / 2) * ZS
    if t >= L.IGN:
        flame(img, X, Yb + 8, t, 50 if t < L.LIFT else 90)
        smoke(img, X, Y - 8, t)
    return img


def frame_at(t):
    img = launch(min(t, 7.2))
    if PAL is None:
        build_palette(np.concatenate([launch(1.0), launch(5.0), launch(6.6)], 0))
    img = pal16(img)
    fr = np.ascontiguousarray(cv2.resize(img, (1080, 1920), interpolation=cv2.INTER_NEAREST))
    captions(fr, t, CAPS)
    return fr
