# Misafir Bardağı: eşyalar (ekran ya da yerel koordinat, düz renk + koyu kontur).
import math, sys
sys.path.insert(0, '/home/user/esik-araclar/karakter')
from kar import OUT

KG = False
GOLD = '#E8B83E'; GOLD2 = '#C9952A'; WOOD = '#B57840'; WOOD2 = '#9C6634'; WOOD3 = '#C98A4E'
GLASS_F = '#E3F1F8'; TEA1 = '#C8501F'; TEA2 = '#8E2A12'; MSKIN = '#E8B48F'
UID = [0]
def uid(): UID[0] += 1; return f'u{UID[0]}'

def o(sw=6): return f'stroke="{OUT}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"'

# ------------------------------------------------------------------ ince belli (yaldızlı) çay bardağı — taban ortası (0,0)
# Gerçek profil (skill): yükseklik ≈ 2.5 × ağız yarıçapı; altta yuvarlak gövde, %60'ta ince bel, ağız dışa açılır.
YS = [0, .03, .10, .22, .32, .44, .56, .64, .76, .88, .97, 1]
RS = [.50, .70, .84, .90, .88, .76, .64, .64, .74, .88, .98, 1]
GR, GH = 36, 90
def _cr(pts, n=6):
    out = []
    m = len(pts)
    for i in range(m - 1):
        p0 = pts[max(0, i - 1)]; p1 = pts[i]; p2 = pts[i + 1]; p3 = pts[min(m - 1, i + 2)]
        for j in range(n):
            t = j / n; t2, t3 = t * t, t * t * t
            out.append(tuple(.5 * (2 * p1[k] + (-p0[k] + p2[k]) * t + (2 * p0[k] - 5 * p1[k] + 4 * p2[k] - p3[k]) * t2
                                   + (-p0[k] + 3 * p1[k] - 3 * p2[k] + p3[k]) * t3) for k in range(2)))
    out.append(pts[-1]); return out
_RIGHT = _cr([(GR * r, -GH * y) for y, r in zip(YS, RS)])
TULIP = 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in _RIGHT + [(-x, y) for x, y in reversed(_RIGHT)]) + ' Z'
def glass_r(fy):  # yükseklik oranında yarıçap
    for (y0, r0), (y1, r1) in zip(zip(YS, RS), zip(YS[1:], RS[1:])):
        if fy <= y1: return GR * (r0 + (r1 - r0) * (fy - y0) / (y1 - y0 + 1e-9))
    return GR

