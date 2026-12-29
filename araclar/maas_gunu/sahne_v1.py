# Maaş Günü: "Pipetler" — Memo (1080x1920, 12 sn döngü). frame_svg(t) -> SVG metni.
import math, sys
sys.path.insert(0, '/home/user/esik-araclar/karakter')
from kar import OUT, _expand

W, H, DUR, FPS = 1080, 1920, 12.0, 30
COVER = False
S, OX, OY = 1.8, 90, 418          # Memo kutusu (500x700) -> ekran
SKIN = '#F1C6A0'; LIDC = '#E9B993'

def clamp(x, a=0, b=1): return max(a, min(b, x))
def ss(a, b, t):
    x = clamp((t - a) / (b - a)); return x * x * (3 - 2 * x)
def ease_out_back(x, k=1.6):
    x = clamp(x); return 1 + (k + 1) * (x - 1) ** 3 + k * (x - 1) ** 2
def ease_in(x): x = clamp(x); return x * x * x
def lerp(a, b, x): return a + (b - a) * x

# ------------------------------------------------------------------ yüz ifadeleri
P = {
 'sad':   dict(lid=.55, dx=0, dy=7, pr=7, spark=0, oy=166, iy=150, my=156, smile=-.6, hollow=0, wide=0),
 'happy': dict(lid=0,   dx=0, dy=6, pr=9, spark=1, oy=156, iy=156, my=146, smile=1,   hollow=0, wide=3),
 'shock': dict(lid=0,   dx=0, dy=0, pr=5, spark=0, oy=152, iy=150, my=144, smile=-.2, hollow=0, wide=5),
 'lookL': dict(lid=.08, dx=-10, dy=4, pr=6, spark=0, oy=154, iy=152, my=146, smile=-.4, hollow=0, wide=3),
 'worry': dict(lid=.3,  dx=-2, dy=5, pr=6, spark=0, oy=160, iy=146, my=150, smile=-.5, hollow=0, wide=1),
 'lookR': dict(lid=.04, dx=10, dy=3, pr=6, spark=0, oy=153, iy=151, my=145, smile=-.5, hollow=0, wide=4),
 'lookL2':dict(lid=.04, dx=-10, dy=0, pr=5, spark=0, oy=152, iy=150, my=144, smile=-.7, hollow=0, wide=5),
 'panic': dict(lid=0,   dx=0, dy=5, pr=4.5, spark=0, oy=154, iy=146, my=144, smile=-.8, hollow=0, wide=6),
 'sip':   dict(lid=.7,  dx=0, dy=4, pr=6, spark=0, oy=154, iy=168, my=160, smile=0,   hollow=1, wide=0),
 'down':  dict(lid=.5,  dx=0, dy=8, pr=7, spark=0, oy=168, iy=148, my=155, smile=-.8, hollow=0, wide=0),
}
KEYS = [(0, 'sad'), (0.15, 'sad'), (0.55, 'happy'), (2.0, 'happy'), (2.12, 'shock'), (2.45, 'lookL'),
        (3.4, 'lookL'), (4.0, 'worry'), (4.95, 'worry'), (5.1, 'lookR'), (5.45, 'lookR'), (5.6, 'lookL2'),
        (6.2, 'panic'), (8.2, 'panic'), (8.45, 'sip'), (9.25, 'sip'), (9.5, 'down'), (12.0, 'sad')]

def expr(t):
    for (t0, a), (t1, b) in zip(KEYS, KEYS[1:]):
        if t0 <= t <= t1:
            x = ss(t0, t1, t) if t1 > t0 else 1
            return {k: lerp(P[a][k], P[b][k], x) for k in P[a]}
    return dict(P['sad'])

