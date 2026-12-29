# Maaş Günü v4 "KENDİME" — ilk sürümün çizimi, referans Reels'in duygusuyla anlatım.
# Djo – End of Beginning ~160 BPM: 1 ölçü = 1,5 sn, 12 sn = 8 ölçü; her ölçü bir çekim, kesmeler vuruşta.
# Çekimler: 1 orta (maaş dolar) · 2 geniş (pipetler sakince girer) · 3 bardak yakın (maaş eriyor) ·
# 4 yüz yakın (fark eder, kendi pipetinden çekmeye çalışır) · 5 çok yakın (KENDİME pipetinden yalnız hava) ·
# 6 yüz çok yakın (tek gözyaşı) · 7 bardak dibi yakın (gözyaşı düşer, 'tıp') · 8 geniş (yalnız, sessiz) -> 1'e döngü.
import math, sys, os
sys.path.insert(0, '/home/user/esik-araclar/karakter')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kar import OUT, _expand
import sahne_v1 as V

W, H, DUR, FPS = 1080, 1920, 12.0, 30
COVER = False; COVER_T = 3.4
S, OX, OY = V.S, V.OX, V.OY
BEAT = .375

def clamp(x, a=0, b=1): return max(a, min(b, x))
def ss(a, b, t):
    x = clamp((t - a) / (b - a)); return x * x * (3 - 2 * x)
def lerp(a, b, x): return a + (b - a) * x

# ------------------------------------------------------------------ çekimler (iç koordinatta kamera: yakınlık, merkez x, y)
SHOTS = [(0.0, 'M'), (1.5, 'W'), (3.0, 'G'), (4.5, 'F'), (6.0, 'E'), (7.5, 'F2'), (9.375, 'E2'), (10.5, 'W2')]
CAM = {'M': (1.4, 540, 930), 'E2': (2.4, 540, 1315), 'W': (1.18, 540, 994), 'W2': (1.0, 540, 1000), 'G': (1.75, 540, 1270),
       'F': (2.4, 540, 850), 'E': (2.8, 540, 1295), 'F2': (2.95, 540, 795)}
DRIFT = {'G': .03, 'F': .03, 'E': .03, 'F2': .04}   # çok hafif yaklaşma (yalnız yakın çekimlerde)

def shot(t):
    cur = SHOTS[0]
    for sh in SHOTS:
        if t >= sh[0]: cur = sh
    return cur

def camera(t):
    t0, k = shot(t) if not COVER else (0, 'W')
    z, cx, cy = CAM[k]
    z *= 1 + DRIFT.get(k, 0) * ss(t0, t0 + 1.5, t)
    return f'translate(540 960) scale({z:.4f}) translate({-cx} {-cy})'

# ------------------------------------------------------------------ yüz ifadeleri (sakin oyunculuk)
P = dict(V.P)
P.update({
 'soft':   dict(lid=.12, dx=0, dy=6, pr=8.5, spark=.9, oy=156, iy=156, my=147, smile=.8, hollow=0, wide=2),
 'glance': dict(lid=.3, dx=-3, dy=10, pr=7, spark=.3, oy=158, iy=154, my=150, smile=.1, hollow=0, wide=1),
 'worry2': dict(lid=.25, dx=0, dy=10, pr=6, spark=0, oy=162, iy=146, my=150, smile=-.5, hollow=0, wide=1),
 'sip2':   dict(lid=.6, dx=0, dy=8, pr=6, spark=0, oy=162, iy=148, my=152, smile=0, hollow=1, wide=0),
 'cry':    dict(lid=.45, dx=0, dy=10, pr=7, spark=0, oy=170, iy=144, my=154, smile=-.85, hollow=0, wide=0),
})
KEYS = [(0, 'sad'), (.25, 'sad'), (.85, 'soft'), (2.6, 'soft'), (3.1, 'glance'), (4.6, 'glance'), (5.0, 'worry2'),
        (5.35, 'worry2'), (5.6, 'sip2'), (7.45, 'sip2'), (7.75, 'cry'), (10.5, 'cry'), (11.8, 'sad'), (12, 'sad')]

def expr(t):
    for (t0, a), (t1, b) in zip(KEYS, KEYS[1:]):
        if t0 <= t <= t1:
            x = ss(t0, t1, t) if t1 > t0 else 1
            return {k: lerp(P[a][k], P[b][k], x) for k in P[a]}
    return dict(P['sad'])

def wet(t): return ss(7.8, 8.15, t) * (1 - ss(10.5, 11.8, t))

# ------------------------------------------------------------------ maaş seviyesi
def level(t):
    if t < .2: return 0
    if t < 1.1: return clamp(V.ease_out_back((t - .2) / .9, 1.2), 0, 1.03)
    if t < 2.25: return 1 - .03 * ss(1.1, 2.25, t)
    if t < 6.45: return .97 * (1 - ((t - 2.25) / 4.2) ** 1.1)
    return 0