def tea_glass(x, y, s=1.0, tea=0.0, gold=True, ripple=None, spoon=False, sw=4):
    i = uid()
    g = f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.4f})">'
    g += (f'<defs><clipPath id="c{i}"><path d="{TULIP}"/></clipPath>'
          f'<radialGradient id="t{i}" cx=".5" cy=".62" r=".7"><stop offset="0" stop-color="#C8461A"/><stop offset=".55" stop-color="#7E1E0C"/>'
          f'<stop offset="1" stop-color="#3A0C06"/></radialGradient></defs>')
    g += f'<path d="{TULIP}" fill="#DCEBF2" opacity=".55"/>'
    ty = -GH * .86 * tea / .86 if tea > 0 else 0
    if spoon:  # kaşık: yüzeyin üstünde düz, altında kırılmış (kaymış) görünür
        g += (f'<path d="M8,{ty:.1f} L22,{-GH-34}" stroke="#2B1D18" stroke-width="6.5" stroke-linecap="round"/>'
              f'<path d="M8,{ty:.1f} L22,{-GH-34}" stroke="#D9DEE5" stroke-width="3.5" stroke-linecap="round"/>')
    if tea > 0:
        g += f'<g clip-path="url(#c{i})"><rect x="-50" y="{ty:.1f}" width="100" height="{-ty+4:.1f}" fill="url(#t{i})"/>'
        if spoon:
            g += f'<path d="M2,-6 L7,{ty:.1f}" stroke="#B8B0A4" stroke-width="4" stroke-linecap="round" opacity=".7"/><ellipse cx="1" cy="-9" rx="5" ry="8" fill="#B8B0A4" opacity=".6"/>'
        rr = glass_r(tea * .86 / .86 if tea < 1 else 1)
        g += f'<ellipse cx="0" cy="{ty:.1f}" rx="{rr:.1f}" ry="{2.6:.1f}" fill="#B4441E"/>'
        if ripple is not None:
            a = ripple
            g += f'<ellipse cx="-3" cy="{ty:.1f}" rx="{4+26*a:.1f}" ry="{1.6+2.4*a:.1f}" fill="none" stroke="#FFE2C0" stroke-width="{3.6-1.6*a:.1f}" opacity="{1-.8*a:.2f}"/>'
            if a > .3: g += f'<ellipse cx="-3" cy="{ty:.1f}" rx="{(a-.3)*30:.1f}" ry="{1.2+(a-.3)*3:.1f}" fill="none" stroke="#FFE2C0" stroke-width="2.4" opacity="{1-a:.2f}"/>'
            if a < .35:
                for k in (-1, 1): g += f'<circle cx="{-3+k*(3+14*a):.1f}" cy="{ty-5-32*a+80*a*a:.1f}" r="2.6" fill="#C8461A"/>'
        g += '</g>'
    # cam parlamaları
    g += f'<path d="M-22,-84 C-19,-70 -15,-62 -16,-52" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" opacity=".9"/>'
    g += f'<path d="M-25,-32 C-28,-22 -27,-14 -23,-7" fill="none" stroke="#fff" stroke-width="3.5" stroke-linecap="round" opacity=".7"/>'
    g += f'<path d="M24,-30 C26,-22 25,-15 22,-9" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" opacity=".5"/>'
    if gold:
        g += f'<path d="M{-GR},-{GH} L{GR},-{GH} L{GR*.97:.1f},-{GH*.955:.1f} L{-GR*.97:.1f},-{GH*.955:.1f} Z" fill="{GOLD}"/>'
        yb = -GH * .80; rb = glass_r(.80)
        g += f'<path d="M{-rb:.1f},{yb:.1f} Q0,{yb+3:.1f} {rb:.1f},{yb:.1f}" fill="none" stroke="{GOLD}" stroke-width="2.4"/>'
        for k in range(-3, 4):
            g += f'<circle cx="{k*rb/3.6:.1f}" cy="{yb-5:.1f}" r="1.8" fill="{GOLD}"/>'
        g += f'<path d="M{-GR*.5},-1 L{GR*.5},-1" stroke="{GOLD}" stroke-width="3"/>'
    g += f'<path d="{TULIP}" fill="none" {o(sw)}/>'
    g += f'<ellipse cx="0" cy="-{GH}" rx="{GR}" ry="4" fill="none" {o(sw-1)}/>'
    return g + '</g>'

def saucer(x, y, s=1.0, sugar=0):
    g = f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.4f})">'
    g += f'<ellipse cx="0" cy="4" rx="74" ry="17" fill="#F4F1EA" {o(4)}/>'
    g += f'<ellipse cx="0" cy="3" rx="64" ry="12" fill="none" stroke="{GOLD}" stroke-width="2.5"/>'
    for k in range(10):  # kırmızı benekler
        a = k / 10 * 2 * math.pi
        g += f'<ellipse cx="{69*math.cos(a):.1f}" cy="{4+15.5*math.sin(a):.1f}" rx="3.6" ry="2.2" fill="#C0392B"/>'
    g += f'<ellipse cx="0" cy="3" rx="24" ry="5.5" fill="#E6E1D6"/>'
    for k in range(sugar):
        sx = 38 + k * 18
        g += f'<rect x="{sx-8}" y="{-13-k*3}" width="17" height="15" rx="2.5" fill="#FFFFFF" {o(3)}/>'
    return g + '</g>'

