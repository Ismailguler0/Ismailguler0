"""EŞİK – Tarihin En Aura Anları #1 · İZOMETRİK PİKSEL tarzı (270x480 → x4 = 1080x1920).
Zamanlama, yazılar ve efektler aura.py ile aynı."""
import math, sys, importlib.util
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, '/home/user/Ismailguler0/.claude/skills/sekiz-bit-aksam-video/scripts')
_sp = importlib.util.spec_from_file_location('aura8', '/home/user/esik-araclar/aura/aura.py')
A = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(A)
from pix8 import signature, blit

DUR, FPS, SIG_T = A.DUR, A.FPS, A.SIG_T
SFX, MUSIC, CAPS = A.SFX, A.MUSIC, A.CAPS
SHOT, DROP, PAPERS, NINETY = A.SHOT, A.DROP, A.PAPERS, A.NINETY
FATIH, CHAIN, LAND, F_ST = A.FATIH, A.CHAIN, A.LAND, A.F_ST
TITANIC, BOATS, BAND, BAND2, DEEP, T_ST = A.TITANIC, A.BOATS, A.BAND, A.BAND2, A.DEEP, A.T_ST
SEYIT, LIFT, FIRE, END = A.SEYIT, A.LIFT, A.FIRE, A.END
CW, CH = 270, 480
FD = '/home/user/esik-araclar/fontlar/node_modules/@expo-google-fonts/'
F_PIX = FD + 'pixelify-sans/700Bold/PixelifySans_700Bold.ttf'
F_POPB = FD + 'poppins/700Bold/Poppins_700Bold.ttf'
BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16
BAY = BAYER[np.mgrid[0:CH, 0:CW][0] % 4, np.mgrid[0:CH, 0:CW][1] % 4]
OUTL = (26, 16, 34)
SKIN, SKIN_L, SKIN_D = (236, 188, 150), (220, 164, 124), (200, 140, 104)
DUSK = [(40, 30, 84), (88, 54, 124), (176, 80, 122), (238, 132, 98), (252, 168, 108)]
NIGHT = [(8, 8, 24), (18, 18, 46), (34, 30, 70), (60, 42, 96)]
SUNSET = [(60, 26, 50), (130, 44, 60), (220, 90, 70), (250, 150, 90), (255, 196, 120)]


def ss(e):
    e = min(1.0, max(0.0, e)); return e * e * (3 - 2 * e)


def shade(c, f):
    return tuple(int(min(255, v * f)) for v in c)


def sky(stops, t, stars=0, seed=5):
    img = np.zeros((CH, CW, 3), np.uint8)
    for y in range(CH):
        u = y / CH * (len(stops) - 1); i = min(len(stops) - 2, int(u)); f = u - i
        img[y] = np.where((BAYER[y % 4, np.arange(CW) % 4] < f)[:, None], stops[i + 1], stops[i])
    rng = np.random.default_rng(seed)
    for _ in range(stars):
        x, y, p = int(rng.uniform(0, CW)), int(rng.uniform(0, 260)), rng.random()
        if math.sin(t * 3 + p * 30) > -0.4:
            img[y, x] = (255, 236, 190)
    return img


def clouds(img, t, cols, ys=(70, 120, 390, 430)):
    for k, y in enumerate(ys):
        x = int((k * 90 + t * (4 + k)) % (CW + 120)) - 60
        cv2.ellipse(img, (x, y), (34 + k * 6, 5), 0, 0, 360, cols[k % len(cols)], -1)


def glow(img, x, y, r, col, a=0.35):
    yy, xx = np.mgrid[0:CH, 0:CW]
    d = np.hypot(xx - x, (yy - y) / 0.8) / max(1, r)
    m = (d < 1) & (BAY < (1 - d) * 0.9)
    img[m] = (img[m] * (1 - a) + np.array(col) * a).astype(np.uint8)


def flash(img, col, k):
    img[:] = (img * (1 - k) + np.array(col) * k).astype(np.uint8)


