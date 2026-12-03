"""Sinematik tarzda paranormal panel (sin.py ışık/film efektleriyle) + yan yana story düzeni."""
import sys, math, importlib.util
import numpy as np, cv2
from PIL import Image
sys.path.insert(0, '/home/user/esik-araclar/aura')
import sin as S
W, H = 1080, 1920


def para_cinematic():
    img = S.vgrad([(0, (6, 6, 10)), (1920, (10, 8, 12))])
    vx, vy = 540, 860                                                    # kaybolma noktası (koridor sonu)
    walls = [((0, 0), (vx - 170, vy - 300), (vx - 170, vy + 260), (0, 1920), (0.05, 0.045, 0.05)),
             ((1080, 0), (vx + 170, vy - 300), (vx + 170, vy + 260), (1080, 1920), (0.045, 0.04, 0.045))]
    for p0, p1, p2, p3, c in walls:
        cv2.fillPoly(img, [np.array([p0, p1, p2, p3], np.int32)], c)
    cv2.fillPoly(img, [np.array([(0, 1920), (vx - 170, vy + 260), (vx + 170, vy + 260), (1080, 1920)], np.int32)], (0.07, 0.05, 0.04))  # zemin
    for k in range(-6, 7):                                               # tahta çizgileri
        cv2.line(img, (vx + k * 28, vy + 260), (vx + k * 260, 1920), (0.035, 0.025, 0.02), 3, cv2.LINE_AA)
    for k in range(5):                                                   # duvar paneli çizgileri
        y = int(vy + 260 + (1920 - vy - 260) * (k / 5) ** 1.6)
        xl = int((vx - 170) * (1 - (y - vy - 260) / (1920 - vy - 260 + 1e-6)))
        cv2.line(img, (xl, y), (xl, y - 200 - k * 40), (0.03, 0.028, 0.03), 2, cv2.LINE_AA)
    dx0, dx1, dy0, dy1 = vx - 90, vx + 90, vy - 190, vy + 260            # kapı aralığı
    cv2.rectangle(img, (dx0, dy0), (dx1, dy1), (0.5, 0.05, 0.05), -1)
    S.light(img, vx, vy + 40, 150, (1.0, 0.12, 0.08), 0.95, 250)
    S.light(img, vx, vy + 420, 260, (0.9, 0.1, 0.06), 0.5, 120)          # zemine düşen kırmızı ışık
    def fig(d, s):                                                       # uzun, ince siluet
        f = (0, 0, 0, 255); x, yb = vx, dy1
        d.ellipse(S.P(s, [(x - 22, dy0 + 40), (x + 22, dy0 + 96)]), fill=f)
        d.polygon(S.P(s, [(x - 30, dy0 + 100), (x + 30, dy0 + 100), (x + 22, yb - 120), (x - 22, yb - 120)]), fill=f)
        d.polygon(S.P(s, [(x - 22, yb - 122), (x - 4, yb - 122), (x - 10, yb), (x - 22, yb)]), fill=f)
        d.polygon(S.P(s, [(x + 4, yb - 122), (x + 22, yb - 122), (x + 22, yb), (x + 10, yb)]), fill=f)
        d.line(S.P(s, [(x - 28, dy0 + 110), (x - 46, dy0 + 260), (x - 40, dy0 + 360)]), fill=f, width=14 * s)
        d.line(S.P(s, [(x + 28, dy0 + 110), (x + 46, dy0 + 260), (x + 40, dy0 + 360)]), fill=f, width=14 * s)
    L = S.layer(fig); a = L[..., 3]
    img[:] = img * (1 - a[..., None]) + np.float32(0.005) * a[..., None]
    img += np.array([1.0, 0.2, 0.15], np.float32) * (S.rim_of(a, 4, 0) * 0.9 + S.rim_of(a, -4, 0) * 0.9)[..., None]
    for ex in (vx - 8, vx + 8):                                          # bembeyaz gözler
        cv2.circle(img, (ex, dy0 + 66), 3, (1.6, 1.6, 1.5), -1, cv2.LINE_AA)
        S.light(img, ex, dy0 + 66, 8, (1.0, 1.0, 1.0), 0.25)
    wx = 150                                                             # soldan ay ışığı (pencere)
    cv2.rectangle(img, (40, 520), (240, 860), (0.12, 0.16, 0.25), -1)
    cv2.line(img, (140, 520), (140, 860), (0.02, 0.02, 0.03), 8); cv2.line(img, (40, 690), (240, 690), (0.02, 0.02, 0.03), 8)
    beam = np.zeros((H, W), np.float32)
    cv2.fillPoly(beam, [np.array([(40, 860), (240, 860), (720, 1700), (300, 1800)], np.int32)], 1)
    beam = cv2.GaussianBlur(beam, (0, 0), 30)
    img += np.array([0.25, 0.35, 0.55], np.float32) * (beam * 0.35)[..., None]
    rng = np.random.default_rng(5)
    for _ in range(90):                                                  # ışıkta toz
        x, y = rng.uniform(80, 700), rng.uniform(800, 1750)
        if beam[int(y), int(x)] > 0.2:
            cv2.circle(img, (int(x), int(y)), 2, (0.6, 0.7, 0.9), -1, cv2.LINE_AA)
    fog = cv2.GaussianBlur((rng.random((H // 8, W // 8)) * 1.0).astype(np.float32), (0, 0), 3)
    fog = cv2.resize(fog, (W, H)) * np.clip((np.arange(H)[:, None] - 1300) / 500, 0, 1)
    img += np.array([0.3, 0.28, 0.35], np.float32) * (fog * 0.25)[..., None]
    out = S.post(img.astype(np.float32), 0.0)
    return (out * 255).astype(np.uint8)


if __name__ == '__main__':
    arr = para_cinematic()
    Image.fromarray(arr).save(sys.argv[1] + '/para_sinematik_panel.jpg', quality=93)
    print('ok')
