"""EŞİK – Meme: "Bu adam bir daha kampa gitmez 💀" – 2D çizgi film (vektör) sürümü.
Akış: kazığı sivrilt -> diske çak -> "kamp sandalyesi" -> oturur -> kalkınca disk düşer -> çay alır -> çıplak kazığa oturur.
Araya giren siyah-beyaz tepki yüzleri özgün (gerçek kişi yok). Seslendirmesiz, 17.8 sn."""
import math, importlib.util
import numpy as np, cv2, cairo
from PIL import Image, ImageDraw

_sp = importlib.util.spec_from_file_location('memenap', '/home/user/esik-araclar/meme/meme_nap.py')
N = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(N)

FPS = 30
SH = 1.8
SHOW, SIT, RISE, R1, R2, BEND, R3, DRINK, R4, LOOP = 0.7, 2.7, 7.0, 8.3, 9.0, 9.7, 11.3, 12.3, 14.7, 16.0
DUR = SH + LOOP
STROKES = [0.1 + 0.26 * i for i in range(6)]
MUSIC = dict(style='yok'); CAPS = []
SFX = [(a + SH, k) for a, k in [(0.05, 'crash'), (0.4, 'crash'), (SHOW, 'whoosh'), (SIT, 'whoosh'), (RISE + 0.4, 'whoosh'), (R1, 'boom'),
                                (R1 + 0.05, 'glare'), (R2, 'farboom'), (BEND, 'wind'), (BEND + 0.7, 'whoosh'), (R3, 'boom'), (R3 + 0.05, 'glare'),
                                (R4, 'farboom'), (R4 + 0.05, 'crash')]] + [(SH - 0.32, 'sparkle')]
TOP = "Bu adam bir daha kampa gitmez"
SUBS = [(0.0, SH, "Önce kazığı sivrilt."), (SH, SH + SHOW, "İşte bu kadar."), (SH + SHOW, SH + 1.7, "Kamp sandalyesi."),
        (SH + 1.7, SH + SIT + 0.9, "Plastiğe niye para vereyim?"), (SH + SIT + 0.9, SH + 5.6, "Bu varken?"),
        (SH + 5.6, SH + RISE, "Ha, bir şey daha var."), (SH + DRINK + 0.6, SH + R4, "Şimdi keyfini çıkar.")]
WY0, WY1 = 396, 1476
S = 1080                                       # kare pencere (px)


def hx(h):
    h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


OUT = hx('2b1d16'); LW = 7
SKY0, SKY1 = hx('8fcbe8'), hx('ffe6bf')
GROUND, GROUNDD, GROUNDL = hx('dba46a'), hx('c58a52'), hx('e8b880')
TREE, TREED, TREEL = hx('4f8a4b'), hx('3d6e3b'), hx('6fae5a')
TENT, TENTD, TENTL = hx('2f7a6a'), hx('235c50'), hx('48a08c')
SKIN, SKIND, SKINL = hx('f2b58a'), hx('d98f66'), hx('f9cda8')
SHIRT, SHIRTD, SHIRTL = hx('d9c78e'), hx('b8a26a'), hx('ead9a6')
SHORTS, SHORTSD = hx('6f6a55'), hx('57533f')
HAT, HATD, HATL = hx('8a5a33'), hx('5e3b20'), hx('a8744a')
BEARD, BEARDD = hx('8a5536'), hx('6b3f26')
BOOT, SOCK = hx('5b3a26'), hx('ece4d4')
WOOD, WOODD, WOODL, BARK, BARKD = hx('c98a4f'), hx('9a6232'), hx('e8b67c'), hx('6e4a2e'), hx('4f331f')
WHITE = hx('fffaf0')
STX, GY = 430, 925                             # kazığın yeri, ayak hizası
TEAX = 830
STAKE_TOP = GY - 165                           # disk üstü / sivri uç yüksekliği


# ---------------------------------------------------------------- çizim yardımcıları
def new_ctx():
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, S, S)
    ctx = cairo.Context(surf); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    return surf, ctx


def to_np(surf):
    surf.flush()
    a = np.ndarray((S, S, 4), np.uint8, surf.get_data(), strides=(surf.get_stride(), 4, 1))
    return a[:, :, [2, 1, 0]].copy()


def from_np(ctx, arr):
    rgba = np.dstack([arr[:, :, 2], arr[:, :, 1], arr[:, :, 0], np.full(arr.shape[:2], 255, np.uint8)]).copy()
    src = cairo.ImageSurface.create_for_data(rgba, cairo.FORMAT_RGB24, S, S, S * 4)
    ctx.save(); ctx.identity_matrix(); ctx.set_source_surface(src, 0, 0); ctx.paint(); ctx.restore()


def fs(ctx, col, lw=LW, out=OUT):
    ctx.set_source_rgb(*col)
    if lw:
        ctx.fill_preserve(); ctx.set_source_rgb(*out); ctx.set_line_width(lw); ctx.stroke()
    else:
        ctx.fill()


def ell(ctx, cx, cy, rx, ry, rot=0.0):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot); ctx.scale(max(rx, 0.01), max(ry, 0.01))
    ctx.new_sub_path(); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()


def rrect(ctx, x, y, w, h, r):
    r = min(r, w / 2, h / 2)
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0); ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi); ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); ctx.close_path()


def poly(ctx, pts):
    ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    ctx.close_path()


def tube(ctx, pts, w, col, lw=LW):
    """Kalın yuvarlak uçlu uzuv (kol/bacak): önce kontur, sonra renk."""
    for width, c in ((w + 2 * lw, OUT), (w, col)):
        ctx.move_to(*pts[0])
        for p in pts[1:]:
            ctx.line_to(*p)
        ctx.set_source_rgb(*c); ctx.set_line_width(width); ctx.stroke()


def line(ctx, p0, p1, col, w):
    ctx.move_to(*p0); ctx.line_to(*p1); ctx.set_source_rgb(*col); ctx.set_line_width(w); ctx.stroke()


def lerp(a, b, k):
    return a + (b - a) * k


def ease(u):
    u = min(1.0, max(0.0, u)); return u * u * (3 - 2 * u)