class Iso:
    def __init__(self, img, ox, oy, U=2):
        self.img, self.OX, self.OY, self.U = img, ox, oy, U

    def p(self, x, y, z):
        U = self.U
        return (int(round(self.OX + (x - y) * U)), int(round(self.OY + (x + y) * U / 2 - z * U)))

    def box(self, x, y, z, w, d, h, top, left=None, right=None, outline=OUTL):
        if h <= 0 or w <= 0 or d <= 0:
            return
        left = left or shade(top, 0.72); right = right or shade(top, 0.86)
        A_ = self.p(x, y, z + h); B = self.p(x + w, y, z + h); C = self.p(x + w, y + d, z + h); D = self.p(x, y + d, z + h)
        Cb = self.p(x + w, y + d, z); Db = self.p(x, y + d, z); Bb = self.p(x + w, y, z)
        cv2.fillPoly(self.img, [np.array([D, C, Cb, Db])], left)
        cv2.fillPoly(self.img, [np.array([C, B, Bb, Cb])], right)
        cv2.fillPoly(self.img, [np.array([A_, B, C, D])], top)
        if outline:
            cv2.polylines(self.img, [np.array([A_, B, Bb, Cb, Db, D])], True, outline, 1)

    def island(self, x, y, w, d, top=(120, 160, 80), soil=(110, 74, 60), layers=6, roots=True):
        for k in range(layers):
            s = 3 + k * 3
            self.box(x + s, y + s, -6 - (k + 1) * 6, w - 2 * s, d - 2 * s, 6, shade(soil, 0.9 - k * 0.05), shade(soil, 0.8 - k * 0.05), shade(soil, 0.65 - k * 0.04), None)
        self.box(x, y, -6, w, d, 6, top, soil, shade(soil, 0.75))
        if roots:
            for k in range(0, int(w), 5):
                a, b = self.p(x + k, y + d, -6)
                cv2.line(self.img, (a, b), (a + (k % 3) - 1, b + 4 + (k * 7) % 9), shade(soil, 0.55), 1)

    def water(self, x, y, w, d, t, top=(30, 78, 118), side=(18, 50, 84), hl=(120, 180, 210)):
        self.box(x, y, -6, w, d, 6, top, side, shade(side, 0.8))
        rng = np.random.default_rng(int(t * 4))
        for _ in range(int(w * d / 60)):
            px, py = rng.uniform(x, x + w), rng.uniform(y, y + d)
            a, b = self.p(px, py, 0)
            if 0 <= b < CH and 0 <= a < CW - 3:
                self.img[b, a:a + 3] = hl

    def person(self, x, y, z, coat, hat=None, arm='down', h=1.0, must=False, skin=SKIN, legs=None):
        lg = legs or shade(coat, 0.6)
        self.box(x, y, z, 1.4, 1.4, 4 * h, lg); self.box(x + 1.6, y, z, 1.4, 1.4, 4 * h, lg)
        self.box(x - 0.2, y - 0.2, z + 4 * h, 3.4, 1.8, 4.6 * h, coat)
        self.box(x + 0.2, y - 0.1, z + 8.6 * h, 2.6, 1.8, 2.8 * h, skin, SKIN_D, SKIN_L)
        if must:
            a, b = self.p(x + 1.5, y + 1.7, z + 9.3 * h); self.img[b, a - 1:a + 2] = (90, 60, 44)
        if hat == 'fez':
            self.box(x + 0.5, y + 0.1, z + 11.4 * h, 2, 1.4, 1.6 * h, (200, 40, 40))
        elif hat == 'kabalak':
            self.box(x - 0.1, y - 0.3, z + 11.2 * h, 3.2, 2.4, 1.4 * h, (120, 130, 70))
        elif hat == 'cap':
            self.box(x - 0.1, y - 0.2, z + 11.2 * h, 3.2, 2.2, 1.0 * h, (34, 30, 44))
        elif hat == 'hair':
            self.box(x + 0.1, y - 0.2, z + 11.2 * h, 2.8, 2.2, 0.8 * h, (92, 62, 44))
        if arm == 'up':
            self.box(x + 3.2, y + 0.2, z + 7 * h, 1.2, 1.2, 6 * h, coat); self.box(x + 3.2, y + 0.2, z + 13 * h, 1.4, 1.4, 1.4 * h, skin)
        elif arm == 'chest':
            self.box(x + 0.4, y + 1.5, z + 6.4 * h, 1.6, 0.8, 1.6 * h, skin)
        elif arm == 'pull':
            self.box(x - 2.4, y + 0.3, z + 7 * h, 2.4, 1.0, 1.0 * h, coat)