def eye(cx, cy, e, uid, tear_wet=0):
    w, h = 23, 19 + e['wide']
    s = f'<clipPath id="c{uid}"><ellipse cx="{cx}" cy="{cy}" rx="{w}" ry="{h}"/></clipPath>'
    s += f'<ellipse class="o" fill="#fff" stroke-width="5" cx="{cx}" cy="{cy}" rx="{w}" ry="{h}"/>'
    px, py, r = cx + e['dx'], cy + e['dy'], e['pr']
    s += f'<g clip-path="url(#c{uid})"><circle fill="{OUT}" cx="{px:.1f}" cy="{py:.1f}" r="{r:.1f}"/>'
    if e['spark'] > .05:
        a = e['spark']
        s += (f'<circle fill="#fff" opacity="{a:.2f}" cx="{px+r*.4:.1f}" cy="{py-r*.4:.1f}" r="{r*.38:.1f}"/>'
              f'<circle fill="#fff" opacity="{a:.2f}" cx="{px-r*.35:.1f}" cy="{py+r*.35:.1f}" r="{r*.18:.1f}"/>')
    if tear_wet > 0:
        s += f'<ellipse fill="#8FD0F5" opacity="{.75*tear_wet:.2f}" cx="{cx}" cy="{cy+h-3}" rx="{w-3}" ry="{5*tear_wet:.1f}"/>'
        s += f'<circle fill="#fff" opacity="{tear_wet:.2f}" cx="{px+r*.45:.1f}" cy="{py-r*.45:.1f}" r="{r*.45:.1f}"/>'
    s += '</g>'
    lid = e['lid']
    if lid > .02:
        ly = cy - h + 2 * h * lid
        s += (f'<path class="o" fill="{LIDC}" stroke-width="5" d="M{cx-w-1},{ly:.1f} L{cx-w-1},{cy-2} '
              f'Q{cx-w},{cy-h-2} {cx},{cy-h-2} Q{cx+w},{cy-h-2} {cx+w+1},{cy-2} L{cx+w+1},{ly:.1f} Z"/>')
    s += f'<path class="t" stroke="#B07A5A" stroke-width="3" d="M{cx-17},{cy+h+6} Q{cx},{cy+h+13} {cx+17},{cy+h+6}"/>'
    return s

def memo_body():
    return f'''
<path class="o" fill="#5B3B26" d="M192,626 Q160,628 156,646 Q168,658 222,656 Q234,650 230,626 Z"/>
<path class="o" fill="#5B3B26" d="M308,626 Q340,628 344,646 Q332,658 278,656 Q266,650 270,626 Z"/>
<path class="o" fill="#4B5060" d="M178,440 L322,440 L318,632 L268,632 L254,505 L246,505 L232,632 L182,632 Z"/>
<path class="o" fill="#E6B48C" d="M228,262 L272,262 L274,300 L226,300 Z"/>
<path class="o" fill="#A7CDEB" d="M176,330 Q146,372 144,442 L178,446 Q180,394 198,356 Z"/>
<path class="o" fill="#A7CDEB" d="M324,330 Q354,372 356,442 L322,446 Q320,394 302,356 Z"/>
<path class="o" fill="#A7CDEB" d="M172,335 Q176,302 214,294 L286,294 Q324,302 328,335 L334,452 Q250,468 166,452 Z"/>
<path class="o" fill="#3A2B22" d="M168,436 Q250,450 332,436 L334,456 Q250,470 166,456 Z"/>
<path class="o" fill="#D8463C" d="M241,338 L262,338 L274,408 L258,428 L242,410 Z"/>
<path class="o" fill="#D8463C" d="M240,320 L262,320 L264,338 L238,338 Z"/>
<path class="o" fill="#E3F1FB" d="M222,292 L250,322 L236,338 L210,302 Z"/>
<path class="o" fill="#E3F1FB" d="M278,292 L250,322 L264,338 L290,302 Z"/>
<ellipse class="o" fill="{SKIN}" cx="164" cy="200" rx="17" ry="23"/>
<ellipse class="o" fill="{SKIN}" cx="336" cy="200" rx="17" ry="23"/>
<path class="o" fill="{SKIN}" d="M170,180 Q170,95 250,92 Q330,95 330,180 Q332,250 300,274 Q250,298 200,274 Q168,250 170,180 Z"/>
<path fill="#4E5E78" opacity=".14" d="M176,214 Q180,262 205,278 Q250,298 295,278 Q320,262 324,214 Q300,252 250,254 Q200,252 176,214 Z"/>
<path class="o" fill="#3A2A22" d="M167,186 Q156,112 208,92 Q250,76 294,90 Q344,108 333,186 Q324,152 314,134 Q288,142 262,128 Q238,144 204,136 Q182,152 167,186 Z"/>
'''