# ------------------------------------------------------------------ reçel kavanozundan bozma bardak (kenarı kırık) — taban ortası (0,0)
JAR = 'M-46,-104 L-46,-9 Q-46,0 -37,0 L37,0 Q46,0 46,-9 L46,-104 Z'
def jar_glass(x, y, s=1.0, tea=0.0, upside=False, dust=0.0, sw=5):
    i = uid()
    g = f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.4f})">'
    if upside: g += '<g transform="translate(0 -104) scale(1 -1)">'
    g += f'<defs><clipPath id="c{i}"><path d="{JAR}"/></clipPath><linearGradient id="t{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{TEA1}"/><stop offset="1" stop-color="{TEA2}"/></linearGradient></defs>'
    g += f'<path d="{JAR}" fill="#E8F1EC" opacity=".8"/>'
    if tea > 0:
        ty = -6 - 80 * tea
        g += f'<g clip-path="url(#c{i})"><rect x="-50" y="{ty:.1f}" width="100" height="120" fill="url(#t{i})"/><ellipse cx="0" cy="{ty:.1f}" rx="50" ry="4" fill="#E07A3E"/></g>'
    g += f'<path d="M-46,-94 Q0,-88 46,-94 M-46,-84 Q0,-78 46,-84" fill="none" stroke="#9DB7AA" stroke-width="4"/>'
    g += f'<path d="M-34,-74 L-34,-16" stroke="#fff" stroke-width="6" stroke-linecap="round" opacity=".8"/>'
    g += f'<path d="{JAR}" fill="none" {o(sw)}/>'
    g += f'<ellipse cx="0" cy="-104" rx="46" ry="6" fill="none" {o(sw-1.5)}/>'
    # kırık kenar
    g += f'<path d="M14,-110 L22,-94 L30,-110 Z" fill="#FFFFFF" stroke="none"/><path d="M14,-108 L22,-94 L30,-108" fill="none" {o(sw-1)}/>'
    if upside: g += '</g>'
    if dust > 0:  # ters dururken üstteki (taban) kalın toz + camda gri pus
        g += f'<path d="{JAR}" fill="#A9A293" opacity="{.35*dust:.2f}"/>'
        g += (f'<path d="M-50,-102 Q-40,-124 -10,-122 Q20,-128 50,-102 Z" fill="#B3AB9D" stroke="#8E877C" stroke-width="3" opacity="{dust:.2f}"/>')
        for k in range(9):
            g += f'<circle cx="{-38+k*9.5}" cy="{-112-(k%3)*3}" r="{2.2+(k%2)}" fill="#7E776C" opacity="{dust:.2f}"/>'
        for k in range(7):
            g += f'<circle cx="{-40+k*13}" cy="{-30-(k*23)%60}" r="2.4" fill="#8E877C" opacity="{.8*dust:.2f}"/>'
    return g + '</g>'

# ------------------------------------------------------------------ dantel (kenarı fistolu beyaz örtü) — yatay şerit
def lace_strip(x0, x1, y, drop=46, r=14, fill='#FFFFFF'):
    n = max(2, int((x1 - x0) / (2 * r)))
    w = (x1 - x0) / n
    d = f'M{x0},{y} L{x1},{y} L{x1},{y+drop-r}'
    for k in range(n):
        xa = x1 - k * w; xb = xa - w
        d += f' Q{xa - w/2:.1f},{y+drop+r*.9:.1f} {xb:.1f},{y+drop-r:.1f}'
    d += ' Z'
    s = f'<path d="{d}" fill="{fill}" {o(4)}/>'
    for k in range(n):
        cx = x0 + (k + .5) * w
        s += f'<circle cx="{cx:.1f}" cy="{y+drop-r*.6:.1f}" r="{r*.32:.1f}" fill="none" stroke="#C9C2B6" stroke-width="2.5"/>'
        s += f'<circle cx="{cx:.1f}" cy="{y+drop*.45:.1f}" r="{r*.22:.1f}" fill="#E4DED3"/>'
    return s

def note_svg(x0=254):
    """Büfenin sağ camına bantlı 'MİSAFİRE' notu (büfe yerel koordinatı)."""
    return (f'<g transform="rotate(-4 {x0+120} 240)"><rect x="{x0+28}" y="196" width="184" height="86" rx="4" fill="#FFF8E6" {o(4)}/>'
            f'<rect x="{x0+16}" y="186" width="44" height="18" fill="#F4E7B8" opacity=".9" transform="rotate(-18 {x0+38} 195)"/>'
            f'<rect x="{x0+182}" y="186" width="44" height="18" fill="#F4E7B8" opacity=".9" transform="rotate(18 {x0+204} 195)"/>'
            f'<text x="{x0+120}" y="256" font-family="Y" font-weight="800" font-size="36" fill="#C0392B" text-anchor="middle">MİSAFİRE</text></g>')

