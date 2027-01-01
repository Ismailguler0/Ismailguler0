# Meme #2 "Annemin Misafir Bardakları" — Kerem (karakter 4). 12 sn, 30 fps, sözsüz, döngülü.
# Şarkı (kullanıcı ekler): Djo – End of Beginning, ≈160 BPM → 1 vuruş 0.375 sn, 1 ölçü 1.5 sn.
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, '/home/user/esik-araclar/karakter')
from kar import OUT, _expand
import kerem as K
import esya as E

W, H, FPS, DUR = 1080, 1920, 30, 12.0
KG = True                      # Karagöz perdesi görsel dili (False = sinematik oda)
K.KG = E.KG = KG
COVER = False; COVER_T = 0.55

def clamp(x, a=0, b=1): return max(a, min(b, x))
def ss(a, b, t):
    x = clamp((t - a) / (b - a)); return x * x * (3 - 2 * x)
def lerp(a, b, x): return a + (b - a) * x
def lerp2(p, q, x): return (lerp(p[0], q[0], x), lerp(p[1], q[1], x))
def o(sw=6): return E.o(sw)

SHOTS = [(0.0, 'M'), (1.5, 'N'), (3.0, 'J'), (4.5, 'D'), (6.0, 'D2'), (7.5, 'T'), (9.0, 'R'), (9.75, 'C'), (10.5, 'W')]
def shot(t):
    cur = SHOTS[0]
    for s in SHOTS:
        if t >= s[0]: cur = s
    return cur

CY = 1136                       # görünür resim alanı 470..1802 (alt film bandı 118 px)
def cam(z, fx, fy):
    return (z, fx, fy)
def cam_tr(c):
    z, fx, fy = c
    return f'translate(540 {CY}) scale({z:.4f}) translate({-fx:.1f} {-fy:.1f})'

def keys(t, ks):
    """[(t, ifade_sözlüğü)...] arasında yumuşak geçiş."""
    if t <= ks[0][0]: return ks[0][1]
    for (a, ea), (b, eb) in zip(ks, ks[1:]):
        if t <= b: return K.mix(ea, eb, ss(a, b, t))
    return ks[-1][1]

# ------------------------------------------------------------------ SALON
BX, BY, BS = 560, 520, .88          # büfe yerleşimi
SOFA_SEAT = 1380
def kg_ground(y0=1585, h=95):
    """Perdenin altında sahne zemini: kilim desenli deri şerit."""
    s = f'<rect x="-900" y="{y0}" width="2900" height="{h}" fill="#A8402F" {o(6)}/>'
    s += f'<rect x="-900" y="{y0+12}" width="2900" height="{h-24}" fill="none" stroke="#E8B83E" stroke-width="6"/>'
    for k in range(-8, 18):
        cx = k * 110 + 20; cy = y0 + h / 2
        s += f'<path d="M{cx},{cy-26} L{cx+34},{cy} L{cx},{cy+26} L{cx-34},{cy} Z" fill="#5E1E18" stroke="#E8B83E" stroke-width="4"/>'
        s += f'<circle cx="{cx}" cy="{cy}" r="7" fill="#FFFFFF"/><circle cx="{cx+55}" cy="{cy}" r="3.5" fill="#FFFFFF"/>'
    return s

def kg_nazar(nx=112, ny=800):
    s = f'<path d="M{nx},{ny-120} L{nx},{ny-62}" stroke="{OUT}" stroke-width="4"/><circle cx="{nx}" cy="{ny-124}" r="6" fill="{OUT}"/>'
    for r_, c in ((60, '#1F4FA8'), (42, '#FFFFFF'), (28, '#6FB7E8'), (14, '#1A1A1A')):
        s += f'<circle cx="{nx}" cy="{ny}" r="{r_}" fill="{c}" {o(5) if r_ == 60 else ""}/>'
    return s

def salon_bg(nazar=True):
    if KG: return kg_ground() + (kg_nazar() if nazar else '')
    s = '<rect x="-700" y="0" width="2500" height="1550" fill="#F6E6CF"/>'
    for r in range(11):
        for c in range(-7, 18):
            x = c * 120 + (60 if r % 2 else 0); y = 560 + r * 96
            s += f'<path d="M{x},{y-11} L{x+8},{y} L{x},{y+11} L{x-8},{y} Z" fill="#EBD2AE"/>'
    s += '<rect x="-700" y="1550" width="2500" height="900" fill="#C99A6B"/>'
    for k in range(-6, 20):
        s += f'<path d="M{k*110},1550 L{k*130-300},2400" stroke="#B88A5E" stroke-width="4"/>'
    s += f'<rect x="-700" y="1530" width="2500" height="26" fill="#E9D5B5" {o(5)}/>'
    # kilim
    s += f'<rect x="-160" y="1640" width="1400" height="520" rx="6" fill="#B8453A" {o(6)}/>'
    s += '<rect x="-130" y="1668" width="1340" height="464" fill="none" stroke="#E8B83E" stroke-width="10"/>'
    for k in range(-1, 12):
        cx = k * 120 + 20
        s += f'<path d="M{cx},1720 L{cx+44},1790 L{cx},1860 L{cx-44},1790 Z" fill="#7A2A2A" stroke="#E8B83E" stroke-width="5"/>'
        s += f'<path d="M{cx},1764 L{cx+16},1790 L{cx},1816 L{cx-16},1790 Z" fill="#F3E3C3"/>'
    # nazar boncuğu (koltuğun üstünde)
    if not nazar: return s
    nx, ny = 112, 800
    s += f'<path d="M{nx},{ny-120} L{nx},{ny-62}" stroke="{OUT}" stroke-width="4"/><circle cx="{nx}" cy="{ny-124}" r="6" fill="{OUT}"/>'
    for r_, c in ((60, '#1F4FA8'), (42, '#FFFFFF'), (28, '#6FB7E8'), (14, '#1A1A1A')):
        s += f'<circle cx="{nx}" cy="{ny}" r="{r_}" fill="{c}" {o(5) if r_ == 60 else ""}/>'
    s += f'<circle cx="{nx-5}" cy="{ny-6}" r="4" fill="#fff"/>'
    return s

