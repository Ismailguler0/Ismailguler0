# Kerem (karakter 4) — hareketli sürüm: ifade, kollar, çocuk/yetişkin, sakal, oturuş.
# Kutu koordinatı 500x700 (kar.py ile aynı), ayak tabanı y≈650.
import math, sys
sys.path.insert(0, '/home/user/esik-araclar/karakter')
from kar import OUT

SKIN = '#E2AD86'; LID = '#D9A27A'; HAIR = '#1F1A1A'; HOOD = '#4E9A6B'; HOOD2 = '#438A5D'

def lerp(a, b, x): return a + (b - a) * x

# ------------------------------------------------------------------ ifadeler
BASE = dict(lid=.4, dx=0, dy=5, pr=6, spark=0, wet=0, bi=0, bo=0, sm=0, op=0, ew=0, eh=0)
EX = {
 'tired':  dict(),
 'hope':   dict(lid=.02, dx=-7, dy=3, pr=6.5, spark=1, bi=-5, bo=-3, sm=.55, eh=3, ew=1),
 'surp':   dict(lid=0, dx=-8, dy=-1, pr=5, spark=.3, bi=-9, bo=-7, sm=0, op=.45, eh=4),
 'pout':   dict(lid=.3, dx=-8, dy=5, pr=6, spark=.25, bi=-8, bo=4, sm=-.85, eh=1),
 'sip':    dict(lid=.45, dx=-9, dy=1, pr=6, spark=.5, bi=-4, bo=-1, eh=1),
 'bye':    dict(lid=.3, dx=-8, dy=3, pr=6, spark=.2, bi=-6, bo=3, sm=.25),
 'home':   dict(lid=.12, dx=0, dy=4, pr=6.5, spark=.8, bi=-4, bo=-3, sm=.65, eh=1),
 'wow':    dict(lid=0, dx=0, dy=8, pr=7.5, spark=1, bi=-9, bo=-6, sm=1, op=.55, eh=4, ew=1),
 'fade':   dict(lid=.35, dx=0, dy=7, pr=6, spark=0, bi=-8, bo=4, sm=-.45),
 'cry':    dict(lid=.42, dx=0, dy=8, pr=6, spark=0, wet=1, bi=-10, bo=5, sm=-.7),
 'polite': dict(lid=.3, dx=0, dy=6, pr=6, spark=0, bi=-5, bo=2, sm=.15),
}
def ex(name, **over): d = dict(BASE); d.update(EX[name]); d.update(over); return d
def mix(a, b, x): return {k: lerp(a[k], b[k], x) for k in a}

# ------------------------------------------------------------------ parçalar
_N = [0]
def eye(cx, cy, e, uid, child):
    _N[0] += 1; uid = f'{uid}{_N[0]}'
    w = (21 if child else 19) + e['ew']; h = (19 if child else 16) + e['eh']
    s = f'<clipPath id="k{uid}"><ellipse cx="{cx}" cy="{cy}" rx="{w}" ry="{h}"/></clipPath>'
    s += f'<ellipse fill="#fff" stroke="{OUT}" stroke-width="5" cx="{cx}" cy="{cy}" rx="{w}" ry="{h}"/>'
    px, py, r = cx + e['dx'], cy + e['dy'], e['pr']
    s += f'<g clip-path="url(#k{uid})"><circle fill="{OUT}" cx="{px:.1f}" cy="{py:.1f}" r="{r:.1f}"/>'
    if e['spark'] > .05:
        a = e['spark']
        s += (f'<circle fill="#fff" opacity="{a:.2f}" cx="{px+r*.4:.1f}" cy="{py-r*.4:.1f}" r="{r*.4:.1f}"/>'
              f'<circle fill="#fff" opacity="{a:.2f}" cx="{px-r*.35:.1f}" cy="{py+r*.35:.1f}" r="{r*.2:.1f}"/>')
    if e['wet'] > .02:
        wv = e['wet']
        s += f'<ellipse fill="#8FD0F5" opacity="{.8*wv:.2f}" cx="{cx}" cy="{cy+h-3}" rx="{w-2}" ry="{5*wv:.1f}"/>'
        s += f'<circle fill="#fff" opacity="{wv:.2f}" cx="{px+r*.45:.1f}" cy="{py-r*.45:.1f}" r="{r*.5:.1f}"/>'
    s += '</g>'
    lid = e['lid']
    if lid > .02:
        ly = cy - h + 2 * h * lid
        s += (f'<path fill="{LID}" stroke="{OUT}" stroke-width="5" stroke-linejoin="round" d="M{cx-w-1},{ly:.1f} L{cx-w-1},{cy-2} '
              f'Q{cx-w},{cy-h-2} {cx},{cy-h-2} Q{cx+w},{cy-h-2} {cx+w+1},{cy-2} L{cx+w+1},{ly:.1f} Z"/>')
    return s