# ------------------------------------------------------------------ büfe (vitrin): yerel 520 x 1180, üst (0,0)
SHELF1 = [(78, 'g'), (176, 'g'), (344, 'bowl'), (452, 'g')]
SHELF2 = [(84, 'g'), (186, 'g'), (300, 'g'), (420, 'g')]   # 420 = Kerem'in uzandığı
def bufe(open_=0.0, missing=None, note=True, sparkle_t=None, inner_extra=''):
    """open_: sol cam kapak sağa kaymış (1 = açık). missing: alt rafta olmayan bardak (x)."""
    s = f'<rect x="0" y="40" width="520" height="1090" rx="10" fill="{WOOD}" {o(7)}/>'
    s += f'<rect x="-14" y="22" width="548" height="30" rx="8" fill="{WOOD3}" {o(7)}/>'
    s += lace_strip(70, 450, 22, drop=52, r=16)
    # iç bölme
    s += f'<rect x="24" y="66" width="472" height="640" rx="6" fill="#6A4A34" {o(6)}/>'
    s += '<rect x="40" y="80" width="440" height="270" fill="#8A6A4E" opacity=".35"/><rect x="40" y="380" width="440" height="300" fill="#8A6A4E" opacity=".35"/>'
    for (sy, row) in ((356, SHELF1), (690, SHELF2)):
        s += f'<rect x="24" y="{sy}" width="472" height="16" fill="{WOOD3}" {o(5)}/>'
        for (gx, kind) in row:
            if missing is not None and abs(gx - missing) < 1 and sy == 690: continue
            if kind == 'g': s += tea_glass(gx, sy, 1.05)
            else:
                s += (f'<path d="M{gx-70},{sy-70} Q{gx},{sy+8} {gx+70},{sy-70} Z" fill="#DDEFF7" {o(5)}/>'
                      f'<path d="M{gx-58},{sy-62} L{gx-40},{sy-40} M{gx-20},{sy-36} L{gx},{sy-24} M{gx+20},{sy-36} L{gx+40},{sy-48}" stroke="#fff" stroke-width="5" stroke-linecap="round"/>'
                      f'<rect x="{gx-16}" y="{sy-12}" width="32" height="12" fill="#DDEFF7" {o(4)}/>')
    s += inner_extra
    if sparkle_t is not None:
        for k, (sx, sy) in enumerate([(78, 250), (186, 590), (452, 250), (300, 600), (176, 262)]):
            a = max(0, math.sin(sparkle_t * 5 + k * 1.9)) ** 3
            if a > .03: s += sparkle(sx + 18, sy - 70, 22 * (.6 + .4 * a), a)
    # cam kapaklar
    def panel(x0, nt):
        p = (f'<rect x="{x0}" y="70" width="240" height="632" fill="#BFE3F2" opacity=".26"/>'
             f'<rect x="{x0}" y="70" width="240" height="632" fill="none" stroke="{WOOD2}" stroke-width="12"/>'
             f'<path d="M{x0+40},120 L{x0+110},70 M{x0+30},200 L{x0+180},90 M{x0+150},690 L{x0+230},630" stroke="#fff" stroke-width="7" stroke-linecap="round" opacity=".55"/>'
             f'<rect x="{x0}" y="70" width="240" height="632" fill="none" {o(4)}/>')
        if nt: p += note_svg(x0)
        return p
    s += panel(254, note)                 # sağ kapak (arka ray) sabit, notlu
    s += panel(26 + 228 * open_, False)   # sol kapak (ön ray) sağa kayar
    if KG:
        for x in range(20, 510, 16): s += f'<circle cx="{x}" cy="37" r="3" fill="#FFFFFF"/>'
        for x in range(60, 470, 22): s += f'<circle cx="{x}" cy="1118" r="3" fill="#FFFFFF"/>'
    # alt dolap
    s += f'<rect x="24" y="726" width="472" height="380" rx="6" fill="{WOOD3}" {o(6)}/>'
    s += f'<path d="M260,726 L260,1106" {o(6)}/>'
    for kx in (232, 288):
        s += f'<circle cx="{kx}" cy="916" r="12" fill="{GOLD}" {o(4)}/>'
    s += f'<path d="M60,760 L224,760 L224,1070 L60,1070 Z M296,760 L460,760 L460,1070 L296,1070 Z" fill="none" stroke="{WOOD2}" stroke-width="5"/>'
    for lx in (30, 460):
        s += f'<rect x="{lx}" y="1128" width="30" height="52" rx="6" fill="{WOOD2}" {o(6)}/>'
    return s