# ---------------------------------------------------------------- arka plan
def camp_bg(ctx, t, zoom=1.0, cx=540, cy=540):
    ctx.save()
    ctx.translate(cx, cy); ctx.scale(zoom, zoom); ctx.translate(-540, -540)
    g = cairo.LinearGradient(0, -400, 0, 460); g.add_color_stop_rgb(0, *SKY0); g.add_color_stop_rgb(1, *SKY1)
    ctx.rectangle(-600, -600, 2400, 1100); ctx.set_source(g); ctx.fill()
    ctx.set_source_rgba(1, 0.97, 0.85, 0.9); ell(ctx, 820, 150, 70, 70); ctx.fill()                   # güneş
    for x, w in ((150, 240), (600, 300)):                                                               # bulutlar
        ctx.set_source_rgb(1, 1, 1)
        for dx, r in ((-w * 0.3, 34), (0, 48), (w * 0.3, 36)):
            ell(ctx, x + dx + 8 * math.sin(t * 0.3), 120 + (48 - r) * 0.5, r * 1.6, r); ctx.fill()
    ctx.set_source_rgb(*hx('9cc59d'))                                                                   # uzak tepeler
    ctx.move_to(-600, 420); ctx.curve_to(100, 300, 400, 330, 600, 380); ctx.curve_to(800, 330, 1100, 300, 1700, 400)
    ctx.line_to(1700, 600); ctx.line_to(-600, 600); ctx.close_path(); ctx.fill()
    rng = np.random.default_rng(3)
    for i in range(16):                                                                                 # ağaç sırası
        x = -200 + i * 100 + rng.uniform(-20, 20); y = 410 + rng.uniform(-15, 15); r = rng.uniform(60, 90)
        ctx.rectangle(x - 9, y, 18, 70); ctx.set_source_rgb(*BARK); ctx.fill()
        ell(ctx, x, y - r * 0.4, r * 0.8, r); fs(ctx, TREED if i % 2 else TREE, 5)
        ell(ctx, x - r * 0.25, y - r * 0.75, r * 0.35, r * 0.3); ctx.set_source_rgb(*TREEL); ctx.fill()
    ctx.rectangle(-600, 470, 2400, 1200); ctx.set_source_rgb(*GROUND); ctx.fill()                       # toprak
    ctx.move_to(-600, 470); ctx.line_to(1700, 470); ctx.set_source_rgb(*GROUNDD); ctx.set_line_width(6); ctx.stroke()
    rng = np.random.default_rng(9)
    for _ in range(40):                                                                                 # çakıl, ot
        x, y = rng.uniform(-100, 1180), rng.uniform(500, 1080)
        if rng.random() < 0.6:
            ell(ctx, x, y, rng.uniform(5, 10), rng.uniform(3, 6)); ctx.set_source_rgb(*GROUNDD); ctx.fill()
        else:
            for k in (-1, 0, 1):
                line(ctx, (x, y), (x + k * 8, y - 18 - abs(k) * -4), TREE, 4)
    # çadır
    poly(ctx, [(700, 610), (870, 290), (1060, 610)]); fs(ctx, TENT)
    poly(ctx, [(870, 290), (1060, 610), (960, 610)]); fs(ctx, TENTD, 0)
    poly(ctx, [(845, 610), (870, 420), (895, 610)]); fs(ctx, hx('163f37'), 5)
    line(ctx, (870, 290), (870, 255), BARKD, 6)
    line(ctx, (700, 610), (640, 650), hx('e8e0cc'), 3); line(ctx, (1060, 610), (1110, 650), hx('e8e0cc'), 3)
    ctx.restore()


def campfire(ctx, t, x=120, y=860, k=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k)
    g = cairo.RadialGradient(0, -40, 10, 0, -40, 260)
    g.add_color_stop_rgba(0, 1, 0.7, 0.3, 0.45); g.add_color_stop_rgba(1, 1, 0.6, 0.2, 0)
    ctx.set_source(g); ell(ctx, 0, -40, 260, 200); ctx.fill()
    for i in range(7):                                                                                  # taşlar
        a = math.pi * (0.05 + i / 6 * 0.9)
        ell(ctx, math.cos(a) * 70, 12 + math.sin(a) * 6, 22, 14); fs(ctx, hx('8d8a86'), 5)
    for a in (-0.4, 0.4):
        ctx.save(); ctx.rotate(a); rrect(ctx, -60, -8, 120, 18, 9); fs(ctx, BARK, 5); ctx.restore()
    for j, (col, s) in enumerate(((hx('ff6b1a'), 1.0), (hx('ffa62b'), 0.72), (hx('ffe15c'), 0.42))):
        fl = 1 + 0.08 * math.sin(t * 13 + j * 2)
        h = 120 * s * fl; w = 50 * s
        ctx.move_to(-w, 0); ctx.curve_to(-w * 1.1, -h * 0.5, -w * 0.2 + 6 * math.sin(t * 9), -h * 0.7, 4 * math.sin(t * 11 + j), -h)
        ctx.curve_to(w * 0.3, -h * 0.6, w * 1.1, -h * 0.5, w, 0); ctx.close_path()
        fs(ctx, col, 5 if j == 0 else 0)
    for i in range(4):                                                                                  # kıvılcım
        ph = (t * 0.9 + i * 0.27) % 1
        ell(ctx, math.sin(i * 3 + ph * 6) * 30, -120 - ph * 150, 4, 4); ctx.set_source_rgba(1, 0.8, 0.3, 1 - ph); ctx.fill()
    ctx.restore()


# ---------------------------------------------------------------- nesneler
def tea_glass(ctx, x, y, k=1.0, t=0.0, steam=True):
    """İnce belli çay bardağı (tabaklı). (x, y) = tabak ortası."""
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k)
    ell(ctx, 0, 0, 34, 9); fs(ctx, WHITE, 4)
    ctx.move_to(-16, -4); ctx.curve_to(-14, -18, -7, -24, -8, -32); ctx.curve_to(-9, -44, -18, -52, -18, -62)
    ctx.line_to(18, -62); ctx.curve_to(18, -52, 9, -44, 8, -32); ctx.curve_to(7, -24, 14, -18, 16, -4); ctx.close_path()
    fs(ctx, hx('b8321a'), 4)
    ctx.rectangle(-17, -62, 34, 8); ctx.set_source_rgb(*hx('f4ece0')); ctx.fill()
    line(ctx, (-10, -50), (-6, -36), hx('ef8a5c'), 3)
    ell(ctx, 0, -62, 18, 4); ctx.set_source_rgb(*OUT); ctx.set_line_width(3); ctx.stroke()
    if steam:
        for j in (-1, 1):
            ctx.move_to(j * 6, -70)
            for q in range(1, 5):
                ctx.line_to(j * 6 + 6 * math.sin(t * 5 + q + j), -70 - q * 14)
            ctx.set_source_rgba(1, 1, 1, 0.85); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()


