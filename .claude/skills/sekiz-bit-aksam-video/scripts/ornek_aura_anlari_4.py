"""EŞİK – Tarihin En Aura Anları #4. 8-bit, seslendirmesiz (Aura Farming 1:14.5, kullanıcı Instagram'dan ekler).
Kurallar (B1/B2 verisi): ilk karede net sahne + ters köşe hemen, flaşla açma; Türk kahramanı; son kart 2.7 sn + takip çağrısı."""
import math, sys, importlib.util
import numpy as np, cv2
sys.path.insert(0, '/home/user/Ismailguler0/.claude/skills/sekiz-bit-aksam-video/scripts')
_sp = importlib.util.spec_from_file_location('aura2m', '/home/user/esik-araclar/aura/aura2.py')
B = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(B)
A = B.A
from pix8 import signature, captions
from ymotor import CW, CH, BAY, pal8, glow, press_text, vgrad, flash, shake

DUR, FPS, SIG_T = 41.5, 30, 39.3
TWIST, DROP, FREE, LEGEND = 1.8, 3.99, 3.99, 8.35                                     # darağacına dönmeden doğrudan 'serbest'
NENE, BABY, CHARGE, N_ST = 10.53, 12.7, 14.88, 17.06
SULLY, DEAD, GLIDE, WINGS, ALL, S_ST = 19.23, 21.41, 22.4, 25.0, 27.4, 28.5
HEZ, JUMP, FLY, H_ST, END = 30.12, 32.3, 34.47, 36.65, 38.8
TRIES = (0.25, 0.85, 1.45)
MEME0, MEME_END = 1.85, 3.99
import os as _os
MEME_STYLE = _os.environ.get('MEME_STYLE', 'gozluk')                                     # 'gigachad' (siyah-beyaz) / 'gozluk' (renkli + inen gözlük)                                                            # 'giga chad' yakın plan
MUSIC = dict(style='yok')
CY1, CY2 = A.CY1, A.CY2
CAPS = [(-0.2, END, "Tarihin En [Aura] Anları #4", 230),
        (-0.2, TWIST, "Onu [3 kez] astılar...", CY1),
        (TWIST, DROP, "...[3'ünde de] ölmedi!", CY1),
        (FREE, 6.18, "[1885]. Cezası [değişti]...", CY1),
        (6.18, LEGEND, "...[22 yıl] sonra serbest!", CY1),
        (LEGEND, NENE, "Adı: [asılamayan adam]", CY1),
        (NENE, BABY, "[1920]. Antep. Dev bir ordu [geliyor]", CY1),
        (BABY, CHARGE, "Karşısında [Şahin Bey] ve bir avuç adam", CY1),
        (CHARGE, N_ST, "\"Ben ölmeden Antep'e [giremezsiniz]!\"", CY1),
        (N_ST, SULLY, "Ordu günlerce [ilerleyemedi]", CY1),
        (SULLY, DEAD, "[2009]. New York. Kuşlar [motora] girdi!", CY1),
        (DEAD, GLIDE, "İki motor da [durdu]...", CY1),
        (GLIDE, WINGS, "Kaptan Sully uçağı [nehre] indiriyor", CY1),
        (WINGS, ALL, "Yolcular [kanatlarda]...", CY1),
        (ALL, HEZ, "[155 kişinin] 155'i de kurtuldu", CY1),
        (HEZ, JUMP, "Anlatılır ki [Galata Kulesi]'nden...", CY1),
        (JUMP, FLY, "Hezarfen Ahmet Çelebi [atlıyor]!", CY1),
        (FLY, H_ST, "Boğaz'ı [uçarak] geçiyor!", CY1),
        (H_ST, END, "...ve [Üsküdar]'a iniyor", CY1),
        (END + 0.5, DUR, "Bence en [AURA] [1] sence [hangisi]?", 1312),
        (END + 0.8, DUR, "Bölüm 5 için [takip et]", 1398)]
SFX = ([(0.0, 'whoosh'), (TWIST, 'glare'), (TWIST + 0.05, 'whoosh')] + [(x, 'crash') for x in TRIES] + [(x, 'boom') for x in TRIES] +
       [(FREE, 'boom'), (FREE + 0.05, 'chime'), (6.18, 'chime'), (LEGEND, 'boom'), (LEGEND + 0.05, 'sparkle'),
        (NENE, 'farboom'), (NENE + 0.2, 'rumble'), (BABY, 'wind'), (CHARGE, 'boom'), (CHARGE + 0.1, 'glare'), (CHARGE + 0.4, 'crash'), (N_ST, 'boom'), (N_ST + 0.05, 'sparkle'),
        (SULLY, 'whoosh'), (SULLY + 0.6, 'crash'), (DEAD, 'wind'), (GLIDE, 'whoosh'), (24.0, 'crash'), (ALL, 'chime'), (S_ST, 'chime'),
        (HEZ, 'boom'), (HEZ, 'wind'), (JUMP, 'whoosh'), (FLY, 'boom'), (FLY + 0.1, 'flutter'), (H_ST, 'boom'), (H_ST + 0.05, 'sparkle'),
        (END, 'whoosh'), (SIG_T + 0.05, 'chime')])

SKIN, SKIN_D, OUT, GOLD, CREAM, RED = A.SKIN, A.SKIN_D, A.OUT, A.GOLD, A.CREAM, A.RED
DUSK, NIGHT = A.DUSK, A.NIGHT
ss, new, stars, sea, figure = A.ss, A.new, A.stars, A.sea, A.figure
stamp, man_up, flagpole = B.stamp, B.man_up, B.flagpole
WOOD, WOOD_D = (150, 96, 70), (110, 70, 50)


