"""KANAVİÇE (çarpı işi) stili: krem etamin kumaş, her hücre bir çarpı ilmeği, konturlar sırma/geri iğne, başlık işlenmiş."""
import numpy as np, cv2, math, sys
from PIL import Image
from maske import load
from ortak import vnoise, fbm
C1 = 12; S = 2; C = C1 * S                      # hücre: 12 px (çıktı), 24 px (çizim)
W1, H1 = 1080, 1920; COLS, ROWS = W1 // C1, H1 // C1; W2, H2 = W1 * S, H1 * S
SHIFT = 120                                      # başlığa yer: tüm sahne 10 hücre aşağı
M1 = {k: np.roll(v, SHIFT, 0) for k, v in load().items()}
for v in M1.values(): v[:SHIFT] = 0
ORDER = list(M1.keys())
M1['k_pupils'] = cv2.dilate(M1['k_pupils'], cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13)))   # iri göz bebeği (hücreye sığsın)
R0, R1, C0, CC1 = 50, 147, 2, 87                 # çerçeve (hücre)

def hexc(s): return np.array([int(s[i:i + 2], 16) / 255 for i in (1, 3, 5)], np.float32)
T = {  # iplik renkleri
    'red': '#B81E2E', 'dark': '#3A2622', 'hair': '#2A2224', 'hair2': '#4A3C40', 'skin': '#F2C4A0', 'skin2': '#DDA07C',
    'blush': '#EC8C8C', 'white': '#FBF8F1', 'pupil': '#1E1A1C', 'green': '#3E8C54', 'green2': '#2A6A3E', 'green3': '#62AA70',
    'wood': '#96603A', 'wood2': '#6E4026', 'wood3': '#B47A4A', 'inside': '#4E3426', 'glass': '#CFDCE2', 'glass2': '#A8BCC6',
    'gold': '#D4A846', 'purple': '#7E3470', 'purple2': '#5E2452', 'nzblue': '#1E4696', 'nzlight': '#6EAADC', 'tea': '#7A1E14',
    'paper': '#FFFDF6', 'tape': '#B8CCE0', 'skinm': '#E8B48E', 'skinm2': '#CC9070'}
T = {k: hexc(v) for k, v in T.items()}
# parça -> (ana renk, gölge rengi, gölge yönü)
FILL = {'bufe': ('wood', 'wood2', (14, 10)), 'pane_L': ('inside', None, None), 'pane_R': ('inside', None, None),
        'doors': ('wood3', 'wood', (12, 12)), 'knobs': ('gold', None, None), 'shelves': ('wood3', None, None),
        'glasses': ('glass', 'glass2', (10, 0)), 'glasses_gold': ('gold', None, None), 'note': ('paper', None, None),
        'tape': ('tape', None, None), 'nz_blue': ('nzblue', None, None), 'nz_white': ('white', None, None),
        'nz_light': ('nzlight', None, None), 'nz_dark': ('pupil', None, None), 'k_hood': ('green', 'green2', (40, 10)),
        'k_neck': ('skin2', None, None), 'k_ears': ('skin', 'skin2', (10, 0)), 'k_face': ('skin', 'skin2', (26, 14)),
        'k_hair': ('hair', None, None), 'k_eyes': ('white', None, None), 'k_pupils': ('pupil', None, None),
        'k_mouth': ('dark', None, None), 'k_blush': ('blush', None, None), 'k_arm': ('green', 'green2', (0, 30)),
        'k_cuff': ('green2', None, None), 'g_hand': ('glass', 'glass2', (12, 0)), 'g_hand_gold': ('gold', None, None),
        'g_tea_rest': ('tea', None, None), 'k_hand': ('skin', 'skin2', (14, 12)), 'm_sleeve': ('purple', 'purple2', (0, 30)),
        'm_cuff': ('purple2', None, None), 'm_hand': ('skinm', 'skinm2', (12, 12)), 'm_nails': ('red', None, None),
        'm_bangles': ('gold', None, None), 'k_catch': ('white', None, None)}
