"""Meme #2 — KANAVİÇE görsel dili. sahne.py'nin çekimlerini (Karagöz düzeni: duvarsız, yalnız eşyalar) alır,
her kareyi iki kez çizdirir (dolgu + kontur), hücrelere çarpı ilmeği, konturlara geri iğne işler.
Kullanım: python kan.py sheet cikti.jpg t1 t2 ... | python kan.py video cikti.mp4 [bas bit]"""
import sys, os, math, re, subprocess, shutil, numpy as np, cv2
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT); sys.path.insert(0, os.path.join(ROOT, 'stil'))
import sahne as SC, kerem as K, esya as E
from ortak import vnoise, fbm
from skimage.morphology import skeletonize
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import minimum_spanning_tree
K.KG = E.KG = False                       # deri delikleri yok
SC.sofa = SC.sofa_plain
SC.pull = lambda svg, cx, cy, k: svg      # uzaklaşma yok: ilmek sökülerek gider
SC.restyle = lambda svg: svg
OUT = '#262222'; WEB = '#9A958C'
FPS, STEP, DUR = 30, 15, 12.0             # video 30 fps, işleme 15 kare/sn (stop-motion)

C1 = 10; S = 2; C = C1 * S; W1, H1 = 1080, 1920; W2, H2 = W1 * S, H1 * S
COLS, ROWS = W1 // C1, H1 // C1
FR0, FR1, FC0, FC1 = 56, 177, 2, 105      # çerçeve satır/sütunları
PY0, PY1 = 500, 1840                      # resim tuvali (1x, kamera payı dahil)
CYK = (FR0 + 1 + FR1) * C1 / 2            # resim alanı merkezi
ZK = {'M': 1.0, 'N': 1.0, 'J': 1.0, 'D': 1.0, 'D2': 1.0, 'T': 1.0, 'R': 1.0, 'C': 1.0, 'W': 1.0}

def hexc(s): return np.array([int(s[i:i + 2], 16) / 255 for i in (1, 3, 5)], np.float32)
RED, DARK, GHOST, GREY = hexc('#B81E2E'), hexc('#3A2622'), hexc('#8FA4B8'), hexc('#A29C92')

# ---------------------------------------------------------------- kamera: çekim başına sabit ızgara + fotoğraf kamerası gibi yakınlaşma
BASE = {}
def base_cam(k):
    if k not in BASE:
        t0 = [s for s in SC.SHOTS if s[1] == k][0][0]
        i = [s[1] for s in SC.SHOTS].index(k)
        t1 = SC.SHOTS[i + 1][0] if i + 1 < len(SC.SHOTS) else DUR
        cams = [SC.FN[k](t0 + (t1 - t0) * u)['cam'] for u in np.linspace(0, .999, 9)]
        BASE[k] = min(cams, key=lambda c: c[0])
    return BASE[k]
CUR = {}
def cam_tr_k(c):
    z, fx, fy = CUR['base']; z *= ZK[CUR['k']]
    return f'translate(540 {CYK}) scale({z:.4f}) translate({-fx:.1f} {-fy:.1f})'
SC.cam_tr = cam_tr_k

def fade_of(k, t, i, ly):
    if k == 'D' and i == 1: return 1 - SC.ss(5.0, 5.75, t)
    if k == 'D2' and i == 1: return SC.ss(6.0, 6.75, t)
    return ly.get('fade', 1.0)

DOTS = re.compile(r'<circle cx="[^"]+" cy="[^"]+" r="3(\.2)?" fill="#FFFFFF"/>')
def frame_layers(t):
    k = SC.shot(t)[1]; CUR['k'] = k; CUR['base'] = base_cam(k)
    sp = SC.frame_spec(t)
    L = []
    for i, ly in enumerate(sp['layers']):
        s = DOTS.sub('', ly['svg'])
        full = s.replace(OUT, '#FF00FF').replace(f'stroke="{WEB}"', 'stroke="#00FFFF"')
        fill = re.sub(f'stroke="{OUT}"', 'stroke="none"', s).replace(f'stroke="{WEB}"', 'stroke="none"')
        L.append(dict(full=full, fill=fill, fade=fade_of(k, t, i, ly), mode=ly.get('mode', 'over')))
    return k, sp['cam'], L