def sofa():
    y = SOFA_SEAT
    if KG:
        return sofa_plain() + ''.join(f'<circle cx="{x}" cy="{y-262+0.00035*(x-290)**2:.1f}" r="3.2" fill="#FFFFFF"/>' for x in range(70, 520, 20))
    return sofa_plain()

def sofa_plain():
    y = SOFA_SEAT
    s = f'<rect x="10" y="{y-300}" width="560" height="330" rx="46" fill="#5F82B8" {o(7)}/>'
    s += f'<path d="M60,{y-250} Q290,{y-275} 520,{y-250}" fill="none" stroke="#7B9BCB" stroke-width="10" stroke-linecap="round"/>'
    s += E.lace_strip(150, 430, y - 306, drop=96, r=18)
    s += f'<rect x="30" y="{y-10}" width="520" height="90" rx="22" fill="#6E90C4" {o(7)}/>'
    s += f'<rect x="40" y="{y+70}" width="500" height="90" rx="10" fill="#4E6FA3" {o(7)}/>'
    for ax in (-20, 480):
        s += f'<rect x="{ax}" y="{y-160}" width="120" height="330" rx="40" fill="#5F82B8" {o(7)}/>'
        s += E.lace_strip(ax + 8, ax + 112, y - 166, drop=58, r=13)
    for fx in (60, 500):
        s += f'<rect x="{fx}" y="{y+160}" width="26" height="24" fill="#6B4425" {o(5)}/>'
    return s

def bufe_at(**kw):
    return f'<g transform="translate({BX} {BY}) scale({BS})">{E.bufe(**kw)}</g>'

def bufe_glass_pos(lx, shelf_y=690):
    return BX + lx * BS, BY + shelf_y * BS

# ------------------------------------------------------------------ MUTFAK
DOOR = (70, 700, 470, 1540)          # kapı boşluğu (salona açılır)
SHELF = (560, 1060, 340)             # raf x, y, genişlik
JAR = (730, 1060, 1.25)              # Kerem'in bardağı (raf üstünde)
def kitchen_far():
    if KG: return ''
    x0, y0, x1, y1 = DOOR
    s = f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="#E7D1AF"/>'
    s += f'<rect x="{x0}" y="1400" width="{x1-x0}" height="{y1-1400}" fill="#B98C60"/>'
    s += f'<g transform="translate(300 1040) scale(.30)">{E.bufe(note=False)}</g>'
    s += f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="#5A3A20" opacity=".10"/>'
    return s