def ship(I, x, y, z, s=1.0, sail=(246, 242, 232), flag=(226, 52, 44), hull=(110, 74, 52)):
    I.box(x, y, z, 16 * s, 4 * s, 3 * s, shade(hull, 1.2), hull, shade(hull, 0.85))
    I.box(x + 7 * s, y + 1.5 * s, z + 3 * s, 0.8, 0.8, 14 * s, (70, 46, 34))
    a = I.p(x + 7.4 * s, y + 1.9 * s, z + 17 * s); b = I.p(x + 7.4 * s, y + 1.9 * s, z + 6 * s); c = I.p(x + 14 * s, y + 1.9 * s, z + 6 * s)
    cv2.fillPoly(I.img, [np.array([a, b, c])], sail); cv2.polylines(I.img, [np.array([a, b, c])], True, OUTL, 1)
    f = I.p(x + 7.4 * s, y + 1.9 * s, z + 17 * s); cv2.rectangle(I.img, (f[0], f[1] - 3), (f[0] + 4, f[1]), flag, -1)
    for k in range(5):
        p0 = I.p(x + 2 * s + k * 3 * s, y + 4 * s, z + 1 * s); cv2.line(I.img, p0, (p0[0] - 2, p0[1] + 4), (200, 140, 104), 1)


def sparkles(img, t, cx, cy, r, n=16, col=(255, 236, 190)):
    for k in range(n):
        a = k / n * 6.28 + t * 0.6; rr = r + 6 * math.sin(t * 3 + k)
        x, y = int(cx + math.cos(a) * rr), int(cy + math.sin(a) * rr * 0.45)
        if 0 <= x < CW and 0 <= y < CH and (k + int(t * 8)) % 3:
            img[y, x] = col


# ================================================================= 1) ROOSEVELT
def stage(I, t, on, cheer):
    I.island(-34, -30, 66, 62)
    I.box(-28, -26, 0, 54, 34, 3, (170, 112, 80), (120, 78, 60), (96, 60, 50))
    for k in range(-28, 26, 4):
        cv2.line(I.img, I.p(k, -26, 3), I.p(k, 8, 3), (150, 98, 70), 1)
    I.box(-28, -28, 3, 54, 2, 40, shade((150, 26, 30), 0.8 + 0.3 * on), (110, 20, 26), shade((150, 26, 30), 0.7 + 0.3 * on))
    for k in range(-26, 26, 4):
        cv2.line(I.img, I.p(k, -26, 4), I.p(k, -26, 42), (100, 18, 24), 1)
    for k in range(-28, 26, 8):
        q = I.p(k + 4, -26, 40); cv2.ellipse(I.img, q, (9, 6), 0, 0, 180, (246, 242, 232), -1); cv2.ellipse(I.img, q, (6, 4), 0, 0, 180, (226, 52, 44), -1)


def roosevelt(I, t, pose, hurt):
    suit, suit_l = (44, 46, 66), (60, 64, 88)
    x, y, z = -4, -16, 3
    I.box(x, y, z, 2.6, 3, 10, (30, 28, 44)); I.box(x + 3.4, y, z, 2.6, 3, 10, (30, 28, 44))
    I.box(x - 1, y - 0.5, z + 10, 8, 4, 12, suit_l, suit, shade(suit_l, 0.85))
    a, b = I.p(x + 3, y + 3.5, z + 21); cv2.line(I.img, (a, b), (a, b + 12), (246, 242, 232), 2); cv2.line(I.img, (a, b + 2), (a, b + 14), (226, 52, 44), 1)
    I.box(x + 0.5, y, z + 22, 5, 4, 7, SKIN, SKIN_D, SKIN_L)
    I.box(x + 0.5, y, z + 29, 5, 4, 1.4, (92, 62, 44))
    fx, fy = I.p(x + 3, y + 4, z + 25)
    I.img[fy - 2, fx - 4:fx + 5] = (110, 70, 50); I.img[fy - 1, fx - 3:fx + 4] = (110, 70, 50)
    for gx in (fx - 3, fx + 2):
        cv2.rectangle(I.img, (gx - 1, fy - 6), (gx + 2, fy - 4), (20, 16, 40), 1)
    if pose == 'fist':
        I.box(x + 7, y + 0.5, z + 18, 2.2, 2.2, 13, suit_l, suit); I.box(x + 7, y + 0.5, z + 31, 2.6, 2.6, 2.6, SKIN, SKIN_D, SKIN_L)
    elif pose == 'chest':
        I.box(x + 0.5, y + 3.5, z + 14, 3, 1.4, 3, SKIN, SKIN_D, SKIN_L)
    if hurt:
        hx, hy = I.p(x + 1, y + 3.5, z + 17)
        cv2.circle(I.img, (hx, hy), 2, (226, 52, 44), -1)
        if int(t * 6) % 2: I.img[hy, hx] = (255, 236, 190)


