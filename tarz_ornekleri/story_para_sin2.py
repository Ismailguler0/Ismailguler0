"""Piksel paranormal sahnenin AYNI düzeni, sinematik tarzda (ev, kırmızı pencere + siluet, kuru ağaç, ay, sis)."""
import sys, math
import numpy as np, cv2
from PIL import Image
sys.path.insert(0, '/home/user/esik-araclar/aura')
import sin as S
W, H = 1080, 1920
K = 6                                                                    # piksel tuvali (180x320) -> 1080x1920


def P(pts):
    return np.array([(int(x * K), int(y * K)) for x, y in pts], np.int32)


def para_cinematic2():
    img = S.vgrad([(0, (4, 3, 10)), (700, (14, 9, 24)), (1440, (32, 16, 40))])
    rng = np.random.default_rng(3)
    for _ in range(120):                                                 # yıldızlar
        x, y = rng.uniform(0, W), rng.uniform(0, 960); b = rng.uniform(0.3, 0.9)
        cv2.circle(img, (int(x), int(y)), 1 + int(b > 0.8), (b, b, b * 1.1), -1, cv2.LINE_AA)
    S.light(img, 140 * K, 50 * K, 160, (0.6, 0.65, 0.85), 0.5)             # ay
    cv2.circle(img, (140 * K, 50 * K), 14 * K, (1.05, 1.05, 1.1), -1, cv2.LINE_AA)
    cl = np.zeros((H, W), np.float32); cv2.ellipse(cl, (128 * K, 54 * K), (30 * K, 5 * K), 0, 0, 360, 1, -1)
    cl = cv2.GaussianBlur(cl, (0, 0), 14)                                   # ayın önünde yumuşak bulut
    img[:] = img * (1 - 0.85 * cl[..., None]) + np.array([0.08, 0.06, 0.12], np.float32) * (0.85 * cl[..., None])
    img[240 * K:] = np.array([0.04, 0.03, 0.045], np.float32)               # zemin
    house = P([(30, 240), (30, 150), (90, 104), (150, 150), (150, 240)])
    roof = P([(22, 152), (90, 98), (158, 152)])
    def lay_house(d, s):
        d.polygon([(x * s, y * s) for x, y in house], fill=(52, 42, 54, 255))
        d.polygon([(x * s, y * s) for x, y in roof], fill=(30, 24, 34, 255))
        d.rectangle([110 * K * s, 112 * K * s, 122 * K * s, 140 * K * s], fill=(34, 26, 36, 255))   # baca
        for k in range(9):                                                                          # tahta kaplama çizgileri
            y = (156 + k * 9) * K
            d.line([(30 * K * s, y * s), (150 * K * s, y * s)], fill=(40, 32, 42, 255), width=3 * s)
    L = S.layer(lay_house)
    key = (0.1 + 0.42 * S.g2(140 * K, 50 * K, 900, 900)).astype(np.float32)
    S.comp_lit(img, L, key, (0.45, 0.5, 0.75), 0.7, dx=-7, dy=6)                                   # ay kenar ışığı
    for (x, y) in ((46, 172), (114, 172)):                                                          # karanlık camlar
        cv2.rectangle(img, (x * K, y * K), ((x + 18) * K, (y + 22) * K), (0.01, 0.008, 0.012), -1)
        cv2.line(img, (x * K, (y + 11) * K), ((x + 18) * K, (y + 11) * K), (0.06, 0.05, 0.06), 6)
        cv2.line(img, ((x + 9) * K, y * K), ((x + 9) * K, (y + 22) * K), (0.06, 0.05, 0.06), 6)
    x0, y0, x1, y1 = 80 * K, 122 * K, 100 * K, 146 * K                                              # kırmızı ışıklı pencere
    cv2.rectangle(img, (x0, y0), (x1, y1), (0.9, 0.08, 0.06), -1)
    S.light(img, 90 * K, 134 * K, 160, (1.0, 0.12, 0.08), 0.9)
    S.light(img, 90 * K, 134 * K, 420, (0.8, 0.08, 0.06), 0.22)
    cv2.ellipse(img, (90 * K, 132 * K), (5 * K, 6 * K), 0, 0, 360, (0.005, 0.003, 0.005), -1, cv2.LINE_AA)   # siluet baş
    cv2.rectangle(img, (85 * K, 137 * K), (95 * K, y1), (0.005, 0.003, 0.005), -1)                            # omuzlar
    for ex in (88, 92):                                                                                        # bembeyaz gözler
        cv2.circle(img, (ex * K, 131 * K), 4, (1.8, 1.8, 1.7), -1, cv2.LINE_AA)
        S.light(img, ex * K, 131 * K, 10, (1.0, 1.0, 1.0), 0.3)
    cv2.line(img, (x0, (y0 + y1) // 2), (x1, (y0 + y1) // 2), (0.05, 0.01, 0.01), 5)                         # pencere kayıtları
    cv2.rectangle(img, (82 * K, 200 * K), (98 * K, 240 * K), (0.005, 0.004, 0.006), -1)                       # aralık kapı
    cv2.line(img, (98 * K, 200 * K), (104 * K, 240 * K), (0.35, 0.06, 0.06), 5)
    S.light(img, 96 * K, 238 * K, 90, (0.9, 0.1, 0.06), 0.35, 30)
    def lay_tree(d, s):                                                                                         # kuru ağaç
        f = (8, 6, 10, 255)
        d.line([(170 * K * s, 240 * K * s), (164 * K * s, 150 * K * s)], fill=f, width=20 * s)
        for a, l in ((-2.2, 22), (-1.0, 18), (-2.8, 14), (-0.6, 12)):
            d.line([(166 * K * s, 170 * K * s), ((166 + math.cos(a) * l) * K * s, (170 + math.sin(a) * l) * K * s)], fill=f, width=10 * s)
    T = S.layer(lay_tree); S.comp_sil(img, T, (0.5, 0.55, 0.8), 0.8, dx=-6, dy=4)
    fog = cv2.GaussianBlur(rng.random((H // 10, W // 10)).astype(np.float32), (0, 0), 2.5)                     # sis
    fog = cv2.resize(fog, (W, H)) * np.clip((np.arange(H)[:, None] - 1180) / 300, 0, 1)
    img += np.array([0.3, 0.28, 0.36], np.float32) * (fog * 0.6)[..., None]
    out = S.post(img.astype(np.float32), 0.0)
    return (out * 255).astype(np.uint8)


if __name__ == '__main__':
    Image.fromarray(para_cinematic2()).save(sys.argv[1] + '/para_sinematik2.jpg', quality=93); print('ok')
