"""Karakterler: yatakta korkan çocuk, susturan köylü nine, camın içindeki yüz. 1000x1700 RGBA, 2x örnekleme."""
import numpy as np, cv2
from PIL import ImageFilter
from common import Cv, spline

CW, CH = 1000, 1700


def eye(c, x, y, s, look=0.0, closed=False, iris=(92, 58, 36)):
    if closed:
        c.arc(x, y - 4 * s, 12 * s, 7 * s, 15, 165, (40, 26, 22, 255), 3.2 * s)
        c.line([(x + 11 * s, y - 2 * s), (x + 15 * s, y - 6 * s)], (40, 26, 22, 255), 2.2 * s)
        return
    c.ell(x, y, 11 * s, 8.5 * s, (250, 248, 244, 255))
    ix = x + look * 3.2 * s
    c.ell(ix, y + 0.5 * s, 6.8 * s, 7.8 * s, iris + (255,))
    c.ell(ix, y + 0.5 * s, 3.6 * s, 4.2 * s, (22, 14, 12, 255))
    c.ell(ix + 2.2 * s, y - 2.6 * s, 1.9 * s, 1.9 * s, (255, 255, 255, 255))
    c.ell(ix - 2.2 * s, y + 2.4 * s, 1.0 * s, 1.0 * s, (255, 255, 255, 230))
    c.arc(x, y + 1 * s, 12 * s, 9.5 * s, 195, 345, (36, 22, 20, 255), 2.6 * s)            # üst kirpik çizgisi
    c.line([(x + 11 * s, y - 2.5 * s), (x + 15.5 * s, y - 6 * s)], (36, 22, 20, 255), 2.0 * s)


def child(closed=False, look=1.0):
    """Ön cepheden göğüs çekimi: kısa kahve saç, kâkül, mavi çizgili pijama, yorganı tutan eller. Endişeli yüz."""
    c = Cv(CW, CH)
    s = 2.5
    hair = (58, 38, 28, 255); skin = (246, 208, 182, 255); skin_d = (226, 180, 154, 255)
    c.poly(spline([(500, 330), (690, 420), (705, 640), (640, 760), (360, 760), (295, 640), (310, 420)]), hair)   # arka saç
    c.rect(455, 700, 545, 830, skin_d)                                                    # boyun
    body = [(250, 1700), (275, 960), (330, 850), (430, 800), (570, 800), (670, 850), (725, 960), (750, 1700)]
    c.poly(body, (98, 122, 164, 255))
    for x in range(270, 740, 34):
        c.line([(x, 860), (x + 6, 1700)], (124, 150, 190, 255), 9)
    c.poly([(430, 800), (500, 880), (570, 800), (552, 796), (500, 850), (448, 796)], (78, 98, 136, 255))   # yaka
    c.ell(352, 590, 22, 34, skin_d); c.ell(648, 590, 22, 34, skin_d)                       # kulaklar
    c.poly(spline([(500, 410), (640, 450), (652, 600), (600, 715), (500, 752), (400, 715), (348, 600), (360, 450)]), skin)  # yüz
    bl = c.sub(); bl.ell(418, 642, 30, 17, (240, 130, 130, 97)); bl.ell(582, 642, 30, 17, (240, 130, 130, 97)); c.paste(bl, blur=6)
    # kâkül (ortadan ayrılmış perde kâkül) + saç üstü
    c.poly(spline([(345, 560), (338, 450), (390, 372), (500, 345), (610, 372), (662, 450), (655, 560), (628, 470), (560, 445),
                   (512, 470), (500, 440), (488, 470), (440, 445), (372, 470)]), hair)
    for x0, x1 in [(420, 395), (460, 445), (545, 560), (585, 610)]:
        c.line([(x0, 380), (x1, 455)], (44, 28, 20, 255), 3)
    # kaşlar: endişeli (iç uçlar yukarıda)
    c.line([(408, 520), (438, 510), (466, 498)], (60, 38, 28, 255), 6)
    c.line([(592, 520), (562, 510), (534, 498)], (60, 38, 28, 255), 6)
    eye(c, 440, 572, s, look, closed); eye(c, 560, 572, s, look, closed)
    c.line([(500, 600), (494, 628), (504, 632)], (200, 140, 118, 255), 3.5)               # burun
    c.ell(500, 672, 11, 13, (176, 80, 96, 255)); c.ell(500, 674, 7, 8.5, (86, 30, 36, 255))   # küçük "o" ağız
    # yorgan + eller
    q = [(0, 1700), (0, 1110), (200, 1090), (380, 1070), (500, 1078), (640, 1066), (820, 1092), (1000, 1110), (1000, 1700)]
    c.poly(q, (150, 50, 46, 255))
    for i in range(-1, 9):
        for j in range(6):
            cx, cy = 60 + i * 120 + (60 if j % 2 else 0), 1170 + j * 100
            c.poly([(cx, cy - 30), (cx + 30, cy), (cx, cy + 30), (cx - 30, cy)], (222, 196, 160, 255))
            c.ell(cx, cy, 8, 8, (150, 50, 46, 255))
    c.line([(0, 1112), (380, 1072), (500, 1080), (1000, 1112)], (196, 160, 120, 255), 12)  # yorgan kenarı
    for hx in (418, 582):
        c.ell(hx, 1080, 46, 34, skin)
        for k in range(4):
            fx = hx - 30 + k * 20
            c.ell(fx, 1106, 10, 18, skin)
            c.line([(fx, 1094), (fx, 1112)], skin_d, 2)
    return c.arr()