def liquid(t):
    L = level(t)
    s = '<defs><clipPath id="gc"><path d="' + V.GLASS + '"/></clipPath>'
    s += '<linearGradient id="lq" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFD95E"/><stop offset="1" stop-color="#F3A626"/></linearGradient></defs>'
    s += '<g clip-path="url(#gc)"><path d="' + V.GLASS + '" fill="#EAF5FA" opacity=".55"/>'
    s += '<ellipse fill="#BFE6FA" opacity=".9" cx="515" cy="1550" rx="62" ry="9"/>'
    if L > .003:
        y = 1552 - L * 520
        amp = 6 if .2 < t < 1.2 else (3.5 if 2.25 < t < 6.45 else 1.5)
        x0, x1 = V.glass_x(y)
        xs = range(int(x0) - 20, int(x1) + 30, 10)
        wv = ' '.join(f'L{xx:.1f},{y + amp*math.sin(xx/38 + t*6):.1f}' for xx in xs)
        s += f'<path d="M{x0-20:.1f},1600 {wv} L{x1+30:.1f},1600 Z" fill="url(#lq)" opacity=".93"/>'
        s += (f'<path d="M{x0-20:.1f},{y+8:.1f} ' + ' '.join(f'L{xx:.1f},{y + 8 + amp*math.sin(xx/38 + t*6):.1f}' for xx in xs)
              + '" fill="none" stroke="#FFF0B8" stroke-width="8" opacity=".8"/>')
        for i in range(9):
            ph = (t * (.45 + .1 * i) + i * .37) % 1
            by = 1545 - ph * (1545 - y); bx = 420 + (i * 71) % 240 + 8 * math.sin(t * 3 + i)
            if by > y + 12:
                s += f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="{4 + i % 3 * 2}" fill="#fff" opacity=".55"/>'
    # gözyaşı düştükten sonra dipteki küçük birikinti biraz büyür
    if t >= 9.75:
        s += f'<ellipse fill="#8FD0F5" opacity=".75" cx="470" cy="1551" rx="{34*ss(9.75, 10.1, t):.1f}" ry="6"/>'
    return s + '</g>'

# ------------------------------------------------------------------ hırsız pipetler: sakin, vuruşta girer
def far(pts, k=3.2):  # dış ucu ekran dışına uzat
    (bx, by), (ox, oy) = pts[2], pts[3]
    return pts[:3] + [(bx + (ox - bx) * k, by + (oy - by) * k)]
STRAWS = [  # ad, renk, noktalar, giriş yönü, giriş, çıkış, etiket x
 ('KİRA',   '#E5484D', far([(470, 1490), (432, 1005), (414, 938), (-140, 878)]), (-1, -.11), 1.5, 6.95, 300),
 ('KART',   '#3D7DD8', far([(615, 1490), (652, 1005), (670, 938), (1220, 895)]), (1, -.08), 1.875, 7.0, 780),
 ('FATURA', '#F08C2E', far([(505, 1495), (470, 1005), (455, 948), (-140, 640)]), (-.89, -.46), 2.25, 7.05, 230),
]
ACTIVE = {'KİRA': (2.25, 6.45), 'KART': (2.625, 6.45), 'FATURA': (3.0, 6.45)}

def straw_offset(t, t_in, t_out, d):
    if t < t_in or t > t_out + .5: return None
    k = 1 - ss(t_in, t_in + .6, t) if t < t_out else ss(t_out, t_out + .5, t)
    return d[0] * k * 1150, d[1] * k * 1150

def kendime_tag():
    return V.tag(540, 1150, 'KENDİME', '#3BAA5C')

