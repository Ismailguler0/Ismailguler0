"""Martı çizimleri (sarı bacaklı martı: beyaz baş, gri sırt, siyah kanat uçları, sarı gaga + kırmızı benek, sarı göz).
Yerel koordinatlar: ayak dibi (0,0), sağa bakıyor, gövde boyu ~420 birim. s = ölçek."""
import math
from common import *

WHITE = (238, 240, 245, 255); SHADE = (196, 204, 216, 255); GREY = (140, 150, 166, 255); GREYD = (104, 114, 130, 255)
BLACK = (26, 26, 30, 255); YEL = (238, 196, 62, 255); YELD = (196, 150, 40, 255); RED = (208, 56, 40, 255)


class T:
    def __init__(self, ox, oy, s, flip=False):
        self.ox, self.oy, self.s, self.f = ox, oy, s, -1 if flip else 1

    def __call__(self, pts):
        return [(self.ox + self.f * x * self.s, self.oy + y * self.s) for x, y in pts]

    def p(self, x, y):
        return self.ox + self.f * x * self.s, self.oy + y * self.s


def _col(c, sil):
    return sil if sil is not None else c


def side(cv, ox, oy, s, flip=False, head='side', beak=0.0, sil=None, legs=True, eye_glow=False, angry=True):
    """Duran martı, yandan. head='front' -> baş kameraya dönük (iki göz). beak 0..1 gaga açıklığı (bağırma)."""
    t = T(ox, oy, s, flip); S = lambda c: _col(c, sil)
    if legs:
        for x0, x1 in ((-4, -12), (24, 20)):
            cv.line(t([(x0, -70), (x1, -4)]), S(YELD), max(1, 7 * s))
            cv.poly(t([(x1 - 4, 0), (x1 + 24, 2), (x1 + 2, -10)]), S(YELD))
    body = spline([(-172, -120), (-90, -150), (10, -176), (78, -172), (104, -132), (86, -88), (24, -62), (-70, -76), (-150, -106)])
    cv.poly(t(body), S(WHITE))
    if sil is None:
        cv.poly(t(spline([(98, -110), (60, -70), (-20, -64), (-110, -90), (-30, -84), (50, -88)])), SHADE)
    wing = spline([(48, -168), (-30, -160), (-120, -142), (-236, -116), (-196, -104), (-100, -96), (-20, -102), (36, -124)])
    cv.poly(t(wing), S(GREY))
    cv.poly(t([(-160, -134), (-238, -116), (-204, -104), (-160, -106)]), S(BLACK))
    if sil is None:
        cv.ell(*t.p(-214, -112), 5 * s, 2.6 * s, WHITE)
        cv.line(t(spline([(-160, -104), (-100, -97), (-30, -103), (30, -122)], closed=False)), WHITE, max(1, 4 * s))
        for k in range(3):
            x = -30 - k * 36
            cv.line(t([(x, -152 + k * 5), (x - 36, -122 + k * 3)]), GREYD, max(1, 2 * s))
    if head == 'side':
        cv.poly(t(spline([(10, -176), (40, -198), (62, -224), (100, -228), (128, -206), (120, -170), (104, -134), (60, -150)])), S(WHITE))
        cv.poly(t(spline([(56, -236), (78, -266), (112, -268), (134, -250), (142, -226), (128, -202), (98, -192), (62, -204)])), S(WHITE))
        o = beak * (36 if sil is not None else 22)
        cv.poly(t([(134, -246), (190, -238), (200, -228 - o * 0.2), (190, -224 - o * 0.3), (138, -226)]), S(YEL))
        cv.poly(t([(138, -224), (186, -222 + o), (178, -212 + o), (158, -215 + o * 0.6), (138, -216)]), S(YEL))
        if beak > 0.05 and sil is None:
            cv.poly(t([(142, -225), (188, -224 - o * 0.3), (184, -222 + o), (146, -218)]), S((110, 34, 34, 255)))
        ex, ey = t.p(110, -240)
        if sil is None:
            cv.ell(*t.p(174, -216 + o * 0.9), 4.5 * s, 3.6 * s, RED)
            cv.ell(ex, ey, 8.5 * s, 8.5 * s, RED)
            cv.ell(ex, ey, 6.6 * s, 6.6 * s, (255, 240, 170, 255) if eye_glow else (246, 214, 80, 255))
            cv.ell(ex + t.f * 0.8 * s, ey + 0.5 * s, 2.6 * s, 2.6 * s, BLACK)
            cv.ell(ex + t.f * 2 * s, ey - 1.5 * s, 1.1 * s, 1.1 * s, (255, 255, 255, 255))
            if angry:
                cv.poly(t([(96, -262), (128, -256), (124, -242), (98, -247)]), WHITE)                                # çatık kapak
                cv.line(t([(97, -248), (125, -242)]), (120, 126, 140, 255), max(1, 2.4 * s))
        elif eye_glow:
            cv.ell(ex, ey, 4.5 * s, 3.2 * s, (255, 226, 120, 255))
    else:
        cv.poly(t(spline([(10, -176), (40, -198), (56, -222), (128, -222), (124, -170), (104, -134), (60, -150)])), S(WHITE))
        cx, cy = t.p(92, -232)
        cv.ell(cx, cy, 50 * s, 42 * s, S(WHITE))
        cv.poly([(cx - 12 * s, cy + 2 * s), (cx + 12 * s, cy + 2 * s), (cx + 6 * s, cy + 30 * s), (cx, cy + 38 * s), (cx - 6 * s, cy + 30 * s)], S(YEL))
        if sil is None:
            cv.line([(cx, cy + 4 * s), (cx, cy + 34 * s)], YELD, max(1, 1.4 * s))
            cv.ell(cx + 4 * s, cy + 28 * s, 3 * s, 3 * s, RED)
        for sx in (-1, 1):
            ex, ey = cx + sx * 26 * s, cy - 6 * s
            if sil is None:
                cv.ell(ex, ey, 8 * s, 8 * s, RED)
                cv.ell(ex, ey, 6.2 * s, 6.2 * s, (255, 240, 170, 255) if eye_glow else (246, 214, 80, 255))
                cv.ell(ex, ey + 0.5 * s, 2.6 * s, 2.6 * s, BLACK); cv.ell(ex + 1.2 * s, ey - 1.6 * s, 1.1 * s, 1.1 * s, (255, 255, 255, 255))
                cv.poly([(ex - 12 * s, ey - 18 * s), (ex + 12 * s, ey - 18 * s), (ex + sx * 11 * s, ey - 9 * s + sx * 0), (ex - sx * 11 * s, ey - 3 * s)], WHITE)
                cv.line([(ex - sx * 11 * s, ey - 3 * s), (ex + sx * 11 * s, ey - 9 * s)], (120, 126, 140, 255), max(1, 2.4 * s))
            elif eye_glow:
                cv.ell(ex, ey, 4.5 * s, 3.2 * s, (255, 226, 120, 255))