def tea_set(ctx, t, glass=True, x=TEAX + 20, y=GY + 20):
    rrect(ctx, x - 110, y - 95, 220, 120, 16); fs(ctx, hx('f2f2f4'))                                   # soğutucu
    rrect(ctx, x - 110, y - 95, 220, 34, 12); fs(ctx, hx('4f7fc4'))
    rrect(ctx, x - 30, y - 40, 60, 14, 6); fs(ctx, hx('3a3a44'), 4)
    tx, ty = x - 45, y - 95                                                                             # çaydanlık
    ell(ctx, tx, ty - 38, 44, 38); fs(ctx, hx('d23a2a'))
    ell(ctx, tx, ty - 92, 30, 24); fs(ctx, hx('e5533c'))
    ell(ctx, tx, ty - 118, 8, 6); fs(ctx, OUT, 0)
    ctx.move_to(tx + 38, ty - 40); ctx.line_to(tx + 72, ty - 70); ctx.set_source_rgb(*OUT); ctx.set_line_width(16); ctx.stroke()
    ctx.move_to(tx + 38, ty - 40); ctx.line_to(tx + 72, ty - 70); ctx.set_source_rgb(*hx('d23a2a')); ctx.set_line_width(8); ctx.stroke()
    ctx.arc(tx - 44, ty - 46, 22, math.pi * 0.5, math.pi * 1.5); ctx.set_source_rgb(*OUT); ctx.set_line_width(7); ctx.stroke()
    ell(ctx, tx - 14, ty - 50, 7, 7); ctx.set_source_rgb(1, 0.85, 0.8); ctx.fill()
    for j in range(2):
        ctx.move_to(tx + 72, ty - 76)
        for q in range(1, 5):
            ctx.line_to(tx + 72 + 7 * math.sin(t * 4 + q + j * 2), ty - 76 - q * 16)
        ctx.set_source_rgba(1, 1, 1, 0.8); ctx.set_line_width(4); ctx.stroke()
    if glass:
        tea_glass(ctx, x + 55, y - 98, 1.0, t)


def disc_top(ctx, x, y, k=1.0):
    """Kütük disk (oturak) — üstten eğik bakış. (x, y) = üst yüz ortası."""
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k)
    ell(ctx, 0, 24, 118, 34); fs(ctx, BARK)
    ctx.rectangle(-118, 0, 236, 24); ctx.set_source_rgb(*BARK); ctx.fill()
    for i in range(-110, 111, 22):
        line(ctx, (i, 4), (i + 3, 44 - abs(i) * 0.12), BARKD, 3)
    line(ctx, (-118, 0), (-118, 24), OUT, LW); line(ctx, (118, 0), (118, 24), OUT, LW)
    ell(ctx, 0, 0, 118, 34); fs(ctx, WOOD)
    for r in (24, 50, 78, 100):
        ell(ctx, 0, 0, r, r * 0.29); ctx.set_source_rgb(*(WOODL if r % 4 else WOODD)); ctx.set_line_width(3); ctx.stroke()
    ctx.restore()


def stake(ctx, x, top, sharp=True, bottom=GY + 10, w=30):
    """Yere çakılı kazık; sharp=True ise ucu sivri."""
    tip = 46 if sharp else 0
    pts = [(x - w / 2, bottom), (x - w / 2, top + tip), (x, top), (x + w / 2, top + tip), (x + w / 2, bottom)] if sharp else \
          [(x - w / 2, bottom), (x - w / 2, top), (x + w / 2, top), (x + w / 2, bottom)]
    poly(ctx, pts); fs(ctx, BARK)
    if sharp:
        poly(ctx, [(x - w / 2, top + tip), (x, top), (x + w / 2, top + tip), (x + w / 2, top + tip + 10), (x - w / 2, top + tip + 10)]); fs(ctx, WOODL)
        line(ctx, (x, top + 8), (x - 4, top + tip), WOOD, 3)
    for yy in range(int(top + tip + 24), int(bottom - 10), 28):
        line(ctx, (x - 6, yy), (x - 2, yy + 12), BARKD, 3)
    ell(ctx, x, bottom, w * 1.2, 8); ctx.set_source_rgba(0, 0, 0, 0.18); ctx.fill()


def shadow(ctx, x, y, rx, ry=16):
    ell(ctx, x, y, rx, ry); ctx.set_source_rgba(0.3, 0.15, 0.05, 0.22); ctx.fill()