def render_svgs(jobs, tmp):
    """jobs: [(ad, svg)] -> {ad: RGBA dizisi}"""
    d_in, d_out = os.path.join(tmp, 'svg'), os.path.join(tmp, 'png')
    shutil.rmtree(tmp, ignore_errors=True); os.makedirs(d_in); os.makedirs(d_out)
    for n, s in jobs: open(os.path.join(d_in, n + '.svg'), 'w').write(s)
    subprocess.run(['node', os.path.join(ROOT, 'katman.js'), d_in, d_out], check=True)
    return {n: np.asarray(Image.open(os.path.join(d_out, n + '.png')).convert('RGBA'))[PY0:PY1].astype(np.float32) / 255 for n, _ in jobs}

# ---------------------------------------------------------------- palet (sahnedeki gerçek renkler = iplik renkleri)
def palette_from(svgs):
    cs = set()
    for s in svgs: cs.update(re.findall(r'#[0-9A-Fa-f]{6}', s))
    cs -= {'#FF00FF', '#00FFFF'}
    return np.array([hexc(c) for c in sorted(cs)], np.float32)
PAL = None

# ---------------------------------------------------------------- ilmek ve kumaş sprite'ları
def fabric_tile():
    y, x = np.mgrid[0:C, 0:C].astype(np.float32) + .5
    bx = np.minimum(x, C - x); by = np.minimum(y, C - y)
    s = .9 + .1 * np.clip(np.minimum(bx, by) / 4, 0, 1)
    s *= 1 - .05 * (np.sin(x / C * 2 * math.pi * 3) > .6) - .05 * (np.sin(y / C * 2 * math.pi * 3) > .6)
    s *= 1 - .55 * np.exp(-(bx ** 2 + by ** 2) / 4.0)
    return s
def ln(cv, p0, p1, w, v=1.0):
    cv2.line(cv, (int(p0[0] * 16), int(p0[1] * 16)), (int(p1[0] * 16), int(p1[1] * 16)), v, max(1, int(w)), cv2.LINE_AA, shift=4)
def stitch_sprite(seed):
    r = np.random.default_rng(seed); Kk = 4; c = C * Kk
    L = np.zeros((c, c), np.float32); A = np.zeros((c, c), np.float32); ins = 1.8 * Kk
    def leg(p0, p1, dark):
        d = np.array(p1) - np.array(p0); dn = d / np.linalg.norm(d); n = np.array([-d[1], d[0]]) / np.linalg.norm(d)
        for off, sh in ((-1.6, .92), (1.6, 1.0)):
            q0 = np.array(p0) + n * off * Kk; q1 = np.array(p1) + n * off * Kk
            a = np.zeros((c, c), np.float32); ln(a, q0, q1, 3.9 * Kk)
            core = np.zeros((c, c), np.float32); ln(core, q0 + n * .4 * Kk, q1 + n * .4 * Kk, 1.3 * Kk)
            tw = np.zeros((c, c), np.float32)
            for t in np.linspace(.1, .9, 6):
                p = q0 + (q1 - q0) * t; ln(tw, p - n * 1.7 * Kk + dn * 1.2 * Kk, p + n * 1.7 * Kk - dn * 1.2 * Kk, .9 * Kk)
            lum = (.84 + .26 * core + .1 * tw * a) * sh * dark
            L[:] = L * (1 - a) + lum * a; A[:] = np.maximum(A, a)
    j = lambda: (r.random() - .5) * 1.4 * Kk
    leg((ins + j(), c - ins + j()), (c - ins + j(), ins + j()), .86)
    shd = np.zeros((c, c), np.float32); ln(shd, (ins + 1.3 * Kk, ins + 2.2 * Kk), (c - ins + 1.3 * Kk, c - ins + 2.2 * Kk), 7 * Kk)
    L *= 1 - .35 * cv2.GaussianBlur(shd, (0, 0), 1.8 * Kk) * A
    leg((ins + j(), ins + j()), (c - ins + j(), c - ins + j()), 1.0)
    return cv2.resize(L, (C, C), interpolation=cv2.INTER_AREA), cv2.resize(A, (C, C), interpolation=cv2.INTER_AREA)