def fly(cv, cx, cy, s, phase, sil=None, tilt=0.0):
    """Kanatları açık uçan martı (önden/alttan). phase: kanat çırpma açısı (-1 aşağı .. 1 yukarı)."""
    S = lambda c: _col(c, sil)
    ca, sa = math.cos(tilt), math.sin(tilt)
    R = lambda pts: [(cx + (x * ca - y * sa) * s, cy + (x * sa + y * ca) * s) for x, y in pts]
    up = phase * 70
    for sx in (-1, 1):
        wrist = (sx * 130, -20 - up * 0.6); tip = (sx * 270, 10 - up * 1.3)
        wing = [(sx * 14, -14), wrist, tip, (sx * 250, 26 - up * 1.1), (sx * 150, 18 - up * 0.5), (sx * 16, 16)]
        cv.poly(R(spline(wing)), S(GREY))
        cv.poly(R([(sx * 200, -2 - up * 0.95), tip, (sx * 250, 26 - up * 1.1), (sx * 196, 20 - up * 0.85)]), S(BLACK))
        if sil is None:
            cv.line(R(spline([(sx * 16, 15), (sx * 150, 17 - up * 0.5), (sx * 200, 20 - up * 0.85)], closed=False)), WHITE, max(1, 4 * s))
    cv.poly(R(spline([(0, -40), (20, -10), (16, 40), (0, 70), (-16, 40), (-20, -10)])), S(WHITE))
    cv.ell(*R([(0, -46)])[0], 22 * s, 22 * s, S(WHITE))
    cv.poly(R([(-6, -40), (6, -40), (0, -14)]), S(YEL))


def far_gull(cv, x, y, w, phase, col):
    """Uzak martı: ince 'M' çizgisi."""
    up = phase * w * 0.35
    cv.line(spline([(x - w, y - up), (x - w * 0.45, y - w * 0.32), (x, y), (x + w * 0.45, y - w * 0.32), (x + w, y - up)], closed=False), col, max(1.5, w * 0.12))
