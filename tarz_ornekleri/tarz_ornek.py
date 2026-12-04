"""Roosevelt sahnesi – 3 tarz örneği (1080x1920): sinematik aura edit, kağıt-mürekkep, izometrik piksel."""
import math, sys
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1080, 1920
FD = '/home/user/esik-araclar/fontlar/node_modules/@expo-google-fonts/'
F_CINZEL = FD + 'cinzel/700Bold/Cinzel_700Bold.ttf'
F_CAVEAT = FD + 'caveat/700Bold/Caveat_700Bold.ttf'
F_CAVEAT_R = FD + 'caveat/500Medium/Caveat_500Medium.ttf'
F_POP = FD + 'poppins/500Medium/Poppins_500Medium.ttf'
F_POPB = FD + 'poppins/700Bold/Poppins_700Bold.ttf'
F_PIX = FD + 'pixelify-sans/700Bold/PixelifySans_700Bold.ttf'
OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
YY, XX = np.mgrid[0:H, 0:W].astype(np.float32)


def F(p, s):
    return ImageFont.truetype(p, s)


def gauss(cx, cy, sx, sy=None):
    sy = sy or sx
    return np.exp(-(((XX - cx) / sx) ** 2 + ((YY - cy) / sy) ** 2) / 2)


def ctext(d, txt, cx, y, font, fill, spacing=0, stroke=0, sfill=None):
    if spacing:
        ws = [font.getlength(c) for c in txt]; tw = sum(ws) + spacing * (len(txt) - 1); x = cx - tw / 2
        for c, w in zip(txt, ws):
            d.text((x, y), c, font=font, fill=fill, stroke_width=stroke, stroke_fill=sfill); x += w + spacing
    else:
        d.text((cx - font.getlength(txt) / 2, y), txt, font=font, fill=fill, stroke_width=stroke, stroke_fill=sfill)


