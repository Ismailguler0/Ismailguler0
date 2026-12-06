"""Gerçek İstanbul simidi: ince, burgulu (iki kol), pekmezli koyu kızıl-kahve kabuk, bol susam, parlak."""
import math
from functools import lru_cache
import numpy as np, cv2


@lru_cache(None)
def sprite(R=130, squash=0.82, seed=3):
    """RGBA float dizi, boyut (2R+8)x(2R+8). R: dış yarıçap (piksel)."""
    k = 3                                                                       # süper örnekleme
    S = (2 * R + 8) * k
    yy, xx = np.mgrid[0:S, 0:S].astype(np.float32)
    cx = cy = S / 2
    X = (xx - cx) / (R * k); Y = (yy - cy) / (R * k * squash)
    rho = np.hypot(X, Y); th = np.arctan2(Y, X)
    Rc, r = 0.78, 0.21                                                          # kolun merkez çemberi ve kalınlığı
    q = (rho - Rc) / r
    inside = np.clip((1 - np.abs(q)) * 40, 0, 1)
    h = np.sqrt(np.clip(1 - q ** 2, 0, 1))
    # yüzey normali (yaklaşık): radyal bileşen q, yukarı bileşen h; ışık sol üstten
    nx = q * np.cos(th); ny = q * np.sin(th) * squash
    lx, ly, lz = -0.45, -0.55, 0.70
    shade = np.clip(nx * lx + ny * ly + h * lz, 0, 1)
    # burgu: iki kolun çapraz oluk çizgileri
    N = 16
    ph = th * N + q * 2.6
    tw = 0.5 + 0.5 * np.cos(ph)
    groove = np.clip((0.22 - tw) / 0.22, 0, 1)
    strand = 0.5 + 0.5 * np.sin(ph)                                             # kol üzerinde yuvarlak şişkinlik
    base = np.array([126, 50, 22], np.float32) / 255
    lite = np.array([200, 106, 46], np.float32) / 255
    col = base[None, None] * (1 - shade[..., None]) + lite[None, None] * shade[..., None]
    col *= (0.82 + 0.22 * strand)[..., None]
    col *= (1 - 0.55 * groove)[..., None]
    # susam: kabuğun üstüne sık, oluklarda daha az
    rng = np.random.default_rng(seed)
    ses = np.zeros((S, S), np.float32); sesh = np.zeros((S, S), np.float32)
    for _ in range(int(10 * R)):
        a = rng.uniform(0, 2 * math.pi); qq = rng.uniform(-0.92, 0.92)
        if 0.5 + 0.5 * math.cos(a * N + qq * 2.6) < 0.18 and rng.random() < 0.8:
            continue
        rr = (Rc + qq * r)
        px = cx + math.cos(a) * rr * R * k; py = cy + math.sin(a) * rr * R * k * squash
        ang = math.degrees(a) + 90 + rng.normal(0, 35)
        ax = rng.uniform(2.2, 3.0) * k * R / 130; ay = ax * 0.55
        cv2.ellipse(sesh, (int(px + 1.2 * k), int(py + 1.5 * k)), (int(ax), int(ay)), ang, 0, 360, 1.0, -1, cv2.LINE_AA)
        cv2.ellipse(ses, (int(px), int(py)), (int(ax), int(ay)), ang, 0, 360, rng.uniform(0.85, 1.0), -1, cv2.LINE_AA)
    sesc = np.array([238, 214, 164], np.float32) / 255
    col *= (1 - 0.35 * np.clip(sesh - ses, 0, 1))[..., None]
    col = col * (1 - ses[..., None]) + ses[..., None] * sesc[None, None] * (0.75 + 0.35 * shade[..., None])
    # pekmez parlaklığı
    spec = np.clip(shade - 0.86, 0, 1) / 0.14
    col += (spec ** 2 * 0.35)[..., None] * (1 - ses[..., None])
    # deliğin içi ve alt kenar gölgesi (iç duvar)
    inner = np.clip((-q - 0.55) * 3, 0, 1) * (Y < 0)
    col *= (1 - 0.35 * inner)[..., None]
    out = np.dstack([np.clip(col, 0, 1), inside]).astype(np.float32)
    out = cv2.resize(out, (S // k, S // k), interpolation=cv2.INTER_AREA)
    return out


def paste(img, spr, cx, cy, scale=1.0, rot=0.0, alpha=1.0):
    """Simidi görüntüye (float RGB) yerleştir."""
    h, w = spr.shape[:2]
    M = cv2.getRotationMatrix2D((w / 2, h / 2), rot, scale)
    M[0, 2] += cx - w / 2; M[1, 2] += cy - h / 2
    L = cv2.warpAffine(spr, M, (img.shape[1], img.shape[0]), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
    a = L[..., 3:4] * alpha
    return img * (1 - a) + L[..., :3] * a