def s_roosevelt(t):
    if PAPERS <= t < NINETY:
        return s_papers(t)
    on = 1.0 if t >= DROP else 0.0
    img = sky(DUSK if on else [(20, 16, 40), (40, 30, 84), (88, 54, 124), (160, 80, 130)], t, 30)
    clouds(img, t, [(220, 110, 120), (160, 80, 130)])
    bob = 2 * math.sin(t * 1.4)
    sh = A.shake(t, SHOT, 0.5, 4)
    I = Iso(img, 135 + sh, 250 + bob, 2.6)
    if on:
        glow(img, 130, 170, 70, (255, 214, 120), 0.35)
        for k in range(10):                                                            # ışık huzmeleri
            a = -1.57 + (k - 4.5) * 0.18 + 0.05 * math.sin(t)
            cv2.line(img, (130, 170), (int(130 + math.cos(a) * 160), int(170 + math.sin(a) * 160)), (255, 200, 130), 1)
    stage(I, t, on, t >= NINETY)
    pose = 'fist' if t >= DROP else ('chest' if t >= SHOT else 'down')
    roosevelt(I, t, pose, t >= SHOT)
    I.box(-8, -8, 3, 14, 5, 15, (150, 96, 70), (110, 70, 50), (130, 84, 60))           # kürsü
    gx, gy = I.p(-1, -3, 11); cv2.circle(img, (gx, gy), 2, (255, 214, 60), -1)
    cols = [(60, 120, 160), (160, 80, 130), (120, 130, 70), (220, 110, 120), (200, 160, 90)]
    for k in range(9):                                                                 # kalabalık
        x, y = -30 + k * 7, 12 + (k % 2) * 7
        hop = 1.5 * abs(math.sin(t * 7 + k)) if t >= NINETY else 0
        I.person(x, y, hop, cols[k % 5], 'hair' if k % 2 else 'cap', 'up' if (t >= NINETY and k % 2 == 0) else 'down', 0.9)
    if SHOT <= t < SHOT + 0.12:
        a, b = I.p(-26, 26, 8); cv2.circle(img, (a, b), 6, (255, 236, 190), -1); flash(img, (255, 236, 190), 0.4)
    if t >= DROP and t < DROP + 0.15:
        flash(img, (255, 236, 190), 0.5 * (1 - (t - DROP) / 0.15))
    if t >= NINETY:
        cx, cy = 222, 190                                                              # saat
        cv2.circle(img, (cx, cy), 16, (246, 242, 232), -1); cv2.circle(img, (cx, cy), 16, OUTL, 1)
        a = (t - NINETY) * 6
        cv2.line(img, (cx, cy), (int(cx + 12 * math.sin(a)), int(cy - 12 * math.cos(a))), OUTL, 1)
        cv2.line(img, (cx, cy), (int(cx + 7 * math.sin(a / 12)), int(cy - 7 * math.cos(a / 12))), (226, 52, 44), 2)
    return img


def s_papers(t):
    u = t - PAPERS
    img = sky([(40, 28, 24), (70, 46, 34), (110, 70, 50)], t)
    I = Iso(img, 135, 250 + 2 * math.sin(t * 1.4), 4)
    I.island(-22, -22, 44, 40, (150, 96, 70), (110, 70, 50), 4)
    glow(img, 135, 220, 80, (255, 214, 140), 0.25)
    for k in range(5):
        I.box(-12 + k * 0.4, -14 + k * 0.4, k * 0.8, 22, 26, 0.8, (246, 242, 232) if k == 4 else (214, 206, 188), (190, 180, 160), (200, 190, 170))
    for j in range(8):
        cv2.line(img, I.p(-9, -11 + j * 3, 4), I.p(7, -11 + j * 3, 4), (150, 146, 140), 1)
    hx, hy = I.p(1, -1, 4)
    cv2.circle(img, (hx, hy), 5, (110, 70, 50), -1); cv2.circle(img, (hx, hy), 3, (20, 16, 40), -1)
    k = 0.5 + 0.5 * math.sin(t * 8); cv2.circle(img, (hx, hy), int(9 + 3 * k), (226, 52, 44), 1)
    I.box(-12, 14, 0, 16, 5, 3, (60, 64, 76), (40, 40, 52), (50, 52, 64))
    if u < 0.12:
        flash(img, (255, 236, 190), 0.4)
    return img