def sparkle(x, y, r, a=1.0):
    k = r * .28
    return (f'<path fill="#FFE27A" stroke="{OUT}" stroke-width="4" opacity="{a:.2f}" '
            f'd="M{x},{y-r} Q{x+k},{y-k} {x+r},{y} Q{x+k},{y+k} {x},{y+r} Q{x-k},{y+k} {x-r},{y} Q{x-k},{y-k} {x},{y-r} Z"/>')

# ------------------------------------------------------------------ annenin kolu (bilezikli), ekrandan girer
def mom_arm(x0, y0, x1, y1, pose='grip', k=1.0, under=''):
    """(x0,y0) ekran dışı omuz tarafı, (x1,y1) bilek. El, kol yönünde ileri uzanır. under: elin altına çizilecek şey."""
    ang = math.atan2(y1 - y0, x1 - x0); deg = math.degrees(ang)
    nx, ny = -math.sin(ang), math.cos(ang)
    w0, w1 = 62 * k, 44 * k
    pts = [(x0 + nx * w0, y0 + ny * w0), (x1 + nx * w1, y1 + ny * w1), (x1 - nx * w1, y1 - ny * w1), (x0 - nx * w0, y0 - ny * w0)]
    s = '<path d="M' + ' L'.join(f'{a:.1f},{b:.1f}' for a, b in pts) + f' Z" fill="#8E4A7A" {o(6)}/>'
    L = math.hypot(x1 - x0, y1 - y0)
    for j in range(int(L / (34 * k))):  # çiçekli kumaş
        t = (j + .5) * 34 * k / L
        for side in (-.5, .45):
            px = x0 + (x1 - x0) * t + nx * w0 * side * (1 - .3 * t); py = y0 + (y1 - y0) * t + ny * w0 * side * (1 - .3 * t)
            s += f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{5*k:.1f}" fill="#F3D9E6"/>'
    hs = f'<g transform="translate({x1:.1f} {y1:.1f}) rotate({deg:.1f}) scale({k:.4f})">'
    hs += f'<rect x="-34" y="-46" width="30" height="92" rx="10" fill="#A85E92" {o(6)}/>'          # manşet
    hs += under
    hs += f'<path d="M-6,-34 Q30,-44 60,-32 L64,32 Q30,44 -6,34 Z" fill="{MSKIN}" {o(6)}/>'
    for bx in (6, 22, 38):  # bilezikler
        hs += f'<ellipse cx="{bx}" cy="0" rx="9" ry="41" fill="{GOLD}" {o(5)}/><path d="M{bx-3},-30 L{bx-3},-6" stroke="#FFF3B8" stroke-width="4" stroke-linecap="round"/>'
    if pose == 'open':
        for j, fy in enumerate((-27, -9, 9, 27)):
            ln = 104 - abs(fy) * .5
            hs += f'<rect x="54" y="{fy-9}" width="{ln-54:.1f}" height="18" rx="9" fill="{MSKIN}" {o(5)}/>'
        hs += f'<path d="M30,-34 Q52,-60 78,-56 Q86,-48 74,-42 Q56,-40 46,-26 Z" fill="{MSKIN}" {o(5)}/>'
    else:  # grip / bottle: parmaklar kıvrık, nesne (88,0) noktasında
        for j, fy in enumerate((-24, -8, 8, 24)):
            hs += f'<path d="M56,{fy-8} L84,{fy-8} Q96,{fy} 84,{fy+8} L56,{fy+8} Z" fill="{MSKIN}" {o(5)}/>'
        hs += f'<path d="M34,-32 Q60,-54 92,-44 Q100,-36 90,-30 Q66,-30 52,-18 Z" fill="{MSKIN}" {o(5)}/>'
    hs += f'<path d="M22,30 L22,-30" fill="none"/>'
    return s + hs + '</g>'

def grip_point(x0, y0, x1, y1, k=1.0, d=88):
    ang = math.atan2(y1 - y0, x1 - x0)
    return x1 + math.cos(ang) * d * k, y1 + math.sin(ang) * d * k

# ------------------------------------------------------------------ kapı (içeriden, menteşe solda), çerçeve dahil
def door_frame(x, y, w, h):
    return (f'<rect x="{x-34}" y="{y-34}" width="{w+68}" height="{h+34}" fill="#8A5A34" {o(7)}/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#E9E6E1" {o(5)}/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h*.55}" fill="#F3F1ED"/>'
            f'<path d="M{x+w*.15},{y+h*.62} L{x+w*.95},{y+h*.38} M{x+w*.15},{y+h*.66} L{x+w*.95},{y+h*.42}" stroke="#B8B3AB" stroke-width="10"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" {o(5)}/>')