def nine():
    """Karadeniz köylü ninesi: siyah yemeni, kenarı çiçekli; işaret parmağı dudakta (sus)."""
    c = Cv(CW, CH)
    skin = (226, 186, 158, 255); skin_d = (196, 152, 126, 255); line = (150, 104, 84, 255)
    scarf = (34, 32, 38, 255)
    c.poly(spline([(500, 300), (720, 400), (760, 700), (720, 980), (280, 980), (240, 700), (280, 400)]), scarf)   # yemeni arka
    c.poly([(220, 1700), (250, 1000), (360, 900), (640, 900), (750, 1000), (780, 1700)], (86, 54, 40, 255))      # hırka
    c.poly([(420, 900), (500, 1060), (580, 900)], (60, 40, 32, 255))
    for y in range(1020, 1700, 44):
        c.line([(262, y), (738, y)], (100, 66, 50, 255), 4)
    c.poly(spline([(500, 440), (620, 470), (640, 600), (608, 730), (500, 790), (392, 730), (360, 600), (380, 470)]), skin)
    # yemeni ön: yüzü çerçeveleyen bant + çiçekli kenar
    c.poly(spline([(500, 360), (660, 410), (690, 600), (650, 820), (600, 900), (640, 960), (360, 960), (400, 900), (350, 820),
                   (310, 600), (340, 410)]) , scarf)
    c.poly(spline([(500, 440), (620, 470), (640, 600), (608, 730), (500, 790), (392, 730), (360, 600), (380, 470)]), skin)
    for i in range(34):
        import math
        a = math.pi * (0.06 + 0.88 * i / 33)
        x = 500 - math.cos(a) * 150; y = 615 - math.sin(a) * 182
        col = (196, 52, 48, 255) if i % 3 else (226, 190, 70, 255)
        c.ell(x, y, 9, 9, col); c.ell(x + 7, y + 8, 4, 4, (60, 130, 70, 255))
    # kırışıklıklar
    for y in (500, 515):
        c.arc(500, y + 40, 70, 30, 200, 340, line, 2.5)
    for sx in (-1, 1):
        c.line([(500 + sx * 98, 590), (500 + sx * 118, 582)], line, 2.5)
        c.line([(500 + sx * 98, 600), (500 + sx * 120, 604)], line, 2.5)
        c.line([(500 + sx * 40, 690), (500 + sx * 58, 728)], line, 3)
    # gözler: ciddi, hafif kısık
    for sx in (-1, 1):
        x = 500 + sx * 58
        c.ell(x, 590, 22, 11, (246, 242, 236, 255)); c.ell(x, 591, 11, 11, (70, 52, 38, 255)); c.ell(x, 591, 5, 5, (20, 14, 12, 255))
        c.ell(x + 4, 586, 3, 3, (255, 255, 255, 255))
        c.poly([(x - 26, 576), (x + 26, 576), (x + 26, 586), (x - 26, 584)], skin)           # ağır göz kapağı
        c.line([(x - 26, 584), (x + 24, 584)], (60, 40, 32, 255), 3.5)
        c.line([(x - sx * 28, 566), (x + sx * 30, 554)], (120, 110, 104, 255), 7)            # gri kaşlar (sert, iç uçlar aşağıda)
    c.line([(500, 600), (494, 650), (510, 656)], skin_d, 4)
    c.line([(470, 712), (530, 712)], (150, 80, 76, 255), 5)                                 # kapalı dudak
    # el: işaret parmağı dudakta
    palm = spline([(560, 1000), (640, 900), (590, 800), (530, 790), (490, 820), (500, 900)])
    c.poly([(x - 0, y) for x, y in palm], (150, 104, 84, 255))
    c.poly(spline([(560, 992), (632, 900), (586, 808), (530, 798), (498, 822), (507, 900)]), skin)
    c.rect(477, 664, 527, 826, (150, 104, 84, 255), r=24)
    c.rect(482, 668, 522, 820, skin, r=20)
    c.line([(487, 770), (517, 770)], skin_d, 2.5); c.line([(487, 720), (517, 720)], skin_d, 2.5)
    c.ell(502, 680, 14, 12, (240, 214, 196, 255))
    c.line([(530, 860), (600, 850)], skin_d, 3); c.line([(530, 900), (600, 890)], skin_d, 3)
    return c.arr()


