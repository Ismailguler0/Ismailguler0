"""Karakterler: 'sen' (genç adam, gri kapüşonlu), Kapıcı Rıza Amca (kasket, gri bıyık), aynadaki karaltı. 1000x1700 RGBA."""
import math
import numpy as np
from common import Cv, spline

CW, CH = 1000, 1700


def eye(c, x, y, s, look=0.0, closed=False, iris=(70, 50, 36), wide=1.0):
    if closed:
        c.arc(x, y - 4 * s, 12 * s, 7 * s, 15, 165, (40, 26, 22, 255), 3.2 * s)
        return
    c.ell(x, y, 11.5 * s, 8.5 * s * wide, (250, 248, 244, 255))
    ix = x + look * 3.2 * s
    ir = 1.0 if wide <= 1.0 else 0.8                       # korkuda göz bebeği küçülür
    c.ell(ix, y + 0.5 * s, 6.4 * s * ir, 7.4 * s * ir, iris + (255,))
    c.ell(ix, y + 0.5 * s, 3.2 * s * ir, 3.8 * s * ir, (18, 12, 10, 255))
    c.ell(ix + 2.0 * s, y - 2.4 * s, 1.7 * s, 1.7 * s, (255, 255, 255, 255))
    c.arc(x, y + 1 * s, 12.5 * s, 9.5 * s * wide, 195, 345, (30, 20, 18, 255), 2.8 * s)


def man(closed=False, fear=0, pale=0.0, look=0.0):
    """'Sen': yirmili yaşlarda genç adam. Kısa dağınık koyu saç, hafif sakal gölgesi, koyu gri kapüşonlu."""
    c = Cv(CW, CH)
    s = 2.5
    def mix(a, b):
        return tuple(int(a[i] * (1 - pale) + b[i] * pale) for i in range(3)) + (255,)
    skin = mix((236, 196, 168), (206, 204, 196)); skin_d = mix((212, 170, 142), (180, 178, 172))
    hair = (34, 26, 24, 255)
    hood = (62, 64, 72, 255); hood_d = (44, 46, 54, 255)
    # kapüşon (boynun arkasında yığılmış) + gövde
    c.poly(spline([(250, 1000), (300, 840), (500, 790), (700, 840), (750, 1000), (500, 1060)]), hood_d)
    c.rect(452, 690, 548, 860, skin_d)                                                     # boyun
    body = [(200, 1700), (230, 1000), (330, 890), (440, 850), (560, 850), (670, 890), (770, 1000), (800, 1700)]
    c.poly(body, hood)
    c.poly(spline([(400, 860), (500, 960), (600, 860), (580, 850), (500, 920), (420, 850)]), hood_d)   # yaka açıklığı
    for x0 in (452, 548):                                                                   # ipler
        c.line([(x0, 930), (x0 + (x0 - 500) * 0.1, 1180)], (210, 210, 214, 255), 7)
        c.ell(x0 + (x0 - 500) * 0.1, 1186, 7, 10, (170, 170, 176, 255))
    c.rect(330, 1360, 670, 1520, hood_d, r=20)                                             # kanguru cebi
    for x in (330, 670):
        c.line([(x, 900), (x - (x - 500) * 0.15, 1700)], (52, 54, 62, 255), 4)
    c.ell(352, 590, 22, 34, skin_d); c.ell(648, 590, 22, 34, skin_d)                       # kulaklar
    face = spline([(500, 405), (640, 445), (655, 600), (612, 712), (500, 760), (388, 712), (345, 600), (360, 445)])
    c.poly(face, skin)
    st = c.sub(); st.poly(spline([(392, 640), (430, 720), (500, 760), (570, 720), (608, 640), (600, 700), (500, 748), (400, 700)]),
                          (60, 44, 40, 70)); c.paste(st, blur=6)                            # sakal gölgesi
    # dağınık saç: üstte kabarık tutamlar, alında düşen perçem
    tufts = [(338, 560), (330, 470), (352, 400), (330, 372), (392, 352), (390, 318), (452, 328), (480, 296), (530, 320), (574, 294),
             (600, 330), (650, 330), (646, 372), (676, 392), (664, 470), (662, 560), (640, 470), (600, 452), (560, 470), (540, 430),
             (500, 470), (470, 430), (430, 480), (380, 455)]
    c.poly(spline(tufts, 10), hair)
    for (x0, y0), (x1, y1) in [((410, 360), (395, 440)), ((470, 330), (460, 420)), ((560, 330), (575, 420)), ((620, 360), (630, 440))]:
        c.line([(x0, y0), (x1, y1)], (22, 16, 14, 255), 3)
    # kaşlar: endişeli, korkuda daha yukarı
    lift = 10 * fear
    c.line([(404, 522 - lift * 0.3), (436, 510 - lift), (466, 496 - lift * 1.4)], (40, 28, 24, 255), 8)
    c.line([(596, 522 - lift * 0.3), (564, 510 - lift), (534, 496 - lift * 1.4)], (40, 28, 24, 255), 8)
    wide = 1.0 + 0.25 * fear
    eye(c, 440, 572, s, look, closed, wide=wide); eye(c, 560, 572, s, look, closed, wide=wide)
    c.ell(440, 600, 20, 6, mix((200, 156, 136), (160, 160, 158))[:3] + (110,))             # göz altı yorgunluk
    c.ell(560, 600, 20, 6, mix((200, 156, 136), (160, 160, 158))[:3] + (110,))
    c.line([(500, 598), (493, 640), (505, 645)], skin_d, 4)                               # burun
    if fear:
        c.ell(500, 692, 12, 15, (150, 70, 76, 255)); c.ell(500, 694, 8, 10, (60, 22, 26, 255))
    else:
        c.line(spline([(470, 694), (500, 688), (530, 696)], 6, closed=False), (150, 84, 86, 255), 5)
    return c.arr()