def door_panel(x, y, w, h, open_):
    """open_ 0 kapalı, 1 tam açık (panel menteşe tarafında daralır)."""
    pw = w * (1 - .86 * open_); e = 34 * open_
    s = f'<path d="M{x},{y} L{x+pw:.1f},{y-e:.1f} L{x+pw:.1f},{y+h+e:.1f} L{x},{y+h} Z" fill="#9C6634" {o(7)}/>'
    if open_ < .7:
        sc = pw / w
        s += f'<g transform="translate({x} {y}) scale({sc:.4f} 1)">'
        s += f'<rect x="{w*.12:.1f}" y="{h*.08:.1f}" width="{w*.76:.1f}" height="{h*.36:.1f}" rx="6" fill="none" stroke="#7E4F28" stroke-width="7"/>'
        s += f'<rect x="{w*.12:.1f}" y="{h*.52:.1f}" width="{w*.76:.1f}" height="{h*.40:.1f}" rx="6" fill="none" stroke="#7E4F28" stroke-width="7"/>'
        s += f'<circle cx="{w*.5:.1f}" cy="{h*.30:.1f}" r="10" fill="#D9C27A" {o(4)}/>'
        s += f'<rect x="{w*.80:.1f}" y="{h*.47:.1f}" width="52" height="16" rx="8" fill="{GOLD}" {o(4)}/>'
        s += '</g>'
    return s

# ------------------------------------------------------------------ valiz, etiket
def suitcase(x, y, s=1.0, tag=None, handle_up=True):
    g = f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.4f})">'
    if handle_up:
        g += f'<path d="M-46,-270 L-46,-430 M46,-270 L46,-430" stroke="{OUT}" stroke-width="16" stroke-linecap="round"/><path d="M-46,-270 L-46,-430 M46,-270 L46,-430" stroke="#9AA3AF" stroke-width="8" stroke-linecap="round"/>'
        g += f'<rect x="-62" y="-452" width="124" height="34" rx="14" fill="#2B2F38" {o(6)}/>'
    g += f'<rect x="-110" y="-280" width="220" height="262" rx="26" fill="#2F5A8C" {o(7)}/>'
    for k in (-50, 0, 50):
        g += f'<path d="M{k},-262 L{k},-36" stroke="#244A75" stroke-width="10" stroke-linecap="round"/>'
    for wx in (-76, 76):
        g += f'<circle cx="{wx}" cy="-6" r="16" fill="#2B2F38" {o(5)}/>'
    if tag:
        g += f'<path d="M30,-440 Q70,-420 92,-372" fill="none" stroke="#C0392B" stroke-width="5"/>'
        g += (f'<g transform="rotate(10 92 -372)"><rect x="-10" y="-372" width="204" height="78" rx="10" fill="#FFF8E6" {o(5)}/>'
              f'<circle cx="8" cy="-333" r="7" fill="#fff" {o(3)}/>'
              f'<text x="102" y="-319" font-family="Y" font-weight="800" font-size="38" fill="#C0392B" text-anchor="middle">{tag}</text></g>')
    return g + '</g>'

# ------------------------------------------------------------------ kolonya şişesi (yerel: gövde ortası 0,0; ağız -y yönünde)
def kolonya(x, y, ang=0, s=1.0, level=.7):
    i = uid()
    g = f'<g transform="translate({x:.1f} {y:.1f}) rotate({ang:.1f}) scale({s:.4f})">'
    body = 'M-38,-70 L38,-70 L38,64 Q38,76 26,76 L-26,76 Q-38,76 -38,64 Z'
    g += f'<defs><clipPath id="c{i}"><path d="{body}"/></clipPath></defs>'
    g += f'<path d="M-14,-96 L14,-96 L18,-70 L-18,-70 Z" fill="#EAF3E0" {o(5)}/>'
    g += f'<rect x="-16" y="-122" width="32" height="28" rx="5" fill="{GOLD}" {o(5)}/>'
    g += f'<path d="{body}" fill="#F1F7EA" {o(6)}/>'
    g += f'<g clip-path="url(#c{i})"><rect x="-60" y="{76-146*level:.1f}" width="120" height="160" fill="#F2DE7A" opacity=".85"/></g>'
    g += f'<rect x="-30" y="-24" width="60" height="58" rx="6" fill="#FFFFFF" {o(4)}/>'
    g += f'<ellipse cx="0" cy="6" rx="16" ry="12" fill="#F4D03F" {o(3)}/><path d="M8,-6 Q14,-14 20,-10" fill="none" stroke="#5DA34A" stroke-width="4"/>'
    g += f'<path d="{body}" fill="none" {o(6)}/><path d="M-26,-56 L-26,50" stroke="#fff" stroke-width="6" stroke-linecap="round" opacity=".8"/>'
    return g + '</g>'