# ================================================================= 2) FATİH
def s_fatih(t):
    if t >= LAND:
        return s_land(t)
    img = sky(DUSK, t, 20)
    cv2.circle(img, (70, 150), 18, (255, 200, 130), -1); glow(img, 70, 150, 50, (255, 200, 130), 0.3)
    clouds(img, t, [(220, 110, 120), (160, 80, 130)])
    sx = A.shake(t, CHAIN, 0.4, 4)
    I = Iso(img, 135 + sx, 230 + 2 * math.sin(t * 1.4), 2)
    I.island(-40, -40, 80, 80, (120, 160, 80), (110, 74, 60), 6)
    I.water(-36, -30, 72, 66, t)
    I.box(-40, -40, 0, 80, 10, 4, (190, 170, 140), (150, 130, 100), (170, 150, 120))   # kuzey kıyı (surlar)
    for k in range(-38, 40, 10):
        I.box(k, -40, 4, 6, 6, 12, (170, 150, 120), (130, 112, 90), (150, 130, 104))
    I.box(10, -38, 4, 14, 8, 6, (190, 170, 140)); a, b = I.p(17, -34, 13); cv2.ellipse(img, (a, b), (9, 7), 0, 180, 360, (170, 150, 120), -1)
    for k in range(-34, 38, 5):                                                        # zincir
        a, b = I.p(k, 6, 0.6 + 0.4 * math.sin(k + t)); cv2.ellipse(img, (a, b), (2, 1), 0, 0, 360, (200, 204, 212), 1)
    for k in range(-30, 38, 14):
        I.box(k, 5, 0, 2, 2, 1.5, (110, 70, 50))
    ship(I, -10, -20, 0, 0.8, (150, 26, 30), (255, 214, 60))
    ship(I, 14, -24, 0, 0.7, (150, 26, 30), (255, 214, 60))
    gy = 34 - min(t - FATIH, CHAIN - FATIH) / (CHAIN - FATIH) * 22 + (1.5 * math.exp(-(t - CHAIN) * 5) if t > CHAIN else 0)
    ship(I, -12, gy, 0, 1.0)
    if t >= CHAIN:
        a, b = I.p(-4, gy, 22); cv2.putText(img, "!", (a, b), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (226, 52, 44), 2)
    I.box(-40, 26, 0, 10, 14, 3, (120, 160, 80))                                      # Osmanlı çadırları
    for k in range(2):
        a, b = I.p(-36, 30 + k * 6, 3); cv2.fillPoly(img, [np.array([(a - 6, b), (a + 6, b), (a, b - 9)])], (226, 52, 44))
    return img


def s_land(t):
    u = t - LAND
    img = sky(NIGHT, t, 70)
    cv2.circle(img, (205, 90), 22, (255, 236, 190), -1); glow(img, 205, 90, 60, (255, 236, 190), 0.25)
    I = Iso(img, 135, 240 + 2 * math.sin(t * 1.4), 2.2)
    I.island(-36, -36, 72, 72, (90, 130, 70), (90, 60, 50), 6)
    hz = lambda x: 18 * math.exp(-((x) / 18) ** 2)
    for k in range(-34, 36, 4):                                                        # tepe (basamaklı)
        h = hz(k + 2)
        I.box(k, -20, 0, 4, 30, h, (90, 130, 70), (70, 100, 56), (80, 116, 62), None)
        I.box(k, -6, h, 4, 2, 0.8, (150, 96, 70))                                      # kızak
    for j in range(3):
        p = (u * 0.13 + j * 0.34) % 1.0; x = -40 + p * 76
        ship(I, x - 8, -7, hz(x) + 0.8, 0.7)
        for m in range(3):
            fx = x + 6 + m * 3; I.person(fx, 2, hz(fx), (150, 26, 30), 'fez', 'pull', 0.7)
        a, b = I.p(x + 14, 1, hz(x + 14) + 12); cv2.circle(img, (a, b), 2, (255, 120, 40), -1); glow(img, a, b, 18, (255, 200, 130), 0.35)
    I.water(-36, 20, 72, 16, t, (24, 60, 100), (14, 40, 70))
    if u < 0.15:
        flash(img, (255, 236, 190), 0.6 * (1 - u / 0.15))
    return img


# ================================================================= 3) TİTANİK
def titanic(I, sink, tilt):
    def seg(x0, w, z0, h, col, y0=-3, d=6):
        z = z0 - sink - tilt * (x0 + w / 2)
        if z < 0:
            h += z; z = 0
        I.box(x0, y0, z, w, d, h, col)
    for x0 in range(-36, 36, 3):
        seg(x0, 3, 0, 2, (150, 26, 30))
        seg(x0, 3, 2, 5, (44, 42, 56))
    for x0 in range(-28, 28, 3):
        seg(x0, 3, 7, 3, (246, 242, 232), -2, 4)
    for x0 in range(-20, 20, 3):
        seg(x0, 3, 10, 2, (220, 224, 230), -1.5, 3)
    for k in range(4):
        x0 = -16 + k * 9
        seg(x0, 3, 12, 9, (250, 150, 110), -0.5, 2)
        seg(x0, 3, 21, 2, (20, 16, 30), -0.5, 2)