def memo_face(e, t, wet):
    s = eye(216, 188, e, 'L', wet) + eye(284, 188, e, 'R', wet)
    oy, iy, my = e['oy'], e['iy'], e['my']
    s += f'<path class="t" stroke-width="9" stroke="#3A2A22" d="M194,{oy:.1f} Q214,{my:.1f} 238,{iy:.1f}"/>'
    s += f'<path class="t" stroke-width="9" stroke="#3A2A22" d="M306,{oy:.1f} Q286,{my:.1f} 262,{iy:.1f}"/>'
    if e['smile'] > .3:
        a = (e['smile'] - .3) / .7
        s += f'<ellipse fill="#F2938F" opacity="{.4*a:.2f}" cx="196" cy="236" rx="16" ry="9"/><ellipse fill="#F2938F" opacity="{.4*a:.2f}" cx="304" cy="236" rx="16" ry="9"/>'
        s += f'<path class="t" stroke-width="3" opacity="{a:.2f}" d="M190,246 Q196,256 206,258 M310,246 Q304,256 294,258"/>'
    if e['hollow'] > .05:
        a = e['hollow']
        s += f'<path class="t" stroke-width="3.5" opacity="{a:.2f}" d="M196,226 Q212,246 200,268 M304,226 Q288,246 300,268"/>'
    s += '<path class="o" fill="#E8AE86" d="M244,200 Q230,228 240,238 Q252,246 264,238 Q272,228 256,200 Z"/>'
    return s

def memo_mouth(e):
    sm = e['smile']; q = -sm * 9
    lips = f'<ellipse fill="#C98466" stroke="{OUT}" stroke-width="3.5" cx="250" cy="282" rx="{13 - 3*e["hollow"]:.1f}" ry="7"/>'
    must = (f'<path class="o" fill="#2E211B" d="M204,{258+q:.1f} Q212,238 250,240 Q288,238 296,{258+q:.1f} '
            f'Q298,{270+q:.1f} 282,{266+q*.8:.1f} Q266,256 250,261 Q234,256 218,{266+q*.8:.1f} Q202,{270+q:.1f} 204,{258+q:.1f} Z"/>')
    return lips + must

def sweat(a):
    if a <= .02: return ''
    return (f'<g opacity="{a:.2f}" transform="translate(330 128) scale({.6+.4*a:.2f})"><path fill="#9AD7F7" stroke="{OUT}" stroke-width="3.5" '
            f'd="M0,-22 Q14,0 10,10 Q0,22 -10,10 Q-14,0 0,-22 Z"/><circle fill="#fff" cx="-3" cy="4" r="3"/></g>')

# ------------------------------------------------------------------ pipetler
STRAWS = [  # ad, renk, uç->kenar->dirsek->dış, dış yön, dalış, çıkış, etiket x
 ('KİRA',   '#E5484D', [(470,1490),(432,1005),(414,938),(-140,878)], (-1,-.11), 2.0, 8.0, 300),
 ('KART',   '#3D7DD8', [(615,1490),(652,1005),(670,938),(1220,895)], (1,-.08),  5.0, 8.1, 780),
 ('FATURA', '#F08C2E', [(505,1495),(470,1005),(455,948),(-140,640)], (-.89,-.46), 5.5, 8.2, 230),
]
ACTIVE = {'KİRA': (2.3, 3.3), 'KART': (5.25, 7.9), 'FATURA': (5.75, 7.9)}