# ------------------------------------------------------------------ tepsi, şekerlik
def tray(x, y, s=1.0, inner=''):
    g = f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.4f})">'
    g += f'<ellipse cx="0" cy="10" rx="250" ry="62" fill="#AEB6C1" {o(6)}/>'
    g += f'<ellipse cx="0" cy="0" rx="236" ry="52" fill="#D3D9E0" {o(5)}/>'
    g += '<path d="M-170,-20 Q-80,-44 40,-40" fill="none" stroke="#fff" stroke-width="8" stroke-linecap="round" opacity=".7"/>'
    return g + inner + '</g>'

def sekerlik(x, y, s=1.0):
    g = f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.4f})">'
    g += f'<path d="M-30,0 L30,0 L18,-26 L-18,-26 Z" fill="#DDEFF7" {o(5)}/>'
    g += f'<path d="M-70,-26 L70,-26 Q66,-90 0,-96 Q-66,-90 -70,-26 Z" fill="#DDEFF7" {o(5)}/>'
    for k, (cx, cy, c) in enumerate([(-40, -44, '#E74C3C'), (-14, -50, '#F1C40F'), (12, -46, '#2ECC71'), (38, -42, '#E67E22'), (-26, -66, '#9B59B6'), (6, -70, '#E74C3C'), (30, -64, '#3498DB')]):
        g += f'<ellipse cx="{cx}" cy="{cy}" rx="15" ry="10" fill="{c}" {o(3)}/>'
    g += f'<path d="M-74,-96 Q0,-118 74,-96 Q72,-88 -72,-88 Z" fill="#CBE6F2" {o(5)}/><circle cx="0" cy="-116" r="12" fill="#CBE6F2" {o(5)}/>'
    g += '<path d="M-54,-40 Q-60,-70 -40,-84" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" opacity=".8"/>'
    return g + '</g>'

# ------------------------------------------------------------------ duvar rafı
def shelf(x, y, w):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="22" rx="4" fill="{WOOD3}" {o(6)}/>'
            f'<path d="M{x+30},{y+22} L{x+30},{y+80} L{x+80},{y+22} Z M{x+w-30},{y+22} L{x+w-30},{y+80} L{x+w-80},{y+22} Z" fill="{WOOD2}" {o(5)}/>')

# ------------------------------------------------------------------ muşamba (kırmızı-beyaz kareli) masa
def oilcloth(y0, y1, x0=-20, x1=1100, sq=70):
    i = uid()
    s = f'<defs><pattern id="p{i}" width="{sq*2}" height="{sq*1.2}" patternUnits="userSpaceOnUse">'
    s += f'<rect width="{sq*2}" height="{sq*1.2}" fill="#FFFFFF"/><rect width="{sq}" height="{sq*.6}" fill="#E05A4E"/><rect x="{sq}" y="{sq*.6}" width="{sq}" height="{sq*.6}" fill="#E05A4E"/>'
    s += f'<rect width="{sq*2}" height="{sq*1.2}" fill="#E05A4E" opacity=".25"/></pattern></defs>'
    s += f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="url(#p{i})"/>'
    s += f'<path d="M{x0},{y0} L{x1},{y0}" {o(7)}/>'
    return s

def header(lines=('ANNEMİN', 'MİSAFİR BARDAKLARI')):
    return (f'<rect x="0" y="0" width="1080" height="470" fill="#FFFFFF"/>'
            f'<text x="540" y="342" font-family="Y" font-weight="800" font-size="60" fill="{OUT}" text-anchor="middle">{lines[0]}</text>'
            f'<text x="540" y="424" font-family="Y" font-weight="800" font-size="66" fill="#C0392B" stroke="{OUT}" stroke-width="2.5" text-anchor="middle">{lines[1]}</text>')