def mouth(e):
    sm, op = e['sm'], e['op']
    if op > .05 and sm > .3:
        d = 26 * op + 6
        return (f'<path fill="#5A1F1A" stroke="{OUT}" stroke-width="5" stroke-linejoin="round" '
                f'd="M232,256 Q250,{258+2*sm:.1f} 268,256 Q266,{256+d:.1f} 250,{258+d:.1f} Q234,{256+d:.1f} 232,256 Z"/>'
                f'<path fill="#fff" d="M238,259 L262,259 L260,265 L240,265 Z"/>'
                f'<ellipse fill="#E06A5E" cx="250" cy="{256+d*.82:.1f}" rx="9" ry="{3+3*op:.1f}"/>')
    if op > .05:
        return f'<ellipse fill="#5A1F1A" stroke="{OUT}" stroke-width="4.5" cx="250" cy="266" rx="{7+5*op:.1f}" ry="{5+9*op:.1f}"/>'
    a = abs(sm)
    return (f'<path fill="none" stroke="{OUT}" stroke-width="5" stroke-linecap="round" '
            f'd="M{236-5*a:.1f},{262-4*sm:.1f} Q250,{262+14*sm:.1f} {264+5*a:.1f},{262-4*sm:.1f}"/>')

def head(e, child=False, stubble=0, bags=True):
    s = (f'<ellipse fill="{SKIN}" stroke="{OUT}" stroke-width="6" cx="170" cy="204" rx="15" ry="21"/>'
         f'<ellipse fill="{SKIN}" stroke="{OUT}" stroke-width="6" cx="330" cy="204" rx="15" ry="21"/>'
         f'<path fill="{SKIN}" stroke="{OUT}" stroke-width="6" stroke-linejoin="round" d="M174,188 Q174,108 250,104 Q326,108 326,188 Q328,248 298,270 Q250,290 202,270 Q172,248 174,188 Z"/>')
    if stubble > .02:
        s += (f'<path fill="#4A5868" opacity="{.26*stubble:.2f}" d="M180,222 Q186,258 206,272 Q250,292 294,272 Q314,258 320,222 '
              f'Q306,246 284,250 Q266,244 250,246 Q234,244 216,250 Q194,246 180,222 Z"/>')
        for i in range(14):
            x = 196 + i * 8.3; y = 262 + 10 * math.sin(i * 1.7) + (6 if 4 < i < 10 else 0)
            s += f'<circle fill="#3C4654" opacity="{.35*stubble:.2f}" cx="{x:.1f}" cy="{y:.1f}" r="1.8"/>'
    s += (f'<path fill="{HAIR}" stroke="{OUT}" stroke-width="6" stroke-linejoin="round" d="M168,196 Q150,150 170,118 L162,96 Q196,108 200,90 Q222,104 236,70 Q252,96 276,78 '
          f'Q284,100 318,92 Q312,110 336,118 Q342,156 332,196 Q324,162 306,146 Q300,164 282,150 Q270,170 252,150 Q236,170 222,150 Q206,166 196,148 Q180,164 168,196 Z"/>')
    if bags and not child:
        s += '<path fill="#7D6B9A" opacity=".40" d="M196,216 Q216,228 236,216 Q232,234 216,234 Q200,234 196,216 Z M264,216 Q284,228 304,216 Q300,234 284,234 Q268,234 264,216 Z"/>'
    if child:
        s += '<ellipse fill="#F09A8A" opacity=".35" cx="196" cy="238" rx="15" ry="9"/><ellipse fill="#F09A8A" opacity=".35" cx="304" cy="238" rx="15" ry="9"/>'
    s += eye(216, 196, e, 'L', child) + eye(284, 196, e, 'R', child)
    bi, bo = e['bi'], e['bo']
    s += (f'<path fill="none" stroke="{HAIR}" stroke-width="8" stroke-linecap="round" d="M196,{166+bo:.1f} L236,{170+bi:.1f}"/>'
          f'<path fill="none" stroke="{HAIR}" stroke-width="8" stroke-linecap="round" d="M264,{170+bi:.1f} L304,{166+bo:.1f}"/>')
    s += f'<path fill="none" stroke="{OUT}" stroke-width="4" stroke-linecap="round" d="M250,214 Q240,236 252,240"/>'
    return s + mouth(e)

def arm(side, ang, hand=True):
    """side 'L' (ekranda sol), 'R'. ang derece: + değer kolu dışarı/yukarı açar."""
    if side == 'L':
        sl = 'M178,330 Q150,376 150,446 L182,450 Q184,396 200,358 Z'; h = (166, 462); pv = (182, 338); a = ang
    else:
        sl = 'M322,330 Q350,376 350,446 L318,450 Q316,396 300,358 Z'; h = (334, 462); pv = (318, 338); a = -ang
    s = f'<g transform="rotate({a:.1f} {pv[0]} {pv[1]})"><path fill="{HOOD}" stroke="{OUT}" stroke-width="6" stroke-linejoin="round" d="{sl}"/>'
    if hand: s += f'<circle fill="{SKIN}" stroke="{OUT}" stroke-width="6" cx="{h[0]}" cy="{h[1]}" r="17"/>'
    return s + '</g>'