def s_titanic(t):
    if BAND <= t < DEEP:
        return s_band(t)
    img = sky(NIGHT, t, 90)
    cv2.circle(img, (210, 70), 14, (230, 236, 246), -1); glow(img, 210, 70, 40, (200, 210, 240), 0.2)
    I = Iso(img, 135, 250 + 2 * math.sin(t * 1.4), 2.4)
    I.water(-44, -30, 88, 60, t, (18, 50, 84), (10, 30, 54), (90, 140, 190))
    if t < BAND:
        sink, tilt = 0.5 + (t - TITANIC) * 0.5, 0.04 + (t - TITANIC) * 0.025
    else:
        sink, tilt = 4 + (t - DEEP) * 2.0, 0.16 + (t - DEEP) * 0.07
    titanic(I, sink, tilt)
    flick = (int(t * 9) % 11) != 0
    rng = np.random.default_rng(2)
    for k in range(40):                                                                # pencere ışıkları
        x = rng.uniform(-34, 34); z = rng.uniform(3, 11) - sink - tilt * x
        if z > 0.5 and flick:
            a, b = I.p(x, 3, z)
            if 0 <= b < CH and 0 <= a < CW: img[b, a] = (255, 214, 60)
    if t >= BOATS:
        for k, (bx, by) in enumerate(((-30, 20), (22, 22))):
            x = bx + (k * 2 - 1) * (t - BOATS) * 2.5
            I.box(x, by, 0, 7, 3, 1.4, (246, 242, 232))
            for j in range(3):
                I.person(x + 0.5 + j * 2.2, by + 0.6, 1.4, (60, 64, 76), None, 'down', 0.45)
            a, b = I.p(x + 7, by, 4); cv2.circle(img, (a, b), 1, (255, 214, 60), -1); glow(img, a, b, 10, (255, 200, 130), 0.3)
    return img


def s_band(t):
    u = t - BAND
    img = sky(NIGHT, t, 90)
    I = Iso(img, 135, 250, 3.4)
    I.water(-40, -40, 80, 80, t, (18, 50, 84), (10, 30, 54), (90, 140, 190))
    I.box(-24, -18, 0, 48, 30, 4, (150, 98, 70), (110, 70, 50), (130, 84, 60))         # güverte
    for k in range(-24, 24, 3):
        cv2.line(img, I.p(k, -18, 4), I.p(k, 12, 4), (120, 78, 56), 1)
    for k in range(-24, 25, 4):
        I.box(k, -18, 4, 0.6, 0.6, 5, (246, 242, 232))
    I.box(-24, -18, 9, 48, 0.8, 0.8, (246, 242, 232))
    flick = (int(t * 8) % 13) != 0
    for lx in (-20, 18):
        I.box(lx, -14, 4, 1, 1, 16, (60, 64, 76))
        a, b = I.p(lx + 0.5, -13.5, 21); cv2.circle(img, (a, b), 3, (255, 214, 60) if flick else (120, 100, 60), -1)
        if flick: glow(img, a, b, 30, (255, 200, 130), 0.3)
    for i, x in enumerate((-15, -6, 3, 12)):
        I.person(x, -6, 4, (20, 18, 30), 'cap', 'down', 1.0)
        if i == 1:
            I.box(x + 0.4, -4, 4, 2.2, 1.4, 6, (150, 96, 70))
            a, b = I.p(x + 2, -3, 8 + math.sin(t * 4)); cv2.line(img, (a - 9, b - 2), (a + 9, b + 2), (246, 242, 232), 1)
        else:
            I.box(x - 0.6, -4.6, 10.6, 2.2, 1.2, 1.2, (150, 96, 70))
            b0 = math.sin(t * 6 + i) * 3
            a, b = I.p(x + 1 + b0, -4, 11); cv2.line(img, (a - 8, b - 5), (a + 8, b + 5), (246, 242, 232), 1)
    for k in range(7):                                                                 # notalar
        p = (u * 0.4 + k / 7) % 1.0; nx = int(40 + k * 32 + 10 * math.sin(p * 6 + k)); ny = int(170 - p * 140)
        cv2.circle(img, (nx, ny), 2, (255, 236, 190), -1); cv2.line(img, (nx + 2, ny), (nx + 2, ny - 8), (255, 236, 190), 1)
    ang = 3 + u * 0.8
    M = cv2.getRotationMatrix2D((135, 260), -ang, 1.0)
    img = cv2.warpAffine(img, M, (CW, CH), flags=cv2.INTER_NEAREST, borderMode=cv2.BORDER_REPLICATE)
    if not flick:
        img = (img * 0.55).astype(np.uint8)
    return img