def straw_offset(t, t_in, t_out, d):
    if t < t_in: return None
    if t < t_in + .3: k = 1 - ease_out_back((t - t_in) / .3)
    elif t < t_out: k = 0
    elif t < t_out + .3: k = ease_in((t - t_out) / .3)
    else: return None
    return (d[0] * k * 1150, d[1] * k * 1150)

def straw_path(pts):
    return 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts)

def straw(pts, col, flow=0, phase=0, stripe=None, w=24, fill_frac=None):
    d = straw_path(pts)
    s = f'<path d="{d}" fill="none" stroke="{OUT}" stroke-width="{w+9}" stroke-linejoin="round" stroke-linecap="round"/>'
    s += f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>'
    if stripe:
        s += f'<path d="{d}" fill="none" stroke="{stripe}" stroke-width="{w}" stroke-dasharray="16 16"/>'
    s += f'<path d="{d}" fill="none" stroke="#fff" stroke-width="5" opacity=".45" transform="translate(-6 0)"/>'
    if fill_frac is not None and fill_frac > 0:
        L = sum(math.dist(a, b) for a, b in zip(pts, pts[1:]))
        s += f'<path d="{d}" fill="none" stroke="#FFC93C" stroke-width="{w-9}" stroke-dasharray="{L*fill_frac:.1f} 9999" stroke-linecap="round"/>'
    if flow > 0:
        s += (f'<path d="{d}" fill="none" stroke="#FFC93C" stroke-width="{w-9}" opacity="{flow:.2f}" '
              f'stroke-dasharray="30 18" stroke-dashoffset="{-phase:.1f}" stroke-linecap="round"/>')
    if len(pts) < 4:
        return s
    bx, by = pts[2]
    ax, ay = pts[1]
    ang = math.atan2(by - ay, bx - ax)
    for k in (-.5, 0, .5):
        cx, cy = ax + (bx - ax) * (.3 + .25 * (k + .5)), ay + (by - ay) * (.3 + .25 * (k + .5))
        nx, ny = -math.sin(ang) * (w / 2 + 2), math.cos(ang) * (w / 2 + 2)
        s += f'<path d="M{cx-nx:.1f},{cy-ny:.1f} L{cx+nx:.1f},{cy+ny:.1f}" stroke="{OUT}" stroke-width="3" opacity=".55"/>'
    return s

def tag(x, y, label, col):
    wdt = 50 + 31 * len(label)
    return (f'<g><rect x="{x-wdt/2:.1f}" y="{y-35:.1f}" width="{wdt}" height="70" rx="17" fill="{col}" stroke="{OUT}" stroke-width="6"/>'
            f'<text x="{x:.1f}" y="{y+16:.1f}" font-family="Y" font-weight="800" font-size="46" fill="#fff" text-anchor="middle">{label}</text></g>')

def on_line(p, q, x):
    (x0, y0), (x1, y1) = p, q
    return y0 + (y1 - y0) * (x - x0) / (x1 - x0)

# ------------------------------------------------------------------ bardak
GLASS = 'M375,1000 L395,1528 Q398,1560 432,1560 L648,1560 Q682,1560 685,1528 L705,1000 Z'
def glass_x(y):  # iç duvarlar
    k = (y - 1000) / 528
    return 375 + 20 * k + 6, 705 - 20 * k - 6

def level(t):
    if t < .15: L = 0
    elif t < 1.15:
        x = (t - .15) / 1.0; L = ease_out_back(x, 1.2) if x < 1 else 1
    elif t < 2.25: L = 1 - .03 * ss(1.3, 2.0, t)
    elif t < 3.3: L = lerp(.97, .64, ss(2.25, 3.3, t))
    elif t < 5.2: L = .64
    elif t < 7.9: L = .64 * (1 - ((t - 5.2) / 2.7) ** 1.6)
    else: L = 0
    return clamp(L, 0, 1.03)