def hand_box(side, ang):
    """Kutu koordinatında el merkezi."""
    if side == 'L': hx, hy, px, py, a = 166, 462, 182, 338, ang
    else: hx, hy, px, py, a = 334, 462, 318, 338, -ang
    r = math.radians(a); dx, dy = hx - px, hy - py
    return px + dx * math.cos(r) - dy * math.sin(r), py + dx * math.sin(r) + dy * math.cos(r)

DROP = 46   # oturunca üst gövde bu kadar aşağı iner (kutu birimi)

def legs(sit=False):
    if not sit:
        return (f'<path fill="#FFFFFF" stroke="{OUT}" stroke-width="6" stroke-linejoin="round" d="M196,624 Q164,628 160,648 Q176,660 230,656 Q240,646 236,624 Z"/>'
                f'<path fill="#FFFFFF" stroke="{OUT}" stroke-width="6" stroke-linejoin="round" d="M304,624 Q336,628 340,648 Q324,660 270,656 Q260,646 264,624 Z"/>'
                f'<path stroke="#E04B3C" stroke-width="6" d="M168,650 L228,650 M272,650 L332,650"/>'
                f'<path fill="#44649A" stroke="{OUT}" stroke-width="6" stroke-linejoin="round" d="M182,450 L318,450 L314,630 L266,630 L254,515 L246,515 L234,630 L186,630 Z"/>'
                f'<path fill="none" stroke="#36527F" stroke-width="3" d="M214,560 l10,6 M286,560 l-10,6"/>')
    # oturuş (önden): kucak (kısalan uyluklar), dik baldırlar, ayaklar bitişik
    return (f'<path fill="#FFFFFF" stroke="{OUT}" stroke-width="6" stroke-linejoin="round" d="M206,624 Q180,628 178,648 Q190,660 238,656 Q246,646 244,624 Z"/>'
            f'<path fill="#FFFFFF" stroke="{OUT}" stroke-width="6" stroke-linejoin="round" d="M294,624 Q320,628 322,648 Q310,660 262,656 Q254,646 256,624 Z"/>'
            f'<path stroke="#E04B3C" stroke-width="6" d="M186,650 L236,650 M264,650 L314,650"/>'
            f'<path fill="#44649A" stroke="{OUT}" stroke-width="6" stroke-linejoin="round" d="M206,540 L246,540 L244,630 L208,630 Z M254,540 L294,540 L292,630 L256,630 Z"/>'
            f'<path fill="#4F70A8" stroke="{OUT}" stroke-width="6" stroke-linejoin="round" d="M178,488 L322,488 L328,540 Q324,562 298,564 L262,564 Q250,558 238,564 L202,564 Q176,562 172,540 Z"/>'
            f'<path fill="none" stroke="#36527F" stroke-width="3" d="M250,500 L250,556"/>')

def torso(gear=True):
    s = f'<path fill="{SKIN}" stroke="{OUT}" stroke-width="6" stroke-linejoin="round" d="M230,262 L270,262 L272,298 L228,298 Z"/>'
    s += (f'<path fill="{HOOD}" stroke="{OUT}" stroke-width="6" stroke-linejoin="round" d="M174,336 Q176,302 212,292 L288,292 Q324,302 326,336 L332,462 Q250,478 168,462 Z"/>'
          f'<path fill="{HOOD2}" stroke="{OUT}" stroke-width="6" stroke-linejoin="round" d="M206,394 L294,394 L300,446 L200,446 Z"/>'
          f'<path fill="{HOOD2}" stroke="{OUT}" stroke-width="6" stroke-linejoin="round" d="M196,296 Q250,338 304,296 Q316,318 300,326 Q250,354 200,326 Q184,318 196,296 Z"/>'
          f'<path fill="none" stroke="#F4F4F4" stroke-width="4" stroke-linecap="round" d="M236,334 L232,378 M264,334 L268,378"/>')
    if gear:
        s += (f'<path fill="#E9783A" stroke="{OUT}" stroke-width="6" stroke-linejoin="round" d="M190,300 L206,304 L204,452 L188,452 Z"/>'
              f'<path fill="#E9783A" stroke="{OUT}" stroke-width="6" stroke-linejoin="round" d="M310,300 L294,304 L296,452 L312,452 Z"/>'
              f'<path fill="#22232A" stroke="{OUT}" stroke-width="6" stroke-linejoin="round" d="M204,292 Q250,318 296,292 L300,302 Q250,332 200,302 Z"/>'
              f'<ellipse fill="#E04B3C" stroke="{OUT}" stroke-width="6" cx="206" cy="286" rx="16" ry="20"/>'
              f'<ellipse fill="#E04B3C" stroke="{OUT}" stroke-width="6" cx="294" cy="286" rx="16" ry="20"/>')
    return s