def ghost():
    """Camın içindeki yüz: uzun ıslak siyah saç, solgun uzun yüz, kara göz çukurları, açık ağız, cama dayalı eller."""
    c = Cv(CW, CH)
    hair = (12, 12, 14, 255); skin = (196, 204, 198, 255)
    c.poly(spline([(500, 200), (700, 300), (760, 700), (770, 1300), (690, 1650), (310, 1650), (230, 1300), (240, 700), (300, 300)]), hair)
    c.poly(spline([(500, 330), (620, 380), (650, 600), (620, 900), (500, 1010), (380, 900), (350, 600), (380, 380)]), skin)
    sock = c.sub()
    for sx in (-1, 1):
        sock.ell(500 + sx * 70, 590, 52, 44, (10, 10, 12, 255))
    sock.ell(500, 860, 34, 62, (10, 8, 10, 255))
    sock.ell(500, 720, 14, 40, (110, 120, 116, 160))
    c.paste(sock, blur=10)
    for sx in (-1, 1):
        c.ell(500 + sx * 66, 594, 4, 4, (240, 240, 230, 255))
    import math
    for pts, w in [([(392, 330), (380, 520), (402, 700), (388, 900)], 16), ([(430, 340), (446, 470), (432, 620)], 9),
                   ([(612, 330), (626, 520), (604, 720), (618, 940)], 18), ([(574, 340), (560, 450), (570, 560)], 8)]:
        c.line(spline(pts, closed=False), (14, 14, 16, 235), w)                           # yüze düşen ıslak saç tutamları
    sh = c.sub()
    sh.ell(500 - 120, 760, 40, 90, (120, 130, 126, 120)); sh.ell(500 + 120, 760, 40, 90, (120, 130, 126, 120))
    c.paste(sh, blur=20)
    for hx, side in ((210, -1), (790, 1)):                                                # cama dayalı açık eller
        c.ell(hx, 1010, 66, 78, skin)
        for dx, ln, ang in [(-46, 150, -0.30), (-16, 182, -0.10), (16, 188, 0.08), (46, 160, 0.26)]:
            x0, y0 = hx + dx, 960
            x2, y2 = x0 + math.sin(ang) * ln, y0 - math.cos(ang) * ln
            c.line([(x0, y0), (x2, y2)], skin, 30); c.ell(x2, y2, 15, 15, skin)
            c.ell(x2 + math.sin(ang) * -4, y2 + 6, 9, 7, (226, 232, 226, 255))               # cama bastırılmış parmak ucu
        tx, ty = hx - side * 70, 1000
        c.line([(hx - side * 30, 1040), (tx - side * 50, ty - 70)], skin, 32); c.ell(tx - side * 50, ty - 70, 16, 16, skin)
    a = c.arr()
    return a