OUTL = {'bufe': 'dark', 'doors': 'dark', 'glasses': 'dark', 'note': 'dark', 'k_hood': 'dark', 'k_ears': 'dark',
        'k_face': 'dark', 'k_hair': 'dark', 'k_eyes': 'dark', 'k_arm': 'dark', 'g_hand': 'dark', 'k_hand': 'dark',
        'm_sleeve': 'dark', 'm_hand': 'dark', 'k_neck': 'dark'}

# ---------------------------------------------------------------- hücre deseni
covered = np.zeros((H1, W1), np.float32); VIS = {}
for k in reversed(ORDER):
    m = M1[k]; VIS[k] = m * (1 - covered)
    if k in FILL: covered = np.maximum(covered, m)      # çizgi parçaları ilmekleri delmesin
def cells(a): return a.reshape(ROWS, C1, COLS, C1).mean((1, 3))
best = np.full((ROWS, COLS), -1); bestv = np.full((ROWS, COLS), .42)
col = np.zeros((ROWS, COLS, 3), np.float32)
for i, k in enumerate(ORDER):
    if k not in FILL: continue
    cv_ = cells(VIS[k])
    # küçük parçalar (göz bebeği parıltısı, çivi, tırnak) daha düşük eşikle kazanır
    thr = .22 if k in ('k_catch', 'm_nails', 'knobs', 'glasses_gold', 'g_hand_gold', 'm_bangles', 'k_pupils', 'nz_dark') else 0
    sel = (cv_ + thr > bestv)
    best[sel] = i; bestv[sel] = cv_[sel] + thr
    base, sh, d = FILL[k]
    col[sel] = T[base]
    if sh:
        m = M1[k]; dx, dy = d
        band = np.clip(m - np.roll(m, (-dy, -dx), (0, 1)), 0, 1)
        shc = cells(band) > .45
        col[sel & shc] = T[sh]
stitched = best >= 0
# annenin kolunda beyaz benekler
ii, jj = np.mgrid[0:ROWS, 0:COLS]
sl = stitched & (np.array(ORDER)[np.maximum(best, 0)] == 'm_sleeve')
col[sl & ((ii + 2 * jj) % 5 == 0) & (ii % 2 == 0)] = T['white']
# saçta tek tük parlak ilmek
hr = stitched & (np.array(ORDER)[np.maximum(best, 0)] == 'k_hair')
col[hr & ((ii * 7 + jj * 3) % 11 == 0)] = T['hair2']
# çerçeve dışını boşalt
inside = (ii > R0) & (ii < R1) & (jj > C0) & (jj < CC1)
stitched &= inside
# nazar boncuğu: elle desen (daire halkaları)
ncx, ncy = 8, (604 + SHIFT) // C1
for r in range(ncy - 5, ncy + 6):
    for c in range(ncx - 5, ncx + 6):
        d = math.hypot(r - ncy, c - ncx)
        if d <= 4.3:
            stitched[r, c] = True
            col[r, c] = T['nzblue'] if d > 3.0 else T['white'] if d > 2.0 else T['nzlight'] if d > 1.0 else T['pupil']