SH = {'L': (184, 342), 'R': (316, 342)}
def ik(side, hand, l1=82, l2=92):
    """Omuzdan ele iki parçalı kol: dirsek dışa/aşağı."""
    sx, sy = SH[side]; hx, hy = hand
    dx, dy = hx - sx, hy - sy; d = min(math.hypot(dx, dy), l1 + l2 - 1); d = max(d, abs(l1 - l2) + 1)
    a = math.atan2(dy, dx); b = math.acos((l1 * l1 + d * d - l2 * l2) / (2 * l1 * d))
    sgn = 1 if side == 'L' else -1      # sol kolda dirsek sola, sağda sağa
    ea = a + sgn * b
    return sx + l1 * math.cos(ea), sy + l1 * math.sin(ea)

def bent_arm(side, hand, hand_r=17, elbow=None):
    ex_, ey_ = elbow if elbow else ik(side, hand)
    sx, sy = SH[side]; hx, hy = hand
    d = f'M{sx},{sy} L{ex_:.1f},{ey_:.1f} L{hx:.1f},{hy:.1f}'
    return (f'<path d="{d}" fill="none" stroke="{OUT}" stroke-width="40" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="{HOOD}" stroke-width="32" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<circle fill="{SKIN}" stroke="{OUT}" stroke-width="6" cx="{hx:.1f}" cy="{hy:.1f}" r="{hand_r}"/>')

KG = False
def holes_body(gear):
    s = ''
    for x in range(192, 312, 11): s += f'<circle cx="{x}" cy="{450 + 4*((x-250)/60)**2:.1f}" r="2.6" fill="#FFFFFF"/>'
    for x in range(214, 290, 10): s += f'<circle cx="{x}" cy="404" r="2.2" fill="#FFFFFF"/>'
    for i in range(7):
        a = math.pi * (.15 + .7 * i / 6)
        s += f'<circle cx="{250 - 50*math.cos(a):.1f}" cy="{312 + 20*math.sin(a):.1f}" r="2.2" fill="#FFFFFF"/>'
    return s

def holes_legs(sit):
    if sit: return ''.join(f'<circle cx="{x}" cy="{y}" r="2.3" fill="#FFFFFF"/>' for y in (590, 610) for x in (226, 274))
    return ''.join(f'<circle cx="{x}" cy="{y}" r="2.3" fill="#FFFFFF"/>' for y in range(480, 612, 16) for x in (198, 302))

def kerem(e, armL=0, armR=0, stubble=0, gear=True, sit=False, hands=None, front='', over=''):
    """hands=(sol_el, sag_el) verilirse kollar bükülü çizilir (gövdenin önünde).
    front: kolların arkasında, gövdenin önünde (ör. bardak tabağı); over: en üstte (ör. elde tutulan bardak)."""
    up = ''
    if hands is None:
        up += arm('L', armL) + arm('R', armR) + torso(gear)
    else:
        up += torso(gear)
    up += head(e, False, stubble)
    if hands is not None:
        up += front + bent_arm('L', hands[0]) + bent_arm('R', hands[1])
    if KG:   # Karagöz: deri figürde süs delikleri + kol eklemi perçinleri
        up += holes_body(gear) + ''.join(f'<circle cx="{x}" cy="{y}" r="7" fill="#3A2216"/><circle cx="{x}" cy="{y}" r="2.6" fill="#D9B27A"/>' for x, y in SH.values())
    up += over
    dy = DROP if sit else 0
    return legs(sit) + (holes_legs(sit) if KG else '') + f'<g transform="translate(0 {dy})">{up}</g>'

def place(x, y, k):
    """Ayak ortası (250, 656) -> ekran (x, y), ölçek k."""
    return f'translate({x:.1f} {y:.1f}) scale({k:.4f}) translate(-250 -656)'

def to_screen(bx, by, x, y, k, sit=False):
    return x + (bx - 250) * k, y + (by + (DROP if sit else 0) - 656) * k

def reach(target, x, y, k, side='R'):
    """Düz kolu ekrandaki hedefe çevir: en yakın açıyı ara."""
    best = None
    for a10 in range(-300, 1800, 5):
        a = a10 / 10
        hx, hy = hand_box(side, a)
        sx, sy = to_screen(hx, hy, x, y, k)
        d = (sx - target[0]) ** 2 + (sy - target[1]) ** 2
        if best is None or d < best[0]: best = (d, a)
    return best[1]
