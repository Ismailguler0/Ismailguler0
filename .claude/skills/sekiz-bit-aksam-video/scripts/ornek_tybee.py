"""EŞİK – Okyanusta kaybolan hidrojen bombası (Tybee, 1958). 8-bit akşam, yandan bakış piksel sahneler.
Seslendirmesiz: kullanıcı üstüne okuyacak; zamanlama tabloya göre."""
import math, sys
import numpy as np, cv2
sys.path.insert(0, '/home/user/Ismailguler0/.claude/skills/sekiz-bit-aksam-video/scripts')
sys.path.insert(0, '/home/user/esik-araclar/ortak')
from pix8 import signature, captions
from ymotor import CW, CH, BAY, XX, YY, set_palette, pal8, glow, press_text, vgrad, flash, shake

DUR, FPS, SIG_T = 40.8, 30, 38.4
HOOK3, NIGHT, CRASH, DROP, SEARCH, LOST, PAPER, MAP, DOCS, DOC2, END = 3.0, 5.4, 9.6, 10.8, 13.2, 16.0, 17.4, 19.8, 26.2, 29.4, 33.0
MUSIC = dict(style='gerilim', bpm=96, root=146.8,
             parts=[(0, 0), (HOOK3, 1), (7.2, 2), (CRASH, 3), (SEARCH, 2), (14.6, 3), (15.75, -1), (LOST, 0),
                    (MAP, 1), (DOCS, 2), (DOC2, 3), (END, 0)],
             hits=[HOOK3, CRASH, LOST, DOC2])
CAPS = [(0.0, 1.3, "Plajda [güneşleniyorsun].", 1608), (1.3, 3.0, "Ayaklarının altında [bir şey var].", 1608),
        (3.0, 5.3, "Ama bu... bir [nükleer bomba]!", 1608), (5.4, 7.2, "[1958]. Sen bir pilotsun.", 1608),
        (7.2, 10.8, "Gece uçuşu... ve bir uçak [sana çarpıyor]!", 1608), (10.8, 13.1, "Tek çaren: bombayı [denize bırakmak]", 1608),
        (13.2, 15.6, "Ordu [10 hafta] arıyor...", 1608), (15.6, 17.3, "...ve [pes ediyor].", 1608),
        (17.4, 19.7, "Bomba resmen [KAYIP]", 1608), (19.8, 23.6, "[3,4 ton]... hâlâ orada", 1608),
        (23.6, 26.1, "Sen yüzerken, [birkaç metre altında]", 1608), (26.2, 29.3, "Ordu: \"İçinde [çekirdek yok]\"", 1608),
        (29.4, 32.9, "Ama bazı belgeler [tersini söylüyor]", 1608), (33.0, 37.0, "Sen olsan [o denize girer miydin?]", 1608),
        (37.0, 38.4, "[Yorumlara] yaz!", 1608)]
SFX = ([(0.0, 'chirp'), (1.3, 'whoosh'), (HOOK3, 'boom'), (HOOK3 + 0.05, 'glare'), (NIGHT, 'whoosh'), (NIGHT + 0.2, 'wind'),
        (CRASH, 'crash'), (CRASH + 0.05, 'boom'), (DROP, 'whoosh'), (12.6, 'crash'), (SEARCH, 'whoosh'), (LOST, 'boom'),
        (LOST + 0.05, 'bell'), (PAPER, 'whoosh'), (MAP, 'whoosh'), (DOCS, 'whoosh'), (DOC2, 'glare'), (END, 'whoosh'),
        (SIG_T + 0.05, 'chime')] + [(SEARCH + 0.3 + k * 0.27, 'tick') for k in range(10)])

set_palette([
    (10, 8, 20), (20, 16, 40), (36, 28, 66), (60, 42, 96), (100, 60, 120), (160, 80, 130), (220, 110, 120), (250, 150, 110), (255, 200, 130), (255, 236, 190),
    (12, 30, 54), (18, 50, 84), (30, 78, 118), (60, 120, 160), (120, 180, 210), (230, 246, 250),
    (230, 200, 140), (200, 166, 106), (160, 126, 80), (110, 84, 56), (70, 52, 38), (44, 32, 26),
    (80, 84, 92), (120, 126, 136), (170, 176, 186), (220, 224, 230),
    (226, 52, 44), (150, 26, 30), (255, 120, 40), (60, 150, 80), (30, 100, 60), (240, 236, 220), (190, 180, 160)])