# ---------------------------------------------------------------- kampçı (önden)
def man(ctx, x, yb, t, k=1.0, sit=0.0, bend=0.0, arm_r='down', arm_l='down', face='smug', talk=False, tea=False,
        reach=None, hide_face=False):
    """(x, yb) = ayak ortası. Döner: kalça y (dünya px)."""
    ctx.save(); ctx.translate(x, yb); ctx.scale(k, k)
    hip = -300 + 130 * sit + 40 * bend
    for sx in (-1, 1):                                                                                  # bacaklar
        hipj = (sx * 38, hip)
        knee = (sx * lerp(44, 100, sit) + sx * 14 * bend, hip + lerp(150, 25, sit) - 20 * bend)
        foot = (sx * lerp(46, 78, sit), -22)
        tube(ctx, [hipj, knee], 44, SKIN); tube(ctx, [knee, foot], 40, SKIN)
        ell(ctx, knee[0] + sx * 2, knee[1], 14, 10); ctx.set_source_rgb(*SKIND); ctx.fill()
        tube(ctx, [(foot[0], foot[1] - 34), (foot[0], foot[1] - 6)], 42, SOCK, 5)
        rrect(ctx, foot[0] - 30 + sx * 6, -36, 60, 38, 14); fs(ctx, BOOT)
        line(ctx, (foot[0] - 22 + sx * 6, -6), (foot[0] + 26 + sx * 6, -6), hx('3d2618'), 6)
        thigh_end = (lerp(hipj[0], knee[0], 0.5), lerp(hipj[1], knee[1], 0.5))                         # şort paçası
        tube(ctx, [hipj, thigh_end], 64, SHORTS)
    rrect(ctx, -78, hip - 40, 156, 64, 22); fs(ctx, SHORTS)
    tl = 210 * (1 - 0.45 * bend)
    top = hip - tl
    # gövde
    ctx.move_to(-92, top + 22); ctx.curve_to(-96, top, -60, top - 6, 0, top - 6); ctx.curve_to(60, top - 6, 96, top, 92, top + 22)
    ctx.line_to(80, hip + 4); ctx.line_to(-80, hip + 4); ctx.close_path(); fs(ctx, SHIRT)
    rrect(ctx, -82, hip - 14, 164, 24, 8); fs(ctx, hx('6a4a2c'), 5)
    rrect(ctx, -12, hip - 16, 24, 28, 5); fs(ctx, hx('e3b64c'), 4)
    line(ctx, (0, top + 22), (0, hip - 16), SHIRTD, 4)
    for by in np.arange(top + 40, hip - 24, 34):
        ell(ctx, 6, by, 4.5, 4.5); ctx.set_source_rgb(*WHITE); ctx.fill()
    if bend < 0.6:
        for sx in (-1, 1):
            rrect(ctx, sx * 46 - 24, top + 44, 48, 44, 6); fs(ctx, SHIRTD, 4)
            line(ctx, (sx * 46 - 24, top + 58), (sx * 46 + 24, top + 58), OUT, 4)
    for sx in (-1, 1):
        poly(ctx, [(0, top + 30), (sx * 46, top - 4), (sx * 14, top - 6)]); fs(ctx, SHIRTL, 5)
    sh = top + 24
    head_y = top - lerp(92, 30, bend)
    # kollar (önce arkadaki sol)
    def hand_pos(side):
        mode = arm_r if side > 0 else arm_l
        if reach is not None and bend > 0:
            return (reach[side > 0][0], reach[side > 0][1]), None
        if mode == 'talk':
            return (side * 150, sh + 60 + 26 * math.sin(t * 9)), (side * 140, sh + 150)
        if mode == 'finger':
            return (side * 158, sh - 40), (side * 150, sh + 120)
        if mode == 'tea':
            return (side * 70, sh + 120), (side * 130, sh + 160)
        if mode == 'drink':
            return (side * 34, head_y + 60), (side * 130, sh + 110)
        if mode == 'knee' or (mode == 'down' and sit > 0.5):
            return (side * 92, hip + 6), (side * 120, sh + 110)
        if mode == 'hip':
            return (side * 98, hip - 20), (side * 150, sh + 90)
        return (side * 112, hip + 40), (side * 118, sh + 120)
    for side in (-1, 1):
        hp, el = hand_pos(side)
        s0 = (side * 84, sh)
        if el is None:
            el = (lerp(s0[0], hp[0], 0.5) + side * 30, lerp(s0[1], hp[1], 0.5))
        tube(ctx, [s0, el], 50, SHIRT); tube(ctx, [el, hp], 38, SKIN)
        ell(ctx, lerp(s0[0], el[0], 0.8), lerp(s0[1], el[1], 0.8), 28, 18, math.atan2(el[1] - s0[1], el[0] - s0[0]) + math.pi / 2)
        fs(ctx, SHIRTD, 5)
        if tea and side > 0:
            tea_glass(ctx, hp[0], hp[1] + 22, 0.9, t, steam=(arm_r != 'drink'))
        ell(ctx, hp[0], hp[1], 24, 22); fs(ctx, SKIN)
        mode = arm_r if side > 0 else arm_l
        if mode == 'finger' and side > 0 and bend == 0:
            rrect(ctx, hp[0] - 7, hp[1] - 52, 14, 42, 7); fs(ctx, SKIN, 5)
    # boyun + kafa
    rrect(ctx, -26, head_y + 40, 52, sh - head_y - 30, 10); fs(ctx, SKIND, 5)
    for sx in (-1, 1):
        ell(ctx, sx * 76, head_y + 6, 16, 22); fs(ctx, SKIN, 5)
    ell(ctx, 0, head_y, 76, 86); fs(ctx, SKIN)
    face_on = bend < 0.5 and not hide_face
    # sakal
    ctx.move_to(-74, head_y + 4); ctx.curve_to(-72, head_y + 90, -30, head_y + 104, 0, head_y + 104)
    ctx.curve_to(30, head_y + 104, 72, head_y + 90, 74, head_y + 4); ctx.curve_to(50, head_y + 30, 30, head_y + 22, 0, head_y + 24)
    ctx.curve_to(-30, head_y + 22, -50, head_y + 30, -74, head_y + 4); ctx.close_path(); fs(ctx, BEARD)
    if face_on:
        for sx in (-1, 1):                                                                              # gözler
            ex, ey = sx * 30, head_y - 14
            if face == 'happy':
                ctx.arc(ex, ey + 6, 14, math.pi * 1.1, math.pi * 1.9); ctx.set_source_rgb(*OUT); ctx.set_line_width(6); ctx.stroke()
            else:
                ell(ctx, ex, ey, 17, 20 if face != 'smug' else 15); fs(ctx, WHITE, 5)
                ell(ctx, ex + 3, ey + 2, 8, 9); ctx.set_source_rgb(*OUT); ctx.fill()
                ell(ctx, ex + 5, ey - 2, 3, 3); ctx.set_source_rgb(1, 1, 1); ctx.fill()
                if face == 'smug':
                    ctx.rectangle(ex - 20, ey - 22, 40, 12); ctx.set_source_rgb(*SKIN); ctx.fill()
                    line(ctx, (ex - 18, ey - 10), (ex + 18, ey - 10), OUT, 5)
            by = head_y - 44 - (6 if face in ('talk', 'oops') else 0)
            line(ctx, (ex - 18, by + (4 if sx > 0 else 0)), (ex + 18, by + (0 if sx > 0 else 4)), BEARDD, 9)
        ctx.move_to(-4, head_y - 6); ctx.curve_to(10, head_y + 12, 8, head_y + 20, -6, head_y + 20)     # burun
        ctx.set_source_rgb(*SKIND); ctx.set_line_width(6); ctx.stroke()
        mo = talk and int(t * 9) % 2
        ctx.move_to(-34, head_y + 30); ctx.curve_to(-14, head_y + 22, 14, head_y + 22, 34, head_y + 30)  # bıyık
        ctx.curve_to(18, head_y + 40, -18, head_y + 40, -34, head_y + 30); fs(ctx, BEARDD, 4)
        if mo:
            ell(ctx, 0, head_y + 54, 16, 12); fs(ctx, hx('7a2a24'), 5)
        elif face in ('smug', 'happy'):
            ctx.arc(0, head_y + 40, 18, math.pi * 0.15, math.pi * 0.85); ctx.set_source_rgb(*OUT); ctx.set_line_width(5); ctx.stroke()
        else:
            line(ctx, (-12, head_y + 52), (12, head_y + 52), OUT, 5)
    # şapka
    bry = lerp(26, 60, ease(bend * 1.4))
    hy0 = head_y - 58 + 30 * bend
    ell(ctx, 0, hy0, 150, bry); fs(ctx, HAT)
    ell(ctx, 0, hy0 + bry * 0.25, 140, bry * 0.65); ctx.set_source_rgba(*HATD, 0.35); ctx.fill()
    if bend < 0.5:
        ctx.move_to(-80, hy0); ctx.curve_to(-82, hy0 - 90, 82, hy0 - 90, 80, hy0); ctx.close_path(); fs(ctx, HAT)
        ctx.move_to(-82, hy0 - 6); ctx.curve_to(-40, hy0 + 4, 40, hy0 + 4, 82, hy0 - 6); ctx.line_to(80, hy0 - 26)
        ctx.curve_to(40, hy0 - 16, -40, hy0 - 16, -80, hy0 - 26); ctx.close_path(); fs(ctx, HATD, 5)
        line(ctx, (-14, hy0 - 70), (10, hy0 - 60), HATD, 6)
        ctx.arc(-34, hy0 - 44, 16, math.pi * 1.1, math.pi * 1.6); ctx.set_source_rgb(*HATL); ctx.set_line_width(6); ctx.stroke()
    else:
        ell(ctx, 0, hy0 - 6, 84, 62 * bend); fs(ctx, HATD)
        ell(ctx, 0, hy0 - 10, 72, 50 * bend); fs(ctx, HAT, 5)
        line(ctx, (-24, hy0 - 10), (24, hy0 - 10), HATD, 6)
    ctx.restore()
    return yb + hip * k