for r in range((470 + SHIFT) // C1, ncy - 4): stitched[r, ncx] = True; col[r, ncx] = T['dark']

# ---------------------------------------------------------------- başlık (işlenmiş harfler)
G = {
 'A': [" ### ", "#   #", "#   #", "#####", "#   #", "#   #", "#   #"],
 'N': ["#   #", "##  #", "##  #", "# # #", "#  ##", "#  ##", "#   #"],
 'E': ["#####", "#    ", "#    ", "#### ", "#    ", "#    ", "#####"],
 'M': ["#   #", "## ##", "# # #", "# # #", "#   #", "#   #", "#   #"],
 'İ': [" # ", "   ", "###", " # ", " # ", " # ", " # ", " # ", "###"],
 'I': ["###", " # ", " # ", " # ", " # ", " # ", "###"],
 'S': [" ####", "#    ", "#    ", " ### ", "    #", "    #", "#### "],
 'F': ["#####", "#    ", "#    ", "#### ", "#    ", "#    ", "#    "],
 'R': ["#### ", "#   #", "#   #", "#### ", "# #  ", "#  # ", "#   #"],
 'B': ["#### ", "#   #", "#   #", "#### ", "#   #", "#   #", "#### "],
 'D': ["#### ", "#   #", "#   #", "#   #", "#   #", "#   #", "#### "],
 'K': ["#   #", "#  # ", "# #  ", "##   ", "# #  ", "#  # ", "#   #"],
 'L': ["#    ", "#    ", "#    ", "#    ", "#    ", "#    ", "#####"]}
def put_word(word, row, color):
    wd = sum(len(G[c][0]) for c in word) + len(word) - 1
    x = (COLS - wd) // 2
    for ch in word:
        g = G[ch]; top = row - (len(g) - 7)
        for r, line in enumerate(g):
            for c, px in enumerate(line):
                if px == '#': stitched[top + r, x + c] = True; col[top + r, x + c] = T[color]
        x += len(g[0]) + 1
    return wd
assert put_word('BARDAKLARI', 41, 'red') * C1 <= 780
put_word('MİSAFİR', 32, 'red')
# çerçeve: kırmızı tek sıra + köşelerde baklava
for r in range(R0, R1 + 1):
    for c in (C0, CC1): stitched[r, c] = True; col[r, c] = T['red']
for c in range(C0, CC1 + 1):
    for r in (R0, R1): stitched[r, c] = True; col[r, c] = T['red']

# ---------------------------------------------------------------- kumaş (etamin)
def fabric():
    s = np.ones((C, C), np.float32)
    y, x = np.mgrid[0:C, 0:C].astype(np.float32) + .5
    # blok: ortası kabarık, kenarlar gölgeli; köşelerde delik
    bx = np.minimum(x, C - x); by = np.minimum(y, C - y)
    s *= .9 + .1 * np.clip(np.minimum(bx, by) / 5, 0, 1)
    s *= 1 - .05 * (np.sin(x / C * 2 * math.pi * 3) > .6) - .05 * (np.sin(y / C * 2 * math.pi * 3) > .6)
    hole = np.exp(-((np.minimum(x, C - x)) ** 2 + (np.minimum(y, C - y)) ** 2) / 5.0)
    s *= 1 - .55 * hole
    return s
FAB = np.tile(fabric(), (ROWS, COLS))
base = hexc('#F6F0E4')
img = np.ones((H2, W2, 3), np.float32) * base * FAB[..., None]
img *= (1 + .05 * (fbm(H2, W2, 300, 3) - .5))[..., None]
img *= (1 + .025 * (vnoise(H2, W2, 3, 4) - .5))[..., None]

# ---------------------------------------------------------------- çarpı ilmeği sprite'ları
def ply_line(canvas, p0, p1, w, val):
    cv2.line(canvas, (int(p0[0] * 16), int(p0[1] * 16)), (int(p1[0] * 16), int(p1[1] * 16)), val, int(w), cv2.LINE_AA, shift=4)
def stitch_sprite(seed):
    r = np.random.default_rng(seed); K = 4; c = C * K
    L = np.zeros((c, c), np.float32); A = np.zeros((c, c), np.float32)
    inset = 2.2 * K
    def leg(p0, p1, dark):
        d = np.array(p1) - np.array(p0); n = np.array([-d[1], d[0]]) / np.linalg.norm(d)
        for off, sh in ((-1.9, .9), (1.9, 1.0)):          # iki kat iplik
            q0 = np.array(p0) + n * off * K; q1 = np.array(p1) + n * off * K
            a = np.zeros((c, c), np.float32); ply_line(a, q0, q1, 4.6 * K, 1.0)
            core = np.zeros((c, c), np.float32); ply_line(core, q0 + n * .5 * K, q1 + n * .5 * K, 1.6 * K, 1.0)
            # büküm: ipliğe çapraz açık çizgiler
            tw = np.zeros((c, c), np.float32)
            for t in np.linspace(.08, .92, 7):
                p = q0 + (q1 - q0) * t; ply_line(tw, p - n * 2 * K + d / np.linalg.norm(d) * 1.5 * K, p + n * 2 * K - d / np.linalg.norm(d) * 1.5 * K, 1.0 * K, 1.0)
            lum = (.84 + .26 * core + .1 * tw * a) * sh * dark
            L[:] = L * (1 - a) + lum * a; A[:] = np.maximum(A, a)
    j = lambda: (r.random() - .5) * 1.6 * K
    leg((inset + j(), c - inset + j()), (c - inset + j(), inset + j()), .86)      # alt kol (/)
    # üst kol gölgesi alt kola düşer
    shd = np.zeros((c, c), np.float32); ply_line(shd, (inset + 1.5 * K, inset + 2.5 * K), (c - inset + 1.5 * K, c - inset + 2.5 * K), 9 * K, 1.0)
    shd = cv2.GaussianBlur(shd, (0, 0), 2 * K); L *= 1 - .35 * shd * A
    leg((inset + j(), inset + j()), (c - inset + j(), c - inset + j()), 1.0)      # üst kol (\)
    return cv2.resize(L, (C, C), interpolation=cv2.INTER_AREA), cv2.resize(A, (C, C), interpolation=cv2.INTER_AREA)
SPR = [stitch_sprite(s) for s in range(5)]
rng = np.random.default_rng(9)
var = rng.integers(0, len(SPR), (ROWS, COLS))
up = lambda a: np.repeat(np.repeat(a, C, 0), C, 1)
Lf = np.zeros((H2, W2), np.float32); Af = np.zeros((H2, W2), np.float32)
for v, (sL, sA) in enumerate(SPR):
    sel = up((stitched & (var == v)).astype(np.float32))
    Lf += np.tile(sL, (ROWS, COLS)) * sel; Af += np.tile(sA, (ROWS, COLS)) * sel
colf = up(col)
metal = up(np.all(np.abs(col - T['gold']) < .01, -1).astype(np.float32))
spark = (vnoise(H2, W2, 2.5, 21) > .8) * metal
thr = colf * Lf[..., None] * (1 + .35 * metal[..., None] * (fbm(H2, W2, 6, 22)[..., None] - .3)) + spark[..., None] * .35
shadow = cv2.GaussianBlur(np.roll(Af, (3, 2), (0, 1)), (0, 0), 2.2)
img *= (1 - .38 * shadow)[..., None]
img = img * (1 - Af[..., None]) + thr * Af[..., None]

# ---------------------------------------------------------------- geri iğne (kontur ve çizgiler)
BL = np.zeros((H2, W2), np.float32); BLc = np.zeros((H2, W2, 3), np.float32); BH = np.zeros((H2, W2), np.float32)
def backstitch(pts, color, unit=6, width=5.0, maxlen=24, snap=True):
    q = []
    for x, y in pts:
        if snap: x, y = round(x / unit) * unit, round(y / unit) * unit
        if not q or (x, y) != q[-1]: q.append((x, y))
    segs = []
    for a, b in zip(q[:-1], q[1:]):
        n = max(1, int(math.ceil(math.hypot(b[0] - a[0], b[1] - a[1]) / maxlen)))
        for t in range(n):
            segs.append(((a[0] + (b[0] - a[0]) * t / n, a[1] + (b[1] - a[1]) * t / n), (a[0] + (b[0] - a[0]) * (t + 1) / n, a[1] + (b[1] - a[1]) * (t + 1) / n)))
    for (x0, y0), (x1, y1) in segs:
        L = math.hypot(x1 - x0, y1 - y0)
        if L < 1: continue
        ux, uy = (x1 - x0) / L, (y1 - y0) / L; g = 1.3
        p0 = ((x0 + ux * g) * S, (y0 + uy * g) * S); p1 = ((x1 - ux * g) * S, (y1 - uy * g) * S)
        a = np.zeros((1, 1)); 
        cv2.line(BLtmp, (int(p0[0] * 16), int(p0[1] * 16)), (int(p1[0] * 16), int(p1[1] * 16)), 1.0, int(width), cv2.LINE_AA, shift=4)
        cv2.line(BHtmp, (int(p0[0] * 16 - 8), int(p0[1] * 16 - 8)), (int(p1[0] * 16 - 8), int(p1[1] * 16 - 8)), 1.0, 1, cv2.LINE_AA, shift=4)
    flush(color)
BLtmp = np.zeros((H2, W2), np.float32); BHtmp = np.zeros((H2, W2), np.float32)
def flush(color):
    global BL, BLc, BH
    BLc[:] = BLc * (1 - BLtmp[..., None]) + T[color] * BLtmp[..., None]
    BL[:] = np.maximum(BL, BLtmp); BH[:] = np.maximum(BH, BHtmp * BLtmp); BLtmp[:] = 0; BHtmp[:] = 0

clip_in = np.zeros((H1, W1), np.float32); clip_in[(R0 + 1) * C1:R1 * C1, (C0 + 1) * C1:CC1 * C1] = 1
for k, cname in OUTL.items():
    v = (VIS[k] * clip_in > .5).astype(np.uint8)
    cs, _ = cv2.findContours(v, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    for cn in cs:
        if cv2.contourArea(cn) < 150: continue
        ap = cv2.approxPolyDP(cn, 2.5, True)[:, 0, :].tolist(); ap.append(ap[0])
        backstitch(ap, cname)
def qb(p0, p1, p2, n=10): return [((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0], (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]) for t in np.linspace(0, 1, n)]
dy = SHIFT
LN = [qb((220, 830 + dy), (262, 806 + dy), (304, 828 + dy)), qb((356, 828 + dy), (398, 806 + dy), (440, 830 + dy)),
      qb((226, 962 + dy), (262, 980 + dy), (298, 962 + dy)), qb((362, 962 + dy), (398, 980 + dy), (434, 962 + dy)),
      qb((332, 930 + dy), (318, 966 + dy), (338, 972 + dy)),
      [(292, 1196 + dy), (282, 1350 + dy)], [(368, 1196 + dy), (378, 1350 + dy)],
      qb((230, 1216 + dy), (330, 1150 + dy), (430, 1216 + dy)), [(676, 1130 + dy), (770, 1130 + dy)]]
for p in LN: backstitch(p, 'dark', width=6.0)
for p in ([(700, 990 + dy), (760, 1020 + dy)],): pass
# kaşlar kalın: ikinci sıra
for p in LN[:2]: backstitch([(x, y + 6) for x, y in p], 'dark', width=6.0)

# not üstüne "MİSAFİRE" (geri iğne harfleri, yarım delik)
BS = {'M': [[(0, 4), (0, 0), (1, 2), (2, 0), (2, 4)]], 'İ': [[(1, 0), (1, 4)]], 'S': [[(2, 0), (0, 0), (0, 2), (2, 2), (2, 4), (0, 4)]],
      'A': [[(0, 4), (0, 1), (1, 0), (2, 1), (2, 4)], [(0, 2), (2, 2)]], 'F': [[(2, 0), (0, 0), (0, 4)], [(0, 2), (1.5, 2)]],
      'R': [[(0, 4), (0, 0), (2, 0), (2, 2), (0, 2), (2, 4)]], 'E': [[(2, 0), (0, 0), (0, 4), (2, 4)], [(0, 2), (1.5, 2)]],
      'N': [[(0, 4), (0, 0), (2, 4), (2, 0)]], 'Ş': [[(2, 0), (0, 0), (0, 2), (2, 2), (2, 4), (0, 4)], [(1, 4), (1, 5)]],
      'K': [[(0, 0), (0, 4)], [(2, 0), (0, 2), (2, 4)]]}
KNOTS = []
def bs_word(word, cx, top, u, color, width=5.0):
    wd = len(word) * 3 - 1; x0 = cx - wd * u / 2
    for i, ch in enumerate(word):
        ox = x0 + i * 3 * u
        for pl in BS[ch]: backstitch([(ox + a * u, top + b * u) for a, b in pl], color, unit=u / 2 if u % 12 else 6, width=width, maxlen=2 * u)
        if ch == 'İ': KNOTS.append((ox + u, top - 1.1 * u, color))
bs_word('MİSAFİRE', 942, 664 + dy, 6, 'red', 4.2)
bs_word('ANNEMİN', 540, 300, 12, 'dark', 6.0)
bs_word('EŞİK', 930, 1812, 8, 'red', 5.0)
for x, y, c in KNOTS:   # Fransız düğümü (İ noktası)
    cv2.circle(BLtmp, (int(x * S * 16), int(y * S * 16)), int(5.5 * S * 16 / 2), 1.0, -1, cv2.LINE_AA, shift=4)
flush('red')
sh = cv2.GaussianBlur(np.roll(BL, (3, 2), (0, 1)), (0, 0), 2)
img *= (1 - .4 * sh)[..., None]
lum = (.75 + .35 * BH)[..., None]
img = img * (1 - BL[..., None]) + BLc * lum * BL[..., None]

# ---------------------------------------------------------------- iğne ve kırmızı iplik (sağ alt)
nd = np.zeros((H2, W2), np.float32)
cv2.line(nd, (760 * S * 16, 1868 * S * 16), (1010 * S * 16, 1790 * S * 16), 1.0, int(5 * S), cv2.LINE_AA, shift=4)
thrd = np.zeros((H2, W2), np.float32)
pts = np.array([[(775 + 40 * t + 60 * math.sin(t * 5.5)) * S, (1862 - 10 * t + 30 * math.sin(t * 3.0 + 1)) * S] for t in np.linspace(0, 1, 60)] ) 
pts = np.array([[(770 - 180 * t) * S, (1866 + 16 * math.sin(t * 7)) * S] for t in np.linspace(0, 1, 50)])
cv2.polylines(thrd, [(pts * 16).astype(np.int32)], False, 1.0, int(4 * S), cv2.LINE_AA, shift=4)
for a, c in ((thrd, T['red']), (nd, hexc('#C8CCD0'))):
    s2 = cv2.GaussianBlur(np.roll(a, (4, 3), (0, 1)), (0, 0), 2.5); img *= (1 - .45 * s2)[..., None]
    img = img * (1 - a[..., None]) + c * (.85 + .3 * (vnoise(H2, W2, 4, 31) - .5))[..., None] * a[..., None]

# hafif vinyet (kumaşın kenarları gölgede)
yy, xx = np.mgrid[0:H2, 0:W2].astype(np.float32)
vig = np.clip(1 - .14 * (((xx - W2 / 2) / (W2 / 2)) ** 2 * .5 + ((yy - H2 * .55) / (H2 / 2)) ** 2 * .5), .6, 1)
img *= vig[..., None]
out = cv2.resize(np.clip(img, 0, 1), (W1, H1), interpolation=cv2.INTER_AREA)
Image.fromarray((out * 255).astype(np.uint8)).save(sys.argv[1] if len(sys.argv) > 1 else 'kanavice.jpg', quality=92)
print('ok')