SKY = [(36, 28, 66), (100, 60, 120), (220, 110, 120), (250, 150, 110), (255, 200, 130)]
NSKY = [(10, 8, 20), (20, 16, 40), (36, 28, 66)]
HZ = 150
_r = np.random.default_rng(3)
STARS = [(_r.uniform(0, CW), _r.uniform(0, 140), _r.random()) for _ in range(70)]


# ---------------------------------------------------------------- çizim parçaları
def beach(img, t, y0=0):
    """Gün batımı plajı, dünya y0 kaydırılmış (yukarı kaydırınca su altı görünür)."""
    H = img.shape[0]
    for y in range(H):
        wy = y + y0
        if wy < HZ:
            u = wy / HZ * (len(SKY) - 1); i = min(len(SKY) - 2, int(u)); f = u - i
            img[y] = np.where((BAY[y % 4, np.arange(CW) % 4] < f)[:, None], SKY[i + 1], SKY[i])
    sy = HZ - 10 - y0
    if -20 < sy < H:
        cv2.circle(img, (130, sy), 16, (255, 200, 130), -1); cv2.circle(img, (130, sy), 12, (255, 236, 190), -1)
        glow(img, 130, sy, 50, (255, 200, 130), 0.3)
    for k in range(4):                                                  # ince bulutlar
        cy = 40 + k * 22 - y0; cx = int((k * 70 + t * 4) % 260) - 40
        if 0 <= cy < H:
            cv2.ellipse(img, (cx, cy), (30, 3), 0, 0, 360, (220, 110, 120), -1)
    sea_top, sand_top = HZ - y0, 230 - y0
    for y in range(max(0, sea_top), min(H, sand_top)):                  # deniz
        k = (y + y0 - HZ) / 80
        c = (30, 78, 118) if k < 0.4 else (18, 50, 84)
        img[y] = c
        if (y + y0) % 5 == 0:
            xs = (np.arange(CW) + int(t * 12 + y * 7)) % 24 < 8
            img[y, xs] = (60, 120, 160)
    for x in range(0, CW, 3):                                           # güneş yansıması
        if 0 <= sea_top < H:
            yy = sea_top + 2 + (x * 7) % 30
            if abs(x - 130) < 10 and 0 <= yy < H and (x + int(t * 10)) % 2 == 0:
                img[yy, x:x + 2] = (255, 200, 130)
    if sand_top < H:                                                    # kum
        img[max(0, sand_top):] = (230, 200, 140)
        img[max(0, sand_top):][(BAY[max(0, sand_top):] < 0.15)] = (200, 166, 106)
        for k in range(14):                                             # köpük çizgisi
            x = int((k * 13 + 6 * math.sin(t * 2 + k)) % CW)
            if 0 <= sand_top < H:
                img[sand_top, x:x + 8] = (230, 246, 250)
        # şemsiye, kumdan kale, palmiye
        ux, uy = 40, sand_top + 40
        if uy - 40 < H:
            cv2.line(img, (ux, uy), (ux + 4, uy - 34), (110, 84, 56), 2)
            cv2.ellipse(img, (ux + 4, uy - 34), (24, 10), 0, 180, 360, (226, 52, 44), -1)
            for k in range(3):
                cv2.ellipse(img, (ux - 12 + k * 16, uy - 34), (4, 10), 0, 180, 360, (240, 236, 220), -1)
        cx, cy = 120, sand_top + 60
        if cy - 30 < H:
            cv2.rectangle(img, (cx - 14, cy - 12), (cx + 14, cy), (200, 166, 106), -1)
            for k in (-10, 0, 10):
                cv2.rectangle(img, (cx + k - 4, cy - 22), (cx + k + 4, cy - 12), (200, 166, 106), -1)
                img[max(0, cy - 24):max(0, cy - 22), cx + k - 4:cx + k + 4] = (160, 126, 80)
            cv2.line(img, (cx, cy - 22), (cx, cy - 32), (110, 84, 56), 1); cv2.rectangle(img, (cx, cy - 32), (cx + 6, cy - 28), (226, 52, 44), -1)
        px, py = 160, sand_top + 20
        if py - 60 < H:
            cv2.line(img, (px, py), (px - 8, py - 56), (110, 84, 56), 3)
            for a in (-0.6, -0.2, 0.2, 0.7, 1.1):
                cv2.ellipse(img, (px - 8, py - 56), (18, 5), math.degrees(a), 180, 360, (30, 100, 60), -1)