def liquid(t):
    L = level(t)
    s = '<defs><clipPath id="gc"><path d="' + GLASS + '"/></clipPath>'
    s += '<linearGradient id="lq" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFD95E"/><stop offset="1" stop-color="#F3A626"/></linearGradient></defs>'
    s += '<g clip-path="url(#gc)">'
    s += '<path d="' + GLASS + '" fill="#EAF5FA" opacity=".55"/>'
    s += '<ellipse fill="#BFE6FA" opacity=".9" cx="515" cy="1550" rx="62" ry="9"/>'  # gözyaşı birikintisi
    if L > .003:
        y = 1552 - L * 520
        act = 1 if 2.25 < t < 3.3 or 5.2 < t < 7.9 or .15 < t < 1.2 else .3
        amp = 6 * act
        x0, x1 = glass_x(y)
        wv = ' '.join(f'L{xx:.1f},{y + amp*math.sin(xx/38 + t*9):.1f}' for xx in range(int(x0) - 20, int(x1) + 30, 10))
        s += f'<path d="M{x0-20:.1f},1600 {wv[1:] if False else wv} L{x1+30:.1f},1600 Z" fill="url(#lq)" opacity=".93"/>'
        s += f'<path d="M{x0-20:.1f},{y+8:.1f} ' + ' '.join(f'L{xx:.1f},{y + 8 + amp*math.sin(xx/38 + t*9):.1f}' for xx in range(int(x0) - 20, int(x1) + 30, 10)) + f'" fill="none" stroke="#FFF0B8" stroke-width="8" opacity=".8"/>'
        # kabarcıklar
        for i in range(9):
            ph = (t * (0.6 + .12 * i) + i * .37) % 1
            by = 1545 - ph * (1545 - y)
            bx = 420 + (i * 71) % 240 + 8 * math.sin(t * 3 + i)
            if by > y + 12:
                s += f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="{4 + i % 3 * 2}" fill="#fff" opacity=".55"/>'
    s += '</g>'
    return s

def glass_front():
    s = f'<path d="{GLASS}" fill="none" stroke="{OUT}" stroke-width="8" stroke-linejoin="round"/>'
    s += f'<ellipse cx="540" cy="1000" rx="165" ry="22" fill="none" stroke="{OUT}" stroke-width="7"/>'
    s += '<path d="M402,1040 L420,1500" stroke="#fff" stroke-width="12" stroke-linecap="round" opacity=".8"/>'
    s += '<path d="M430,1060 L436,1150" stroke="#fff" stroke-width="7" stroke-linecap="round" opacity=".7"/>'
    s += '<path d="M672,1060 L662,1420" stroke="#fff" stroke-width="7" stroke-linecap="round" opacity=".5"/>'
    s += (f'<rect x="410" y="1282" width="260" height="104" rx="22" fill="#fff" stroke="{OUT}" stroke-width="7"/>'
          f'<text x="540" y="1360" font-family="Y" font-weight="800" font-size="76" fill="{OUT}" text-anchor="middle">MAAŞ</text>')
    return s

def star(x, y, r, a):
    if a <= .02: return ''
    k = r * .28
    return (f'<path fill="#FFD95E" stroke="{OUT}" stroke-width="3" opacity="{a:.2f}" '
            f'd="M{x},{y-r} Q{x+k},{y-k} {x+r},{y} Q{x+k},{y+k} {x},{y+r} Q{x-k},{y+k} {x-r},{y} Q{x-k},{y-k} {x},{y-r} Z"/>')