# ---------------------------------------------------------------- yakın planlar
def blur_bg(ctx, t, zoom, cx, cy, sigma=10):
    s2, c2 = new_ctx(); camp_bg(c2, t, zoom, cx, cy)
    arr = cv2.GaussianBlur(to_np(s2), (0, 0), sigma); from_np(ctx, arr)


def sharpen_close(ctx, t):
    blur_bg(ctx, t, 2.2, 300, 700)
    sp = ease((t - 0.1) / 1.45)
    A = -0.36; ax, ay = math.cos(A), math.sin(A); nx, ny = -ay, ax
    O = (-120, 880)
    P = lambda s, w: (O[0] + s * ax + w * nx, O[1] + s * ay + w * ny)
    w0 = 44
    Lc = 760 + (1 - sp) * 120; Le = 900 + 70 * sp; wt = w0 * (1 - sp) + 2
    poly(ctx, [P(-50, -w0), P(Lc + 6, -w0), P(Lc + 6, w0), P(-50, w0)]); fs(ctx, BARK)                   # kabuklu gövde
    for s in range(-20, int(Lc) - 20, 54):
        line(ctx, P(s, -w0 * 0.5), P(s + 34, -w0 * 0.4), BARKD, 5); line(ctx, P(s + 24, w0 * 0.3), P(s + 54, w0 * 0.45), BARKD, 5)
    line(ctx, P(-50, -w0 + 10), P(Lc, -w0 + 10), hx('8c6440'), 6)
    poly(ctx, [P(Lc, -w0), P(Le, -wt), P(Le, wt), P(Lc, w0)]); fs(ctx, WOODL)                             # oyulmuş uç
    poly(ctx, [P(Lc, 2), P(Le, 0), P(Le, wt), P(Lc, w0)]); fs(ctx, WOOD, 0)
    for f in (-0.55, 0.45):
        line(ctx, P(Lc + 16, w0 * f), P(Le - 6, wt * f), hx('d79c5e'), 3)
    poly(ctx, [P(Lc, -w0), P(Le, -wt), P(Le, wt), P(Lc, w0)]); ctx.set_source_rgb(*OUT); ctx.set_line_width(LW); ctx.stroke()
    zig = [P(Lc + (12 if i % 2 else 0), -w0 + i * w0 / 3) for i in range(7)]
    ctx.move_to(*zig[0]); [ctx.line_to(*p) for p in zig[1:]]; ctx.set_source_rgb(*BARKD); ctx.set_line_width(5); ctx.stroke()
    if wt > 12:
        ell(ctx, *P(Le, 0), 10, wt, A); fs(ctx, hx('d9a46a'), 5)
    # sol el kazığı tutar
    hx0, hy0 = P(170, 0)
    tube(ctx, [(hx0 - 160, hy0 + 260), (hx0 - 20, hy0 + 40)], 92, SHIRT)
    ell(ctx, hx0, hy0, 74, 64, A); fs(ctx, SKIN)
    for i in range(4):
        a0, a1 = P(130 + i * 28, -50), P(130 + i * 28, 48)
        line(ctx, a0, a1, SKIND, 5)
    ell(ctx, *P(232, -44), 34, 20, A + 0.5); fs(ctx, SKIN, 5)
    # çakı + sağ el
    ph = ((t - 0.1) % 0.26) / 0.26 if 0.1 <= t < STROKES[-1] + 0.26 else 0.95
    if ph < 0.6:
        sb, lift = Lc - 60 + (Le - Lc + 30) * (ph / 0.6), 0
    else:
        q = (ph - 0.6) / 0.4; sb, lift = Le - 30 - (Le - Lc + 30) * q, 30 * math.sin(q * math.pi)
    wb = -w0 - 6 - lift
    poly(ctx, [P(sb - 80, wb), P(sb + 50, wb - 4), P(sb + 74, wb - 22), P(sb - 80, wb - 26)]); fs(ctx, hx('c9ced6'))
    line(ctx, P(sb - 70, wb - 8), P(sb + 46, wb - 10), hx('f4f6fa'), 4)
    poly(ctx, [P(sb - 190, wb + 2), P(sb - 80, wb), P(sb - 80, wb - 28), P(sb - 190, wb - 30)]); fs(ctx, hx('c0392b'))
    ell(ctx, *P(sb - 110, wb - 14), 6, 6); fs(ctx, WHITE, 3)
    hpx, hpy = P(sb - 140, wb - 16)
    tube(ctx, [(hpx - 60, hpy - 420), (hpx - 10, hpy - 30)], 92, SHIRT)
    ell(ctx, hpx, hpy, 58, 48, A); fs(ctx, SKIN)
    for i in range(3):
        line(ctx, P(sb - 170 + i * 26, wb + 8), P(sb - 170 + i * 26, wb + 36), SKIND, 5)
    # talaşlar
    for i, s0 in enumerate(STROKES):
        age = t - (s0 + 0.16)
        if 0 <= age < 0.9:
            bx, by = P(Le - 40, -60)
            for j in range(2):
                x = bx + (90 + 40 * j + i * 12) * age; y = by - (220 - 60 * j) * age + 460 * age * age
                ctx.save(); ctx.translate(x, y); ctx.rotate(age * 12 + i + j * 1.5)
                ctx.arc(0, 0, 18, 0.3, 5.2); ctx.set_source_rgb(*OUT); ctx.set_line_width(13); ctx.stroke()
                ctx.arc(0, 0, 18, 0.3, 5.2); ctx.set_source_rgb(*WOODL); ctx.set_line_width(7); ctx.stroke()
                ctx.restore()
    if t > SH - 0.4:                                                                                    # parıltı
        g = (t - (SH - 0.4)) / 0.4; r = 70 * math.sin(min(1.0, g) * math.pi) + 10
        tx, ty = P(Le, 0)
        ctx.save(); ctx.translate(tx, ty)
        ctx.move_to(0, -r); ctx.curve_to(6, -6, 6, -6, r, 0); ctx.curve_to(6, 6, 6, 6, 0, r); ctx.curve_to(-6, 6, -6, 6, -r, 0)
        ctx.curve_to(-6, -6, -6, -6, 0, -r); ctx.set_source_rgb(1, 1, 1); ctx.fill(); ctx.restore()