# ----------------------------------------------------------------- Roosevelt (düz vektör, önden büst)
def roosevelt_layer(S=2, hand_chest=True, palette=None):
    """RGBA katman, W x H, büst merkezi (540, 820)."""
    p = palette or dict(suit=(34, 36, 52), suit_l=(54, 58, 80), shirt=(236, 232, 222), tie=(170, 30, 36), skin=(226, 176, 138),
                        skin_d=(190, 136, 104), hair=(92, 62, 44), must=(120, 80, 56), line=(40, 28, 24))
    im = Image.new('RGBA', (W * S, H * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    def P(x, y): return (x * S, y * S)
    def E(x0, y0, x1, y1, **kw): d.ellipse([x0 * S, y0 * S, x1 * S, y1 * S], **kw)
    def PL(pts, **kw): d.polygon([P(x, y) for x, y in pts], **kw)
    cx = 540
    PL([(cx - 300, 1920), (cx - 290, 1150), (cx - 250, 1060), (cx - 120, 1010), (cx + 120, 1010), (cx + 250, 1060), (cx + 290, 1150), (cx + 300, 1920)], fill=p['suit'])
    PL([(cx - 95, 1010), (cx + 95, 1010), (cx, 1260)], fill=p['shirt'])
    PL([(cx - 120, 1010), (cx - 40, 1010), (cx - 10, 1300), (cx - 60, 1180), (cx - 150, 1110)], fill=p['suit_l'])   # yaka
    PL([(cx + 120, 1010), (cx + 40, 1010), (cx + 10, 1300), (cx + 60, 1180), (cx + 150, 1110)], fill=p['suit_l'])
    PL([(cx - 18, 1030), (cx + 18, 1030), (cx + 26, 1200), (cx, 1240), (cx - 26, 1200)], fill=p['tie'])
    d.rectangle([P(cx - 55, 930), P(cx + 55, 1030)], fill=p['skin_d'])                                            # boyun
    E(cx - 150, 600, cx + 150, 960, fill=p['skin'])                                                               # yüz
    E(cx - 170, 740, cx - 125, 830, fill=p['skin_d']); E(cx + 125, 740, cx + 170, 830, fill=p['skin_d'])          # kulak
    d.chord([P(cx - 155, 585), P(cx + 155, 780)], 180, 360, fill=p['hair'])                                       # saç
    PL([(cx - 155, 690), (cx - 150, 640), (cx - 60, 640), (cx - 130, 700)], fill=p['hair'])
    for sx in (-1, 1):                                                                                            # kaşlar (sert)
        d.line([P(cx + sx * 25, 742), P(cx + sx * 100, 728)], fill=p['hair'], width=12 * S)
    for sx in (-1, 1):                                                                                            # gözlük + göz
        E(cx + sx * 62 - 42, 750, cx + sx * 62 + 42, 812, outline=p['line'], width=5 * S)
        E(cx + sx * 62 - 9, 772, cx + sx * 62 + 9, 790, fill=p['line'])
    d.line([P(cx - 20, 778), P(cx + 20, 778)], fill=p['line'], width=5 * S)
    d.line([P(cx, 800), P(cx - 10, 850), P(cx + 6, 856)], fill=p['skin_d'], width=5 * S)                         # burun
    d.chord([P(cx - 92, 845), P(cx + 92, 915)], 180, 360, fill=p['must'])                                        # bıyık
    d.pieslice([P(cx - 92, 860), P(cx - 20, 900)], 90, 270, fill=p['must']); d.pieslice([P(cx + 20, 860), P(cx + 92, 900)], 270, 90, fill=p['must'])
    d.line([P(cx - 30, 918), P(cx + 30, 918)], fill=p['line'], width=4 * S)
    if hand_chest:                                                                                                # el göğüste
        PL([(cx - 300, 1500), (cx - 330, 1350), (cx - 250, 1180), (cx - 180, 1150), (cx - 150, 1220), (cx - 230, 1380), (cx - 220, 1500)], fill=p['suit_l'])
        E(cx - 215, 1120, cx - 120, 1215, fill=p['skin'])
    im = im.resize((W, H), Image.LANCZOS)
    return np.array(im).astype(np.float32) / 255


def over(base, lay, mul=None):
    a = lay[..., 3:4]; c = lay[..., :3] * (mul if mul is not None else 1)
    return base * (1 - a) + c * a


# ================================================================= 1) SİNEMATİK AURA EDIT
def sinematik():
    img = np.zeros((H, W, 3), np.float32)
    img[:] = np.array([10, 7, 8]) / 255
    folds = 0.5 + 0.5 * np.sin(XX / 38 + np.sin(XX / 170) * 2)                                                   # perde kıvrımları
    img += (np.array([60, 10, 14]) / 255 * (0.25 + 0.75 * folds[..., None])) * (0.25 + 0.75 * gauss(540, 700, 520, 900)[..., None])
    halo = gauss(540, 760, 260, 300)                                                                              # arka hâle
    img += np.array([1.0, 0.72, 0.36])[None, None] * (halo * 1.1)[..., None]
    cone = np.clip(1 - np.abs(XX - 540) / (120 + (YY / H) * 520), 0, 1) * np.clip(1 - YY / 1500, 0, 1)
    img += np.array([1.0, 0.85, 0.6]) * (0.22 * cone ** 1.5)[..., None]
    rng = np.random.default_rng(4)
    for _ in range(140):                                                                                          # toz
        x, y = rng.uniform(150, 930), rng.uniform(80, 1300)
        r = rng.uniform(1, 3.5); k = float(cone[int(y), int(x)] * rng.uniform(0.4, 1))
        cv2.circle(img, (int(x), int(y)), int(r), (1.0 * k, 0.86 * k, 0.6 * k), -1, cv2.LINE_AA)
    R = roosevelt_layer()
    a = R[..., 3]
    key = 0.08 + 0.42 * gauss(400, 720, 300, 360)                                                                 # soldan sıcak anahtar ışık
    col = R[..., :3] * key[..., None] * np.array([1.0, 0.9, 0.8])
    sh = np.zeros_like(a); sh[:, :] = np.roll(np.roll(a, 9, 0), 7, 1)
    rim = np.clip(a - np.roll(np.roll(a, 10, 0), 6, 1), 0, 1); rim = cv2.GaussianBlur(rim, (0, 0), 2.5)
    img = img * (1 - a[..., None]) + col * a[..., None]
    img += np.array([1.0, 0.75, 0.4]) * (rim * 1.4)[..., None]
    rimR = np.clip(a - np.roll(a, -10, 1), 0, 1); rimR = cv2.GaussianBlur(rimR, (0, 0), 2.5)
    img += np.array([1.0, 0.75, 0.4]) * (rimR * 0.9)[..., None]
    bx, by = 420, 1170                                                                                            # kurşun izi kırmızı parıltı
    img += np.array([1.0, 0.12, 0.08]) * (gauss(bx, by, 26) * 1.6)[..., None]
    cv2.circle(img, (bx, by), 9, (0.5, 0.02, 0.02), -1, cv2.LINE_AA)
    pod = np.array([[300, 1580], [780, 1580], [820, 1920], [260, 1920]], np.int32)                                # kürsü
    m = np.zeros((H, W), np.float32); cv2.fillPoly(m, [pod], 1)
    img = img * (1 - m[..., None]) + (np.array([26, 16, 12]) / 255 * (0.5 + 0.8 * gauss(540, 1580, 300, 120))[..., None]) * m[..., None]
    cv2.line(img, (300, 1580), (780, 1580), (0.9, 0.62, 0.3), 3, cv2.LINE_AA)
    cv2.ellipse(img, (540, 1720), (70, 52), 0, 0, 360, (0.75, 0.52, 0.24), 3, cv2.LINE_AA)
    for i in range(12):                                                                                          # kalabalık siluet
        hx = 40 + i * 92 + (i % 2) * 20; hy = 1780 + (i % 3) * 30
        cv2.circle(img, (hx, hy), 48, (0.01, 0.008, 0.01), -1, cv2.LINE_AA)
        cv2.ellipse(img, (hx, hy + 170), (78, 130), 0, 0, 360, (0.01, 0.008, 0.01), -1, cv2.LINE_AA)
        if i % 3 == 1:
            cv2.line(img, (hx + 40, hy + 40), (hx + 70, hy - 140), (0.01, 0.008, 0.01), 26, cv2.LINE_AA)
    # film post
    small = cv2.resize(img, (W // 4, H // 4)); br = np.clip(small - 0.7, 0, None)
    bloom = cv2.GaussianBlur(br, (0, 0), 2.5) * 0.6 + cv2.GaussianBlur(br, (0, 0), 7.5) * 0.9
    img += cv2.resize(bloom, (W, H)) * np.array([1, 0.82, 0.62])
    img = (1 - np.exp(-1.35 * img)) / (1 - np.exp(-1.35 * 1.25))
    lum = img.mean(-1, keepdims=True)
    img = img + (1 - lum) * np.array([-0.02, 0.01, 0.03]) * 0.8 + lum * np.array([0.03, 0.0, -0.03])
    img = lum + (img - lum) * 0.92
    img = np.clip(img, 0, 1); img = img * 0.8 + img * img * (3 - 2 * img) * 0.2
    r2 = ((XX - 540) / 540) ** 2 + ((YY - 900) / 960) ** 2
    img *= np.clip(1 - 0.5 * r2, 0.25, 1)[..., None]
    g = cv2.GaussianBlur(np.random.default_rng(1).normal(0, 0.05, (H, W)).astype(np.float32), (0, 0), 0.7)
    img = np.clip(img + g[..., None], 0, 1)
    out = Image.fromarray((img * 255).astype(np.uint8)); d = ImageDraw.Draw(out)
    gl = Image.new('RGBA', (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(gl)
    ctext(gd, "AURA +1000", 540, 300, F(F_CINZEL, 120), (255, 196, 90, 255), spacing=8)
    gl = gl.filter(ImageFilter.GaussianBlur(18)); out.paste(gl, (0, 0), gl)
    ctext(d, "AURA +1000", 540, 300, F(F_CINZEL, 120), (255, 226, 160), spacing=8)
    ctext(d, "TARİHİN EN AURA ANLARI  ·  #1", 540, 210, F(F_POP, 30), (230, 210, 180), spacing=4)
    ctext(d, "Göğsünden vuruldu.", 540, 1355 - 10, F(F_POPB, 54), (246, 240, 230), stroke=3, sfill=(10, 6, 6))
    ctext(d, "Konuşmaya devam etti.", 540, 1425, F(F_POPB, 54), (255, 190, 90), stroke=3, sfill=(10, 6, 6))
    ctext(d, "Theodore Roosevelt · 1912", 540, 1510, F(F_POP, 32), (220, 200, 170))
    return out


# ================================================================= 2) KAĞIT VE MÜREKKEP
INK, RED = (44, 34, 30), (190, 40, 36)


def wob(pts, amp=2.2, seed=0, n=6):
    rng = np.random.default_rng(abs(int(seed))); out = []
    pts = np.array(pts, np.float32)
    for a, b in zip(pts[:-1], pts[1:]):
        for k in range(n):
            u = k / n; p = a + (b - a) * u
            out.append(p + rng.normal(0, amp, 2))
    out.append(pts[-1] + rng.normal(0, amp, 2))
    return np.array(out, np.int32)


def stroke(img, pts, col=INK, w=4, seed=0, closed=False, amp=2.2):
    if closed:
        pts = list(pts) + [pts[0]]
    for k in range(2):                                                                                            # çift çizgi = el çizimi
        cv2.polylines(img, [wob(pts, amp, seed + k * 31)], False, col, max(1, w - k * 2), cv2.LINE_AA)


def ell(cx, cy, rx, ry, a0=0, a1=360, n=40):
    return [(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy + ry * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]


def hatch(img, poly, step=14, ang=45, col=INK, seed=0):
    m = np.zeros(img.shape[:2], np.uint8); cv2.fillPoly(m, [np.array(poly, np.int32)], 1)
    lay = np.zeros_like(img); c, s = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    for k in range(-3000, 3000, step):
        p0 = (540 + k * s - 3000 * c, 960 - k * c - 3000 * s); p1 = (540 + k * s + 3000 * c, 960 - k * c + 3000 * s)
        stroke(lay, [p0, p1], (255, 255, 255), 2, seed + k, amp=1.2)
    msk = (lay[..., 0] > 0) & (m > 0)
    img[msk] = (img[msk] * 0.3 + np.array(col) * 0.7).astype(np.uint8)


def kagit():
    rng = np.random.default_rng(2)
    base = np.array([236, 224, 198], np.float32)
    noise = cv2.GaussianBlur(rng.normal(0, 1, (H // 4, W // 4)).astype(np.float32), (0, 0), 3)
    noise = cv2.resize(noise, (W, H)) * 6 + rng.normal(0, 3, (H, W))
    img = np.clip(base[None, None] + noise[..., None], 0, 255)
    r2 = ((XX - 540) / 560) ** 2 + ((YY - 960) / 1000) ** 2
    img = (img * np.clip(1.08 - 0.25 * r2, 0.7, 1)[..., None] * np.array([1, 0.97, 0.92])).astype(np.uint8)
    img = np.ascontiguousarray(img)
    for x in range(40, W, 160):                                                                                    # bayrak süsü
        stroke(img, ell(x + 40, 140, 70, 60, 0, 180), INK, 3, x)
        stroke(img, ell(x + 40, 140, 45, 36, 0, 180), RED, 3, x + 1)
    stroke(img, [(60, 210), (1020, 210)], INK, 3, 5)
    cx = 540                                                                                                      # Roosevelt (çizgi)
    stroke(img, ell(cx, 700, 140, 170), INK, 5, 11)
    stroke(img, ell(cx, 640, 138, 90, 190, 350), INK, 4, 12)
    cv2.fillPoly(img, [wob(ell(cx, 600, 130, 70, 185, 355) + [(cx + 60, 600), (cx - 120, 640)], 1.5, 13)], INK)
    hatch(img, [(cx - 140, 650), (cx - 100, 560), (cx + 100, 560), (cx + 140, 650), (cx + 60, 610), (cx - 60, 610)], 10, 30, INK, 3)
    for sx in (-1, 1):
        stroke(img, ell(cx + sx * 60, 700, 40, 30), INK, 4, 20 + sx)
        cv2.circle(img, (cx + sx * 60, 702), 7, INK, -1, cv2.LINE_AA)
        stroke(img, [(cx + sx * 25, 650), (cx + sx * 100, 640)], INK, 6, 30 + sx)
    stroke(img, [(cx - 20, 700), (cx + 20, 700)], INK, 3, 40)
    stroke(img, [(cx, 720), (cx - 12, 770), (cx + 6, 776)], INK, 3, 41)
    must = ell(cx, 805, 90, 34, 180, 360) + [(cx + 90, 815), (cx, 800), (cx - 90, 815)]
    cv2.fillPoly(img, [wob(must, 1.5, 42)], INK)
    stroke(img, [(cx - 50, 870), (cx - 50, 940)], INK, 4, 43); stroke(img, [(cx + 50, 870), (cx + 50, 940)], INK, 4, 44)
    body = [(cx - 300, 1400), (cx - 280, 1030), (cx - 120, 950), (cx + 120, 950), (cx + 280, 1030), (cx + 300, 1400)]
    stroke(img, body, INK, 5, 50)
    hatch(img, [(cx - 280, 1040), (cx - 120, 960), (cx - 40, 960), (cx - 10, 1300), (cx - 290, 1400)], 16, 60, INK, 51)
    hatch(img, [(cx + 280, 1040), (cx + 120, 960), (cx + 40, 960), (cx + 10, 1300), (cx + 290, 1400)], 16, 120, INK, 52)
    stroke(img, [(cx - 90, 950), (cx, 1200), (cx + 90, 950)], INK, 4, 53)
    tie = [(cx - 18, 975), (cx + 18, 975), (cx + 26, 1130), (cx, 1170), (cx - 26, 1130)]
    cv2.fillPoly(img, [wob(tie, 1.2, 54)], RED); stroke(img, tie, INK, 3, 55, closed=True)
    stroke(img, [(cx - 330, 1340), (cx - 260, 1150), (cx - 190, 1120)], INK, 5, 56)                               # el göğüste
    stroke(img, ell(cx - 175, 1130, 42, 40), INK, 4, 57)
    for i in range(8):                                                                                           # kalabalık eskiz
        hx = 70 + i * 135; hy = 1820 + (i % 2) * 24
        if 250 < hx < 830: continue
        stroke(img, ell(hx, hy, 40, 44), INK, 3, 70 + i)
        stroke(img, ell(hx, hy + 150, 70, 100, 190, 350), INK, 3, 80 + i)
    pod = [(cx - 230, 1560), (cx + 230, 1560), (cx + 260, 1900), (cx - 260, 1900)]                               # kürsü
    cv2.fillPoly(img, [np.array(pod, np.int32)], (226, 212, 184)); stroke(img, pod, INK, 5, 60, closed=True)
    hatch(img, [(cx + 120, 1560), (cx + 230, 1560), (cx + 260, 1900), (cx + 150, 1900)], 12, 100, INK, 61)
    stroke(img, ell(cx, 1720, 70, 52), INK, 4, 62)
    bx, by = cx - 160, 1180                                                                                      # kırmızı halka + ok + not
    stroke(img, ell(bx, by, 60, 52), RED, 6, 90, amp=3)
    stroke(img, ell(bx, by, 72, 60, 20, 380), RED, 4, 91, amp=3)
    cv2.circle(img, (bx, by), 9, RED, -1, cv2.LINE_AA)
    stroke(img, [(bx - 70, by - 30), (200, 1100), (160, 1000)], RED, 5, 92)
    stroke(img, [(160, 1000), (146, 1040)], RED, 5, 93); stroke(img, [(160, 1000), (192, 1026)], RED, 5, 94)
    out = Image.fromarray(img); d = ImageDraw.Draw(out)
    d.text((50, 830), "kurşun buraya!", font=F(F_CAVEAT, 60), fill=RED)
    d.text((50, 895), "50 sayfalık konuşma", font=F(F_CAVEAT_R, 46), fill=INK)
    d.text((50, 942), "metnine saplandı", font=F(F_CAVEAT_R, 46), fill=INK)
    d.text((70, 250), "Milwaukee, 1912", font=F(F_CAVEAT_R, 56), fill=INK)
    st = Image.new('RGBA', (560, 200), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)                                     # damga
    sd.rectangle([8, 8, 552, 192], outline=RED + (235,), width=8); sd.rectangle([22, 22, 538, 178], outline=RED + (235,), width=3)
    ctext(sd, "AURA +1000", 280, 42, F(F_CAVEAT, 112), RED + (235,))
    sa = np.array(st); holes = np.random.default_rng(9).random(sa.shape[:2]) < 0.12; sa[holes, 3] = 0
    st = Image.fromarray(sa).rotate(-9, expand=True, resample=Image.BICUBIC)
    out.paste(st, (470, 300), st)
    ctext(d, "Göğsünden vuruldu...", 540, 1360 + 400 - 400, F(F_CAVEAT, 84), INK)
    ctext(d, "ve konuşmaya devam etti!", 540, 1440 + 0, F(F_CAVEAT, 84), RED)
    return out


# ================================================================= 3) İZOMETRİK PİKSEL
def izometrik():
    CW, CH, SC = 270, 480, 4
    img = np.zeros((CH, CW, 3), np.uint8)
    B = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16
    sky = [(40, 30, 84), (88, 54, 124), (176, 80, 122), (238, 132, 98), (252, 168, 108)]
    for y in range(CH):
        u = y / CH * (len(sky) - 1); i = min(len(sky) - 2, int(u)); f = u - i
        img[y] = np.where((B[y % 4, np.arange(CW) % 4] < f)[:, None], sky[i + 1], sky[i])
    rng = np.random.default_rng(5)
    for _ in range(40):
        img[int(rng.uniform(0, 200)), int(rng.uniform(0, CW))] = (255, 236, 190)
    for k, (x, y, L) in enumerate([(30, 120, 60), (180, 90, 70), (140, 400, 80), (20, 360, 50)]):
        cv2.ellipse(img, (x, y), (L // 2, 5), 0, 0, 360, (220, 110, 120) if k % 2 else (160, 80, 130), -1)
    OX, OY = 135, 250

    def iso(x, y, z): return (int(OX + (x - y) * 2), int(OY + (x + y) - z * 2))

    def box(x, y, z, w, d, h, top, left, right, outline=(26, 16, 34)):
        A = iso(x, y, z + h); Bp = iso(x + w, y, z + h); C = iso(x + w, y + d, z + h); D = iso(x, y + d, z + h)
        Cb = iso(x + w, y + d, z); Db = iso(x, y + d, z); Bb = iso(x + w, y, z)
        cv2.fillPoly(img, [np.array([D, C, Cb, Db])], left)
        cv2.fillPoly(img, [np.array([C, Bp, Bb, Cb])], right)
        cv2.fillPoly(img, [np.array([A, Bp, C, D])], top)
        if outline:
            cv2.polylines(img, [np.array([A, Bp, Bb, Cb, Db, D])], True, outline, 1)
    # ada
    for k in range(6):                                                                                            # alt katmanlar (sivrilen)
        s = 4 + k * 4
        box(-30 + s, -30 + s, -12 - k * 8, 60 - 2 * s, 60 - 2 * s, 8, (110, 74, 60), (88, 58, 62), (64, 42, 50), None)
    box(-30, -30, -12, 60, 60, 12, (120, 160, 80), (110, 74, 60), (80, 52, 50))
    for k in range(10):                                                                                           # sarkan kökler
        x, y = iso(-30 + k * 6, 30, -12); cv2.line(img, (x, y), (x + (k % 3) - 1, y + 6 + k % 4 * 3), (64, 42, 50), 1)
    box(-24, -24, 0, 48, 30, 3, (170, 112, 80), (120, 78, 60), (96, 60, 50))                                     # sahne
    for k in range(-24, 24, 4):
        cv2.line(img, iso(k, -24, 3), iso(k, 6, 3), (150, 98, 70), 1)
    box(-24, -26, 3, 48, 2, 34, (150, 26, 30), (110, 20, 26), (130, 24, 28))                                     # perde duvarı
    for k in range(-22, 24, 4):
        cv2.line(img, iso(k, -24, 4), iso(k, -24, 36), (110, 20, 26), 1)
    for k in range(-24, 24, 8):                                                                                   # bayrak süsü
        p = iso(k + 4, -24, 34); cv2.ellipse(img, p, (8, 5), 0, 0, 180, (246, 242, 232), -1); cv2.ellipse(img, p, (5, 3), 0, 0, 180, (226, 52, 44), -1)
    # Roosevelt voksel
    box(-3, -14, 3, 2, 2, 8, (44, 40, 60), (30, 28, 44), (36, 34, 52)); box(1, -14, 3, 2, 2, 8, (44, 40, 60), (30, 28, 44), (36, 34, 52))
    box(-4, -15, 11, 8, 4, 10, (54, 58, 80), (34, 36, 52), (44, 46, 66))
    tx, ty = iso(0, -11, 20); cv2.line(img, (tx, ty), (tx, ty + 12), (226, 52, 44), 1)
    box(-3, -14, 21, 6, 4, 6, (236, 188, 150), (200, 140, 104), (220, 164, 124))
    box(-3, -14, 27, 6, 4, 1, (92, 62, 44), (70, 46, 34), (80, 54, 40))
    fx, fy = iso(0, -10, 23)
    img[fy - 1, fx - 3:fx + 4] = (110, 70, 50); img[fy - 4, fx - 3] = img[fy - 4, fx + 2] = (20, 16, 40)
    box(4, -14, 30, 2, 2, 3, (236, 188, 150), (200, 140, 104), (220, 164, 124))                                 # yumruk havada
    box(4, -14, 19, 2, 2, 11, (54, 58, 80), (34, 36, 52), (44, 46, 66))
    hx, hy = iso(-3, -11, 17); cv2.circle(img, (hx, hy), 2, (226, 52, 44), -1)                                   # kurşun izi
    box(-6, -6, 3, 12, 4, 14, (150, 96, 70), (110, 70, 50), (130, 84, 60))                                       # kürsü
    gx, gy = iso(0, -2, 10); cv2.circle(img, (gx, gy), 2, (255, 214, 60), -1)
    for k in range(7):                                                                                           # kalabalık
        x, y = -26 + k * 8, 14 + (k % 2) * 6
        col = [(60, 120, 160), (160, 80, 130), (120, 130, 70), (220, 110, 120)][k % 4]
        box(x, y, 0, 3, 3, 7, col, tuple(int(c * 0.7) for c in col), tuple(int(c * 0.85) for c in col))
        box(x, y, 7, 3, 3, 3, (236, 188, 150), (200, 140, 104), (220, 164, 124))
        if k % 2 == 0:
            box(x + 3, y, 7, 1, 1, 6, col, tuple(int(c * 0.7) for c in col), col)
    for k in range(18):                                                                                          # parıltılar
        a = k / 18 * 6.28; r = 60 + (k % 3) * 8
        x, y = int(OX + math.cos(a) * r), int(160 + math.sin(a) * r * 0.4)
        if 0 <= x < CW and 0 <= y < CH: img[y, x] = (255, 236, 190)
    big = cv2.resize(img, (W, H), interpolation=cv2.INTER_NEAREST)
    out = Image.fromarray(big); d = ImageDraw.Draw(out)
    ctext(d, "AURA +1000", 540, 300, F(F_PIX, 130), (255, 214, 60), stroke=8, sfill=(26, 16, 34))
    ctext(d, "TARİHİN EN AURA ANLARI #1", 540, 210, F(F_PIX, 40), (255, 236, 190), stroke=4, sfill=(26, 16, 34))
    ctext(d, "Göğsünden vuruldu...", 540, 1390, F(F_POPB, 56), (250, 240, 226), stroke=4, sfill=(26, 16, 34))
    ctext(d, "Konuşmaya devam etti!", 540, 1470, F(F_POPB, 56), (255, 150, 60), stroke=4, sfill=(26, 16, 34))
    return out


if __name__ == '__main__':
    ims = [sinematik(), kagit(), izometrik()]
    for im, n in zip(ims, ('1_sinematik', '2_kagit_murekkep', '3_izometrik')):
        im.save(f'{OUT}/tarz_{n}.jpg', quality=92)
    lab = F(F_POPB, 60); sheet = Image.new('RGB', (W * 3 + 80, H + 150), (16, 14, 18)); sd = ImageDraw.Draw(sheet)
    for i, (im, t) in enumerate(zip(ims, ("1 · Sinematik aura edit", "2 · Kağıt ve mürekkep", "3 · İzometrik piksel"))):
        sheet.paste(im, (20 + i * (W + 20), 130)); ctext(sd, t, 20 + i * (W + 20) + W / 2, 30, lab, (246, 228, 196))
    sheet.save(f'{OUT}/tarz_karsilastirma.jpg', quality=88)
    print('tamam')
