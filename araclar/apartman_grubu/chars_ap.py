"""APARTMAN GRUBU karakterleri: anlatıcı (pijamalı genç adam), Recep Efendi (yaşlı kapıcı), sargılı el. 1000x1700 RGBA."""
import sys
sys.path.insert(0, '/home/user/esik-araclar/asansor/sin')
import numpy as np
from common import Cv, spline
from chars import eye, CW, CH


def pman(closed=False, fear=0, pale=0.0, look=0.0, ir=False):
    """Anlatıcı: yirmili yaşlar, dağınık koyu saç, lacivert-beyaz çizgili pijama üstü (yakalı, düğmeli)."""
    c = Cv(CW, CH)
    s = 2.5
    def mix(a, b):
        return tuple(int(a[i] * (1 - pale) + b[i] * pale) for i in range(3)) + (255,)
    skin = mix((236, 196, 168), (206, 204, 196)); skin_d = mix((212, 170, 142), (180, 178, 172))
    hair = (34, 26, 24, 255)
    c.rect(452, 690, 548, 830, skin_d)                                                     # boyun
    body = [(200, 1700), (230, 950), (330, 840), (440, 810), (560, 810), (670, 840), (770, 950), (800, 1700)]
    sc = c.sub(); sc.poly(body, (58, 74, 112, 255))
    st = c.sub()
    for x in range(150, 900, 54):                                                          # çizgiler
        st.line([(x, 800), (x - 30, 1700)], (196, 204, 220, 255), 14)
    from PIL import Image as _I
    m = np.asarray(sc.im.split()[3]); a = np.asarray(st.im.split()[3])
    st.im.putalpha(_I.fromarray(np.minimum(a, m)))
    c.paste(sc); c.paste(st)
    # yaka (iki yana açılan pijama yakası) + düğme patı
    c.poly([(440, 810), (500, 950), (380, 960), (330, 850)], (48, 62, 98, 255))
    c.poly([(560, 810), (500, 950), (620, 960), (670, 850)], (48, 62, 98, 255))
    c.poly([(450, 812), (500, 940), (550, 812), (500, 880)], skin_d)
    c.line([(500, 950), (500, 1700)], (40, 52, 84, 255), 6)
    for y in (1080, 1220, 1360, 1500):
        c.ell(512, y, 10, 10, (230, 230, 236, 255))
    for x in (330, 670):                                                                   # omuz kırışığı
        c.line([(x, 850), (x - (x - 500) * 0.15, 1700)], (40, 52, 84, 255), 4)
    c.ell(352, 590, 22, 34, skin_d); c.ell(648, 590, 22, 34, skin_d)
    face = spline([(500, 405), (640, 445), (655, 600), (612, 712), (500, 760), (388, 712), (345, 600), (360, 445)])
    c.poly(face, skin)
    sb = c.sub(); sb.poly(spline([(392, 640), (430, 720), (500, 760), (570, 720), (608, 640), (600, 700), (500, 748), (400, 700)]),
                          (60, 44, 40, 70)); c.paste(sb, blur=6)
    tufts = [(338, 560), (330, 470), (352, 400), (330, 372), (392, 352), (390, 318), (452, 328), (480, 296), (530, 320), (574, 294),
             (600, 330), (650, 330), (646, 372), (676, 392), (664, 470), (662, 560), (640, 470), (600, 452), (560, 470), (540, 430),
             (500, 470), (470, 430), (430, 480), (380, 455)]
    c.poly(spline(tufts, 10), hair)
    for (x0, y0), (x1, y1) in [((410, 360), (395, 440)), ((470, 330), (460, 420)), ((560, 330), (575, 420)), ((620, 360), (630, 440))]:
        c.line([(x0, y0), (x1, y1)], (22, 16, 14, 255), 3)
    lift = 10 * fear
    c.line([(404, 522 - lift * 0.3), (436, 510 - lift), (466, 496 - lift * 1.4)], (40, 28, 24, 255), 8)
    c.line([(596, 522 - lift * 0.3), (564, 510 - lift), (534, 496 - lift * 1.4)], (40, 28, 24, 255), 8)
    if ir:                                                                                 # kızılötesi kamerada parlayan gözler
        for x in (440, 560):
            c.ell(x, 572, 12, 9, (255, 255, 255, 255))
    else:
        wide = 1.0 + 0.25 * fear
        eye(c, 440, 572, s, look, closed, wide=wide); eye(c, 560, 572, s, look, closed, wide=wide)
    c.ell(440, 600, 20, 6, mix((200, 156, 136), (160, 160, 158))[:3] + (110,))
    c.ell(560, 600, 20, 6, mix((200, 156, 136), (160, 160, 158))[:3] + (110,))
    c.line([(500, 598), (493, 640), (505, 645)], skin_d, 4)
    if fear:
        c.ell(500, 692, 12, 15, (150, 70, 76, 255)); c.ell(500, 694, 8, 10, (60, 22, 26, 255))
    elif ir:
        c.line([(468, 694), (500, 698), (532, 694)], (90, 60, 60, 255), 4)
    else:
        c.line(spline([(470, 694), (500, 688), (530, 696)], 6, closed=False), (150, 84, 86, 255), 5)
    return c.arr()