def hammer_close(ctx, t, u):
    blur_bg(ctx, t, 2.0, 480, 820, 8)
    disc_top(ctx, 540, 700, 3.4)
    peg = 30 * (1 - min(1.0, u / 0.6))
    ell(ctx, 540, 700 - peg, 46, 16); fs(ctx, WOODD)
    rrect(ctx, 494, 700 - peg - 4, 92, peg + 4, 6) if peg > 2 else None
    if peg > 2:
        fs(ctx, BARK, 5); ell(ctx, 540, 700 - peg - 4, 46, 16); fs(ctx, WOODD)
    sw = abs(math.sin(u * 9)); ang = -0.5 + 1.25 * sw
    px, py = 860, 520
    ctx.save(); ctx.translate(px, py); ctx.rotate(ang)
    rrect(ctx, -300, -16, 300, 32, 14); fs(ctx, hx('a0703f'))
    rrect(ctx, -380, -95, 110, 190, 20); fs(ctx, hx('5d6470'))
    rrect(ctx, -370, -82, 22, 164, 8); ctx.set_source_rgb(*hx('8d96a3')); ctx.fill()
    ell(ctx, -20, 0, 74, 60); fs(ctx, SKIN)
    for i in range(4):
        line(ctx, (-70 + i * 28, -30), (-70 + i * 28, 30), SKIND, 5)
    ctx.restore()
    tube(ctx, [(px + 60, py + 20), (px + 400, py + 200)], 130, SHIRT)
    if sw < 0.18:                                                                                       # vuruş anı
        for a in range(8):
            an = a / 8 * 2 * math.pi
            line(ctx, (540 + math.cos(an) * 90, 690 + math.sin(an) * 40), (540 + math.cos(an) * 170, 690 + math.sin(an) * 70), WHITE, 9)


def show_close(ctx, t):
    camp_bg(ctx, t, 1.5, 540, 700)
    campfire(ctx, t, -60, 1000, 1.4)
    man(ctx, 680, 1620, t, 1.75, arm_r='hip', arm_l='talk', face='smug', talk=True)
    stake(ctx, 270, 860, sharp=False, bottom=1200, w=64)
    disc_top(ctx, 270, 840, 1.45)


def tea_close(ctx, t, p):
    blur_bg(ctx, t, 2.4, 700, 820, 6)
    ctx.save(); ctx.translate(540, 560); ctx.scale(2.6, 2.6); ctx.translate(-(TEAX + 20), -(GY - 60))
    tea_set(ctx, t, glass=p < 0.6)
    gx, gy = TEAX + 75, GY - 78
    down = ease(p / 0.4); lift = ease((p - 0.6) / 0.4)
    hx_, hy_ = gx + 4 + (1 - down) * 40, gy - 50 - (1 - down) * 110 - lift * 90
    tube(ctx, [(hx_ + 70, hy_ - 220), (hx_ + 14, hy_ - 14)], 40, SHIRT, 4)
    if p >= 0.6:
        tea_glass(ctx, hx_ - 4, hy_ + 48, 1.0, t)
    ell(ctx, hx_, hy_ + 10, 22, 18); fs(ctx, SKIN, 4)
    grip = p >= 0.45
    for i in range(3):
        y = hy_ + 6 + i * 9
        ctx.move_to(hx_ - 4, y); ctx.line_to(hx_ - (24 if grip else 14), y + (2 if grip else 8))
        ctx.set_source_rgb(*OUT); ctx.set_line_width(11); ctx.stroke()
        ctx.move_to(hx_ - 4, y); ctx.line_to(hx_ - (24 if grip else 14), y + (2 if grip else 8))
        ctx.set_source_rgb(*SKIN); ctx.set_line_width(6); ctx.stroke()
    if 0.45 <= p < 0.62:
        for a in range(6):
            an = a / 6 * 2 * math.pi
            line(ctx, (gx + math.cos(an) * 30, gy - 30 + math.sin(an) * 30), (gx + math.cos(an) * 46, gy - 30 + math.sin(an) * 46), WHITE, 4)
    ctx.restore()


