# Meme #2 "Annemin Misafir Bardakları" — Kerem (karakter 4). 12 sn, 30 fps, sözsüz, döngülü.
# Şarkı (kullanıcı ekler): Djo – End of Beginning, ≈160 BPM → 1 vuruş 0.375 sn, 1 ölçü 1.5 sn.
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, '/home/user/esik-araclar/karakter')
from kar import OUT, _expand
import kerem as K
import esya as E

W, H, FPS, DUR = 1080, 1920, 30, 12.0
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
def salon_bg(nazar=True):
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
    x0, y0, x1, y1 = DOOR
    s = f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="#E7D1AF"/>'
    s += f'<rect x="{x0}" y="1400" width="{x1-x0}" height="{y1-1400}" fill="#B98C60"/>'
    s += f'<g transform="translate(300 1040) scale(.30)">{E.bufe(note=False)}</g>'
    s += f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="#5A3A20" opacity=".10"/>'
    return s

def kitchen_wall(cal=None, jar='up', web=0, shelf=True):
    x0, y0, x1, y1 = DOOR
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
        if web > 0:  # örümcek ağı: bardak ile duvar köşesi arası
            a = web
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