def bandaged_hand(c, x, y, k=1.0, up=True):
    """Kaldırılmış sağ el (avuç kameraya dönük), avuç ve bilek beyaz sargılı, sargıda hafif kan lekesi."""
    skin = (232, 192, 164, 255); skd = (204, 160, 134, 255)
    for i, (dx, L) in enumerate([(-42, 120), (-14, 140), (14, 134), (40, 112)]):       # parmaklar
        c.rect(x + dx * k - 13 * k, y - L * k, x + dx * k + 13 * k, y, skin, r=12 * k)
        c.line([(x + dx * k - 8 * k, y - L * k * 0.55), (x + dx * k + 8 * k, y - L * k * 0.55)], skd, 2 * k)
    c.poly(spline([(x - 70 * k, y + 70 * k), (x - 82 * k, y - 10 * k), (x - 120 * k, y - 50 * k), (x - 100 * k, y - 80 * k),
                   (x - 62 * k, y - 40 * k)]), skin)                                     # başparmak
    c.rect(x - 60 * k, y - 20 * k, x + 58 * k, y + 120 * k, skin, r=26 * k)               # avuç
    c.rect(x - 44 * k, y + 100 * k, x + 44 * k, y + 260 * k, skd)                          # bilek
    gz = (238, 236, 228, 255); gl = (200, 198, 190, 255)
    for j in range(7):                                                                     # sargı turları
        yy = y + (5 + j * 34) * k
        c.poly([(x - 64 * k, yy), (x + 62 * k, yy - 14 * k), (x + 62 * k, yy + 22 * k), (x - 64 * k, yy + 34 * k)], gz)
        c.line([(x - 64 * k, yy + 34 * k), (x + 62 * k, yy + 22 * k)], gl, 2 * k)
    c.ell(x + 6 * k, y + 70 * k, 22 * k, 14 * k, (176, 60, 56, 150))                       # kan lekesi


def recep():
    """Recep Efendi: yaşlı kapıcı. Kel tepe, beyaz yan saçlar, kalın beyaz bıyık, ince çerçeveli gözlük, gri hırka."""
    c = Cv(CW, CH)
    skin = (220, 176, 148, 255); skd = (190, 144, 118, 255); line = (150, 104, 84, 255)
    c.rect(450, 720, 550, 900, skd)
    c.poly([(190, 1700), (220, 1020), (340, 910), (660, 910), (780, 1020), (810, 1700)], (104, 104, 100, 255))   # hırka
    c.poly([(400, 905), (500, 1060), (600, 905)], (214, 206, 190, 255))                                           # gömlek
    for y in (1120, 1260, 1400):
        c.ell(528, y, 10, 10, (70, 70, 66, 255))
    c.line([(470, 960), (500, 1700)], (84, 84, 80, 255), 5); c.line([(530, 960), (500, 1700)], (84, 84, 80, 255), 5)
    c.ell(352, 610, 24, 38, skd); c.ell(648, 610, 24, 38, skd)
    c.poly(spline([(500, 400), (632, 440), (650, 620), (612, 742), (500, 800), (388, 742), (350, 620), (368, 440)]), skin)
    c.ell(500, 430, 120, 40, (234, 194, 166, 120))                                                                # kel tepe parlaması
    for sx in (-1, 1):
        c.poly(spline([(500 + sx * 136, 470), (500 + sx * 160, 560), (500 + sx * 152, 660), (500 + sx * 134, 620), (500 + sx * 128, 520)]),
               (226, 224, 220, 255))
    c.arc(500, 520, 84, 24, 200, 340, line, 2.5)
    for sx in (-1, 1):
        x = 500 + sx * 58
        c.ell(x, 618, 20, 11, (246, 242, 236, 255)); c.ell(x, 619, 9, 9, (74, 54, 40, 255)); c.ell(x, 619, 4.5, 4.5, (20, 14, 12, 255))
        c.ell(x + 3, 615, 2.6, 2.6, (255, 255, 255, 255))
        c.ell(x, 618, 40, 30, None, (60, 50, 40, 255), 4)                                                        # gözlük
        c.line([(x - sx * 28, 578), (x + sx * 30, 572)], (220, 218, 214, 255), 9)
        c.line([(500 + sx * 100, 620), (500 + sx * 124, 612)], line, 2.5)
        c.line([(500 + sx * 46, 700), (500 + sx * 72, 752)], line, 3.5)
    c.line([(482, 618), (518, 618)], (60, 50, 40, 255), 4)
    c.line([(500, 628), (492, 680), (510, 686)], skd, 4)
    c.poly(spline([(500, 700), (550, 694), (592, 716), (596, 746), (562, 732), (500, 722), (438, 732), (404, 746), (408, 716), (450, 694)]),
           (236, 234, 230, 255))
    c.line(spline([(476, 758), (500, 762), (524, 758)], 6, closed=False), (150, 90, 86, 255), 4)
    return c.arr()