_T = [0.0]


def underwater(img, y0):
    """Plajın altındaki deniz dibi kesiti (dünya y 230..640): ışık huzmeleri, balıklar, kabarcıklar."""
    H = img.shape[0]; t = _T[0]
    for y in range(H):
        wy = y + y0
        if 300 <= wy < 520:
            k = (wy - 300) / 220
            img[y] = (18, 50, 84) if k < 0.5 else (12, 30, 54)
        elif wy >= 520:
            img[y] = (70, 52, 38) if (wy // 6) % 2 == 0 else (44, 32, 26)
            img[y][BAY[y % 4, np.arange(CW) % 4] < 0.2] = (110, 84, 56)
    for k in range(3):                                                  # ışık huzmeleri
        x0 = int((k * 70 + t * 5) % 240) - 30
        beam = np.zeros((H, CW), np.uint8)
        cv2.fillPoly(beam, [np.array([(x0, 300 - y0), (x0 + 12, 300 - y0), (x0 + 50, 520 - y0), (x0 + 30, 520 - y0)], np.int32)], 1)
        m = (beam > 0) & (BAY < 0.12)
        img[m] = (30, 78, 118)
    for k in range(5):                                                  # balıklar
        fy = 330 + k * 36 - y0; fx = int((k * 53 + t * (14 + k * 3)) % 220) - 20
        if 0 <= fy < H:
            cv2.ellipse(img, (fx, fy), (5, 2), 0, 0, 360, (60, 120, 160), -1)
            cv2.fillPoly(img, [np.array([(fx - 5, fy), (fx - 9, fy - 3), (fx - 9, fy + 3)], np.int32)], (60, 120, 160))
    for k in range(10):                                                 # kabarcıklar
        bx = (k * 37) % CW; by = int(510 - ((t * 25 + k * 30) % 200)) - y0
        if 0 <= by < H:
            img[by, bx] = (120, 180, 210)


def bomb(img, x, y, s=1.0, ang=0.0, glowk=0.0):
    pts = []
    L, R = 34 * s, 9 * s
    c, sn = math.cos(ang), math.sin(ang)
    def P(u, v): return (int(x + u * c - v * sn), int(y + u * sn + v * c))
    body = [P(-L, -R), P(L * 0.6, -R), P(L, 0), P(L * 0.6, R), P(-L, R)]
    cv2.fillPoly(img, [np.array(body, np.int32)], (120, 126, 136))
    cv2.polylines(img, [np.array(body, np.int32)], True, (10, 8, 20), 1)
    cv2.line(img, P(-L, -R + 2), P(L * 0.6, -R + 2), (170, 176, 186), 1)
    for v in (-1, 1):                                                   # kanatçıklar
        fin = [P(-L, v * R), P(-L - 8 * s, v * (R + 8 * s)), P(-L + 6 * s, v * R)]
        cv2.fillPoly(img, [np.array(fin, np.int32)], (80, 84, 92))
    if glowk > 0:
        glow(img, x, y, 40 * s, (226, 52, 44), 0.45 * glowk)
        cv2.circle(img, P(L * 0.2, 0), max(1, int(2 * s)), (226, 52, 44), -1)


def bomber(img, x, y, s=1.0):
    """B-47 benzeri silüet: uzun gövde, geriye açılı kanat, motor kapsülleri (logo yok)."""
    col, dk = (80, 84, 92), (36, 28, 66)
    cv2.ellipse(img, (int(x), int(y)), (int(42 * s), int(5 * s)), 0, 0, 360, col, -1)
    wing = np.array([(x + 4 * s, y), (x - 26 * s, y + 18 * s), (x - 34 * s, y + 18 * s), (x - 8 * s, y)], np.int32)
    cv2.fillPoly(img, [wing], dk)
    tail = np.array([(x - 36 * s, y - 2), (x - 46 * s, y - 16 * s), (x - 40 * s, y - 16 * s), (x - 30 * s, y - 2)], np.int32)
    cv2.fillPoly(img, [tail], col)
    for k in (0.4, 0.75):
        cv2.ellipse(img, (int(x - 26 * s * k), int(y + 14 * s * k)), (int(5 * s), int(2 * s)), 0, 0, 360, (120, 126, 136), -1)
    img[int(y) - 1, int(x + 30 * s):int(x + 36 * s)] = (255, 200, 130)


def fighter(img, x, y, s=1.0):
    col = (170, 176, 186)
    cv2.ellipse(img, (int(x), int(y)), (int(18 * s), int(4 * s)), 0, 0, 360, col, -1)
    wing = np.array([(x - 2 * s, y), (x - 14 * s, y + 10 * s), (x - 18 * s, y + 10 * s), (x - 8 * s, y)], np.int32)
    cv2.fillPoly(img, [wing], (120, 126, 136))
    cv2.fillPoly(img, [np.array([(x - 14 * s, y - 2), (x - 20 * s, y - 10 * s), (x - 16 * s, y - 10 * s), (x - 10 * s, y - 2)], np.int32)], col)


def night_sky(img, t):
    vgrad(img, NSKY, 0, CH)
    for x, y, d in STARS:
        if math.sin(t * (1 + 3 * d) + x) > -0.3:
            img[int(y), int(x)] = (255, 236, 190) if d > 0.6 else (100, 60, 120)
    cv2.circle(img, (40, 50), 9, (240, 236, 220), -1); cv2.circle(img, (44, 47), 8, (20, 16, 40), -1)
    img[260:] = (12, 30, 54)
    for y in range(260, CH, 4):
        xs = (np.arange(CW) + int(t * 8 + y * 5)) % 20 < 6
        img[y, xs] = (18, 50, 84)


def sparks(img, x, y, t, t0, n=24, col=(255, 200, 130)):
    u = t - t0
    if u < 0 or u > 1.2:
        return
    rng = np.random.default_rng(7)
    for k in range(n):
        a = rng.uniform(0, 6.28); sp = rng.uniform(20, 70)
        px, py = int(x + math.cos(a) * sp * u), int(y + math.sin(a) * sp * u + 30 * u * u)
        if 0 <= px < CW - 1 and 0 <= py < CH - 1:
            img[py:py + 2, px:px + 2] = col if k % 3 else (255, 120, 40)


def paper(img, x, y, w, h, lines=6):
    cv2.rectangle(img, (x, y), (x + w, y + h), (240, 236, 220), -1)
    cv2.rectangle(img, (x, y), (x + w, y + h), (110, 84, 56), 1)
    for k in range(lines):
        yy = y + 10 + k * 8
        if yy < y + h - 4:
            cv2.line(img, (x + 6, yy), (x + w - 6 - (k * 7) % 20, yy), (120, 126, 136), 1)


def stamp(img, txt, cx, cy, size, k):
    if k <= 0:
        return
    sz = int(size * (1.6 - 0.6 * min(1.0, k)))
    press_text(img, txt, cx, cy, sz, (226, 52, 44))


# ---------------------------------------------------------------- sahneler
def s_beach(t):
    img = np.zeros((CH, CW, 3), np.uint8)
    pan = 0 if t < 1.3 else min(1.0, (t - 1.3) / 1.6)
    y0 = int((pan ** 2 * (3 - 2 * pan)) * 260)
    beach(img, t, y0)
    underwater(img, y0)
    by = 560 - y0
    if by < CH + 20:
        bomb(img, 90, by, 1.3, 0.12, 0.5 + 0.5 * math.sin(t * 6) if t > 2.0 else 0)
    return img


def s_reveal(t):
    img = np.zeros((CH, CW, 3), np.uint8)
    img[:] = (30, 78, 118)
    underwater(img, 235)
    k = 0.5 + 0.5 * math.sin(t * 7)
    bomb(img, 90, 282, 1.5 + 0.05 * math.sin(t * 3), 0.12, k)
    for j in range(12):                                                 # kabarcıklar
        bx = (j * 37) % CW; by = int((300 - ((t * 30 + j * 40) % 300)))
        img[max(0, by), bx] = (120, 180, 210)
    if t < HOOK3 + 0.25:
        flash(img, (255, 236, 190), 0.6 * (1 - (t - HOOK3) / 0.25))
    press_text(img, "NÜKLEER", 90 + shake(t, HOOK3, 0.4, 4), 100, 16, (226, 52, 44))
    return img


def s_night(t):
    img = np.zeros((CH, CW, 3), np.uint8)
    night_sky(img, t)
    bx = 30 + (t - NIGHT) * 12
    sh = shake(t, CRASH, 0.5, 5)
    if t < DROP:
        bomber(img, bx + sh, 150, 1.2)
        if t > 7.2:
            fx = -40 + (t - 7.2) / (CRASH - 7.2) * (bx + 10 + 40)
            fy = 120 + (t - 7.2) / (CRASH - 7.2) * 26
            if t < CRASH + 0.15:
                fighter(img, fx, fy, 1.1)
        sparks(img, bx + 8, 150, t, CRASH)
        if CRASH <= t < CRASH + 0.25:
            flash(img, (255, 236, 190), 0.55)
        if t < 7.2:
            press_text(img, "1958", 90, 70, 22, (255, 236, 190))
        return img
    u = t - DROP                                                        # bomba düşüyor
    bomber(img, bx, 150, 1.2)
    by = 158 + 120 * u * u
    if by < 262:
        bomb(img, bx - 4, by, 0.7, 1.4)
    else:
        r = int(6 + (u - 1.0) * 40)
        if r < 50:
            for k in range(16):
                a = k / 16 * math.pi
                px, py = int(bx - 4 + math.cos(a) * r), int(262 - math.sin(a) * r * 0.8)
                if 0 <= px < CW and 0 <= py < CH:
                    img[py, px] = (230, 246, 250)
    return img


def s_search(t):
    img = np.zeros((CH, CW, 3), np.uint8)
    underwater(img, 240)
    for k, (dx, ph) in enumerate(((50, 0), (130, 1.7))):                # dalgıçlar ve fener ışıkları
        x = dx + 20 * math.sin(t * 0.8 + ph); y = 120 + 10 * math.sin(t * 1.3 + ph)
        beam = np.zeros((CH, CW), np.uint8)
        cv2.fillPoly(beam, [np.array([(int(x), int(y)), (int(x - 30), int(y + 140)), (int(x + 30), int(y + 140))], np.int32)], 1)
        m = (beam > 0) & (BAY < 0.35)
        img[m] = (img[m] * 0.4 + np.array((120, 180, 210)) * 0.6).astype(np.uint8)
        cv2.ellipse(img, (int(x), int(y)), (10, 5), 0, 0, 360, (44, 32, 26), -1)
        cv2.circle(img, (int(x + 8), int(y - 3)), 3, (255, 200, 130), -1)
    wk = min(10, int((t - SEARCH) / 0.27) + 1)
    if t < LOST:
        press_text(img, f"{wk}. HAFTA", 90, 70, 14, (255, 236, 190))
    else:
        sh = shake(t, LOST, 0.45, 6)
        img[:] = (img * 0.55).astype(np.uint8)
        if t < LOST + 0.25:
            flash(img, (226, 52, 44), 0.5)
        stamp(img, "KAYIP", 90 + sh, 140, 28, (t - LOST) / 0.2)
    return img


def s_paper(t):
    img = np.zeros((CH, CW, 3), np.uint8)
    vgrad(img, [(60, 42, 96), (36, 28, 66)], 0, CH)
    paper(img, 30, 70, 120, 150, 14)
    press_text(img, "16.04.1958", 90, 86, 8, (44, 32, 26))
    stamp(img, "KAYIP", 90, 150, 22, (t - PAPER - 0.3) / 0.2)
    return img


def s_map(t):
    img = np.zeros((CH, CW, 3), np.uint8)
    if t < 23.6:                                                        # kıyı haritası
        img[:] = (30, 78, 118)
        coast = np.array([(180, 0), (110, 0), (100, 60), (120, 110), (95, 160), (110, 220), (90, 320), (180, 320)], np.int32)
        cv2.fillPoly(img, [coast], (60, 150, 80))
        cv2.polylines(img, [coast], False, (230, 200, 140), 2)
        px, py = 78, 170
        k = 0.5 + 0.5 * math.sin(t * 6)
        glow(img, px, py, 26, (226, 52, 44), 0.4 * k)
        cv2.circle(img, (px, py), 4, (226, 52, 44), -1)
        press_text(img, "TYBEE", 140, 150, 9, (255, 236, 190))
        press_text(img, "3,4 TON", 90, 60, 14, (255, 236, 190))
        return img
    underwater(img, 330)                                                # çamur kesiti + derinlik cetveli
    bomb(img, 100, 250, 1.4, 0.1, 0.4 + 0.4 * math.sin(t * 5))
    cv2.line(img, (30, 190), (30, 250), (255, 236, 190), 1)
    for yy in (190, 250):
        cv2.line(img, (26, yy), (34, yy), (255, 236, 190), 1)
    press_text(img, "1,5-4,5 M", 70, 160, 9, (255, 236, 190))
    return img


def s_docs(t):
    img = np.zeros((CH, CW, 3), np.uint8)
    vgrad(img, [(20, 16, 40), (10, 8, 20)], 0, CH)
    glow(img, 90, 60, 80, (255, 200, 130), 0.2)
    if t < DOC2:
        paper(img, 34, 80, 112, 140, 12)
        press_text(img, "ÇEKİRDEK", 90, 110, 10, (44, 32, 26))
        press_text(img, "YOK", 90, 130, 14, (30, 100, 60))
        return img
    paper(img, 20, 90, 100, 130, 12)
    paper(img, 60, 70, 104, 140, 12)
    press_text(img, "TAM SİLAH?", 112, 110, 9, (150, 26, 30))
    if int(t * 8) % 5 == 0:                                             # bozulma
        y0 = int((t * 97) % 280); img[y0:y0 + 8] = np.roll(img[y0:y0 + 8], 10, axis=1)
    if t < DOC2 + 0.2:
        flash(img, (226, 52, 44), 0.4)
    return img


def s_end(t):
    img = np.zeros((CH, CW, 3), np.uint8)
    beach(img, t, 90)
    underwater(img, 90)
    k = 0.5 + 0.5 * math.sin(t * 3)                                     # kumun altında hayalet bomba
    ghost = np.zeros_like(img); bomb(ghost, 90, 230, 1.5, 0.12, 0)
    m = (ghost.sum(-1) > 0) & (BAY < 0.25 + 0.2 * k)
    img[m] = (226, 52, 44)
    for k2, x in enumerate((60, 74)):                                   # kumda yürüyen çocuk ayakları
        yy = 160 + (4 if (int(t * 4) + k2) % 2 else 0)
        cv2.ellipse(img, (x, yy), (5, 3), 0, 0, 360, (250, 150, 110), -1)
    press_text(img, "?", 90, 60, 24, (255, 236, 190))
    return img


def frame_at(t):
    _T[0] = t
    if t < HOOK3:
        img = s_beach(t)
    elif t < NIGHT:
        img = s_reveal(t)
    elif t < SEARCH:
        img = s_night(t)
    elif t < PAPER:
        img = s_search(t)
    elif t < MAP:
        img = s_paper(t)
    elif t < DOCS:
        img = s_map(t)
    elif t < END:
        img = s_docs(t)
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