# ------------------------------------------------------------------ takvim
def calendar(t):
    x, y, w, h = 60, 448, 196, 210
    if t < 10.5: n, fly = 15, None
    elif t < 10.9: n, fly = 16, (t - 10.5) / .4
    elif t < 11.75: n, fly = (16 + int((t - 10.9) / .85 * 28)) % 30 + 1, None
    else: n, fly = 15, None
    s = f'<rect x="{x+6}" y="{y+8}" width="{w}" height="{h}" rx="16" fill="#000" opacity=".08"/>'
    s += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="#fff" stroke="{OUT}" stroke-width="6"/>'
    s += f'<path d="M{x},{y+16} Q{x},{y} {x+16},{y} L{x+w-16},{y} Q{x+w},{y} {x+w},{y+16} L{x+w},{y+56} L{x},{y+56} Z" fill="#E5484D" stroke="{OUT}" stroke-width="6"/>'
    for cx in (x + 52, x + w - 52):
        s += f'<rect x="{cx-7}" y="{y-20}" width="14" height="40" rx="7" fill="#9AA0A8" stroke="{OUT}" stroke-width="4"/>'
    s += f'<text x="{x+w/2}" y="{y+176}" font-family="Y" font-weight="800" font-size="118" fill="{OUT}" text-anchor="middle">{n}</text>'
    if fly is not None:  # "1" sayfası kopup uçuyor
        a = clamp(fly); dx, dy, rot = -260 * a, -120 * a + 400 * a * a, -50 * a
        s += (f'<g transform="translate({dx:.1f} {dy:.1f}) rotate({rot:.1f} {x+w/2} {y+60})" opacity="{1-a:.2f}">'
              f'<rect x="{x}" y="{y+52}" width="{w}" height="{h-52}" rx="10" fill="#fff" stroke="{OUT}" stroke-width="6"/>'
              f'<text x="{x+w/2}" y="{y+176}" font-family="Y" font-weight="800" font-size="118" fill="{OUT}" text-anchor="middle">15</text></g>')
    return s