# ---------------------------------------------------------------- geniş plan
def wide(ctx, t, u):
    ctx.save(); ctx.translate(540, 540); ctx.scale(1.15, 1.15); ctx.translate(-530, -575)   # hafif yakın kamera
    _wide(ctx, t, u)
    ctx.restore()


def _wide(ctx, t, u):
    camp_bg(ctx, t); campfire(ctx, t)
    if u < RISE:                                                                                        # oturakta oturuyor
        stake(ctx, STX, STAKE_TOP, sharp=True); disc_top(ctx, STX, STAKE_TOP)
        shadow(ctx, STX, GY, 150)
        man(ctx, STX, GY, t, sit=1.0, arm_r='finger' if u >= 5.6 else 'talk', arm_l='knee', face='smug', talk=True)
        tea_set(ctx, t)
        return
    if u < R1:                                                                                          # kalkar, disk düşer
        v = u - RISE
        stake(ctx, STX, STAKE_TOP, sharp=True)
        if v < 0.4:
            disc_top(ctx, STX, STAKE_TOP)
        else:
            f = ease((v - 0.4) / 0.35)
            ctx.save(); ctx.translate(lerp(STX, STX - 200, f), lerp(STAKE_TOP, GY - 10, f)); ctx.rotate(-0.6 * math.sin(f * math.pi))
            disc_top(ctx, 0, 0, 1.0); ctx.restore()
        mx = STX + max(0, v - 0.3) * 120
        shadow(ctx, mx, GY, 120)
        man(ctx, mx, GY, t, sit=max(0.0, 1 - v / 0.3), face='smug')
        tea_set(ctx, t)
        return
    if u < DRINK:                                                                                       # çaya gider, eğilir, alır
        v = u - BEND
        stake(ctx, STX, STAKE_TOP, sharp=True); disc_top(ctx, STX - 200, GY - 10)
        x = lerp(STX + 156, TEAX, ease(v / 0.4))
        bb = 0.0 if v < 0.4 else (ease((v - 0.4) / 0.3) if v < 0.7 else max(0.0, 1 - (v - 1.15) / 0.3))
        got = v >= 1.15
        shadow(ctx, x, GY, 120)
        reach = {True: (60, -60), False: (-70, -60)}
        man(ctx, x, GY - (abs(math.sin(v * 14)) * 8 if v < 0.4 else 0), t, sit=0.18 * bb, bend=bb,
            arm_r='tea' if got else 'down', tea=got, reach=reach)
        tea_set(ctx, t, glass=not got)
        return
    v = u - DRINK                                                                                       # geri gelir, çıplak kazığa oturur
    stake(ctx, STX, STAKE_TOP, sharp=True); disc_top(ctx, STX - 200, GY - 10)
    x = lerp(TEAX, STX, ease(v / 0.5))
    low = 0.0 if v < 1.7 else min(0.62, (v - 1.7) * 0.9)
    shadow(ctx, x, GY, 120)
    hip = man(ctx, x, GY, t, sit=low, arm_r='drink' if 1.0 < v < 1.6 else 'tea', arm_l='down', tea=True,
              face='happy' if 1.0 < v < 1.7 else 'smug', talk=0.6 < v < 1.0)
    if abs(x - STX) < 4:                                                                                # kazık önden görünür
        ctx.save(); ctx.rectangle(0, hip + 10, S, S); ctx.clip(); stake(ctx, STX, STAKE_TOP, sharp=True); ctx.restore()
    tea_set(ctx, t, glass=False)


# ---------------------------------------------------------------- siyah-beyaz tepki yüzleri (özgün)
def face_base(ctx, cx, cy, r, skin, hair=None):
    for sx in (-1, 1):
        ell(ctx, cx + sx * r * 0.98, cy + r * 0.1, r * 0.2, r * 0.28); fs(ctx, skin, 8)
    ell(ctx, cx, cy, r, r * 1.12); fs(ctx, skin, 9)


def big_eye(ctx, x, y, rx, ry, look=(0, 0), lid=0.0):
    ell(ctx, x, y, rx, ry); fs(ctx, WHITE, 8)
    ell(ctx, x + look[0] * rx * 0.45, y + look[1] * ry * 0.4, rx * 0.36, ry * 0.36); ctx.set_source_rgb(*OUT); ctx.fill()
    ell(ctx, x + look[0] * rx * 0.45 + rx * 0.12, y + look[1] * ry * 0.4 - ry * 0.12, rx * 0.1, ry * 0.1); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    if lid > 0:
        ctx.save(); ell(ctx, x, y, rx, ry); ctx.clip()
        ctx.rectangle(x - rx, y - ry, 2 * rx, 2 * ry * lid); ctx.set_source_rgb(*hx('c08a66')); ctx.fill(); ctx.restore()
        line(ctx, (x - rx, y - ry + 2 * ry * lid), (x + rx, y - ry + 2 * ry * lid), OUT, 8)


def stare_neighbor(ctx, t, u):
    """Çadırdan bakan komşu kampçı: gözler fal taşı."""
    ctx.set_source_rgb(*TENTD); ctx.paint()
    poly(ctx, [(-100, 1100), (540, -200), (1180, 1100)]); fs(ctx, hx('163f37'), 0)
    face_base(ctx, 540, 600, 300, hx('e9b48c'))
    ctx.move_to(250, 480); ctx.curve_to(260, 220, 820, 220, 830, 480); ctx.curve_to(700, 380, 380, 380, 250, 480); fs(ctx, hx('3b2a20'), 9)
    big_eye(ctx, 430, 580, 78, 92, (0.2, 0)); big_eye(ctx, 650, 580, 78, 92, (0.2, 0))
    for sx in (-1, 1):
        line(ctx, (540 + sx * 40, 450), (540 + sx * 160, 430), OUT, 18)
    ell(ctx, 540, 820, 50, 22); fs(ctx, hx('6b2a24'), 8)


