"""Kapak anının (annenin bilezikli eli bardağı Kerem'in elinden alıyor) biçimsiz geometrisi.
Her parça ayrı SVG (beyaz dolgu) -> katman.js ile maske. Stil çiziciler bu maskeleri kendi tekniğiyle işler."""
import math, os, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else 'parts_svg'
os.makedirs(OUT, exist_ok=True)
W = 'fill="#fff"'
ST = lambda w: f'fill="none" stroke="#fff" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"'

YS = [0, .03, .10, .22, .32, .44, .56, .64, .76, .88, .97, 1]
RS = [.50, .70, .84, .90, .88, .76, .64, .64, .74, .88, .98, 1]
def tulip_pts(cx, by, R, n=60):
    H = 2.5 * R; pts = []
    for i in range(n + 1):
        y = i / n
        k = max(j for j in range(len(YS) - 1) if YS[j] <= y) if y < 1 else len(YS) - 2
        u = (y - YS[k]) / (YS[k + 1] - YS[k]); r = RS[k] + (RS[k + 1] - RS[k]) * (u * u * (3 - 2 * u))
        pts.append((r * R, by - y * H))
    right = [(cx + x, y) for x, y in pts]; left = [(cx - x, y) for x, y in reversed(pts)]
    return right + left
def tulip(cx, by, R): return 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in tulip_pts(cx, by, R)) + ' Z'
def tulip_gold(cx, by, R):
    H = 2.5 * R
    rim = f'<ellipse cx="{cx}" cy="{by-H+2}" rx="{R*.98:.1f}" ry="{R*.16:.1f}" {ST(R*.13)}/>'
    belt = f'<rect x="{cx-R*.66:.1f}" y="{by-H*.62:.1f}" width="{R*1.32:.1f}" height="{R*.13:.1f}" {W}/>'
    return rim + belt

P = {}
# --- duvar / büfe
P['wall'] = f'<rect x="0" y="450" width="1080" height="1470" {W}/>'
P['bufe'] = (f'<rect x="588" y="528" width="492" height="56" rx="6" {W}/><rect x="604" y="584" width="476" height="990" {W}/>'
             f'<rect x="590" y="1570" width="490" height="34" rx="6" {W}/><rect x="622" y="1600" width="34" height="50" {W}/>')
P['pane_L'] = f'<rect x="640" y="612" width="176" height="560" {W}/>'
P['pane_R'] = f'<rect x="842" y="612" width="176" height="560" {W}/>'
P['doors'] = f'<rect x="640" y="1214" width="176" height="320" rx="6" {W}/><rect x="842" y="1214" width="176" height="320" rx="6" {W}/>'
P['knobs'] = f'<circle cx="800" cy="1374" r="11" {W}/><circle cx="858" cy="1374" r="11" {W}/>'
P['shelves'] = f'<rect x="640" y="800" width="378" height="12" {W}/><rect x="640" y="1000" width="378" height="12" {W}/>'
gl, gg = '', ''
for by in (800, 1000, 1172):
    for cx in (672, 728, 784, 874, 930, 986):
        if by == 1000 and cx == 728: continue      # Kerem'in aldığı bardağın boş yeri
        gl += f'<path d="{tulip(cx, by, 23)}" {W}/>'; gg += tulip_gold(cx, by, 23)
P['glasses'] = gl; P['glasses_gold'] = gg
P['note'] = f'<path d="M858,646 L1020,634 L1026,722 L864,734 Z" {W}/>'
P['note_text'] = f'<text x="942" y="698" text-anchor="middle" font-family="Y" font-weight="800" font-size="35" transform="rotate(-4 942 690)" {W}>MİSAFİRE</text>'
P['tape'] = (f'<rect x="846" y="628" width="44" height="18" transform="rotate(-30 868 637)" {W}/>'
             f'<rect x="996" y="618" width="44" height="18" transform="rotate(25 1018 627)" {W}/>')
# --- nazar boncuğu
P['nz_string'] = f'<path d="M98,470 L98,560" {ST(5)}/>'
P['nz_blue'] = f'<circle cx="98" cy="604" r="46" {W}/>'
P['nz_white'] = f'<circle cx="98" cy="604" r="31" {W}/>'
P['nz_light'] = f'<circle cx="98" cy="604" r="20" {W}/>'
P['nz_dark'] = f'<circle cx="98" cy="604" r="10" {W}/>'
# --- Kerem (göğüs plan), yüz merkezi (330, 880)
P['k_hood'] = (f'<path d="M30,1920 L52,1330 C64,1215 150,1158 250,1136 L410,1136 C512,1158 592,1215 606,1320 L640,1920 Z" {W}/>'
               f'<path d="M196,1160 C200,1078 460,1078 464,1160 L430,1216 C398,1170 262,1170 230,1216 Z" {W}/>')
P['k_hood_lines'] = (f'<path d="M196,1160 C200,1078 460,1078 464,1160" {ST(6)}/><path d="M230,1216 C262,1170 398,1170 430,1216" {ST(6)}/>'
                     f'<path d="M160,1560 L500,1560 L540,1780 L120,1780 Z" {ST(6)}/><path d="M120,1400 Q110,1520 124,1640" {ST(5)}/>'
                     f'<path d="M520,1420 Q540,1520 530,1620" {ST(5)}/>')