# ------------------------------------------------------------------ tüm kare
def frame_svg(t):
    tt = COVER_T if COVER else t
    e = expr(tt); w = wet(tt)
    # Memo'nun kendi pipeti (hiç maaş gelmez); boşken yalnız hava kabarcığı
    ms = V.straw([(250, 612), (250, 279)], '#FFFFFF', stripe='#3BAA5C', w=13)
    if 6.6 < tt < 7.45:
        for i in range(6):
            yy = 600 - ((tt * 2.4 + i * .2) % 1) * 320
            ms += f'<circle cx="250" cy="{yy:.1f}" r="{3.6 + (i % 2):.1f}" fill="#fff" stroke="{OUT}" stroke-width="1.6"/>'
    memo = (f'<g transform="translate({OX} {OY}) scale({S})">' + V.memo_body() + V.memo_face(e, tt, w)
            + ms + V.memo_mouth(e) + '</g>')
    hands = (f'<g transform="translate({OX} {OY}) scale({S})">'
             f'<circle class="o" fill="{V.SKIN}" cx="161" cy="458" r="19"/><circle class="o" fill="{V.SKIN}" cx="339" cy="458" r="19"/></g>')
    straws_s, tags_s = '', ''
    for name, col, pts, d, t_in, t_out, tx in STRAWS:
        off = straw_offset(tt, t_in, t_out, d)
        if off is None: continue
        a0, a1 = ACTIVE[name]
        flow = ss(a0 - .1, a0 + .15, tt) * (1 - ss(a1 - .15, a1 + .05, tt))
        pp = [(x + off[0], y + off[1]) for x, y in pts]
        straws_s += V.straw(pp, col, flow=flow, phase=tt * 170)
        if shot(tt)[1] != 'F':  # yüz yakın planında etiketler kadraj kenarında yarım kalmasın
            tags_s += V.tag(tx + off[0], V.on_line(pts[2], pts[3], tx) + off[1], name, col)
    fx = ''
    if .2 < tt < .8:  # maaş yattı: altın halka + birkaç parıltı (sessiz)
        a = (tt - .2) / .6
        fx += f'<ellipse cx="540" cy="1000" rx="{165 + 150*a:.1f}" ry="{22 + 55*a:.1f}" fill="none" stroke="#FFC93C" stroke-width="{10*(1-a)+1:.1f}" opacity="{1-a:.2f}"/>'
    for i, (sx, sy, r) in enumerate([(340, 960, 26), (745, 950, 30), (330, 1180, 20), (760, 1210, 22), (705, 870, 18)]):
        a = ss(.6, .9, tt) * (1 - ss(1.25, 1.5, tt)) * (.55 + .45 * math.sin(tt * 6 + i * 1.7))
        fx += V.star(sx, sy, r * (.8 + .2 * math.sin(tt * 5 + i)), a)
    # tek gözyaşı: göz pınarında birikir -> yanaktan yavaşça iner -> çenede bekler -> bardağa düşer
    tear = ''
    ex, ey = OX + 205 * S, OY + 212 * S          # (459, 800)
    jx, jy = OX + 200 * S, OY + 284 * S          # çene hizası (450, 929)
    def drop(x, y, r):
        return (f'<path fill="#8FD0F5" stroke="{OUT}" stroke-width="4" d="M{x:.1f},{y-r*1.7:.1f} Q{x+r:.1f},{y:.1f} {x:.1f},{y+r:.1f} '
                f'Q{x-r:.1f},{y:.1f} {x:.1f},{y-r*1.7:.1f} Z"/><circle fill="#fff" cx="{x-r*.3:.1f}" cy="{y-r*.15:.1f}" r="{r*.3:.1f}"/>')
    if 9.0 <= tt < 11.8:  # yanakta ıslak iz kalır
        tear += f'<path d="M{ex},{ey} Q{ex-7},{(ey+jy)/2:.1f} {jx},{jy}" stroke="#8FD0F5" stroke-width="7" fill="none" opacity="{.7*(1-ss(10.5, 11.8, tt)):.2f}" stroke-linecap="round"/>'
    if 8.0 < tt < 9.15:
        if tt < 8.3: x, y, r = ex, ey, 13 * ss(8.0, 8.28, tt)
        else:
            u = ss(8.3, 9.0, tt); x, y, r = lerp(ex, jx, u), lerp(ey, jy, u), 13
        if 8.3 < tt < 9.0:
            tear += f'<path d="M{ex},{ey} Q{ex-7},{(ey+y)/2:.1f} {x:.1f},{y:.1f}" stroke="#8FD0F5" stroke-width="7" fill="none" opacity=".7" stroke-linecap="round"/>'
        tear += drop(x, y, r)
    if 9.15 <= tt < 9.75:  # 9.75 = vuruş: 'tıp'
        tau = tt - 9.15; yy = jy + .5 * 3439 * tau * tau
        tear += drop(jx + 20 * tau / .6, yy, 13)
    elif 9.75 <= tt < 10.35:
        a = (tt - 9.75) / .6; cx = 470
        tear += f'<ellipse cx="{cx}" cy="1548" rx="{20+80*a:.1f}" ry="{4+11*a:.1f}" fill="none" stroke="#5DB6EA" stroke-width="4" opacity="{1-a:.2f}"/>'
        for k in (-1, 1):
            tear += f'<circle cx="{cx + k*(10+44*a):.1f}" cy="{1540 - 80*a + 130*a*a:.1f}" r="5" fill="#8FD0F5" opacity="{1-a:.2f}"/>'
    show_cal = COVER or shot(tt)[1] in ('M', 'W', 'W2')   # yakın çekimlerde takvim kenarda yarım kalmasın
    cal = '' if not show_cal else f'<g transform="translate(185 587.2) scale({1/1.18:.4f}) translate(-60 -448)">{V.calendar(0)}</g>'
    scene = (cal + f'<ellipse cx="540" cy="1590" rx="300" ry="20" fill="#000" opacity=".07"/>' + memo + straws_s
             + liquid(tt) + kendime_tag() + V.glass_front() + tags_s + hands + fx + tear)
    scene = f'<g transform="{camera(tt)}">{scene}</g>'
    bar = f'<rect x="0" y="0" width="{W}" height="440" fill="#FFFFFF"/>'
    head = f'<text x="540" y="360" font-family="Y" font-weight="800" font-size="80" fill="{OUT}" text-anchor="middle">MAAŞ GÜNÜ BEN:</text>'
    head += f'<text x="540" y="1760" font-family="L" font-size="40" fill="#BDB5AB" text-anchor="middle" letter-spacing="12">EŞİK</text>'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
            f'<rect width="{W}" height="{H}" fill="#FFFFFF"/>' + _expand(scene + bar + head) + '</svg>')