def riza(look=0.0):
    """Kapıcı Rıza Amca: kahve kasket, gri şakaklar, kalın gri bıyık, kırışık, kahve örgü yelek, ekose gömlek.
    Sağ el kaldırılmış, işaret parmağı yukarıda (uyarı). Ağız karede ayrıca çizilir (mouth_at)."""
    c = Cv(CW, CH)
    skin = (222, 178, 150, 255); skin_d = (192, 146, 120, 255); line = (150, 104, 84, 255)
    c.rect(450, 720, 550, 900, skin_d)
    shirt = [(190, 1700), (220, 1020), (340, 910), (660, 910), (780, 1020), (810, 1700)]
    sleeve = [(700, 1320), (790, 990), (930, 985), (880, 1330)]
    for poly in (shirt, sleeve):
        sc = c.sub(); sc.poly(poly, (186, 172, 150, 255))
        pl = c.sub()
        for x in range(160, 960, 46):
            pl.line([(x, 900), (x, 1700)], (150, 70, 60, 255), 6)
        for y in range(940, 1700, 46):
            pl.line([(160, y), (960, y)], (150, 70, 60, 200), 4)
        import numpy as _np
        from PIL import Image as _I
        m = sc.im.split()[3]
        pl.im.putalpha(_I.fromarray(_np.minimum(_np.asarray(pl.im.split()[3]), _np.asarray(m))))
        c.paste(sc); c.paste(pl)
    c.poly([(400, 905), (500, 1010), (600, 905), (560, 900), (500, 960), (440, 900)], (200, 190, 170, 255))      # yaka
    c.poly([(190, 1700), (220, 1030), (330, 940), (440, 1060), (470, 1700)], (104, 70, 46, 255))                 # yelek
    c.poly([(810, 1700), (780, 1030), (670, 940), (560, 1060), (530, 1700)], (104, 70, 46, 255))
    for y in range(1080, 1700, 30):
        c.line([(226, y), (450, y + 10)], (88, 58, 38, 255), 3); c.line([(774, y), (550, y + 10)], (88, 58, 38, 255), 3)
    for y in (1150, 1290, 1430):
        c.ell(530, y, 10, 10, (60, 40, 28, 255))
    c.ell(355, 610, 22, 36, skin_d); c.ell(645, 610, 22, 36, skin_d)
    c.poly(spline([(500, 450), (630, 480), (648, 620), (612, 742), (500, 800), (388, 742), (352, 620), (370, 480)]), skin)
    # gri şakak saçları
    for sx in (-1, 1):
        c.poly(spline([(500 + sx * 140, 470), (500 + sx * 156, 560), (500 + sx * 150, 640), (500 + sx * 132, 600), (500 + sx * 128, 500)]),
               (176, 172, 168, 255))
    # kasket
    c.poly(spline([(330, 500), (340, 420), (420, 360), (520, 350), (640, 380), (680, 450), (672, 505)]), (110, 92, 72, 255))
    c.poly(spline([(318, 505), (500, 470), (690, 505), (640, 540), (500, 520), (360, 540)]), (86, 70, 54, 255))   # siper
    c.line([(340, 470), (660, 470)], (96, 80, 62, 255), 4)
    for x in range(360, 660, 26):
        c.line([(x, 380), (x + 10, 495)], (100, 84, 66, 255), 2)
    # kırışıklar
    c.arc(500, 590, 80, 26, 200, 340, line, 2.5)
    for sx in (-1, 1):
        c.line([(500 + sx * 100, 618), (500 + sx * 122, 610)], line, 2.5); c.line([(500 + sx * 100, 628), (500 + sx * 124, 632)], line, 2.5)
        c.line([(500 + sx * 46, 700), (500 + sx * 70, 748)], line, 3.5)
    # gözler: ciddi, hafif kısık
    for sx in (-1, 1):
        x = 500 + sx * 58
        c.ell(x, 618, 21, 11, (246, 242, 236, 255)); c.ell(x + look * 6, 619, 10, 10, (74, 54, 40, 255))
        c.ell(x + look * 6, 619, 5, 5, (20, 14, 12, 255)); c.ell(x + 3 + look * 6, 615, 3, 3, (255, 255, 255, 255))
        c.poly([(x - 25, 604), (x + 25, 604), (x + 25, 614), (x - 25, 612)], skin)
        c.line([(x - 25, 612), (x + 24, 612)], (60, 40, 32, 255), 3.5)
        c.line([(x - sx * 28, 594), (x + sx * 32, 584)], (190, 186, 180, 255), 9)          # gür gri kaşlar
    c.line([(500, 628), (492, 680), (510, 686)], skin_d, 4)
    # kalın gri bıyık
    c.poly(spline([(500, 700), (548, 696), (586, 716), (590, 742), (560, 730), (500, 722), (440, 730), (410, 742), (414, 716), (452, 696)]),
           (168, 164, 160, 255))
    for x in range(430, 575, 12):
        c.line([(x, 706), (x + (x - 500) * 0.12, 728)], (140, 136, 132, 255), 2)
    # kaldırılmış el: işaret parmağı yukarıda (çerçevenin sağında, omuz hizasında)
    c.ell(870, 930, 56, 66, skin)                                                          # avuç
    for k in range(3):
        c.ell(838 + k * 26, 968, 16, 26, skin_d); c.ell(838 + k * 26, 962, 14, 22, skin)  # kıvrık parmaklar
    c.rect(888, 770, 930, 920, skin_d, r=20); c.rect(892, 774, 926, 916, skin, r=17)       # işaret parmağı
    c.line([(896, 840), (922, 840)], skin_d, 2.5)
    c.ell(830, 920, 18, 30, skin_d); c.ell(832, 916, 15, 26, skin)                          # başparmak
    return c.arr()


RIZA_MOUTH = (500, 752)          # karakter tuvalinde ağız merkezi (bıyığın hemen altı)


def shadow_man():
    """Aynadaki karaltı: 'sen'in siluetinde, başı hafif yana eğik, yüz seçilmiyor; iki soluk göz noktası."""
    c = Cv(CW, CH)
    col = (8, 8, 10, 255)
    c.poly(spline([(500, 420), (630, 460), (650, 620), (600, 740), (500, 780), (400, 740), (350, 620), (370, 460)]), col)
    c.poly(spline([(330, 560), (340, 420), (420, 340), (500, 300), (600, 330), (670, 430), (668, 560)]), col)
    c.poly([(200, 1700), (230, 1010), (340, 880), (660, 880), (770, 1010), (800, 1700)], col)
    c.rect(450, 700, 550, 900, col)
    for sx in (-1, 1):
        c.ell(500 + sx * 58, 590, 7, 5, (200, 206, 214, 255))
    return c.arr()