def stare_ranger(ctx, t, u):
    """Orman bekçisi: yan bakış, şapka."""
    ctx.set_source_rgb(*hx('5c7d4a')); ctx.paint()
    face_base(ctx, 540, 640, 290, hx('d9a07a'))
    ell(ctx, 540, 400, 470, 80); fs(ctx, hx('7a6a3e'), 9)
    ctx.move_to(330, 400); ctx.curve_to(330, 130, 750, 130, 750, 400); ctx.close_path(); fs(ctx, hx('8d7c4a'), 9)
    rrect(ctx, 330, 340, 420, 50, 10); fs(ctx, hx('4a3f24'), 9)
    big_eye(ctx, 430, 610, 70, 46, (0.85, 0), 0.35); big_eye(ctx, 650, 610, 70, 46, (0.85, 0), 0.35)
    line(ctx, (360, 540), (500, 560), OUT, 18); line(ctx, (580, 560), (720, 540), OUT, 18)
    ctx.move_to(420, 830); ctx.curve_to(500, 810, 600, 850, 660, 820); ctx.set_source_rgb(*OUT); ctx.set_line_width(12); ctx.stroke()
    ctx.move_to(380, 760); ctx.curve_to(460, 730, 620, 730, 700, 760); ctx.curve_to(620, 790, 460, 790, 380, 760); fs(ctx, hx('5a4030'), 8)


def stare_woman(ctx, t, u):
    """Kafa lambalı kampçı kız: şüpheli yan bakış."""
    ctx.set_source_rgb(*hx('2e3a4a')); ctx.paint()
    ell(ctx, 540, 700, 380, 470); fs(ctx, hx('5a3420'), 9)
    face_base(ctx, 540, 640, 270, hx('f0c09a'))
    ctx.move_to(270, 560); ctx.curve_to(290, 280, 800, 280, 810, 560); ctx.curve_to(650, 420, 420, 450, 270, 560); fs(ctx, hx('5a3420'), 9)
    rrect(ctx, 260, 400, 560, 50, 22); fs(ctx, hx('d84a3a'), 8)
    ell(ctx, 540, 425, 56, 46); fs(ctx, hx('f4f4f4'), 8)
    big_eye(ctx, 440, 620, 62, 50, (-0.85, 0.1), 0.25); big_eye(ctx, 640, 620, 62, 50, (-0.85, 0.1), 0.25)
    line(ctx, (380, 545), (500, 560), OUT, 15); line(ctx, (580, 545), (700, 530), OUT, 15)
    ctx.move_to(470, 820); ctx.curve_to(520, 800, 580, 800, 620, 810); ctx.set_source_rgb(*OUT); ctx.set_line_width(12); ctx.stroke()


def scream_raccoon(ctx, t, u):
    """Çığlık atan rakun (kamp hayvanı)."""
    ctx.set_source_rgb(*hx('3a3226')); ctx.paint()
    for sx in (-1, 1):
        poly(ctx, [(540 + sx * 170, 380), (540 + sx * 330, 160), (540 + sx * 340, 420)]); fs(ctx, hx('8a8a86'), 9)
    ell(ctx, 540, 600, 360, 300); fs(ctx, hx('a3a29d'), 9)
    ctx.move_to(200, 560); ctx.curve_to(300, 440, 780, 440, 880, 560); ctx.curve_to(780, 680, 300, 680, 200, 560); fs(ctx, hx('2b2724'), 9)
    big_eye(ctx, 410, 560, 70, 76, (0, 0)); big_eye(ctx, 670, 560, 70, 76, (0, 0))
    ell(ctx, 540, 700, 60, 40); fs(ctx, hx('1e1a18'), 8)
    op = 120 + 20 * math.sin(u * 40)
    ell(ctx, 540, 820, 120, op); fs(ctx, hx('5e1e1e'), 9)
    ell(ctx, 540, 820 + op * 0.55, 70, op * 0.35); ctx.set_source_rgb(*hx('d06070')); ctx.fill()
    for sx in (-1, 1):
        poly(ctx, [(540 + sx * 60, 820 - op + 6), (540 + sx * 40, 820 - op + 50), (540 + sx * 20, 820 - op + 4)]); fs(ctx, WHITE, 5)


def bw_grade(arr, t, u, seed=0, zoom0=1.0, zoom1=1.12, shake=6):
    z = lerp(zoom0, zoom1, min(1.0, u / 1.0))
    M = cv2.getRotationMatrix2D((540, 560), 0, z)
    rng = np.random.default_rng(int(t * 30) + seed)
    M[:, 2] += rng.uniform(-shake, shake, 2)
    arr = cv2.warpAffine(arr, M, (S, S), borderMode=cv2.BORDER_REFLECT)
    g = cv2.cvtColor(arr, cv2.COLOR_RGB2GRAY).astype(np.float32)
    g = (g - 128) * 1.45 + 120
    yy, xx = np.mgrid[0:S, 0:S]
    v = 1 - 0.8 * np.clip(((xx - 540) / 620) ** 2 + ((yy - 560) / 620) ** 2, 0, 1)
    g = g * v + rng.normal(0, 14, g.shape)
    return np.repeat(np.clip(g, 0, 255).astype(np.uint8)[:, :, None], 3, 2)


STARES = [(R1, R2, stare_neighbor), (R2, BEND, stare_ranger), (R3, DRINK, stare_woman), (R4, LOOP, scream_raccoon)]


def scene(t):
    surf, ctx = new_ctx()
    u = t - SH
    for a, b, fn in STARES:
        if a <= u < b:
            fn(ctx, t, u - a)
            return bw_grade(to_np(surf), t, u - a, seed=int(a * 10)), True
    if t < SH:
        sharpen_close(ctx, t)
    elif u < SHOW:
        hammer_close(ctx, t, u)
    elif u < SIT:
        show_close(ctx, t)
    elif BEND + 0.7 <= u < BEND + 1.15:
        tea_close(ctx, t, (u - BEND - 0.7) / 0.45)
    else:
        wide(ctx, t, u)
    return to_np(surf), False


def frame_at(t):
    win, stare = scene(t)
    fr = np.zeros((1920, 1080, 3), np.uint8); fr[WY0:WY1] = win
    im = Image.fromarray(fr); d = ImageDraw.Draw(im)
    d.text((34, WY0 - 96), TOP, font=N.F_TOP, fill=(255, 255, 255))
    im.paste(N.SKULL, (34 + int(N.F_TOP.getlength(TOP)) + 14, WY0 - 92), N.SKULL)
    if not stare:
        for a, b, txt in SUBS:
            if a <= t < b:
                w = N.F_SUB.getlength(txt)
                d.text((540 - w / 2, WY1 - 130), txt, font=N.F_SUB, fill=(255, 255, 255), stroke_width=4, stroke_fill=(0, 0, 0))
    return np.array(im)