SPR = [stitch_sprite(s) for s in range(5)]
RNG = np.random.default_rng(9)
VAR = RNG.integers(0, len(SPR), (ROWS, COLS))
KEEP = RNG.random((ROWS, COLS))                       # sökülme/işlenme sırası (hücre başına sabit)
KEEPN = np.random.default_rng(10).random((H1 // 5 + 1, W1 // 5 + 1))
up = lambda a: np.repeat(np.repeat(a, C, 0), C, 1)

R0c, R1c = PY0 // C1, PY1 // C1                       # resim tuvalinin hücre satırları
PR, PH = R1c - R0c, (PY1 - PY0) * S
FAB_P = np.tile(fabric_tile(), (PR, COLS))
TL = [np.tile(sL, (PR, COLS)) for sL, _ in SPR]; TA = [np.tile(sA, (PR, COLS)) for _, sA in SPR]
BASEC = hexc('#FAF5EA')
LOWN = (1 + .05 * (fbm(H2, W2, 300, 3) - .5) + .025 * (vnoise(H2, W2, 3, 4) - .5)).astype(np.float32)

def stitch_image(stitched, col, fab, y0c, L_t, A_t, lown):
    """hücre deseni -> kumaş üstünde çarpı işi (2x)."""
    Lf = np.zeros(fab.shape, np.float32); Af = np.zeros(fab.shape, np.float32)
    var = VAR[y0c:y0c + stitched.shape[0]]
    for v in range(len(SPR)):
        sel = up((stitched & (var == v)).astype(np.float32)); Lf += L_t[v] * sel; Af += A_t[v] * sel
    img = BASEC * (fab * lown)[..., None]
    colf = up(col)
    gold = up((np.abs(col - hexc('#E8B83E')).sum(-1) < .25).astype(np.float32) * stitched)
    thr = colf * Lf[..., None] * (1 + .3 * gold[..., None] * (vnoise(*fab.shape, 5, 22)[..., None] - .3))
    thr += (vnoise(*fab.shape, 2.5, 21) > .82)[..., None] * gold[..., None] * .35
    sh = cv2.GaussianBlur(np.roll(Af, (3, 2), (0, 1)), (0, 0), 2.0)
    img *= (1 - .36 * sh)[..., None]
    return img * (1 - Af[..., None]) + thr * Af[..., None]

# ---------------------------------------------------------------- geri iğne: kontur maskesi -> yarım delik ızgarası -> en kısa ağaç -> ilmekler
U = C1 / 2
def nodes_from(mask):
    if mask.sum() < 4: return np.zeros(((mask.shape[0] + 4) // 5, (mask.shape[1] + 4) // 5), bool)
    sk = skeletonize(mask)
    sk = cv2.dilate(sk.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)))
    return sk[::5, ::5].astype(bool)
def mst_segments(nd, yoff):
    idx = -np.ones(nd.shape, np.int64); ys, xs = np.nonzero(nd); idx[ys, xs] = np.arange(len(ys))
    if len(ys) < 2: return []
    r, c, w = [], [], []
    for dy, dx, wt in ((0, 1, 1.0), (1, 0, 1.0), (1, 1, 1.42), (1, -1, 1.42)):
        a = idx[max(0, -dy):nd.shape[0] - max(0, dy), max(0, -dx):nd.shape[1] - max(0, dx)]
        b = idx[max(0, dy):, max(0, dx):][:a.shape[0], :a.shape[1]] if dx >= 0 else idx[dy:, :nd.shape[1] + dx][:a.shape[0], :a.shape[1]]
        if dx < 0: a = idx[:nd.shape[0] - dy, -dx:]; b = idx[dy:, :nd.shape[1] + dx]
        ok = (a >= 0) & (b >= 0); r += a[ok].tolist(); c += b[ok].tolist(); w += [wt] * int(ok.sum())
    if not r: return []
    g = coo_matrix((w, (r, c)), shape=(len(ys), len(ys)))
    t = minimum_spanning_tree(g).tocoo()
    adj = [[] for _ in range(len(ys))]
    for a, b in zip(t.row, t.col): adj[a].append(b); adj[b].append(a)
    P = np.stack([xs * U, ys * U + yoff], 1)
    seen = set(); segs = []
    def walk(a, b):
        chain = [a, b]
        while len(adj[chain[-1]]) == 2:
            nx_ = [n for n in adj[chain[-1]] if n != chain[-2]][0]
            if (chain[-1], nx_) in seen or (nx_, chain[-1]) in seen: break
            chain.append(nx_)
        for u_, v_ in zip(chain[:-1], chain[1:]): seen.add((u_, v_))
        # aynı yöndeki ardışık adımları tek ilmekte birleştir (en çok 2 hücre)
        start = 0
        for i in range(1, len(chain)):
            d_prev = P[chain[i]] - P[chain[i - 1]]
            d_first = P[chain[start + 1]] - P[chain[start]]
            if i == len(chain) - 1 or not np.allclose(P[chain[i + 1]] - P[chain[i]], d_first) or i - start >= 4:
                segs.append((P[chain[start]], P[chain[i]])); start = i
    for a in range(len(ys)):
        for b in adj[a]:
            if (a, b) not in seen and (b, a) not in seen:
                if len(adj[a]) != 2: walk(a, b)
    for a in range(len(ys)):
        for b in adj[a]:
            if (a, b) not in seen and (b, a) not in seen: walk(a, b)
    return segs
def draw_back(segs, shape, yoff2, width=4.6):
    A = np.zeros(shape, np.float32); Hh = np.zeros(shape, np.float32)
    for p0, p1 in segs:
        L = float(np.hypot(*(p1 - p0)))
        if L < 1: continue
        u = (p1 - p0) / L; g = 1.1
        a = ((p0 + u * g) * S - [0, yoff2]); b = ((p1 - u * g) * S - [0, yoff2])
        ln(A, a, b, width); ln(Hh, a - .6, b - .6, 1)
    return A, Hh * A

# ---------------------------------------------------------------- sabit kısım: kumaş, başlık, çerçeve, imza, iğne
G = {'A': [" ### ", "#   #", "#   #", "#####", "#   #", "#   #", "#   #"], 'N': ["#   #", "##  #", "##  #", "# # #", "#  ##", "#  ##", "#   #"],
     'E': ["#####", "#    ", "#    ", "#### ", "#    ", "#    ", "#####"], 'M': ["#   #", "## ##", "# # #", "# # #", "#   #", "#   #", "#   #"],
     'İ': [" # ", "   ", "###", " # ", " # ", " # ", " # ", " # ", "###"], 'I': ["###", " # ", " # ", " # ", " # ", " # ", "###"],
     'S': [" ####", "#    ", "#    ", " ### ", "    #", "    #", "#### "], 'F': ["#####", "#    ", "#    ", "#### ", "#    ", "#    ", "#    "],
     'R': ["#### ", "#   #", "#   #", "#### ", "# #  ", "#  # ", "#   #"], 'B': ["#### ", "#   #", "#   #", "#### ", "#   #", "#   #", "#### "],
     'D': ["#### ", "#   #", "#   #", "#   #", "#   #", "#   #", "#### "], 'K': ["#   #", "#  # ", "# #  ", "##   ", "# #  ", "#  # ", "#   #"],
     'L': ["#    ", "#    ", "#    ", "#    ", "#    ", "#    ", "#####"]}
BS = {'M': [[(0, 4), (0, 0), (1, 2), (2, 0), (2, 4)]], 'İ': [[(1, 0), (1, 4)]], 'A': [[(0, 4), (0, 1), (1, 0), (2, 1), (2, 4)], [(0, 2), (2, 2)]],
      'E': [[(2, 0), (0, 0), (0, 4), (2, 4)], [(0, 2), (1.5, 2)]], 'N': [[(0, 4), (0, 0), (2, 4), (2, 0)]],
      'Ş': [[(2, 0), (0, 0), (0, 2), (2, 2), (2, 4), (0, 4)], [(1, 4), (1, 5)]], 'K': [[(0, 0), (0, 4)], [(2, 0), (0, 2), (2, 4)]]}
def build_static():
    st = np.zeros((ROWS, COLS), bool); col = np.zeros((ROWS, COLS, 3), np.float32)
    def word(w, row):
        wd = sum(len(G[c][0]) for c in w) + len(w) - 1; x = (COLS - wd) // 2
        for ch in w:
            g = G[ch]; top = row - (len(g) - 7)
            for r, line in enumerate(g):
                for c, px in enumerate(line):
                    if px == '#': st[top + r, x + c] = True; col[top + r, x + c] = RED
            x += len(g[0]) + 1
        return wd
    assert word('BARDAKLARI', 47) * C1 <= 780
    word('MİSAFİR', 38)
    for r in range(FR0, FR1 + 1):
        for c in (FC0, FC1): st[r, c] = True; col[r, c] = RED
    for c in range(FC0, FC1 + 1):
        for r in (FR0, FR1): st[r, c] = True; col[r, c] = RED
    fab = np.tile(fabric_tile(), (ROWS, COLS))
    TLf = [np.tile(sL, (ROWS, COLS)) for sL, _ in SPR]; TAf = [np.tile(sA, (ROWS, COLS)) for _, sA in SPR]
    img = stitch_image(st, col, fab, 0, TLf, TAf, LOWN)
    # geri iğne yazılar
    segs, knots = [], []
    def bsw(w, cx, top, u):
        wd = len(w) * 3 - 1; x0 = cx - wd * u / 2
        for i, ch in enumerate(w):
            ox = x0 + i * 3 * u
            for pl in BS[ch]:
                pts = [np.array([ox + a * u, top + b * u]) for a, b in pl]
                for p0, p1 in zip(pts[:-1], pts[1:]):
                    n = max(1, int(round(np.hypot(*(p1 - p0)) / (2 * u))))
                    for q in range(n): segs.append((p0 + (p1 - p0) * q / n, p0 + (p1 - p0) * (q + 1) / n))
            if ch == 'İ': knots.append((ox + u, top - 1.1 * u))
    bsw('ANNEMİN', 540, 300, 10); n1 = len(segs)
    bsw('EŞİK', 930, 1812, 8)
    A1, H1_ = draw_back(segs[:n1], (H2, W2), 0, 5.6); A2, H2_ = draw_back(segs[n1:], (H2, W2), 0, 4.8)
    for x, y in knots: cv2.circle(A2, (int(x * S * 16), int(y * S * 16)), int(5 * S * 8), 1.0, -1, cv2.LINE_AA, shift=4)
    for A, Hh, c in ((A1, H1_, DARK), (A2, H2_, RED)):
        img *= (1 - .4 * cv2.GaussianBlur(np.roll(A, (3, 2), (0, 1)), (0, 0), 2))[..., None]
        img = img * (1 - A[..., None]) + c * (.78 + .35 * Hh)[..., None] * A[..., None]
    # iğne + kırmızı iplik
    nd = np.zeros((H2, W2), np.float32); ln(nd, (760 * S, 1868 * S), (1010 * S, 1790 * S), 5 * S)
    th = np.zeros((H2, W2), np.float32)
    pts = np.array([[(770 - 180 * t) * S, (1866 + 16 * math.sin(t * 7)) * S] for t in np.linspace(0, 1, 50)])
    cv2.polylines(th, [(pts * 16).astype(np.int32)], False, 1.0, int(4 * S), cv2.LINE_AA, shift=4)
    for a, c in ((th, RED), (nd, hexc('#C8CCD0'))):
        img *= (1 - .45 * cv2.GaussianBlur(np.roll(a, (4, 3), (0, 1)), (0, 0), 2.5))[..., None]
        img = img * (1 - a[..., None]) + c * (.9 + .25 * (vnoise(H2, W2, 4, 31) - .5))[..., None] * a[..., None]
    return img
VIG = None
def vignette():
    yy, xx = np.mgrid[0:H2, 0:W2].astype(np.float32)
    return np.clip(1 - .14 * (((xx - W2 / 2) / (W2 / 2)) ** 2 * .5 + ((yy - H2 * .55) / (H2 / 2)) ** 2 * .5), .6, 1)[..., None]

# ---------------------------------------------------------------- bir kare
def picture(k, L, R):
    """L: katmanlar, R: çizilmiş RGBA'lar -> resim tuvali (2x, PY0..PY1) + hücre deseni"""
    ph = PY1 - PY0
    stitched = np.zeros((PR, COLS), bool); col = np.zeros((PR, COLS, 3), np.float32)
    keep = KEEP[R0c:R1c]
    for i, ly in enumerate(L):
        if ly['mode'] == 'mul': continue
        f = R[f'{i}b']
        a = f[..., 3].reshape(PR, C1, COLS, C1).mean((1, 3))
        cc = f[3:7, :, :3].copy()
        ctr = f[C1 // 2 - 2:C1 // 2 + 2]
        blk = f.reshape(PR, C1, COLS, C1, 4)[:, 3:7, :, 3:7, :]
        al = blk[..., 3].mean((1, 3)); rgb = (blk[..., :3] * blk[..., 3:4]).sum((1, 3)) / np.maximum(blk[..., 3].sum((1, 3))[..., None], 1e-4)
        on = (a > .5) & (al > .3) & (keep < ly['fade'] if ly['fade'] < 1 else True)
        d = ((rgb[:, :, None, :] - PAL[None, None]) ** 2).sum(-1); q = PAL[d.argmin(-1)]
        stitched |= on; col[on] = q[on]
    # kenar gölgesi: sağ/alt komşusu farklıysa bir ton koyu
    same_r = np.zeros_like(stitched); same_d = np.zeros_like(stitched)
    same_r[:, :-1] = stitched[:, 1:] & (np.abs(col[:, 1:] - col[:, :-1]).sum(-1) < .02)
    same_d[:-1] = stitched[1:] & (np.abs(col[1:] - col[:-1]).sum(-1) < .02)
    edge = stitched & ~(same_r & same_d)
    col[edge] *= .84
    # çerçeve dışı kumaş boş kalsın diye değil: tuvalin tamamı işlenir, kırpma birleştirmede
    img = stitch_image(stitched, col, FAB_P, R0c, TL, TA, LOWN[PY0 * S:PY1 * S])
    # konturlar
    cover = np.zeros((ph, W1), np.float32)
    nd_dark = np.zeros(((ph + 4) // 5, (W1 + 4) // 5), bool); nd_web = nd_dark.copy(); nd_ghost = nd_dark.copy()
    for i in reversed(range(len(L))):
        ly = L[i]; f = R[f'{i}a']
        rgb, al = f[..., :3], f[..., 3]
        mag = np.clip((np.minimum(rgb[..., 0], rgb[..., 2]) - rgb[..., 1]) / .55, 0, 1) * al * (1 - cover)
        cyn = np.clip((np.minimum(rgb[..., 1], rgb[..., 2]) - rgb[..., 0]) / .55, 0, 1) * al * (1 - cover)
        kn = KEEPN[:nd_dark.shape[0], :nd_dark.shape[1]]
        kp = (kn < ly['fade']) if ly['fade'] < 1 else True
        nm = nodes_from(mag > .45)[:nd_dark.shape[0], :nd_dark.shape[1]]
        if ly['mode'] == 'mul': nd_ghost |= nm & kp
        else:
            nd_dark |= nm & kp; nd_web |= nodes_from(cyn > .45)[:nd_dark.shape[0], :nd_dark.shape[1]] & kp
            cover = np.maximum(cover, al)
    for nd, c, w in ((nd_web, GREY, 3.6), (nd_ghost, GHOST, 4.2), (nd_dark, DARK, 4.6)):
        segs = mst_segments(nd, PY0)
        A, Hh = draw_back(segs, img.shape[:2], PY0 * S, w)
        img *= (1 - .4 * cv2.GaussianBlur(np.roll(A, (3, 2), (0, 1)), (0, 0), 2))[..., None]
        img = img * (1 - A[..., None]) + c * (.78 + .35 * Hh)[..., None] * A[..., None]
    return img

def camera_warp(img, k, cam):
    zb, fxb, fyb = BASE[k]; z, fx, fy = cam; zk = ZK[k]
    s = z / zb
    tx = (fxb - fx) * z * zk; ty = (fyb - fy) * z * zk
    cx, cy = 540 * S, (CYK - PY0) * S
    M = np.array([[s, 0, (1 - s) * cx + tx * S], [0, s, (1 - s) * cy + ty * S]], np.float32)
    if abs(s - 1) < 1e-4 and abs(tx) < .05 and abs(ty) < .05: return img
    return cv2.warpAffine(img, M, (img.shape[1], img.shape[0]), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)

STATIC = None
def compose(k, cam, L, R):
    global STATIC, VIG
    if STATIC is None: STATIC = build_static(); VIG = vignette()
    pic = camera_warp(picture(k, L, R), k, cam)
    out = STATIC.copy()
    y0, y1 = (FR0 + 1) * C1 * S, FR1 * C1 * S; x0, x1 = (FC0 + 1) * C1 * S, FC1 * C1 * S
    out[y0:y1, x0:x1] = pic[y0 - PY0 * S:y1 - PY0 * S, x0:x1]
    out *= VIG
    return cv2.resize(np.clip(out, 0, 1), (W1, H1), interpolation=cv2.INTER_AREA)

def render_times(ts, sink, tmp='/tmp/claude-0/s/371454870311/scratchpad/kan_tmp'):
    global PAL
    specs = [frame_layers(t) for t in ts]
    if PAL is None:
        PAL = palette_from([ly['fill'] for _, _, L in [frame_layers(x) for x in np.arange(0, DUR, .25)] for ly in L])
    for a in range(0, len(ts), 12):
        chunk = specs[a:a + 12]
        jobs = []
        for j, (k, cam, L) in enumerate(chunk):
            for i, ly in enumerate(L): jobs += [(f'{j:02d}_{i}a', ly['full']), (f'{j:02d}_{i}b', ly['fill'])]
        RR = render_svgs(jobs, tmp)
        for j, (k, cam, L) in enumerate(chunk):
            R = {n[3:]: v for n, v in RR.items() if n.startswith(f'{j:02d}_')}
            sink(a + j, compose(k, cam, L, R))

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'sheet':
        out = sys.argv[2]; ts = [float(x) for x in sys.argv[3:]]
        ims = {}
        render_times(ts, lambda i, im: ims.__setitem__(i, im))
        if os.environ.get('TEK'):
            for i, t in enumerate(ts): Image.fromarray((ims[i] * 255).astype(np.uint8)).save(out.replace('.jpg', f'_{t:.2f}.jpg'), quality=92)
        n = len(ts); cols = 5; rows = math.ceil(n / cols); tw, th = 216, 384
        sh = Image.new('RGB', (cols * tw, rows * th), (20, 20, 20))
        from PIL import ImageDraw
        d = ImageDraw.Draw(sh)
        for i, t in enumerate(ts):
            sh.paste(Image.fromarray((ims[i] * 255).astype(np.uint8)).resize((tw, th)), ((i % cols) * tw, (i // cols) * th))
            d.text(((i % cols) * tw + 6, (i // cols) * th + 4), f'{t:.2f} sn', fill=(255, 80, 80))
        sh.save(out, quality=90)
    elif mode == 'video':
        out = sys.argv[2]; a = float(sys.argv[3]) if len(sys.argv) > 3 else 0; b = float(sys.argv[4]) if len(sys.argv) > 4 else DUR
        ts = [x / STEP for x in range(int(round(a * STEP)), int(round(b * STEP)))]
        p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W1}x{H1}', '-r', str(FPS), '-i', '-',
                              '-c:v', 'libx264', '-preset', 'slow', '-crf', '16', '-pix_fmt', 'yuv420p', out + '.tmp.mp4'], stdin=subprocess.PIPE)
        def sink(i, im):
            b_ = (im * 255 + .5).astype(np.uint8).tobytes()
            for _ in range(FPS // STEP): p.stdin.write(b_)
            if i % 15 == 0: print('kare', i, flush=True)
        render_times(ts, sink)
        p.stdin.close(); p.wait(); os.replace(out + '.tmp.mp4', out)
    print('ok')