# ------------------------------------------------------------------ tüm kare
def frame_svg(t):
    e = expr(t)
    jit = 3.2 * ss(5.4, 5.8, t) * (1 - ss(7.8, 8.1, t))
    jx, jy = jit * math.sin(t * 61), jit * math.cos(t * 47)
    z = 1 + .12 * ss(9.2, 10.2, t) - .12 * ss(10.9, 11.85, t)
    wet = ss(9.35, 9.8, t) * (1 - ss(10.0, 10.3, t) * .6) if t < 11.9 else 0
    wet = max(wet, .4 * (1 - ss(10.9, 11.85, t)) * (t > 10.3))
    sw = ss(3.6, 4.0, t) * (1 - ss(8.4, 8.9, t))
    # Memo'nun pipetindeki sıvı
    mf = None
    if 1.25 < t < 2.5: mf = .7 * ss(1.25, 2.0, t) * (1 - ss(2.05, 2.45, t))
    mstraw_tr = 1.6 * math.sin(t * 70) * ss(5.4, 5.8, t) * (1 - ss(7.8, 8.1, t))
    # Memo pipeti: ekran koordinatında daha net çizilsin diye kutu içinde ölçekli çiziyoruz
    ms = straw([(250, 612), (250, 279)], '#FFFFFF', stripe='#3BAA5C', w=13)
    if mf:
        ms += f'<path d="M250,612 L250,{612 - (612-279)*mf:.1f}" stroke="#FFC93C" stroke-width="5" stroke-linecap="round"/>'
    if 8.5 < t < 9.3:  # boş pipetten hava kabarcıkları
        for i in range(4):
            yy = 600 - ((t * 3 + i * .25) % 1) * 300
            ms += f'<circle cx="250" cy="{yy:.1f}" r="2.6" fill="#fff" stroke="{OUT}" stroke-width="1.5"/>'
    memo = (f'<g transform="translate({OX+jx:.2f} {OY+jy:.2f}) scale({S})">' + memo_body() + memo_face(e, t, wet) + sweat(sw)
            + f'<g transform="translate({mstraw_tr:.2f} 0)">{ms}</g>' + memo_mouth(e) + '</g>')
    hands = (f'<g transform="translate({OX+jx:.2f} {OY+jy:.2f}) scale({S})">'
             f'<circle class="o" fill="{SKIN}" cx="161" cy="458" r="19"/><circle class="o" fill="{SKIN}" cx="339" cy="458" r="19"/></g>')
    straws_s, tags_s = '', ''
    for name, col, pts, d, t_in, t_out, tx in STRAWS:
        off = straw_offset(t, t_in, t_out, d)
        if off is None: continue
        a0, a1 = ACTIVE[name]
        flow = ss(a0 - .1, a0 + .1, t) * (1 - ss(a1 - .1, a1 + .05, t))
        pp = [(x + off[0], y + off[1]) for x, y in pts]
        straws_s += straw(pp, col, flow=flow, phase=t * 260)
        ty = on_line(pts[2], pts[3], tx)
        tags_s += tag(tx + off[0], ty + off[1], name, col)
    # ding halkası ve yıldızlar
    fx = ''
    if t < .55:
        a = t / .55
        fx += f'<ellipse cx="540" cy="1000" rx="{165 + 160*a:.1f}" ry="{22 + 60*a:.1f}" fill="none" stroke="#FFC93C" stroke-width="{10*(1-a)+1:.1f}" opacity="{1-a:.2f}"/>'
    for i, (sx, sy, r) in enumerate([(340, 960, 26), (745, 950, 30), (330, 1180, 20), (760, 1210, 22), (705, 870, 18)]):
        a = ss(.6, .9, t) * (1 - ss(1.9, 2.1, t)) * (.55 + .45 * math.sin(t * 9 + i * 1.7))
        fx += star(sx, sy, r * (.8 + .2 * math.sin(t * 7 + i)), a)
    # gözyaşı düşüşü
    tear = ''
    ex, ey = OX + 205 * S, OY + 212 * S
    if 9.45 < t < 9.95:
        r = 13 * ss(9.45, 9.9, t)
        tear = f'<path fill="#8FD0F5" stroke="{OUT}" stroke-width="4" d="M{ex},{ey-r*1.6:.1f} Q{ex+r:.1f},{ey:.1f} {ex},{ey+r:.1f} Q{ex-r:.1f},{ey:.1f} {ex},{ey-r*1.6:.1f} Z"/>'
    elif 9.95 <= t < 10.37:
        tau = t - 9.95; yy = ey + .5 * 7700 * tau * tau
        tear = f'<path fill="#8FD0F5" stroke="{OUT}" stroke-width="4" d="M{ex},{yy-22:.1f} Q{ex+13},{yy:.1f} {ex},{yy+13:.1f} Q{ex-13},{yy:.1f} {ex},{yy-22:.1f} Z"/>'
    elif 10.37 <= t < 10.8:
        a = (t - 10.37) / .43
        tear = f'<ellipse cx="{ex}" cy="1548" rx="{20+70*a:.1f}" ry="{4+10*a:.1f}" fill="none" stroke="#5DB6EA" stroke-width="4" opacity="{1-a:.2f}"/>'
        for k in (-1, 1):
            tear += f'<circle cx="{ex + k*(10+40*a):.1f}" cy="{1540 - 70*a + 120*a*a:.1f}" r="5" fill="#8FD0F5" opacity="{1-a:.2f}"/>'
    scene = (memo + straws_s + liquid(t) + glass_front() + tags_s + hands + fx + tear)
    scene = (f'<g transform="translate(540 800) scale({z:.4f}) translate(-540 -800)">{calendar(t)}'
             f'<g transform="translate(540 464) scale(1.18) translate(-540 -574)">'
             f'<ellipse cx="540" cy="1590" rx="300" ry="20" fill="#000" opacity=".07"/>{scene}</g></g>')
    if COVER:
        head = (f'<text x="540" y="318" font-family="Y" font-weight="800" font-size="84" fill="{OUT}" text-anchor="middle">MAAŞ YATTI…</text>'
                f'<text x="540" y="418" font-family="Y" font-weight="800" font-size="84" fill="#E5484D" stroke="{OUT}" stroke-width="3" text-anchor="middle">8 SANİYE SÜRDÜ</text>')
    else:
        head = f'<text x="540" y="360" font-family="Y" font-weight="800" font-size="80" fill="{OUT}" text-anchor="middle">MAAŞ GÜNÜ BEN:</text>'
    head += f'<text x="540" y="1760" font-family="L" font-size="40" fill="#BDB5AB" text-anchor="middle" letter-spacing="12">EŞİK</text>'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
            f'<rect width="{W}" height="{H}" fill="#FFFFFF"/>' + _expand(scene + head) + '</svg>')