def kitchen_wall(cal=None, jar='up', web=0, shelf=True, door=True):
    x0, y0, x1, y1 = DOOR
    if KG:
        s = ''
        if door:
            s += E.door_panel(x0, y0, x1 - x0, y1 - y0, .8)
            s += (f'<path fill="#C98A4E" {o(7)} fill-rule="evenodd" d="M{x0-34},{y0-34} L{x1+34},{y0-34} L{x1+34},{y1} L{x1},{y1} L{x1},{y0} '
                  f'L{x0},{y0} L{x0},{y1} L{x0-34},{y1} Z"/>')
            s += ''.join(f'<circle cx="{x0-17}" cy="{y}" r="3" fill="#FFFFFF"/><circle cx="{x1+17}" cy="{y}" r="3" fill="#FFFFFF"/>' for y in range(y0, y1, 40))
            s += ''.join(f'<circle cx="{x}" cy="{y0-17}" r="3" fill="#FFFFFF"/>' for x in range(x0 - 10, x1 + 20, 40))
        s += kg_ground(1540, 80)
        if cal: s += calendar(520, 590, cal)
        sx, sy, sw = SHELF
        if shelf: s += E.shelf(sx, sy, sw)
        jx, jy, js = JAR
        if jar == 'up': s += E.jar_glass(jx, jy, js)
        elif jar == 'down': s += E.jar_glass(jx, jy, js, upside=True, dust=1) + (cobweb(jx, jy, js) if web else '')
        return s
    s = (f'<path fill-rule="evenodd" fill="#DCEFE6" d="M-700,0 L1800,0 L1800,1540 L-700,1540 Z '
         f'M{x0},{y0} L{x0},{y1} L{x1},{y1} L{x1},{y0} Z"/>')
    # fayans bandı
    s += f'<path fill-rule="evenodd" fill="#FFFFFF" d="M{x1+34},1180 L1800,1180 L1800,1540 L{x1+34},1540 Z"/>'
    for gx in range(x1 + 34, 1800, 72):
        s += f'<path d="M{gx},1180 L{gx},1540" stroke="#C7DCD3" stroke-width="4"/>'
    for gy in range(1180, 1541, 72):
        s += f'<path d="M{x1+34},{gy} L1800,{gy}" stroke="#C7DCD3" stroke-width="4"/>'
    s += f'<path d="M-700,1180 L{x0-34},1180 M{x1+34},1180 L1800,1180" stroke="{OUT}" stroke-width="5"/>'
    s += f'<rect x="-700" y="1540" width="2500" height="900" fill="#EADCC2"/>'
    for gx in range(-700, 1800, 130):
        for gy in range(1540, 2400, 110):
            if ((gx // 130) + (gy // 110)) % 2 == 0:
                s += f'<rect x="{gx}" y="{gy}" width="130" height="110" fill="#DCCBAE"/>'
    s += f'<path d="M-700,1540 L1800,1540" {o(6)}/>'
    # kapı pervazı
    s += (f'<path fill="#C98A4E" {o(7)} fill-rule="evenodd" d="M{x0-34},{y0-34} L{x1+34},{y0-34} L{x1+34},{y1} L{x1},{y1} L{x1},{y0} '
          f'L{x0},{y0} L{x0},{y1} L{x0-34},{y1} Z"/>')
    # takvim
    if cal: s += calendar(520, 590, cal)
    # raf + bardak
    sx, sy, sw = SHELF
    if shelf: s += E.shelf(sx, sy, sw)
    jx, jy, js = JAR
    if jar == 'up': s += E.jar_glass(jx, jy, js)
    elif jar == 'down':
        s += E.jar_glass(jx, jy, js, upside=True, dust=1)
        if web > 0: s += cobweb(jx, jy, js)
    return s

def cobweb(jx, jy, js, a=1.0):
    if True:
        if True:
            s = ''
            s += (f'<g opacity="{a:.2f}" stroke="#9A958C" stroke-width="2.2" fill="none">'
                  f'<path d="M{jx+57*js},{jy-118*js} L{jx+125},{jy-200}"/><path d="M{jx+57*js},{jy-60*js} L{jx+150},{jy-150}"/>'
                  f'<path d="M{jx+57*js},{jy-10} L{jx+165},{jy-80}"/>'
                  f'<path d="M{jx+78},{jy-168} Q{jx+98},{jy-140} {jx+102},{jy-112} Q{jx+118},{jy-84} {jx+118},{jy-44}"/>'
                  f'<path d="M{jx+100},{jy-185} Q{jx+120},{jy-150} {jx+128},{jy-124} Q{jx+140},{jy-100} {jx+142},{jy-62}"/></g>')
    return s

def calendar(x, y, page):
    s = f'<path d="M{x+100},{y-40} L{x+40},{y+6} M{x+100},{y-40} L{x+160},{y+6}" stroke="{OUT}" stroke-width="4"/><circle cx="{x+100}" cy="{y-42}" r="7" fill="{OUT}"/>'
    s += f'<rect x="{x}" y="{y}" width="200" height="262" rx="10" fill="#8A5A34" {o(6)}/>'
    s += f'<rect x="{x+14}" y="{y+30}" width="172" height="218" rx="3" fill="#FFFFFF" {o(5)}/>'
    s += f'<rect x="{x+14}" y="{y+30}" width="172" height="44" fill="{"#C0392B" if page == "bayram" else "#3B3B3B"}" {o(5)}/>'
    for rx in (x + 58, x + 142):
        s += f'<circle cx="{rx}" cy="{y+30}" r="9" fill="#D8D8D8" {o(4)}/>'
    if page == 'bayram':
        s += (f'<path d="M{x+112},{y+98} A34,34 0 1 0 {x+112},{y+160} A27,27 0 1 1 {x+112},{y+98} Z" fill="#C0392B" stroke="{OUT}" stroke-width="3"/>'
              f'<text x="{x+100}" y="{y+224}" font-family="P" font-size="40" fill="#C0392B" text-anchor="middle" letter-spacing="1">BAYRAM</text>')
    else:
        s += f'<text x="{x+100}" y="{y+220}" font-family="P" font-size="130" fill="#3B3B3B" text-anchor="middle">1</text>'
    return s

# ------------------------------------------------------------------ yardımcılar
def kerem_g(x, y, k, body):
    return f'<g transform="{K.place(x, y, k)}">{body}</g>'

def tear_drop(x, y, r):
    return (f'<path fill="#8FD0F5" stroke="{OUT}" stroke-width="3.5" d="M{x:.1f},{y-r*1.7:.1f} Q{x+r:.1f},{y:.1f} {x:.1f},{y+r:.1f} '
            f'Q{x-r:.1f},{y:.1f} {x:.1f},{y-r*1.7:.1f} Z"/><circle fill="#fff" cx="{x-r*.3:.1f}" cy="{y-r*.15:.1f}" r="{r*.3:.1f}"/>')

def saucer_glass(cx, cy, s, tea=.86, ripple=None, sugar=2, spoon=True):
    """Tabak + yaldızlı bardak (Kerem'in kutu birimlerinde)."""
    return E.saucer(cx + 6 * s, cy + 4 * s, .72 * s, sugar=sugar) + E.tea_glass(cx, cy, s, tea=tea, ripple=ripple, spoon=spoon)

# ================================================================== SİNEMATİK ÇEKİMLER
# Her çekim bir sözlük döndürür: katmanlar (SVG, dünya koordinatı), kamera, ışıklar (dünya koordinatı).
WARM = (1.0, .74, .44); WARM2 = (1.0, .84, .62); DAY = (1.0, .93, .82); COOL = (.72, .84, 1.0); DAWN = (.62, .74, 1.0)
BUFE_C = (BX + 260 * BS, BY + 400 * BS)
def bufe_glints(t, k=1.0, big=1.0):
    g = []
    for i, (lx, sh) in enumerate([(78, 356), (176, 356), (452, 356), (84, 690), (186, 690), (300, 690), (420, 690)]):
        tw = .55 + .45 * max(0, math.sin(t * 3.1 + i * 1.9)) ** 4
        g.append((BX + (lx - 22) * BS, BY + (sh - 80) * BS, 5 * big, 1.1 * k * tw))
        g.append((BX + (lx + 24) * BS, BY + (sh - 8) * BS, 3.5 * big, .7 * k * tw))
    return g
def bufe_glow(k=1.0):
    return [(BUFE_C[0], BUFE_C[1] - 60, 190, 300, WARM, .10 * k), (BUFE_C[0], BY + 120 * BS, 150, 40, WARM2, .22 * k)]

def L(svg, blur=0.0, rim=None, lit=1.0, lace=True, fade=1.0, mode='over'):
    return dict(svg=svg, blur=blur, rim=rim, lit=lit, lace=lace, fade=fade, mode=mode)

def pull(svg, cx, cy, k):
    """Karagöz: figür perdeden uzaklaşınca büyür (bulanıklık ayrıca verilir)."""
    return f'<g transform="translate({cx:.1f} {cy:.1f}) scale({1 + .22 * k:.4f}) translate({-cx:.1f} {-cy:.1f})">{svg}</g>'


# ------------------------------------------------------------------ 1) M: büfeye uzanır, annesinin bilezikli eli bardağı geri koyar (geçmiş, akşam)
def shot_M(t):
    KX, KY, KK = 400, 1760, 1.65
    S = bufe_glass_pos(84)
    Lp = (S[0] - 42, S[1] + 30)
    if t < .45: G = lerp2(S, Lp, ss(0, .42, t))
    elif t < .75: G = lerp2(Lp, S, ss(.45, .75, t))
    else: G = S
    glass_out = t < .75
    gmid = (G[0], G[1] - 44)
    if t < .45: ang = K.reach((gmid[0] - 22, gmid[1] + 4), KX, KY, KK)
    else:
        a_hold = K.reach((Lp[0] - 22, Lp[1] - 40), KX, KY, KK)
        ang = lerp(a_hold, 6, ss(.78, 1.12, t))
    e = keys(t, [(0, K.ex('hope', dx=7, dy=-3)), (.3, K.ex('hope', dx=7, dy=-3)), (.48, K.ex('surp', dx=8, dy=-2)),
                 (.62, K.ex('surp', dx=8, dy=-2)), (.9, K.ex('pout', dx=8, dy=1)), (1.5, K.ex('pout', dx=8, dy=1))])
    op = 1 - ss(.85, 1.125, t)
    bg = salon_bg(False) + sofa() + bufe_at(open_=op, missing=84 if glass_out else None)
    fg = kerem_g(KX, KY, KK, K.kerem(e, armL=4, armR=ang, gear=False))
    if glass_out: fg += E.tea_glass(G[0], G[1], BS * 1.05)
    A0 = (1290, 1330); kk = .95
    panel_edge = (BX + (26 + 228 * op) * BS + 6, BY + 420 * BS)
    if t < .2: grip = None
    elif t < .45: grip = lerp2((1180, 1180), gmid, ss(.2, .45, t))
    elif t < .75: grip = gmid
    elif t < .85: grip = lerp2((S[0], S[1] - 44), panel_edge, ss(.75, .85, t))
    elif t < 1.15: grip = panel_edge
    else: grip = lerp2(panel_edge, (1250, 1250), ss(1.15, 1.5, t))
    if grip:
        a_ = math.atan2(grip[1] - A0[1], grip[0] - A0[0])
        wr = (grip[0] - math.cos(a_) * 88 * kk, grip[1] - math.sin(a_) * 88 * kk)
        fg += E.mom_arm(A0[0], A0[1], wr[0], wr[1], 'grip', kk)
    gl = bufe_glints(t)
    if glass_out: gl += [(G[0] - 20, G[1] - 70, 5, 1.0), (G[0] + 18, G[1] - 20, 3.5, .6)]
    u = t / 1.5
    return dict(layers=[L(bg), L(fg, rim=(-9, WARM, .7))], cam=cam(lerp(1.16, 1.22, u), lerp(610, 600, u), lerp(1130, 1120, u)),
                amb=(.17, .14, .13), lights=[(BUFE_C[0], BUFE_C[1], 380, 560, WARM, .85), (-200, 900, 600, 700, WARM2, .5)],
                glows=bufe_glow(), glints=gl, grade='gecmis')

# ------------------------------------------------------------------ 2) N: "MİSAFİRE" notu, camda Kerem'in yansıması
def shot_N(t):
    u = (t - 1.5) / 1.5
    bg = salon_bg(False) + sofa() + bufe_at(open_=0, note=False)
    px0, py0 = BX + 254 * BS, BY + 70 * BS
    e = keys(t, [(1.5, K.ex('pout', dx=0, dy=4)), (2.3, K.ex('pout', dx=0, dy=4)), (2.6, K.ex('fade', dx=-3, dy=5)), (3.0, K.ex('fade', dx=-3, dy=5))])
    refl = f'<g transform="translate({px0+120*BS:.1f} {py0+470*BS:.1f}) scale(-1.05 1.05) translate(-250 -200)">{K.head(e, stubble=0)}</g>'
    fg = (f'<defs><clipPath id="pan"><rect x="{px0:.1f}" y="{py0:.1f}" width="{240*BS:.1f}" height="{632*BS:.1f}"/></clipPath></defs>'
          f'<g clip-path="url(#pan)" opacity=".2">{refl}</g>')
    fg += f'<g transform="translate({BX} {BY}) scale({BS})">{E.note_svg()}</g>'
    z = lerp(2.0, 2.15, u)
    if KG:
        note = f'<g transform="translate({BX} {BY}) scale({BS})">{E.note_svg()}</g>'
        big = f'<g transform="translate({px0+120*BS:.1f} {py0+440*BS:.1f}) scale(-1.5 1.5) translate(-250 -200)">{K.head(e, stubble=0)}</g>'
        return dict(layers=[L(bg), L(note), L(big, blur=9.0, fade=.55, mode='mul')], cam=cam(z, 868, lerp(905, 895, u)), amb=(.2, .2, .2))
    return dict(layers=[L(bg, blur=3.0), L(fg, lit=1.0)], cam=cam(z, 868, lerp(905, 895, u)),
                amb=(.15, .12, .11), lights=[(BUFE_C[0], BUFE_C[1], 320, 480, WARM, .8), (870, 740, 140, 90, WARM2, .45)],
                glows=bufe_glow(1.2), glints=bufe_glints(t, 1.3, 2.2), grade='gecmis')

# ------------------------------------------------------------------ 3) J: mutfakta kendi kırık reçel kavanozundan içer, gözü büfede (sabah)
FAR_BUFE = (300 + 260 * .3, 1040 + 380 * .3)
def shot_J(t):
    KX, KY, KK = 700, 1700, 1.35
    gy = lerp(440, 322, ss(3.0, 3.32, t)); gy = lerp(gy, 352, ss(4.05, 4.4, t))
    tilt = -9 * ss(3.3, 3.5, t) * (1 - ss(4.0, 4.3, t))
    e = keys(t, [(3.0, K.ex('tired', dy=7)), (3.25, K.ex('tired', dy=7)), (3.5, K.ex('sip', dx=-10, dy=0)),
                 (4.1, K.ex('sip', dx=-10, dy=0)), (4.35, K.ex('pout', dx=-10, dy=2)), (4.5, K.ex('pout', dx=-10, dy=2))])
    jar = f'<g transform="rotate({tilt:.1f} 250 {gy:.1f})">{E.jar_glass(250, gy, .6, tea=.7)}</g>'
    hands = ((214, gy - 30), (286, gy - 30))
    body = K.kerem(e, gear=False, sit=True, hands=hands, front=jar)
    bg = kitchen_far() + kitchen_wall(cal=None, jar=None, shelf=False)
    ty = K.to_screen(0, 470, KX, KY, KK)[1]
    if KG:
        far = f'<g transform="translate(300 1040) scale(.30)">{E.bufe(note=False)}</g>'
        fgk = kerem_g(KX, KY, KK, body) + E.oilcloth(ty, ty + 700, -700, 1800)
        return dict(layers=[L(far, blur=5.0, fade=.9), L(bg), L(fgk)], cam=cam(lerp(1.85, 1.95, (t - 3) / 1.5), lerp(590, 600, (t - 3) / 1.5), 1150), amb=(.2, .2, .2))
    fg = kerem_g(KX, KY, KK, body) + E.oilcloth(ty, 2400, -700, 1800)
    z = lerp(1.85, 1.95, (t - 3) / 1.5)
    tw = ss(3.35, 3.6, t)
    return dict(layers=[L(bg, blur=7.0), L(fg, rim=(-9, COOL, .7))], cam=cam(z, lerp(590, 600, (t - 3) / 1.5), 1150),
                amb=(.19, .21, .25), lights=[(1300, 950, 650, 700, COOL, 1.0), (FAR_BUFE[0], FAR_BUFE[1], 220, 260, WARM, .5)],
                glows=[(FAR_BUFE[0], FAR_BUFE[1], 70, 110, WARM, .55 + .25 * tw)],
                bokeh=[(FAR_BUFE[0] - 30, FAR_BUFE[1] - 50, 16, WARM2, .55 * tw), (FAR_BUFE[0] + 25, FAR_BUFE[1] + 30, 12, WARM2, .45 * tw),
                       (FAR_BUFE[0] - 5, FAR_BUFE[1] + 80, 10, WARM2, .4 * tw)], grade='gecmis')

# ------------------------------------------------------------------ 4) D: valizle gider, bardağı rafta kalır (şafak)
def shot_D(t):
    KK = 1.3
    walk = ss(5.0, 5.55, t)
    KX = lerp(250, -190, walk); KY = 1540 - 9 * abs(math.sin(walk * math.pi * 4))
    e = keys(t, [(4.5, K.ex('bye', dx=9, dy=2)), (4.95, K.ex('bye', dx=9, dy=2)), (5.1, K.ex('tired', dx=-8, dy=4)), (6, K.ex('tired', dx=-8, dy=4))])
    back = kitchen_far()
    ch = E.suitcase(KX + 125, KY, .62) + kerem_g(KX, KY, KK, K.kerem(e, armL=3, armR=4, gear=True))
    front = kitchen_wall(cal='bir', jar='up')
    u = (t - 4.5) / 1.5
    if KG:
        pk = ss(5.0, 5.55, t); X0, Y0 = 250, 1540
        ch = E.suitcase(X0 + 125, Y0, .62) + kerem_g(X0, Y0, KK, K.kerem(e, armL=3, armR=4, gear=True))
        return dict(layers=[L(front), L(pull(ch, X0 + 40, Y0 - 380, pk), blur=1 + 18 * pk, fade=1 - pk)],
                    cam=cam(lerp(1.1, 1.15, u), lerp(480, 520, u), lerp(1150, 1140, u)), amb=(.2, .2, .2))
    jx, jy, js = JAR
    return dict(layers=[L(back, lit=1.0), L(ch, rim=(9, DAWN, .9), lit=.8), L(front)],
                cam=cam(lerp(1.1, 1.15, u), lerp(480, 520, u), lerp(1150, 1140, u)),
                amb=(.14, .16, .22), lights=[(270, 1120, 260, 520, DAWN, .8), (jx, jy - 60, 150, 120, WARM2, .75)],
                glows=[(270, 1080, 170, 380, DAWN, .16), (jx, jy - 140, 70, 30, WARM2, .25)],
                glints=[(jx - 30, jy - 95, 4, .8)], grade='gecmis')

# ------------------------------------------------------------------ 5) D2: bayramda döner, annesi eline kolonya döker (gün ışığı)
def shot_D2(t):
    KK = 1.3; KX, KY = 250, 1540
    e = keys(t, [(6.0, K.ex('home', dx=-6, dy=2)), (6.3, K.ex('home', dx=-6, dy=2)), (6.6, K.ex('home', dx=0, dy=8)), (7.5, K.ex('home', dx=0, dy=8))])
    cup = ((236, 418), (266, 422))
    back = kitchen_far()
    ch = E.suitcase(KX + 125, KY, .62) + kerem_g(KX, KY, KK, K.kerem(e, gear=True, stubble=1, hands=cup))
    front = kitchen_wall(cal='bayram', jar='down')
    hx, hy = K.to_screen(251, 410, KX, KY, KK)
    tilt = lerp(40, 118, ss(6.05, 6.35, t)) * (1 - .35 * ss(7.2, 7.5, t))
    A0 = (-300, 1250); kk = .8
    bottle = (hx - 72, hy - 66)
    a_ = math.atan2(bottle[1] - A0[1], bottle[0] - A0[0])
    wr = (bottle[0] - math.cos(a_) * 88 * kk, bottle[1] - math.sin(a_) * 88 * kk)
    arm = E.kolonya(bottle[0], bottle[1], tilt, .72, level=.6) + E.mom_arm(A0[0], A0[1], wr[0], wr[1], 'grip', kk)
    gl = []
    if 6.3 < t < 7.3:
        a = math.radians(tilt)
        mx, my = bottle[0] + 110 * .72 * math.sin(a), bottle[1] - 110 * .72 * math.cos(a)
        for i in range(5):
            f = ((t * 3.2 + i * .2) % 1)
            dx_, dy_ = lerp(mx, hx, f), my + (hy - 6 - my) * f * f
            arm += f'<path d="M{dx_:.1f},{dy_-9:.1f} Q{dx_+5:.1f},{dy_:.1f} {dx_:.1f},{dy_+4:.1f} Q{dx_-5:.1f},{dy_:.1f} {dx_:.1f},{dy_-9:.1f} Z" fill="#F6E58A" stroke="{OUT}" stroke-width="2"/>'
            gl.append((dx_ - 1, dy_ - 3, 2.5, .8))
        for i in range(3):
            a2 = max(0, math.sin(t * 7 + i * 2)) ** 2
            if a2 > .1: gl.append((hx - 30 + i * 30, hy - 26, 4, 1.2 * a2))
    gl.append((bottle[0] - 8, bottle[1] - 20, 4, .7))
    u = ss(6.0, 7.5, t)
    if KG:
        fk = 1 - ss(6.0, 6.3, t)
        return dict(layers=[L(front), L(pull(ch, KX + 40, KY - 380, fk), blur=1 + 14 * fk, fade=1 - .7 * fk), L(arm)],
                    cam=cam(lerp(1.1, 1.34, u), lerp(480, 360, u), lerp(1150, 1140, (t - 6) / 1.5)), amb=(.2, .2, .2), glints=gl)
    return dict(layers=[L(back), L(ch, rim=(9, WARM2, .9), lit=.95), L(front), L(arm, lit=.95)],
                cam=cam(lerp(1.1, 1.34, u), lerp(480, 360, u), lerp(1150, 1140, (t - 6) / 1.5)),
                amb=(.28, .24, .2), lights=[(270, 1100, 300, 560, WARM2, .95), (1250, 800, 700, 700, DAY, .6)],
                glows=[(270, 1060, 190, 400, WARM2, .2)], glints=gl, grade='simdi')

# ------------------------------------------------------------------ 6) T: annesi misafir bardağıyla çay getirir; ilk gerçek gülümseme, sonra fark eder
SX, SY, SK = 300, 1600, 1.4
WIN = (-260, 880)
def shot_T(t):
    e = keys(t, [(7.5, K.ex('home', dx=6, dy=6)), (7.75, K.ex('wow', dx=4, dy=9)), (8.35, K.ex('wow', dx=4, dy=9)),
                 (8.6, K.ex('fade', dx=-9, dy=3)), (9.0, K.ex('fade', dx=-9, dy=3))])
    knees = ((206, 452), (294, 452))
    body = K.kerem(e, gear=False, stubble=1, sit=True, hands=knees)
    bg = salon_bg(False) + sofa() + bufe_at(open_=0)
    slide = ss(7.5, 7.85, t)
    tx, ty = lerp(820, 318, slide), 1405
    inner = E.saucer(-50, 0, .72, sugar=2) + E.tea_glass(-56, -6, 1.15, tea=.86, spoon=True) + E.sekerlik(86, 0, .66)
    for i in range(2):
        f = (t * .9 + i * .5) % 1
        inner += f'<path d="M{-62+i*14},{-128-60*f:.1f} q12,-18 0,-36 q-12,-18 0,-36" fill="none" stroke="#FFFFFF" stroke-width="6" stroke-linecap="round" opacity="{.55*(1-f):.2f}"/>'
    fg = kerem_g(SX, SY, SK, body) + E.tray(tx, ty, .84, inner)
    A0 = (1200, 1720); kk = .8
    grip = (tx + 214, ty + 6)
    a_ = math.atan2(grip[1] - A0[1], grip[0] - A0[0])
    wr = (grip[0] - math.cos(a_) * 88 * kk, grip[1] - math.sin(a_) * 88 * kk)
    fg += E.mom_arm(A0[0], A0[1], wr[0], wr[1], 'grip', kk)
    gx, gy = tx - 56 * .84, ty - 6 * .84
    u = (t - 7.5) / 1.5
    return dict(layers=[L(bg, blur=5.0), L(fg, rim=(9, DAY, .65), lace=False)], cam=cam(lerp(1.62, 1.72, u), lerp(360, 350, u), lerp(1190, 1180, u)),
                amb=(.22, .2, .18), lights=[(WIN[0], WIN[1], 760, 900, DAY, 1.1), (BUFE_C[0], BUFE_C[1], 300, 460, WARM, .35)],
                glows=[(gx, gy - 40, 34, 42, (1.0, .35, .12), .18 * slide)], glints=[(gx - 18, gy - 80, 4.5, .9 * slide), (gx + 20, gy - 22, 3, .6 * slide)],
                lace=1.0, grade='simdi')

# ------------------------------------------------------------------ 7) R: rafta ters dönmüş, tozlu kendi bardağı (tek ışık huzmesi)
def shot_R(t):
    u = (t - 9.0) / .75
    s = kitchen_far() + kitchen_wall(cal=None, jar='down', web=1)
    jx, jy, js = JAR
    return dict(layers=[L(s)], cam=cam(lerp(2.6, 2.8, u), lerp(760, 755, u), lerp(1010, 1002, u)),
                amb=(.09, .09, .11), lights=[(jx, jy - 60, 150, 170, DAY, .78)], beam=(jx + 130, jy - 380, jx - 10, jy - 40, 90),
                motes=dict(x0=jx - 120, x1=jx + 160, y0=jy - 320, y1=jy - 10, n=26), glints=[(jx - 36, jy - 70, 3, .5)], grade='simdi')

# ------------------------------------------------------------------ 8) C: misafir bardağına tek damla gözyaşı
def shot_C(t):
    gx, gy, gs = 224, 444, .9
    ty_surf = gy - gs * E.GH * .86
    rip = ss(10.125, 10.5, t) if t >= 10.125 else None
    sg = saucer_glass(gx, gy, gs, ripple=rip)
    hands = ((188, 452), (272, 454))
    tear = ''
    ex_, ey_ = 208, 214; jx, jy = 213, 280
    td = None
    if t < 9.95:
        u = ss(9.75, 9.95, t)
        tear += f'<path d="M{ex_},{ey_} Q{ex_-4},{(ey_+jy)/2:.1f} {lerp(ex_, jx, u):.1f},{lerp(ey_, jy, u):.1f}" stroke="#A8DCF8" stroke-width="3.5" fill="none" opacity=".6" stroke-linecap="round"/>'
        td = (lerp(ex_, jx, u), lerp(ey_, jy, u))
    else:
        tear += f'<path d="M{ex_},{ey_} Q{ex_-4},{(ey_+jy)/2:.1f} {jx},{jy}" stroke="#A8DCF8" stroke-width="3.5" fill="none" opacity=".5" stroke-linecap="round"/>'
        if t < 10.125:
            tau = t - 9.95; td = (jx + 4, min(jy + .5 * 6300 * tau * tau, ty_surf))
    if td: tear += tear_drop(td[0], td[1], 7.5)
    e = keys(t, [(9.75, K.ex('cry', dy=9)), (10.5, K.ex('cry', dy=9))])
    body = K.kerem(e, gear=False, stubble=1, sit=True, hands=hands, front=sg, over=tear)
    bg = salon_bg(False) + sofa() + bufe_at(open_=0)
    fg = kerem_g(SX, SY, SK, body)
    fx = K.to_screen(242, 0, SX, SY, SK)[0]
    u = (t - 9.75) / .75
    gl = []
    if td:
        wx, wy = K.to_screen(td[0], td[1], SX, SY, SK, sit=True); gl.append((wx - 3, wy - 4, 3.5, 1.2))
    gwx, gwy = K.to_screen(gx, gy - 40, SX, SY, SK, sit=True)
    bok = [(fx + dx, 1000 + dy, r, c, a) for dx, dy, r, c, a in
           [(-260, -120, 34, WARM2, .35), (210, -160, 44, WARM, .4), (300, 60, 30, WARM2, .3), (-330, 120, 26, DAY, .25), (150, -300, 22, WARM2, .3)]]
    return dict(layers=[L(bg, blur=13.0), L(fg, rim=(-9, WARM, .75))], cam=cam(lerp(1.86, 1.94, u), fx, lerp(1178, 1174, u)),
                amb=(.21, .19, .18), lights=[(WIN[0] + 200, 900, 520, 700, DAY, 1.05), (BUFE_C[0], BUFE_C[1], 320, 500, WARM, .55)],
                glows=[(gwx, gwy, 26, 36, (1.0, .35, .12), .2)], glints=gl, bokeh=bok, grade='simdi')

# ------------------------------------------------------------------ 9) W: koltuğun ucunda misafir gibi oturur; ışık akşama döner, kamera büfeye kayar → başa döner
def shot_W(t):
    e = keys(t, [(10.5, K.ex('polite', wet=.6)), (11.4, K.ex('polite', wet=.3)), (12, K.ex('polite', wet=.3))])
    hands = ((212, 452), (286, 452))
    sg = saucer_glass(244, 446, .7, tea=.86, sugar=2)
    body = K.kerem(e, gear=False, stubble=1, sit=True, hands=hands, front=sg)
    bg = salon_bg(COVER) + sofa() + bufe_at(open_=0)
    fg = kerem_g(SX, SY, SK, body)
    u = ss(10.5, 12.0, t)
    ev = ss(10.8, 12.0, t)          # gün ışığı söner, büfe ışığı yanar (ilk çekimin ışığına bağlanır)
    amb = tuple(lerp(a, b, ev) for a, b in zip((.22, .2, .18), (.17, .14, .13)))
    return dict(layers=[L(bg), L(fg, rim=(-9, WARM, .6), lace=False)], cam=cam(lerp(.95, 1.16, u), lerp(520, 610, u), lerp(1180, 1130, u)),
                amb=amb, lights=[(WIN[0], WIN[1], 760, 900, DAY, 1.05 * (1 - ev)), (BUFE_C[0], BUFE_C[1], 380, 560, WARM, lerp(.35, .85, ev)),
                                 (-200, 900, 600, 700, WARM2, .5 * ev)],
                glows=bufe_glow(lerp(.3, 1, ev)), glints=bufe_glints(t, lerp(.4, 1, ev)), lace=1 - ev, grade='simdi')

# Karagöz perdesi: (merkez rengi, kenar rengi, sıcak nokta x, y, yarıçap) dünya koordinatında
PERDE = {
    'M': ((1.0, .92, .72), (.30, .15, .06), 600, 1050, 740),
    'N': ((1.0, .92, .72), (.28, .14, .05), 868, 880, 430),
    'J': ((1.0, .91, .74), (.28, .19, .11), 600, 1150, 540),
    'D': ((.68, .80, 1.0), (.07, .10, .21), 420, 1150, 620),
    'D2': ((1.0, .9, .64), (.34, .19, .07), 330, 1120, 660),
    'T': ((1.0, .94, .76), (.32, .17, .07), 340, 1150, 540),
    'R': ((1.0, .90, .72), (.035, .03, .03), 730, 985, 200),
    'C': ((1.0, .92, .72), (.28, .14, .05), 290, 1130, 500),
    'W': ((1.0, .92, .72), (.30, .15, .06), 600, 1050, 820),
}

FN = {'M': shot_M, 'N': shot_N, 'J': shot_J, 'D': shot_D, 'D2': shot_D2, 'T': shot_T, 'R': shot_R, 'C': shot_C, 'W': shot_W}

import re
def restyle(svg):
    if KG:   # Karagöz: deri kenarı koyu kahve, biraz kalın kalır
        svg = svg.replace(OUT, '#2A160C')
        return re.sub(r'stroke-width="([\d.]+)"', lambda m: f'stroke-width="{float(m.group(1)) * (.85 if float(m.group(1)) <= 12 else 1):.2f}"', svg)
    return restyle_sin(svg)

def restyle_sin(svg):
    """Kalın çizgi film konturunu inceltir, koyu sıcak kahveye çevirir (sinematik ışıkta yumuşak dursun)."""
    svg = svg.replace(OUT, '#2B1D18')
    return re.sub(r'stroke-width="([\d.]+)"', lambda m: f'stroke-width="{float(m.group(1)) * (.62 if float(m.group(1)) <= 12 else 1):.2f}"', svg)

def frame_spec(t):
    E.UID[0] = 0
    tt = COVER_T if COVER else t
    k = shot(tt)[1]
    sp = FN[k](tt)
    if COVER: sp['cam'] = cam(1.0, 560, 1130)
    tr = cam_tr(sp['cam'])
    for ly in sp['layers']:
        ly['svg'] = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
                     + restyle(_expand(f'<g transform="{tr}">{ly["svg"]}</g>')) + '</svg>')
    sp['shot'] = k; sp['t'] = tt
    sp['perde'] = PERDE[k] if not COVER else PERDE['M']
    if k == 'W':
        ev = ss(10.5, 12.0, tt); c0, c1, _, _, R = PERDE['W']
        sp['perde'] = (c0, c1, lerp(430, 600, ev), lerp(1150, 1050, ev), R)
    return sp