P['k_strings'] = f'<path d="M292,1196 L282,1350 M368,1196 L378,1350" {ST(8)}/><circle cx="282" cy="1360" r="9" {W}/><circle cx="378" cy="1360" r="9" {W}/>'
P['k_neck'] = f'<rect x="290" y="1030" width="80" height="120" {W}/>'
P['k_ears'] = f'<ellipse cx="170" cy="905" rx="28" ry="42" {W}/><ellipse cx="490" cy="905" rx="28" ry="42" {W}/>'
P['k_face'] = f'<path d="M170,862 C170,722 250,690 330,690 C410,690 490,722 490,862 C490,992 420,1066 330,1066 C240,1066 170,992 170,862 Z" {W}/>'
P['k_hair'] = ('<path d="M160,910 C148,806 164,736 204,694 L184,642 L244,668 L248,606 L300,650 L330,592 L362,648 L414,610 L420,668 '
               f'L476,640 L460,700 C498,738 512,806 500,910 C484,856 470,808 442,780 C420,806 380,798 350,776 C328,802 282,806 252,782 '
               f'C226,806 198,846 160,910 Z" {W}/>')
P['k_hair_lines'] = f'<path d="M250,700 Q270,740 252,782 M340,660 Q352,720 350,776 M430,700 Q448,740 442,780" {ST(5)}/>'
P['k_eyes'] = f'<ellipse cx="262" cy="905" rx="40" ry="45" {W}/><ellipse cx="398" cy="905" rx="40" ry="45" {W}/>'
P['k_pupils'] = f'<circle cx="278" cy="898" r="18" {W}/><circle cx="414" cy="898" r="18" {W}/>'
P['k_catch'] = f'<circle cx="271" cy="890" r="6" {W}/><circle cx="407" cy="890" r="6" {W}/>'
P['k_brows'] = f'<path d="M220,830 Q262,806 304,828 M356,828 Q398,806 440,830" {ST(12)}/>'
P['k_bags'] = f'<path d="M226,962 Q262,980 298,962 M362,962 Q398,980 434,962" {ST(7)}/>'
P['k_nose'] = f'<path d="M332,930 Q318,966 338,972" {ST(6)}/>'
P['k_mouth'] = f'<ellipse cx="336" cy="1012" rx="17" ry="21" {W}/>'
P['k_blush'] = f'<ellipse cx="218" cy="990" rx="28" ry="13" {W}/><ellipse cx="444" cy="990" rx="28" ry="13" {W}/>'
# uzanan kol + bardağı alttan tutan el
P['k_arm'] = f'<path d="M500,1360 Q600,1290 668,1196" {ST(112)}/>'
P['k_cuff'] = f'<path d="M640,1232 L700,1172" {ST(118)}/>'
GX, GB, GR = 726, 1130, 50
P['g_hand'] = f'<path d="{tulip(GX, GB, GR)}" {W}/>'
P['g_hand_gold'] = tulip_gold(GX, GB, GR)
P['g_tea_rest'] = f'<ellipse cx="{GX}" cy="{GB-12}" rx="{GR*.55:.1f}" ry="9" {W}/>'
P['k_hand'] = (f'<ellipse cx="718" cy="1156" rx="54" ry="36" {W}/>'
               f'<rect x="668" y="1100" width="110" height="30" rx="15" {W}/>')
P['k_hand_lines'] = f'<path d="M676,1130 L770,1130 M700,1160 L740,1160" {ST(5)}/>'
# annenin kolu: sağ üstten, bilezikler, parmaklar bardağın ağzında
P['m_sleeve'] = f'<path d="M1150,842 L935,955" {ST(124)}/>'
P['m_cuff'] = f'<path d="M950,947 L926,960" fill="none" stroke="#fff" stroke-width="132" stroke-linecap="butt"/>'
dots = ''
for i in range(-2, 12):
    for j in range(-2, 3):
        x = 1150 - 215 * (i / 10) + 34 * j * .47; y = 842 + 113 * (i / 10) + 34 * j * .88
        dots += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7" {W}/>'
P['m_dots'] = dots
P['m_hand'] = (f'<ellipse cx="846" cy="990" rx="58" ry="44" transform="rotate(-25 846 990)" {W}/>'
               f'<path d="M818,968 L714,984 M818,990 L706,1006 M812,1010 L718,1024" {ST(25)}/><path d="M838,1026 L792,1046" {ST(27)}/>')
P['m_nails'] = f'<circle cx="715" cy="984" r="7" {W}/><circle cx="707" cy="1006" r="7" {W}/><circle cx="719" cy="1024" r="7" {W}/>'
bang = ''
for k, (x, y) in enumerate(((884, 980), (904, 969), (924, 958))):
    bang += f'<ellipse cx="{x}" cy="{y}" rx="15" ry="66" transform="rotate(-28 {x} {y})" {ST(11)}/>'
P['m_bangles'] = bang
ORDER = list(P.keys())
for i, (k, v) in enumerate(P.items()):
    open(f'{OUT}/{i:02d}_{k}.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920">{v}</svg>')
print(len(P), 'parça')