# ================================================================= 1) JOHN LEE
def gallows(img, t, shake_x=0):
    vgrad(img, [(10, 8, 20), (36, 28, 66), (100, 60, 120), (160, 80, 130), (220, 110, 120)], 0, 200)   # fırtınalı akşam
    for k in range(3):
        cv2.ellipse(img, (int((k * 70 + t * 6) % 260) - 40, 40 + k * 22), (40, 4), 0, 0, 360, (60, 42, 96), -1)
    cv2.rectangle(img, (0, 120), (CW, 200), (70, 64, 70), -1)                             # hapishane duvarı
    for y in range(120, 200, 8):
        off = 0 if (y // 8) % 2 else 6
        for x in range(off, CW, 12):
            cv2.rectangle(img, (x, y), (x + 11, y + 7), (60, 54, 62), 1)
    for tx in (20, 46, 118, 166):                                                         # meşaleler
        cv2.line(img, (tx, 150), (tx, 162), (70, 46, 34), 2)
        fl = 2 + int(2 * math.sin(t * 17 + tx))
        cv2.circle(img, (tx, 147), 3 + fl // 2, (255, 120, 40), -1); cv2.circle(img, (tx, 147), 2, (255, 214, 60), -1)
        glow(img, tx, 150, 36, (255, 160, 80), 0.35)
    for x in (30, 150):
        cv2.rectangle(img, (x, 132), (x + 8, 146), (20, 16, 40), -1)
        for k in range(3): cv2.line(img, (x + 2 + k * 3, 132), (x + 2 + k * 3, 146), (100, 106, 118), 1)
    sx = shake_x
    cv2.rectangle(img, (34 + sx, 200), (146 + sx, 212), WOOD, -1); cv2.rectangle(img, (34 + sx, 200), (146 + sx, 212), OUT, 1)   # platform
    cv2.rectangle(img, (76 + sx, 200), (104 + sx, 203), WOOD_D, -1)                       # kapak
    cv2.line(img, (76 + sx, 200), (104 + sx, 200), OUT, 1)
    for x in (40, 140):
        cv2.line(img, (x + sx, 212), (x + sx, 250), WOOD_D, 3)
    cv2.rectangle(img, (52 + sx, 86), (57 + sx, 200), WOOD, -1); cv2.rectangle(img, (52 + sx, 86), (57 + sx, 200), OUT, 1)       # direk
    cv2.rectangle(img, (52 + sx, 86), (116 + sx, 91), WOOD, -1); cv2.rectangle(img, (52 + sx, 86), (116 + sx, 91), OUT, 1)       # kiriş
    cv2.line(img, (57 + sx, 106), (72 + sx, 91), WOOD, 2)
    img[212:] = (40, 28, 24)


def john(img, x, yb, t, free=False, rope=True):
    figure(img, x, yb, 44, (246, 242, 232), None, must=True, arms='none', legs=(44, 40, 60))
    k = 44 / 40; hy = int(yb - 44 + 5 * k)
    cv2.ellipse(img, (x, hy - 4), (6, 3), 0, 180, 360, (70, 46, 34), -1)                 # saç
    if not free and rope:
        cv2.line(img, (x, 91), (x, hy - 6), (200, 166, 106), 1)                           # ip
        cv2.ellipse(img, (x, hy + 6), (4, 2), 0, 0, 360, (200, 166, 106), 1)
    elif free:
        for sx in (-1, 1):
            cv2.line(img, (int(x + sx * 7 * k), hy + 8), (int(x + sx * 10 * k), hy - 4), (246, 242, 232), 2)


def meme_face(t):
    """Yakın plan: John Lee'nin 'giga chad' ifadesi (bir kaş yukarı, bir kaş çatık, bir göz kısık, büzük dudak)."""
    img = np.zeros((CH, CW, 3), np.uint8)
    gallows(img, t, 0)
    john(img, 90, 200, t)
    figure(img, 128, 200, 40, (20, 16, 40), 'cap', arms='none')
    u = t - MEME0
    z = 3.2 if u > 0.12 else 1.0 + 2.2 * (u / 0.12)                                            # anlık yaklaşma
    cw, ch = int(CW / z), int(CH / z)
    crop = img[158 - ch // 2:158 - ch // 2 + ch, 90 - cw // 2:90 - cw // 2 + cw]
    img = cv2.resize(crop, (CW, CH), interpolation=cv2.INTER_NEAREST)
    if u < 0.12:
        return img
    if MEME_STYLE == 'gozluk':
        img[:] = (img * 0.55).astype(np.uint8)                                                  # renkli, karanlık arka plan
    else:
        g = img.mean(-1, keepdims=True)                                                         # siyah-beyaz, karanlık arka plan
        img[:] = (np.repeat(g, 3, -1) * 0.45).astype(np.uint8)
    for jj in range(18):                                                                        # altın aura ışınları
        a = jj / 18 * 6.28 + t * 0.7; r0, r1 = 58, 80 + 8 * math.sin(t * 6 + jj)
        cv2.line(img, (int(90 + math.cos(a) * r0), int(132 + math.sin(a) * r0)), (int(90 + math.cos(a) * r1), int(132 + math.sin(a) * r1)), GOLD, 2)
    x, y = 90, 132
    L1, L2, M, D1, D2 = (246, 242, 232), (210, 214, 222), (150, 156, 168), (100, 106, 118), (44, 40, 60)
    if MEME_STYLE == 'gozluk':
        L1, L2, M, D1, D2 = (255, 214, 170), (236, 188, 150), (200, 140, 104), (150, 96, 70), (60, 40, 30)
    cv2.fillPoly(img, [np.array([(x - 22, y + 40), (x + 22, y + 40), (x + 28, y + 76), (x - 28, y + 76)])], M)          # kalın boyun
    cv2.fillPoly(img, [np.array([(x + 4, y + 40), (x + 22, y + 40), (x + 28, y + 76), (x + 6, y + 76)])], D1)
    cv2.fillPoly(img, [np.array([(x - 70, CH), (x - 60, y + 76), (x + 60, y + 76), (x + 70, CH)])], (246, 242, 232))   # beyaz gömlek
    cv2.fillPoly(img, [np.array([(x + 10, y + 76), (x + 60, y + 76), (x + 70, CH), (x + 14, CH)])], (210, 214, 222))
    cv2.ellipse(img, (x, y + 62), (22, 7), 0, 0, 360, (200, 166, 106), 3); cv2.line(img, (x, y + 55), (x + 2, 0), (200, 166, 106), 3)   # ilmek + ip
    head = np.array([(x - 27, y - 36), (x + 27, y - 36), (x + 31, y - 10), (x + 33, y + 6), (x + 30, y + 30),
                     (x + 13, y + 50), (x - 13, y + 50), (x - 30, y + 30), (x - 33, y + 6), (x - 31, y - 10)])          # köşeli kafa, kare çene
    cv2.fillPoly(img, [head], L2)
    cv2.fillPoly(img, [np.array([(x + 2, y - 36), (x + 27, y - 36), (x + 31, y - 10), (x + 33, y + 6), (x + 30, y + 30),
                                 (x + 13, y + 50), (x + 2, y + 50), (x + 6, y + 20), (x + 4, y)])], M)                 # sağ yarı gölgede (yandan sert ışık)
    cv2.ellipse(img, (x - 34, y + 2), (5, 9), 0, 0, 360, M, -1); cv2.ellipse(img, (x + 34, y + 2), (5, 9), 0, 0, 360, D1, -1)   # kulaklar
    cv2.line(img, (x - 30, y + 10), (x - 18, y + 24), M, 2); cv2.line(img, (x + 30, y + 10), (x + 18, y + 24), D2, 2)              # elmacık altı ince gölge
    cv2.fillPoly(img, [np.array([(x - 30, y + 30), (x - 13, y + 50), (x + 13, y + 50), (x + 30, y + 30), (x + 14, y + 47), (x - 14, y + 47)])], D1)   # çene altı
    cv2.line(img, (x - 1, y + 43), (x - 1, y + 49), D1, 2)                                      # çene gamzesi
    cv2.fillPoly(img, [np.array([(x - 29, y - 30), (x - 20, y - 50), (x + 10, y - 54), (x + 30, y - 44), (x + 30, y - 26), (x + 12, y - 38), (x - 14, y - 36)])], D2)   # geriye taranmış saç
    for k in range(5):
        cv2.line(img, (x - 18 + k * 9, y - 48 + k), (x - 4 + k * 9, y - 40 + k), (70, 64, 80), 1)
    cv2.line(img, (x - 26, y - 14), (x - 14, y - 22), D2, 4); cv2.line(img, (x - 14, y - 22), (x - 4, y - 18), D2, 4)    # sol kaş: kalkık
    cv2.line(img, (x + 4, y - 13), (x + 25, y - 14), D2, 4)                                     # sağ kaş: düz, alçak
    cv2.ellipse(img, (x - 15, y - 7), (10, 5), 0, 0, 360, D1, -1); cv2.ellipse(img, (x + 15, y - 7), (10, 5), 0, 0, 360, D2, -1)   # derin göz çukurları
    cv2.line(img, (x - 21, y - 8), (x - 9, y - 8), L1, 1); img[y - 8, x - 14] = (20, 16, 30)      # kısık bakış
    cv2.line(img, (x + 9, y - 7), (x + 21, y - 7), D1, 1); img[y - 7, x + 14] = (20, 16, 30)
    cv2.line(img, (x, y - 4), (x - 2, y + 16), M, 2); cv2.fillPoly(img, [np.array([(x, y - 2), (x + 6, y + 16), (x - 2, y + 18)])], D1)   # keskin burun
    cv2.line(img, (x - 8, y + 21), (x + 10, y + 21), D2, 2)                                     # kısa bıyık
    cv2.line(img, (x - 9, y + 30), (x + 6, y + 30), D2, 2); cv2.line(img, (x + 6, y + 30), (x + 12, y + 27), D2, 2)      # tek taraflı yarım gülümseme
    cv2.line(img, (x - 6, y + 33), (x + 6, y + 33), M, 1)
    cv2.polylines(img, [np.array([(x - 31, y - 10), (x - 33, y + 6), (x - 30, y + 30), (x - 13, y + 50)])], False, L1, 2)     # sol kenar ışığı (havalı)
    if MEME_STYLE == 'gozluk':                                                                  # "deal with it" piksel gözlük yukarıdan iner
        e = min(1.0, max(0.0, (u - 0.15) / 0.35)); gy = int(y - 8 - 120 * (1 - e) ** 2)
        cv2.rectangle(img, (x - 30, gy - 3), (x + 30, gy), (10, 8, 12), -1)
        for sx in (-1, 1):
            cv2.rectangle(img, (x + sx * 16 - 12, gy - 3), (x + sx * 16 + 12, gy + 9), (10, 8, 12), -1)
            cv2.rectangle(img, (x + sx * 16 - 9, gy + 1), (x + sx * 16 - 6, gy + 3), (246, 242, 232), -1)
        cv2.line(img, (x - 34, gy - 1), (x - 30, gy - 1), (10, 8, 12), 3); cv2.line(img, (x + 30, gy - 1), (x + 34, gy - 1), (10, 8, 12), 3)
    return img


def s_john(t):
    img = np.zeros((CH, CW, 3), np.uint8)
    if MEME0 <= t < MEME_END:
        return meme_face(t)
    if t < FREE:
        sx = 0
        for tr in TRIES:
            sx += shake(t, tr, 0.35, 4)
        gallows(img, t, sx)
        john(img, 90 + sx, 200, t)
        figure(img, 128 + sx, 200, 40, (20, 16, 40), 'cap', arms='none')                  # cellat
        lx = 136 + sx
        pulled = any(tr <= t < tr + 0.3 for tr in TRIES)
        cv2.line(img, (lx, 200), (lx + (8 if pulled else 2), 176), (60, 64, 76), 2)
        cv2.line(img, (128 + sx, 176), (lx + (8 if pulled else 2), 177), (20, 16, 40), 2)
        for i in range(10):                                                               # kalabalık
            hx = 8 + i * 18; hy = 262 + (i % 2) * 6
            cv2.circle(img, (hx, hy), 6, (44, 40, 60), -1)
            cv2.ellipse(img, (hx, hy + 16), (8, 11), 0, 180, 360, (44, 40, 60), -1)
            if t >= DROP and i % 2 == 0:                                                  # şaşkın kalabalık: eller havada
                cv2.line(img, (hx - 6, hy + 8), (hx - 9, hy - 8 - int(2 * abs(math.sin(t * 8 + i)))), (44, 40, 60), 2)
                cv2.line(img, (hx + 6, hy + 8), (hx + 9, hy - 8 - int(2 * abs(math.sin(t * 8 + i + 1)))), (44, 40, 60), 2)
        img[270:] = (30, 22, 20)
        n = sum(1 for tr in TRIES if t >= tr)
        if t < DROP:                                                                      # YAKIN ÇEKİM (2x): ilk saniyeden aksiyon
            if t >= TWIST:                                                                # aura ışınları
                for j in range(14):
                    a = j / 14 * 6.28 + t * 0.8; r0, r1 = 26, 34 + 6 * math.sin(t * 6 + j)
                    cv2.line(img, (int(90 + math.cos(a) * r0), int(170 + math.sin(a) * r0)), (int(90 + math.cos(a) * r1), int(170 + math.sin(a) * r1)), (255, 214, 60), 1)
            z = 1.0 + 0.04 * t
            cw, ch = int(90 / z), int(160 / z)
            x0, y0 = 95 - cw // 2, 182 - ch // 2
            crop = img[y0:y0 + ch, x0:x0 + cw]
            img = cv2.resize(crop, (CW, CH), interpolation=cv2.INTER_NEAREST)
            for tr in TRIES:                                                              # her çekişte kırmızı çerçeve vuruşu
                if tr <= t < tr + 0.12:
                    img[:6] = RED; img[-6:] = RED; img[:, :6] = RED; img[:, -6:] = RED
        if n:
            press_text(img, str(n), 90, 70, 40, RED if n < 3 else GOLD)
        if t >= DROP:
            press_text(img, "x3", 150, 60, 16, GOLD)
        return img
    return s_free(t)


def prison(img, t, gate):
    """Taş hapishane: tuğla doku, parmaklıklı pencereler, kemerli demir kapı (gate: 0 kapalı .. 1 açık)."""
    W0, W1, TOP = 0, 92, 96
    cv2.rectangle(img, (W0, TOP), (W1, 232), (118, 110, 104), -1)
    for y in range(TOP, 232, 6):                                                          # taş sıraları
        off = 0 if (y // 6) % 2 else 6
        cv2.line(img, (W0, y), (W1, y), (92, 86, 82), 1)
        for x in range(W0 + off, W1, 12):
            cv2.line(img, (x, y), (x, y + 5), (92, 86, 82), 1)
            if (x * 7 + y * 3) % 5 == 0:
                img[y + 2, min(W1 - 1, x + 4)] = (136, 128, 120)
    for x in range(W0, W1, 10):                                                           # mazgallar
        cv2.rectangle(img, (x, TOP - 6), (x + 5, TOP), (118, 110, 104), -1)
    cv2.rectangle(img, (2, TOP - 34), (28, TOP), (108, 100, 96), -1)                     # gözetleme kulesi
    cv2.fillPoly(img, [np.array([(-2, TOP - 34), (15, TOP - 50), (32, TOP - 34)])], (70, 50, 46))
    cv2.rectangle(img, (10, TOP - 26), (20, TOP - 14), (30, 22, 20), -1)
    glow(img, 15, TOP - 20, 10, (255, 200, 120), 0.25)
    for (wx, wy) in ((8, 112), (30, 112), (8, 140), (68, 112)):                           # parmaklıklı pencereler
        cv2.rectangle(img, (wx, wy), (wx + 12, wy + 14), (24, 18, 18), -1)
        for bx in range(wx + 2, wx + 12, 3):
            cv2.line(img, (bx, wy), (bx, wy + 14), (70, 70, 76), 1)
    gx0, gx1, gy = 38, 76, 164                                                            # kemerli kapı
    cv2.rectangle(img, (gx0 - 4, gy - 4), (gx1 + 4, 232), (96, 90, 86), -1)
    cv2.ellipse(img, ((gx0 + gx1) // 2, gy), ((gx1 - gx0) // 2 + 4, 16), 0, 180, 360, (96, 90, 86), -1)
    cv2.rectangle(img, (gx0, gy), (gx1, 232), (255, 220, 160), -1)                        # içeriden ışık
    cv2.ellipse(img, ((gx0 + gx1) // 2, gy), ((gx1 - gx0) // 2, 12), 0, 180, 360, (255, 220, 160), -1)
    half = (gx1 - gx0) // 2
    w = int(half * (1 - gate))                                                            # kanatlar açılıyor
    for side in (0, 1):
        x0 = gx0 if side == 0 else gx1 - w
        if w > 0:
            cv2.rectangle(img, (x0, gy - 8), (x0 + w, 232), (40, 34, 34), -1)
            for bx in range(x0 + 2, x0 + w, 4):
                cv2.line(img, (bx, gy - 8), (bx, 232), (86, 84, 90), 1)
            cv2.line(img, (x0, gy + 10), (x0 + w, gy + 10), (86, 84, 90), 1)
    if gate > 0.2:                                                                        # yola düşen ışık
        cv2.fillPoly(img, [np.array([(gx0, 232), (gx1, 232), (gx1 + 40, 250), (gx0 + 10, 250)])], (150, 150, 96))


def s_free(t):
    img = np.zeros((CH, CW, 3), np.uint8)
    vgrad(img, DUSK + [(250, 150, 110)], 0, 210); stars(img, t, 30)
    cv2.circle(img, (138, 176), 18, (255, 206, 140), -1); glow(img, 138, 176, 60, (255, 200, 130), 0.35)
    for k, (cx, cy) in enumerate(((120, 60), (40, 40), (150, 110))):                      # bulutlar
        x = int(cx + (t * 3 + k * 20) % 30)
        cv2.ellipse(img, (x, cy), (16, 3), 0, 0, 360, (250, 170, 150), -1)
    cv2.fillPoly(img, [np.array([(92, 210), (130, 196), (180, 204), (180, 232), (92, 232)])], (96, 70, 90))   # tepeler
    img[232:] = (62, 92, 52)
    rng = np.random.default_rng(5)
    for _ in range(140):                                                                  # çimen dokusu
        x, y = int(rng.uniform(0, CW)), int(rng.uniform(234, CH))
        img[y, x] = (80, 116, 64)
    cv2.fillPoly(img, [np.array([(50, 232), (66, 232), (140, 320), (90, 320)])], (150, 124, 90))             # toprak yol
    for (tx, sz) in ((150, 14), (172, 10)):                                               # ağaçlar
        cv2.line(img, (tx, 232), (tx, 232 - sz - 6), (60, 40, 30), 2)
        cv2.circle(img, (tx, 232 - sz - 10), sz, (54, 96, 56), -1)
        cv2.circle(img, (tx - 3, 232 - sz - 13), sz // 2, (76, 124, 70), -1)
    u = t - FREE
    prison(img, t, min(1.0, u / 0.6))
    for k in range(4):                                                                    # özgürlük kuşları
        bx = int(70 + (u * 30 + k * 18) % 120); by = int(70 - k * 8 + 4 * math.sin(t * 5 + k))
        f = 2 if int(t * 8 + k) % 2 else -1
        cv2.line(img, (bx - 3, by + f), (bx, by), (40, 26, 40), 1); cv2.line(img, (bx, by), (bx + 3, by + f), (40, 26, 40), 1)
    x = int(57 + min(max(u - 0.4, 0), 1.6) * 30) if t < LEGEND else 105
    yb = int(232 + min(max(u - 0.4, 0), 1.6) * 6) if t < LEGEND else 242
    john(img, x, yb, t, free=t >= FREE + 1.0, rope=False)
    hy = int(yb - 44 + 5 * 44 / 40)
    if t >= FREE + 1.3:
        cv2.ellipse(img, (x, hy - 4), (6, 3), 0, 180, 360, (170, 166, 160), -1)           # 22 yıl sonra: kırlaşmış saç
    if t < 6.18:                                                                          # yıl sayacı 1885 -> 1907
        yr = 1885 + int(min(1.0, max(0.0, (t - FREE - 0.3) / 1.7)) * 22)
        press_text(img, str(yr), 90, 70, 18, GOLD if yr == 1907 else CREAM)
    elif t < LEGEND:
        press_text(img, "22 YIL", 90, 70, 16, GOLD)
        for j in range(10):
            a = j / 10 * 6.28 + t; r = 36 + 4 * math.sin(t * 6 + j)
            img[int(70 + math.sin(a) * r * 0.4), int(90 + math.cos(a) * r)] = GOLD
    else:
        stamp(img, t, LEGEND)
    return img


# ================================================================= 2) NENE HATUN
def mountains(img, t):
    vgrad(img, [(10, 8, 20), (20, 16, 40), (36, 28, 66), (60, 42, 96)], 0, 220); stars(img, t, 140)
    cv2.circle(img, (150, 50), 10, (230, 246, 250), -1); glow(img, 150, 50, 30, (200, 210, 240), 0.2)
    cv2.fillPoly(img, [np.array([(0, 200), (50, 130), (90, 180), (140, 110), (CW, 170), (CW, 230), (0, 230)])], (60, 64, 76))
    for p in ((50, 130), (140, 110)):
        cv2.fillPoly(img, [np.array([(p[0] - 12, p[1] + 14), (p[0], p[1]), (p[0] + 12, p[1] + 14)])], (230, 246, 250))
    img[230:] = (220, 224, 230)                                                           # kar


def nene(img, x, yb, t, axe=True, run=False):
    figure(img, x, yb, 46, (90, 16, 26), None, arms='none', legs=(90, 16, 26), ph=t * 12 if run else 0)
    k = 46 / 40; hy = int(yb - 46 + 5 * k)
    cv2.fillPoly(img, [np.array([(x - 9, yb - 18), (x + 9, yb - 18), (x + 12, yb), (x - 12, yb)])], (90, 16, 26))   # etek
    cv2.ellipse(img, (x, hy - 1), (8, 8), 0, 180, 360, RED, -1)                           # yazma
    cv2.fillPoly(img, [np.array([(x - 8, hy - 1), (x - 9, hy + 10), (x - 5, hy + 6)])], RED)
    cv2.fillPoly(img, [np.array([(x + 8, hy - 1), (x + 9, hy + 10), (x + 5, hy + 6)])], RED)
    if axe:
        cv2.line(img, (x + 7, hy + 10), (x + 14, hy - 6), (90, 16, 26), 3)
        cv2.line(img, (x + 14, hy + 2), (x + 20, hy - 18), WOOD, 2)
        cv2.fillPoly(img, [np.array([(x + 18, hy - 18), (x + 26, hy - 20), (x + 25, hy - 10), (x + 19, hy - 12)])], (210, 214, 222))


def tabya(img, flag=None, t=0):
    cv2.fillPoly(img, [np.array([(100, 170), (170, 150), (CW, 150), (CW, 236), (90, 236)])], (110, 74, 52))
    for x in range(110, CW, 12):
        cv2.rectangle(img, (x, 152 + (x - 110) // 6 * 0), (x + 6, 160), (110, 74, 52), -1)
    if flag == 'tr':
        flagpole(img, 150, 150, t, 1.0)


def s_nene(t):
    img = np.zeros((CH, CW, 3), np.uint8); mountains(img, t)
    if t < BABY:
        tabya(img)
        for k in range(5):                                                                # tabyada düşman
            figure(img, 116 + k * 12, 156, 20, (60, 64, 76), 'cap', legs=(40, 40, 52))
        cv2.circle(img, (140, 140), 4 + int(2 * math.sin(t * 12)), (255, 120, 40), -1); glow(img, 140, 140, 18, (255, 200, 130), 0.4)
        return img
    if t < CHARGE:
        cv2.rectangle(img, (14, 170), (84, 240), (110, 74, 52), -1)                         # ev
        cv2.fillPoly(img, [np.array([(8, 172), (90, 172), (49, 146)])], (70, 46, 34))
        cv2.rectangle(img, (24, 194), (52, 222), (255, 200, 130), -1)                       # pencere: beşik
        cv2.ellipse(img, (38, 216), (10, 5), 0, 0, 180, WOOD, -1)
        cv2.circle(img, (38, 211), 3, SKIN, -1)
        glow(img, 38, 208, 28, (255, 200, 130), 0.3)
        nene(img, 110, 238, t, axe=t > BABY + 1.2)
        tabya(img)
        return img
    u = t - CHARGE
    tabya(img, 'tr' if t >= N_ST else None, t)
    if t < N_ST:
        x = int(40 + u * 28)
        for k in range(5):                                                                # köylüler arkada
            fx = x - 22 - k * 12
            figure(img, fx, 240 - (k % 2) * 3, 30, [(110, 74, 52), (60, 64, 76), (120, 130, 70)][k % 3], 'fez' if k % 2 else None, ph=t * 12 + k)
            cv2.line(img, (fx + 5, 222), (fx + 9, 204), WOOD, 1)
        nene(img, x, 240, t, run=True)
        for k in range(4):
            figure(img, 132 + k * 12, 156 + int(u * 6), 20, (60, 64, 76), 'cap', legs=(40, 40, 52))
        if u < 0.18:
            flash(img, CREAM, 0.55 * (1 - u / 0.18))
        img = np.roll(img, shake(t, CHARGE, 0.4, 5), 1)
        return img
    nene(img, 120, 152, t)
    for k in range(4):
        figure(img, 40 + k * 16, 240, 30, [(110, 74, 52), (60, 64, 76), (120, 130, 70)][k % 3], 'fez' if k % 2 else None, arms='none')
    stamp(img, t, N_ST)
    return img


# ================================================================= 2b) ŞAHİN BEY (Antep, 1920) – saygılı, dimdik
def pass_bg(img, t):
    """Antep, gün batımı: tepeler, fıstık ağaçları, taş kemerli köprü ve dere, toz ve duman."""
    vgrad(img, [(40, 18, 30), (110, 44, 50), (220, 110, 80), (250, 160, 100), (255, 200, 130)], 0, 196)
    cv2.circle(img, (34, 176), 18, (255, 214, 140), -1); glow(img, 34, 176, 60, (255, 200, 130), 0.35)
    cv2.fillPoly(img, [np.array([(0, 186), (30, 160), (70, 176), (110, 150), (CW, 168), (CW, 214), (0, 214)])], (150, 96, 70))   # uzak tepeler
    cv2.fillPoly(img, [np.array([(0, 200), (50, 180), (100, 196), (CW, 184), (CW, 222), (0, 222)])], (120, 80, 60))
    rng = np.random.default_rng(11)
    for k in range(14):                                                                   # fıstık ağaçları
        tx = int(rng.uniform(4, 120)); ty = int(190 + rng.uniform(0, 20))
        cv2.line(img, (tx, ty), (tx, ty + 5), (70, 46, 34), 1)
        cv2.circle(img, (tx, ty - 1), 3 + k % 2, (80, 88, 50), -1); cv2.circle(img, (tx - 1, ty - 2), 1, (120, 130, 70), -1)
    img[218:] = (150, 110, 76)
    cv2.fillPoly(img, [np.array([(0, 262), (CW, 252), (CW, 268), (0, 280)])], (60, 90, 120))                        # dere
    for k in range(10):
        x = int((k * 23 + t * 12) % CW); cv2.line(img, (x, 266 - k % 3), (x + 5, 266 - k % 3), (150, 180, 210), 1)
    for k in range(4):                                                                    # taş kemerli köprü
        bx = 10 + k * 26
        cv2.rectangle(img, (bx, 244), (bx + 26, 264), (176, 150, 120), -1)
        cv2.ellipse(img, (bx + 13, 264), (9, 12), 0, 180, 360, (40, 46, 60), -1)
        for yy in range(246, 262, 5):
            cv2.line(img, (bx, yy), (bx + 26, yy), (150, 126, 100), 1)
    cv2.rectangle(img, (6, 240), (114, 244), (200, 176, 140), -1)
    cv2.fillPoly(img, [np.array([(0, 232), (CW, 222), (CW, 240), (0, 248)])], (196, 156, 112))                      # yol
    cv2.fillPoly(img, [np.array([(118, 152), (148, 118), (CW, 126), (CW, CH), (126, CH), (134, 238)])], (100, 66, 52))   # sağda kayalık geçit
    for k in range(7):
        cv2.line(img, (138 + k * 6, 150 + k * 9), (CW, 158 + k * 12), (76, 50, 42), 1)
    for k in range(5):                                                                    # kum torbası siper
        cv2.ellipse(img, (140 + k * 9, 156 + k * 6), (6, 3), 0, 0, 360, (200, 176, 130), -1)
        cv2.ellipse(img, (140 + k * 9, 156 + k * 6), (6, 3), 0, 0, 360, (110, 84, 56), 1)
    m = (np.arange(CH)[:, None] > 200) & (np.arange(CH)[:, None] < 236) & (BAY < 0.18)     # toz pusu
    img[m] = (img[m] * 0.6 + np.array((230, 200, 150)) * 0.4).astype(np.uint8)


def column(img, t, x0, stop=False):
    """Kalabalık ordu: iki sıra piyade, atlı subay, top arabası, arkalarında toz bulutu."""
    for k in range(5):                                                                    # toz bulutu
        cx = int(x0 - 120 + k * 16 + 4 * math.sin(t * 2 + k)); cy = 216 - (k % 2) * 4
        mm = np.zeros((CH, CW), np.uint8); cv2.ellipse(mm, (cx, cy), (14, 7), 0, 0, 360, 1, -1)
        mm = (mm > 0) & (BAY < 0.5)
        img[mm] = (img[mm] * 0.4 + np.array((220, 190, 140)) * 0.6).astype(np.uint8)
    for k in range(22):
        row = k % 2; x = int(x0 + (k // 2) * 10 - 100 - (0 if stop else (t * 6) % 10)) + row * 5; y = 226 + row * 12
        if x < -10 or x > 118: continue
        figure(img, x, y, 22, (50, 70, 120), 'cap', legs=(150, 26, 30), ph=0 if stop else t * 10 + k)   # mavi ceket, kırmızı pantolon
        cv2.line(img, (x + 4, y - 18), (x + 8, y - 28), (200, 204, 212), 1)
    hx = int(x0 - 6)                                                                      # atlı subay
    if -20 < hx < 118:
        cv2.ellipse(img, (hx, 222), (10, 5), 0, 0, 360, (70, 46, 34), -1)
        cv2.line(img, (hx + 8, 220), (hx + 13, 212), (70, 46, 34), 3); cv2.circle(img, (hx + 14, 211), 2, (70, 46, 34), -1)
        for lx in (-7, -3, 4, 8):
            cv2.line(img, (hx + lx, 225), (hx + lx + (1 if int(t * 8) % 2 else -1) * (0 if stop else 1), 233), (60, 40, 30), 1)
        figure(img, hx, 220, 18, (50, 70, 120), 'cap', arms='none', legs=(150, 26, 30))
        cv2.line(img, (hx + 4, 206), (hx + 10, 200), (220, 224, 230), 1)                  # kılıç
    cx = int(x0 - 40)                                                                     # top arabası
    if -20 < cx < 118:
        cv2.rectangle(img, (cx - 12, 228), (cx + 6, 234), (60, 64, 76), -1); cv2.line(img, (cx + 4, 229), (cx + 20, 223), (44, 40, 60), 3)
        cv2.circle(img, (cx - 6, 238), 5, (70, 46, 34), -1); cv2.circle(img, (cx - 6, 238), 5, OUT, 1)


def sahin(img, x, yb, t, raise_rifle=False):
    figure(img, x, yb, 50, (110, 96, 70), None, must=True, arms='none', legs=(80, 70, 50))
    k = 50 / 40; hy = int(yb - 50 + 5 * k)
    cv2.rectangle(img, (x - 6, hy - 13), (x + 6, hy - 3), (40, 30, 26), -1)
    for j in range(4): img[hy - 12 + j * 3, x - 5:x + 6:2] = (70, 56, 46)
    cv2.line(img, (x - 7, hy + 9), (x + 7, hy + 27), (200, 160, 80), 2)
    cv2.line(img, (x + 7, hy + 9), (x - 7, hy + 27), (200, 160, 80), 2)
    if raise_rifle:
        cv2.line(img, (x + 7, hy + 10), (x + 12, hy - 6), (110, 96, 70), 4); cv2.line(img, (x + 8, hy - 2), (x + 20, hy - 30), (70, 46, 34), 3)
    else:
        cv2.line(img, (x + 7, hy + 10), (x + 10, hy + 24), (110, 96, 70), 4); cv2.line(img, (x + 2, hy + 30), (x + 18, hy + 2), (70, 46, 34), 3)
    cv2.line(img, (x - 7, hy + 10), (x - 9, hy + 24), (110, 96, 70), 4)


def sahin_bust(img, x, y, t):
    """Yakın plan Şahin Bey (saygılı, dimdik): siyah kalpak, gür bıyık, çapraz fişeklikler, yelek, tüfek."""
    SK, SKD, SKL = (222, 170, 128), (186, 128, 92), (240, 196, 156)
    JACKET, JACKET_D = (60, 64, 76), (44, 40, 60)
    cv2.ellipse(img, (x, y + 44), (52, 22), 0, 180, 360, JACKET, -1); cv2.rectangle(img, (x - 52, y + 44), (x + 52, CH), JACKET, -1)   # koyu ceket
    cv2.fillPoly(img, [np.array([(x - 12, y + 30), (x + 12, y + 30), (x, y + 60)])], (246, 242, 232))                                 # beyaz gömlek yakası
    cv2.line(img, (x, y + 60), (x, CH), JACKET_D, 1)
    cv2.fillPoly(img, [np.array([(x - 52, y + 44), (x - 60, y + 64), (x - 62, CH), (x - 44, CH), (x - 40, y + 60)])], JACKET_D)    # kollar
    cv2.fillPoly(img, [np.array([(x + 52, y + 44), (x + 60, y + 64), (x + 62, CH), (x + 44, CH), (x + 40, y + 60)])], JACKET_D)
    for a, b in (((x - 40, y + 40), (x + 30, y + 120)), ((x + 40, y + 40), (x - 30, y + 120))):              # çapraz fişeklikler
        cv2.line(img, a, b, (140, 100, 60), 8)
        for q in range(9):
            px = int(a[0] + (b[0] - a[0]) * q / 9); py = int(a[1] + (b[1] - a[1]) * q / 9)
            cv2.rectangle(img, (px - 2, py - 3), (px + 2, py + 3), (220, 180, 80), -1)
    cv2.line(img, (x + 70, y + 130), (x + 30, y - 40), (70, 46, 34), 6)                      # tüfek (dik tutulmuş)
    cv2.line(img, (x + 34, y - 30), (x + 26, y - 56), (60, 64, 76), 3)
    cv2.circle(img, (x + 52, y + 60), 8, SK, -1)                                              # tüfeği tutan el
    cv2.rectangle(img, (x - 7, y + 18), (x + 7, y + 30), SKD, -1)                              # boyun
    fp = np.array([(x - 16, y - 12), (x + 16, y - 12), (x + 17, y + 2), (x + 14, y + 13), (x + 7, y + 21), (x - 7, y + 21), (x - 14, y + 13), (x - 17, y + 2)])
    cv2.fillPoly(img, [fp], SK)
    cv2.fillPoly(img, [np.array([(x + 8, y + 2), (x + 15, y + 2), (x + 12, y + 12), (x + 6, y + 18)])], SKD)
    cv2.line(img, (x - 10, y - 9), (x + 6, y - 9), SKL, 1)
    cv2.ellipse(img, (x - 17, y + 1), (3, 5), 0, 0, 360, SKD, -1); cv2.ellipse(img, (x + 17, y + 1), (3, 5), 0, 0, 360, SKD, -1)
    for sx in (-1, 1):                                                                        # kararlı, keskin bakış
        gx = x + sx * 7
        cv2.line(img, (gx + 5 * sx, y - 5), (gx - 4 * sx, y - 4), (40, 28, 24), 2)
        cv2.rectangle(img, (gx - 3, y - 1), (gx + 3, y), (250, 246, 236), -1); cv2.rectangle(img, (gx - 1, y - 1), (gx + 1, y), (60, 40, 30), -1)
    cv2.line(img, (x, y - 1), (x - 1, y + 7), SKD, 1); cv2.line(img, (x - 2, y + 8), (x + 2, y + 8), SKD, 1)
    cv2.ellipse(img, (x, y + 12), (11, 4), 0, 0, 360, (40, 28, 24), -1)                        # gür bıyık
    cv2.ellipse(img, (x - 9, y + 14), (4, 2), 30, 0, 360, (40, 28, 24), -1); cv2.ellipse(img, (x + 9, y + 14), (4, 2), -30, 0, 360, (40, 28, 24), -1)
    cv2.line(img, (x - 3, y + 17), (x + 3, y + 17), (150, 90, 70), 1)
    kp = np.array([(x - 17, y - 11), (x + 17, y - 11), (x + 18, y - 34), (x - 18, y - 34)])    # siyah kalpak
    cv2.fillPoly(img, [kp], (34, 26, 24))
    for jj in range(7):
        for ii in range(9):
            img[y - 32 + jj * 3, x - 15 + ii * 4 + (jj % 2) * 2] = (66, 52, 44)
    cv2.line(img, (x - 18, y - 12), (x + 18, y - 12), (20, 16, 14), 2)


def s_sahin(t):
    img = np.zeros((CH, CW, 3), np.uint8); pass_bg(img, t)
    if t < BABY:                                                                          # ordu geliyor
        column(img, t, 70 + (t - NENE) * 12)
        return img
    if t < CHARGE:                                                                        # Şahin Bey ve avuç dolusu adam
        column(img, t, 96 + (t - BABY) * 4)
        for k in range(4):
            fx = 140 + k * 9; figure(img, fx, 150 + k * 6, 20, (110, 96, 70), 'fez' if k % 2 else None, legs=(80, 70, 50))
        sahin(img, 150, 226, t)
        return img
    u = t - CHARGE
    if t < N_ST:                                                                          # 16. sn: yakın plan portre
        img[:] = 0; vgrad(img, [(40, 18, 30), (110, 44, 50), (220, 110, 80), (250, 160, 100)], 0, CH)
        glow(img, 90, 120, 80, (255, 200, 130), 0.35)
        B.flagpole(img, 150, 200, t, 1.6)
        for jj in range(16):
            a = jj / 16 * 6.28 + t * 0.6; r0, r1 = 40, 58 + 8 * math.sin(t * 5 + jj)
            cv2.line(img, (int(84 + math.cos(a) * r0), int(112 + math.sin(a) * r0)), (int(84 + math.cos(a) * r1), int(112 + math.sin(a) * r1)), GOLD, 1)
        for k in range(14):                                                               # uçuşan kıvılcım/toz
            px = int((k * 31 + t * 30) % CW); py = int(260 - ((t * 25 + k * 17) % 240)); img[py, px] = (255, 214, 140)
        sahin_bust(img, 84, 124, t)
        if u < 0.18:
            flash(img, CREAM, 0.5 * (1 - u / 0.18))
        return img
    column(img, t, 108, stop=True)                                                        # ordu durdu
    for k in range(4):
        fx = 140 + k * 9; fy = 150 + k * 6
        figure(img, fx, fy, 20, (110, 96, 70), 'fez' if k % 2 else None, legs=(80, 70, 50))
        if (int(t * 6) + k) % 3 == 0:
            cv2.circle(img, (fx - 6, fy - 14), 2, (255, 236, 190), -1)
            cv2.circle(img, (fx - 10, fy - 16), 3, (200, 196, 190), -1)
    sahin(img, 150, 226, t, raise_rifle=True)
    press_text(img, "GÜNLERCE", 60, 120, 10, CREAM)
    stamp(img, t, N_ST)
    return img


# ================================================================= 3) SULLY
def plane(img, x, y, ang=0.0, s=1.0, smoke=False, t=0):
    c, sn = math.cos(ang), math.sin(ang)
    def R(px, py): return (int(x + (px * c - py * sn) * s), int(y + (px * sn + py * c) * s))
    body = np.array([R(-40, -5), R(30, -5), R(42, 0), R(30, 5), R(-36, 5), R(-44, -2)])
    cv2.fillPoly(img, [body], (246, 242, 232)); cv2.polylines(img, [body], True, OUT, 1)
    cv2.fillPoly(img, [np.array([R(-38, -5), R(-46, -18), R(-40, -18), R(-30, -5)])], (60, 120, 160))   # kuyruk
    cv2.fillPoly(img, [np.array([R(-6, 2), R(14, 2), R(-2, 14), R(-10, 14)])], (210, 214, 222))           # kanat
    cv2.ellipse(img, R(2, 9), (int(6 * s), int(3 * s)), math.degrees(ang), 0, 360, (100, 106, 118), -1)  # motor
    cv2.line(img, R(-30, 0), R(26, 0), (60, 120, 160), 1)
    for k in range(10):
        img[min(CH - 1, max(0, R(-28 + k * 5, -2)[1])), min(CW - 1, max(0, R(-28 + k * 5, -2)[0]))] = (20, 16, 40)
    if smoke:
        for k in range(6):
            px, py = R(-10 - k * 9, 10 + k * 2)
            cv2.circle(img, (px, py - int(k * 1.5)), 2 + k, (100, 106, 118), -1)
            if k < 2: cv2.circle(img, R(2, 9), 3, (255, 120, 40), -1)


def skyline(img, base, col=(60, 64, 76)):
    rng = np.random.default_rng(9); x = 0
    while x < CW:
        w = int(rng.uniform(8, 18)); h = int(rng.uniform(16, 60))
        cv2.rectangle(img, (x, base - h), (x + w, base), col, -1)
        for wy in range(base - h + 4, base - 2, 6):
            for wx in range(x + 2, x + w - 2, 4):
                if rng.random() < 0.3: img[wy, wx] = (255, 214, 60)
        x += w + 1


def s_sully(t):
    img = new([(60, 120, 160), (120, 180, 210), (150, 156, 168), (210, 214, 222)], 210)
    skyline(img, 210)
    sea(img, 210, t, (60, 90, 120), (30, 50, 84), (210, 214, 222))
    if t < GLIDE:
        u = t - SULLY
        x = int(40 + u * 12); y = int(120 - u * 4 if t < DEAD else 108 + (t - DEAD) * 4)
        plane(img, x, y, -0.08 if t < DEAD else 0.06, 1.2, smoke=t > SULLY + 0.6, t=t)
        if t < SULLY + 0.8:                                                                # kuş sürüsü
            for k in range(9):
                bx = int(150 - u * 120 + (k % 3) * 8); by = int(100 + (k // 3) * 7 + 3 * math.sin(t * 20 + k))
                cv2.line(img, (bx - 2, by), (bx, by + 2), OUT, 1); cv2.line(img, (bx, by + 2), (bx + 2, by), OUT, 1)
        if t >= DEAD:
            press_text(img, "0 MOTOR", 90, 70, 10, RED)
        return img
    if t < WINGS:
        e = ss((t - GLIDE) / (WINGS - GLIDE - 0.4))
        x = int(30 + e * 70); y = int(150 + e * 64)
        plane(img, x, y, 0.12 * (1 - e), 1.2)
        if e >= 0.98:
            for k in range(10):
                a = k * 0.6; cv2.circle(img, (int(x + 10 + math.cos(a) * 26), int(216 - abs(math.sin(a)) * 10)), 2, (230, 246, 250), -1)
        return img
    plane(img, 100, 216, 0.0, 1.2)
    for k in range(8):                                                                     # kanatta yolcular
        figure(img, 86 + k * 4, 228 + (k % 2), 10, [(150, 26, 30), (60, 64, 76), (120, 130, 70), (44, 40, 60)][k % 4], arms='none')
    for k, fx in enumerate((22, 158)):                                                     # kurtarmaya gelen feribotlar
        d = 1 if k == 0 else -1; bx = int(fx + d * min(t - WINGS, 3.0) * 6)
        hull = np.array([(bx - 18 * d, 226), (bx + 14 * d, 226), (bx + 22 * d, 230), (bx + 14 * d, 236), (bx - 18 * d, 236)])
        cv2.fillPoly(img, [hull], (246, 242, 232)); cv2.polylines(img, [hull], True, OUT, 1)
        cv2.line(img, (bx - 18 * d, 232), (bx + 18 * d, 232), (60, 120, 160), 2)                      # mavi şerit
        cv2.rectangle(img, (min(bx - 12 * d, bx + 8 * d), 218), (max(bx - 12 * d, bx + 8 * d), 226), (230, 232, 236), -1)   # kabin
        cv2.rectangle(img, (min(bx - 12 * d, bx + 8 * d), 218), (max(bx - 12 * d, bx + 8 * d), 226), OUT, 1)
        for w in range(4):
            wx = bx - 10 * d + w * 5 * d; cv2.rectangle(img, (wx - 1, 220), (wx + 1, 223), (60, 120, 160), -1)
        cv2.rectangle(img, (min(bx - 4 * d, bx), 213), (max(bx - 4 * d, bx), 218), (230, 232, 236), -1)  # köprü üstü
        for q in range(5):                                                                 # arkada köpük izi
            ex = bx - (22 + q * 6) * d; cv2.line(img, (ex - 2, 234 + q % 2), (ex + 2, 234 + q % 2), (230, 246, 250), 1)
    if t >= ALL:
        press_text(img, "155/155", 90, 90, 12, CREAM)
    if t >= S_ST:
        stamp(img, t, S_ST, col=CREAM, y=60)
    return img


# ================================================================= 4) HEZARFEN
def bosphorus(img, t):
    """İstanbul, gün batımı: taş Galata Kulesi, kırmızı çatılı evler, Boğaz'da kayıklar, martılar, Üsküdar camileri."""
    vgrad(img, [(60, 26, 50), (130, 44, 60), (220, 90, 70), (250, 150, 90), (255, 196, 120)], 0, 200)
    for k in range(4):                                                                     # ince bulutlar
        cx = int((k * 60 + t * 3) % 240) - 30; cv2.ellipse(img, (cx, 60 + k * 26), (30, 3), 0, 0, 360, (250, 150, 110) if k % 2 else (220, 110, 120), -1)
    cv2.circle(img, (112, 192), 15, (255, 214, 140), -1); glow(img, 112, 192, 56, (255, 200, 130), 0.3)
    sea(img, 200, t, (60, 90, 120), (20, 30, 54), (255, 200, 130))
    for k in range(16):                                                                    # güneşin sudaki yansıması
        y = 202 + k * 5; w = 4 + k; cv2.line(img, (112 - w, y), (112 + w - (k % 3), y), (255, 200, 130), 1)
    cv2.fillPoly(img, [np.array([(0, 140), (50, 156), (66, 202), (0, 202)])], (70, 46, 60))               # Galata yamacı
    rng = np.random.default_rng(21)
    for k in range(12):                                                                    # kırmızı çatılı ahşap evler
        hx = int(rng.uniform(0, 56)); hy = int(150 + rng.uniform(0, 44)) + hx // 6
        cv2.rectangle(img, (hx, hy), (hx + 9, hy + 7), (200, 176, 140), -1)
        cv2.fillPoly(img, [np.array([(hx - 1, hy), (hx + 10, hy), (hx + 4, hy - 4)])], (170, 60, 50))
        img[hy + 3, hx + 3] = (255, 214, 140)
    cv2.rectangle(img, (14, 64), (32, 200), (170, 160, 140), -1)                           # taş kule
    for yy in range(66, 200, 5):
        off = 0 if (yy // 5) % 2 else 3
        for xx in range(14 + off, 32, 6):
            cv2.rectangle(img, (xx, yy), (xx + 5, yy + 4), (150, 140, 120), 1)
    cv2.line(img, (31, 64), (31, 200), (120, 110, 100), 1)
    for yy in range(84, 196, 16):
        cv2.rectangle(img, (21, yy), (25, yy + 7), (20, 16, 40), -1); cv2.ellipse(img, (23, yy), (2, 2), 0, 180, 360, (20, 16, 40), -1)
    cv2.rectangle(img, (9, 58), (37, 64), (190, 180, 160), -1)                              # balkon
    for xx in range(10, 37, 3): cv2.line(img, (xx, 58), (xx, 64), (120, 110, 100), 1)
    cv2.rectangle(img, (12, 50), (34, 58), (170, 160, 140), -1)
    for xx in range(14, 33, 5): cv2.rectangle(img, (xx, 51), (xx + 2, 56), (20, 16, 40), -1)
    cv2.fillPoly(img, [np.array([(10, 50), (36, 50), (23, 24)])], (60, 64, 76))            # külah
    cv2.line(img, (23, 24), (23, 18), (200, 160, 80), 1)
    cv2.fillPoly(img, [np.array([(130, 198), (CW, 184), (CW, 206), (122, 206)])], (70, 46, 60))      # Üsküdar kıyısı
    for k in range(8):
        hx = 132 + k * 6; cv2.rectangle(img, (hx, 194 - k % 3), (hx + 5, 200), (200, 176, 140), -1)
    for mx, w in ((158, 12), (174, 8)):                                                    # cami kubbeleri
        cv2.rectangle(img, (mx - w, 186), (mx + w, 198), (170, 160, 150), -1)
        cv2.ellipse(img, (mx, 186), (w, w - 3), 0, 180, 360, (110, 106, 118), -1)
        cv2.line(img, (mx, 186 - w + 3), (mx, 186 - w - 1), (200, 160, 80), 1)
    for mx in (144, 172, 188):                                                             # minareler
        cv2.line(img, (mx, 198), (mx, 166), (200, 196, 190), 2); cv2.line(img, (mx - 2, 178), (mx + 2, 178), (200, 196, 190), 1)
        cv2.fillPoly(img, [np.array([(mx - 2, 166), (mx + 2, 166), (mx, 158)])], (110, 106, 118))
    for k in range(3):                                                                     # Boğaz'da kayıklar
        bx = int((60 + k * 40 + t * (3 + k)) % 200) - 10; by = 216 + k * 16
        cv2.fillPoly(img, [np.array([(bx - 8, by), (bx + 8, by), (bx + 5, by + 3), (bx - 5, by + 3)])], (110, 70, 50))
        cv2.line(img, (bx, by), (bx, by - 9), (70, 46, 34), 1)
        cv2.fillPoly(img, [np.array([(bx, by - 9), (bx + 6, by - 2), (bx, by - 2)])], (246, 242, 232))
    for k in range(5):                                                                     # martılar
        mx = int((k * 37 + t * 14) % 200) - 10; my = 90 + (k * 19) % 60
        ph = 2 if int(t * 6 + k) % 2 else 0
        cv2.line(img, (mx - 3, my - ph), (mx, my), (246, 242, 232), 1); cv2.line(img, (mx, my), (mx + 3, my - ph), (246, 242, 232), 1)


def hezarfen(img, x, y, t, spread=1.0, flap=0.0, shadow=False):
    w = int(26 * spread); f = int(4 * math.sin(flap))
    if shadow:                                                                             # sudaki gölge
        cv2.ellipse(img, (x, 240), (w, 3), 0, 0, 360, (20, 30, 54), -1)
    for sx in (-1, 1):
        cv2.fillPoly(img, [np.array([(x, y - 14), (x + sx * w, y - 22 + f), (x + sx * (w - 6), y - 10), (x, y - 8)])], (246, 242, 232))
        for q in range(4):                                                                 # tüy deseni
            fx = x + sx * int((q + 1) * w / 5); cv2.line(img, (fx, y - 16 + f * q // 4), (fx - sx * 2, y - 9), (200, 196, 190), 1)
        cv2.line(img, (x, y - 14), (x + sx * w, y - 22 + f), WOOD_D, 1)
    cv2.line(img, (x - w, y - 22 + f), (x + w, y - 22 + f), WOOD_D, 1)
    figure(img, x, y, 26, (60, 120, 160), None, arms='none', legs=(110, 70, 50))
    cv2.ellipse(img, (x, y - 24), (4, 3), 0, 180, 360, (246, 242, 232), -1)               # sarık


def s_hez(t):
    img = np.zeros((CH, CW, 3), np.uint8); bosphorus(img, t)
    if t < JUMP:
        hezarfen(img, 23, 56, t, 0.6)
        return img
    if t < H_ST:
        u = (t - JUMP) / (H_ST - JUMP)
        x = int(23 + u * 140); y = int(56 + u * 120 - 26 * math.sin(u * math.pi))
        hezarfen(img, x, y, t, 1.0, t * 10, shadow=True)
        if t >= FLY and t < FLY + 0.15:
            flash(img, CREAM, 0.4)
        for k in range(8):                                                                 # izleyen kalabalık (kıyı), eller havada
            fx, fy = 36 + k * 4, 196 - k // 2
            if k % 2:
                man_up(img, fx, fy, 11, [(150, 26, 30), (60, 64, 76), (120, 130, 70)][k % 3], 'fez')
            else:
                figure(img, fx, fy, 11, [(150, 26, 30), (60, 64, 76), (120, 130, 70)][k % 3], None, arms='none')
        return img
    hezarfen(img, 165, 186, t, 0.7)
    for k in range(5):
        man_up(img, 190 + k * 0, 186, 12, (150, 26, 30), 'fez') if False else figure(img, 176 + k * 8, 190, 12, [(150, 26, 30), (60, 64, 76), (120, 130, 70)][k % 3], 'fez', arms='none')
    stamp(img, t, H_ST)
    return img


# ================================================================= SON
def _g(sb, c0, c1, y0, y1):
    for y in range(y0, y1):
        f = (y - y0) / max(1, y1 - y0); sb[y] = [int(c0[i] + (c1[i] - c0[i]) * f) for i in range(3)]


def _ic_john(sb):
    _g(sb, (60, 42, 96), (160, 80, 130), 0, 60)
    cv2.line(sb, (20, 56), (20, 10), (150, 96, 70), 3); cv2.line(sb, (20, 10), (46, 10), (150, 96, 70), 3)
    cv2.line(sb, (40, 10), (40, 22), (200, 166, 106), 1)
    cv2.circle(sb, (40, 26), 4, SKIN, -1); cv2.rectangle(sb, (36, 30), (44, 44), (246, 242, 232), -1)
    cv2.rectangle(sb, (34, 22), (46, 25), (10, 8, 12), -1)                                  # gözlük
    cv2.rectangle(sb, (10, 50), (60, 56), (110, 70, 50), -1)


def _ic_sahin(sb):
    _g(sb, (110, 44, 50), (250, 160, 100), 0, 60)
    cv2.rectangle(sb, (28, 26), (42, 56), (60, 64, 76), -1)
    cv2.line(sb, (28, 28), (42, 46), (220, 180, 80), 2); cv2.line(sb, (42, 28), (28, 46), (220, 180, 80), 2)
    cv2.circle(sb, (35, 20), 6, (222, 170, 128), -1); cv2.rectangle(sb, (29, 8), (41, 15), (34, 26, 24), -1)
    cv2.line(sb, (31, 23), (39, 23), (40, 28, 24), 2)
    cv2.line(sb, (46, 56), (52, 8), (70, 46, 34), 2)
    cv2.rectangle(sb, (54, 12), (66, 20), RED, -1); cv2.circle(sb, (59, 16), 2, (246, 242, 232), -1)


def _ic_sully(sb):
    _g(sb, (120, 180, 210), (210, 214, 222), 0, 36)
    sb[36:] = (30, 78, 118)
    cv2.fillPoly(sb, [np.array([(10, 36), (58, 36), (62, 39), (58, 42), (12, 42)])], (246, 242, 232))
    cv2.fillPoly(sb, [np.array([(14, 36), (8, 26), (14, 26), (20, 36)])], (60, 120, 160))
    for k in range(6): sb[38, 20 + k * 6] = (60, 120, 160)
    for k in range(5): cv2.circle(sb, (28 + k * 5, 34), 2, (150, 26, 30) if k % 2 else (60, 64, 76), -1)


def _ic_hez(sb):
    _g(sb, (130, 44, 60), (250, 150, 90), 0, 46)
    sb[46:] = (60, 90, 120)
    cv2.rectangle(sb, (8, 14), (18, 50), (170, 160, 140), -1); cv2.fillPoly(sb, [np.array([(6, 14), (20, 14), (13, 2)])], (60, 64, 76))
    cv2.fillPoly(sb, [np.array([(44, 22), (26, 16), (30, 26)])], (246, 242, 232)); cv2.fillPoly(sb, [np.array([(44, 22), (62, 16), (58, 26)])], (246, 242, 232))
    cv2.circle(sb, (44, 22), 3, SKIN, -1); cv2.rectangle(sb, (42, 25), (46, 32), (60, 120, 160), -1)
    cv2.ellipse(sb, (56, 46), (8, 4), 0, 180, 360, (110, 106, 118), -1)


_THUMBS = {}


def _thumbs():
    """Son kart için videodaki asıl sahnelerden küçük resimler (bir kez hesaplanır)."""
    if not _THUMBS:
        spec = [(s_john, 2.6, (0, 50, 180, 290)), (s_sahin, 15.6, (10, 50, 170, 290)),
                (s_sully, 26.0, (30, 120, 170, 300)), (s_hez, 34.0, (20, 30, 180, 270))]
        for k, (fn, tt, (x0, y0, x1, y1)) in enumerate(spec):
            fr = fn(tt)
            _THUMBS[k] = cv2.resize(fr[y0:y1, x0:x1], (76, 96), interpolation=cv2.INTER_AREA)
    return _THUMBS


def s_end(t):
    img = new(NIGHT + [(100, 60, 120), (220, 110, 120)], 230); stars(img, t, 200)
    img[230:] = (20, 16, 40)
    th = _thumbs()
    rng = np.random.default_rng(int(t * 8))
    for i, (dx, dy) in enumerate([(9, 8), (95, 8), (9, 110), (95, 110)]):
        a = t - END - i * 0.12
        if a > 0:
            pulse = 0.25 + 0.12 * math.sin(t * 5 + i)
            glow(img, dx + 38, dy + 48, 60, GOLD, pulse)                                    # kart arkası parıltı
            cv2.rectangle(img, (dx - 3, dy - 3), (dx + 78, dy + 98), (120, 70, 20), -1)      # koyu dış çerçeve
            cv2.rectangle(img, (dx - 2, dy - 2), (dx + 77, dy + 97), GOLD, -1)              # altın çerçeve
            cv2.line(img, (dx - 2, dy - 2), (dx + 77, dy - 2), (255, 250, 200), 1)           # üst parlak kenar
            img[dy:dy + 96, dx:dx + 76] = th[i]
            sh = int((t * 60 + i * 40) % 220) - 60                                           # kayan parlama
            for k in range(6):
                x = dx + sh + k
                if dx <= x < dx + 76:
                    for y in range(dy, dy + 96):
                        xx = x + (y - dy) // 3
                        if dx <= xx < dx + 76:
                            img[y, xx] = np.minimum(255, img[y, xx].astype(int) + 40)
            for (cx, cy) in ((dx - 2, dy - 2), (dx + 77, dy - 2), (dx - 2, dy + 97), (dx + 77, dy + 97)):
                cv2.rectangle(img, (cx - 2, cy - 2), (cx + 2, cy + 2), (255, 250, 200), -1)  # köşe perçinleri
            cv2.rectangle(img, (dx + 2, dy + 2), (dx + 14, dy + 14), (20, 16, 40), -1)
            cv2.rectangle(img, (dx + 2, dy + 2), (dx + 14, dy + 14), GOLD, 1)
            press_text(img, str(i + 1), dx + 8, dy + 8, 8, GOLD)
    for _ in range(14):                                                                      # uçuşan altın kıvılcımlar
        x, y = int(rng.uniform(4, 176)), int(rng.uniform(14, 246))
        img[y, x] = (255, 240, 170)
        if rng.random() < 0.4:
            img[y - 1:y + 2, x] = (255, 214, 90); img[y, x - 1:x + 2] = (255, 214, 90)
    return img


def frame_at(t):
    if t < NENE:
        img = s_john(t)
    elif t < SULLY:
        img = s_sahin(t)
    elif t < HEZ:
        img = s_sully(t)
    elif t < END:
        img = s_hez(t)
    else:
        img = s_end(t)
    img = pal8(img)
    fr = np.ascontiguousarray(cv2.resize(img, (1080, 1920), interpolation=cv2.INTER_NEAREST))
    if t > SIG_T - 0.3:
        k = min(1.0, (t - SIG_T + 0.3) / 0.6); yy = np.arange(1920)[:, None, None]
        fr[:] = (fr * (1 - 0.55 * k * np.clip((yy - 1250) / 300, 0, 1))).astype(np.uint8)
    captions(fr, t, CAPS)
    signature(fr, t, SIG_T)
    return fr