# ================================================================= 4) SEYİT ONBAŞI
def s_seyit(t):
    img = sky(SUNSET, t, 10)
    cv2.circle(img, (200, 200), 20, (255, 214, 140), -1); glow(img, 200, 200, 60, (255, 200, 130), 0.3)
    sx = A.shake(t, SEYIT, 0.5, 4) + A.shake(t, FIRE, 0.4, 4)
    I = Iso(img, 132 + sx, 262 + 2 * math.sin(t * 1.4), 2.7)
    I.water(-24, -28, 48, 8, t, (60, 90, 120), (40, 60, 90), (255, 200, 130))
    for k, bx in enumerate((-20, -4, 12)):                                             # zırhlılar
        I.box(bx, -26, 0, 9, 3, 2, (100, 106, 118)); I.box(bx + 3, -25.5, 2, 4, 2, 2, (100, 106, 118)); I.box(bx + 4, -25, 4, 1, 1, 3, (80, 84, 92))
        if (t * 1.3 + k * 0.7) % 2.0 < 0.1:
            a, b = I.p(bx + 9, -26, 2); cv2.circle(img, (a, b), 3, (255, 236, 190), -1)
    I.island(-24, -20, 48, 44, (150, 156, 168), (110, 106, 100), 6)
    for k in range(-24, 24, 4):                                                        # taş derz
        cv2.line(img, I.p(k, -20, 0), I.p(k, 24, 0), (120, 126, 136), 1)
    for k in range(-24, 24, 6):
        I.box(k, -20, 0, 4, 3, 4, (170, 176, 186))
    I.box(16, -14, 0, 2, 2, 22, (60, 64, 76)); I.box(6, -14, 20, 12, 1.4, 1.4, (60, 64, 76))   # kırık vinç
    u = t - SEYIT
    if u < 0.9:
        a, b = I.p(12, -14, 20); r = int(4 + u * 26)
        cv2.circle(img, (a, b), r, (255, 120, 40), -1); cv2.circle(img, (a, b), max(1, r - 6), (255, 236, 190), -1)
        if u < 0.15: flash(img, (255, 236, 190), 0.5)
    for k in range(4):
        a, b = I.p(14, -14, 22 + ((u * 10 + k * 6) % 30)); cv2.circle(img, (a + k, b), 4, (110, 106, 118), -1)
    rec = 2 * math.exp(-(t - FIRE) * 6) if t >= FIRE else 0
    I.box(-22 - rec, -6, 0, 3, 6, 3, (70, 46, 34))
    I.box(-20 - rec, -5, 3, 18, 3, 3, (44, 40, 60), (30, 28, 44), (40, 38, 54))        # top
    kh = (120, 130, 70)
    if t < LIFT:
        I.box(2, 4, 0, 8, 3, 3, (170, 176, 186)); I.box(9.5, 4.2, 0.2, 1.4, 2.6, 2.6, (255, 200, 130))
        I.person(6, 10, 0, kh, 'kabalak', 'down', 1.3, True, legs=(80, 88, 50))
    elif t < FIRE:
        e = ss((t - LIFT) / 1.3)
        I.person(6, 10, 0, kh, 'kabalak', 'down', 1.3 - 0.15 * (1 - e), True, legs=(80, 88, 50))
        I.box(3, 9, 3 + e * 14, 8, 3, 3, (170, 176, 186)); I.box(10.5, 9.2, 3.2 + e * 14, 1.4, 2.6, 2.6, (255, 200, 130))
    else:
        I.person(6, 10, 0, kh, 'kabalak', 'up', 1.3, True, legs=(80, 88, 50))
        v = t - FIRE
        a, b = I.p(-2, -3.5, 4.5)
        if v < 0.25:
            cv2.circle(img, (a + 6, b - 4), 10, (255, 236, 190), -1); cv2.circle(img, (a + 6, b - 4), 15, (255, 120, 40), 2)
            flash(img, (255, 236, 190), 0.4 * (1 - v / 0.25))
        for k in range(4):
            cv2.circle(img, (int(a + 8 + v * 30 + k * 6), int(b - 6 - v * 20 - k * 4)), int(4 + v * 6), (150, 146, 150), -1)
        if 0.4 < v < 1.3:
            c, d = I.p(0, -26, 4); r = int((v - 0.4) * 14)
            cv2.circle(img, (c, d), r, (255, 120, 40), -1); cv2.circle(img, (c, d), max(1, r - 3), (255, 236, 190), -1)
    return img


# ================================================================= SON
def s_end(t):
    img = sky(NIGHT, t, 90)
    clouds(img, t, [(60, 42, 96), (34, 30, 70)], (300, 340, 400, 440))
    return img


# ================================================================= yazılar
_T = {}


def T(key, fn):
    if key not in _T: _T[key] = fn()
    return _T[key]


def pix_text(txt, size, col, stroke=6):
    f = ImageFont.truetype(F_PIX, size); w = int(f.getlength(txt)) + 4 * stroke + 20; h = size + 4 * stroke + 20
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); ImageDraw.Draw(im).text((10 + 2 * stroke, 10), txt, font=f, fill=col + (255,), stroke_width=stroke, stroke_fill=OUTL + (255,))
    return np.array(im)


def cap_rgba(text, size=56):
    f = ImageFont.truetype(F_POPB, size); segs, cur, k = [], '', False
    for ch in text:
        if ch in '[]':
            if cur: segs.append((cur, k))
            cur, k = '', ch == '['
        else:
            cur += ch
    if cur: segs.append((cur, k))
    full = ''.join(s for s, _ in segs); w = int(f.getlength(full)) + 40; h = size + 40
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); x = 20
    for s, kk in segs:
        d.text((x, 10), s, font=f, fill=(255, 150, 60, 255) if kk else (250, 240, 226, 255), stroke_width=5, stroke_fill=OUTL + (255,)); x += f.getlength(s)
    return np.array(im)


STAMPS = [(NINETY, FATIH), (F_ST, TITANIC), (T_ST, SEYIT), (FIRE, END)]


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
    if bt > 0.4 and t < END:                                                            # vuruşta 1 piksel zıplama
        img = np.roll(img, -1, 0)
    fr = np.ascontiguousarray(cv2.resize(img, (1080, 1920), interpolation=cv2.INTER_NEAREST))
    if t > SIG_T - 0.3:
        k = min(1.0, (t - SIG_T + 0.3) / 0.6); yy = np.arange(1920)[:, None, None]
        fr[:] = (fr * (1 - 0.55 * k * np.clip((yy - 1250) / 300, 0, 1))).astype(np.uint8)
    if t < END:
        blit(fr, T('hdr', lambda: pix_text("TARİHİN EN AURA ANLARI #1", 44, (255, 236, 190), 4)), 540, 215)
    for a0, b0, text, y in CAPS[1:]:
        if a0 <= t < b0 and not text.startswith('Sence'):
            yy = 1395 if y == A.CY1 else (1478 if y == A.CY2 else y)
            blit(fr, T(('c', text), lambda: cap_rgba(text)), 540, yy, min(1.0, (t - a0) / 0.1, (b0 - t) / 0.1))
    for a0, b0 in STAMPS:
        if a0 <= t < b0:
            u = t - a0
            im = T(('a', a0 == T_ST), lambda: pix_text("AURA +1000", 136, (246, 242, 232) if a0 == T_ST else (255, 214, 60), 9))
            yy = 350 - 8 * bt - (70 * (1 - u / 0.2) ** 2 if u < 0.2 else 0)
            blit(fr, im, 540, yy, min(1.0, u / 0.1))
    if LIFT + 0.65 <= t < FIRE:
        blit(fr, T('kg', lambda: cap_rgba("[215 KG]", 110)), 540, 640 + A.shake(t, LIFT + 0.65, 0.3, 10))
    if t >= END:
        blit(fr, T('e1', lambda: pix_text("SENCE EN AURA", 100, (255, 214, 60), 8)), 540, 560, min(1.0, (t - END) / 0.3))
        blit(fr, T('e2', lambda: pix_text("HANGİSİ?", 100, (255, 214, 60), 8)), 540, 680, min(1.0, (t - END) / 0.3))
        for i, s in enumerate(("1 Roosevelt", "2 Fatih'in gemileri", "3 Titanik orkestrası", "4 Seyit Onbaşı")):
            ti = END + 0.3 + i * 0.25
            if t >= ti:
                blit(fr, T(('ei', i), lambda: pix_text(s, 64, (250, 240, 226), 6)), 540, 850 + i * 100, min(1.0, (t - ti) / 0.15))
    signature(fr, t, SIG_T)
    return fr
