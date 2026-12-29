# EŞİK meme karakterleri: 2. tur, 11-20 (aynı çizgi dili)
import math
from kar import OUT, shadow, eyes_tired, _expand

# ---------------------------------------------------------------- 11 KUMBİ (kil kumbara)
def kumbi():
    T = '#D2763F'; D = '#B05A2B'
    dots = ''.join(f'<circle fill="#F4E3CF" cx="{x}" cy="{494 + (6 if i % 2 else 0)}" r="4"/>' for i, x in enumerate(range(160, 350, 22)))
    return shadow(115) + f'''
<path class="t" stroke-width="8" d="M146,424 Q116,456 118,500 M354,424 Q386,444 392,486"/>
<circle class="o" fill="{T}" stroke-width="5" cx="118" cy="506" r="14"/>
<circle class="o" fill="{T}" stroke-width="5" cx="392" cy="492" r="14"/>
<rect class="o" fill="{T}" x="200" y="528" width="36" height="98" rx="14"/>
<rect class="o" fill="{T}" x="264" y="528" width="36" height="98" rx="14"/>
<ellipse class="o" fill="{D}" cx="214" cy="636" rx="30" ry="13"/>
<ellipse class="o" fill="{D}" cx="286" cy="636" rx="30" ry="13"/>
<path class="o" fill="{T}" d="M250,292 Q140,300 132,420 Q128,548 250,556 Q372,548 368,420 Q360,300 250,292 Z"/>
<path fill="{D}" opacity=".45" d="M334,334 Q374,400 362,480 Q350,540 290,552 Q352,500 352,430 Q350,372 334,334 Z"/>
<path stroke="#F4E3CF" stroke-width="7" fill="none" stroke-linecap="round" d="M140,472 Q170,458 200,472 T260,472 T320,472 T362,468"/>
{dots}
<ellipse class="o" fill="{D}" cx="250" cy="298" rx="46" ry="13"/>
<rect fill="#3A1E10" x="226" y="293" width="48" height="9" rx="4"/>
<circle class="o" fill="#F2C14E" stroke-width="4" cx="250" cy="282" r="18"/>
<path class="t" stroke="#C99A2E" stroke-width="3" d="M250,272 L250,292"/>
<path class="o" fill="{D}" stroke-width="5" d="M204,300 Q250,318 296,300 L296,306 Q250,326 204,306 Z"/>
<path class="t" stroke-width="3" d="M318,330 L306,352 L318,364 L304,392"/>
{eyes_tired(214, 286, 402, T, w=21, h=18, look=(0,5), bags=False, lid=0.5)}
<path class="t" stroke-width="6" d="M192,366 Q212,356 234,362 M266,362 Q288,356 308,366"/>
<path class="t" d="M230,450 Q240,442 250,450 Q260,458 270,450"/>
'''

# ---------------------------------------------------------------- 12 BONCUK (nazar boncuğu)
def boncuk():
    B = '#1E4FA3'
    return shadow(105) + f'''
<path class="t" stroke-width="8" d="M222,500 L218,630 M278,500 L282,630"/>
<ellipse class="o" fill="{OUT}" cx="210" cy="638" rx="22" ry="11"/>
<ellipse class="o" fill="{OUT}" cx="290" cy="638" rx="22" ry="11"/>
<path class="t" stroke-width="8" d="M136,420 Q110,450 112,496 M364,420 Q390,450 388,496"/>
<circle class="o" fill="{B}" stroke-width="5" cx="112" cy="502" r="13"/>
<circle class="o" fill="{B}" stroke-width="5" cx="388" cy="502" r="13"/>
<path fill="none" stroke="#2C5FB8" stroke-width="6" stroke-linecap="round" d="M250,280 Q222,238 250,212 Q278,238 250,280"/>
<circle class="o" fill="{B}" cx="250" cy="400" r="122"/>
<path stroke="#fff" stroke-width="9" fill="none" stroke-linecap="round" opacity=".35" d="M160,350 Q176,306 220,290"/>
<circle fill="#E3B23C" stroke="{OUT}" stroke-width="4" cx="250" cy="282" r="10"/>
<circle fill="#fff" stroke="{OUT}" stroke-width="4" cx="250" cy="392" r="80"/>
<circle fill="#86CDF2" stroke="{OUT}" stroke-width="4" cx="250" cy="396" r="54"/>
<circle fill="#141414" cx="250" cy="400" r="28"/>
<circle fill="#fff" cx="262" cy="388" r="8"/>
<path class="o" fill="{B}" stroke-width="5" d="M166,380 Q168,308 250,308 Q332,308 334,380 Q250,366 166,380 Z"/>
<path class="t" stroke="#0E2C66" stroke-width="7" d="M190,340 Q216,330 236,342 M264,342 Q284,330 310,340"/>
<path fill="none" stroke="#BFE3FA" stroke-width="5" stroke-linecap="round" d="M232,494 Q250,502 268,494"/>
'''

# ---------------------------------------------------------------- 13 KARABAŞ (sokak köpeği)
def karabas():
    T = '#E7CFA0'; K = '#3A2E2A'; L = '#F6E9CF'
    return shadow(120) + f'''
<path class="o" fill="{T}" d="M330,520 Q394,500 394,440 Q394,398 362,402 Q342,408 350,428 Q370,430 366,452 Q360,488 322,494 Z"/>
<path class="o" fill="{T}" d="M196,540 L240,540 L238,634 L198,634 Z"/>
<path class="o" fill="{T}" d="M260,540 L304,540 L302,634 L262,634 Z"/>
<ellipse class="o" fill="{L}" cx="216" cy="640" rx="29" ry="14"/>
<ellipse class="o" fill="{L}" cx="284" cy="640" rx="29" ry="14"/>
<path class="o" fill="{T}" d="M192,320 Q152,380 158,470 Q164,566 250,570 Q336,566 342,470 Q348,380 308,320 Z"/>
<path fill="{L}" d="M220,350 Q198,430 210,504 Q226,552 250,552 Q274,552 290,504 Q302,430 280,350 Z"/>
<path class="o" fill="{T}" d="M186,340 Q156,388 158,452 L190,458 Q192,404 208,372 Z"/>
<path class="o" fill="{T}" d="M314,340 Q344,388 342,452 L310,458 Q308,404 292,372 Z"/>
<ellipse class="o" fill="{L}" cx="174" cy="464" rx="20" ry="16"/>
<ellipse class="o" fill="{L}" cx="326" cy="464" rx="20" ry="16"/>
<path class="o" fill="{T}" d="M162,220 Q160,128 250,124 Q340,128 338,220 Q340,290 300,312 Q250,330 200,312 Q160,290 162,220 Z"/>
<path fill="{K}" opacity=".28" d="M180,206 Q200,172 236,190 Q240,222 214,232 Q186,230 180,206 Z M320,206 Q300,172 264,190 Q260,222 286,232 Q314,230 320,206 Z"/>
<path class="o" fill="{K}" d="M178,146 Q132,160 130,236 Q130,290 162,288 Q184,252 192,176 Z"/>
<path class="o" fill="{K}" d="M322,146 Q368,160 370,236 Q370,290 338,288 Q316,252 308,176 Z"/>
<rect class="o" fill="#F2C230" stroke-width="4" x="140" y="238" width="28" height="24" rx="4" transform="rotate(-12 154 250)"/>
<circle fill="{OUT}" cx="154" cy="244" r="3" transform="rotate(-12 154 250)"/>
<path class="o" fill="{K}" stroke-width="5" d="M198,256 Q202,226 250,226 Q298,226 302,256 Q306,304 250,314 Q194,304 198,256 Z"/>
<ellipse fill="#111" cx="250" cy="248" rx="24" ry="16"/>
<ellipse fill="#fff" opacity=".6" cx="242" cy="242" rx="8" ry="4"/>
<path fill="none" stroke="#8C7B6B" stroke-width="4" stroke-linecap="round" d="M250,264 L250,280 M230,288 Q242,298 250,282 Q258,298 270,288"/>
{eyes_tired(214, 286, 200, T, w=20, h=19, look=(0,4), bags=False, lid=0.22)}
<path class="t" stroke="#8C6B44" stroke-width="7" d="M194,172 Q214,170 234,160 M266,160 Q286,170 306,172"/>
'''

# ---------------------------------------------------------------- 14 KURYE MERT
def kurye():
    S = '#E2AD86'; J = '#1F8A8A'
    return shadow(130) + f'''
<rect class="o" fill="#EEF2F3" x="146" y="232" width="208" height="200" rx="20"/>
<rect fill="{J}" x="149" y="298" width="202" height="28"/>
<rect fill="none" stroke="{OUT}" stroke-width="6" x="146" y="232" width="208" height="200" rx="20"/>
<path class="o" fill="#2B2B30" d="M190,624 Q160,626 156,646 Q170,658 224,656 Q236,648 232,624 Z"/>
<path class="o" fill="#2B2B30" d="M310,624 Q340,626 344,646 Q330,658 276,656 Q264,648 268,624 Z"/>
<path class="o" fill="#3E5C8E" d="M182,452 L318,452 L314,630 L266,630 L254,515 L246,515 L234,630 L186,630 Z"/>
<path class="o" fill="{S}" d="M230,262 L270,262 L272,298 L228,298 Z"/>
<path class="o" fill="{J}" d="M178,330 Q150,376 150,446 L182,450 Q184,396 200,358 Z"/>
<path class="o" fill="{J}" d="M174,336 Q176,302 212,292 L288,292 Q324,302 326,336 L332,466 Q250,482 168,466 Z"/>
<path fill="#D9DEE2" d="M172,392 L328,392 L329,408 L171,408 Z M170,432 L330,432 L331,446 L169,446 Z"/>
<path class="t" stroke-width="3" d="M250,300 L250,466"/>
<path class="o" fill="#2B2B30" d="M196,296 L212,294 L210,360 L194,362 Z"/>
<path class="o" fill="#2B2B30" d="M304,296 L288,294 L290,360 L306,362 Z"/>
<path class="o" fill="{J}" d="M322,330 Q350,376 350,446 L318,450 Q316,396 300,358 Z"/>
<path class="o" fill="#C9A06A" d="M128,452 L188,452 L192,530 L124,530 Z"/>
<path class="o" fill="#B38A55" d="M128,452 L188,452 L186,466 L130,466 Z"/>
<circle class="o" fill="#3A3A40" cx="166" cy="456" r="17"/>
<circle class="o" fill="#3A3A40" cx="334" cy="462" r="17"/>
<path class="o" fill="{S}" d="M174,188 Q174,108 250,104 Q326,108 326,188 Q328,248 298,270 Q250,290 202,270 Q172,248 174,188 Z"/>
<path fill="#4E5E78" opacity=".16" d="M180,220 Q186,262 210,274 Q250,292 290,274 Q314,262 320,220 Q298,250 250,252 Q202,250 180,220 Z"/>
<path class="o" fill="#D8463C" d="M162,226 Q152,92 250,88 Q348,92 338,226 L338,250 Q328,262 318,250 L318,196 Q312,150 250,148 Q188,150 182,196 L182,250 Q172,262 162,250 Z"/>
<path class="o" fill="#2B3A4A" d="M176,142 Q250,108 324,142 L320,160 Q250,128 180,160 Z"/>
<path stroke="#fff" stroke-width="5" opacity=".5" fill="none" stroke-linecap="round" d="M206,130 Q226,122 246,120"/>
<path class="t" stroke-width="4" d="M180,250 Q200,292 250,294 Q300,292 320,250"/>
{eyes_tired(216, 284, 198, '#D9A27A', w=19, h=16, look=(0,5), bags=True, lid=0.48)}
<path class="t" stroke-width="7" stroke="#2A1F1A" d="M196,170 Q216,164 236,170 M264,170 Q284,164 304,170"/>
<path class="t" d="M250,214 Q240,236 252,240"/>
<path class="t" d="M236,262 Q250,258 264,262"/>
'''

# ---------------------------------------------------------------- 15 SUSAM (simit)
def susam():
    B = '#C98033'; D = '#9E5A22'
    cx, cy = 250, 386
    tw = ''
    for k in range(0, 360, 22):
        if 50 < k < 130:
            continue
        a = math.radians(k); b = math.radians(k + 14)
        x1, y1 = cx + 58 * math.cos(a), cy + 58 * math.sin(a)
        x2, y2 = cx + 124 * math.cos(b), cy + 124 * math.sin(b)
        mx, my = cx + 96 * math.cos(a - 0.05), cy + 96 * math.sin(a - 0.05)
        tw += f'M{x1:.0f},{y1:.0f} Q{mx:.0f},{my:.0f} {x2:.0f},{y2:.0f} '
    ses = ''
    for k in range(0, 360, 13):
        if 48 < k < 132:
            continue
        a = math.radians(k + 6); r = 74 + (k * 7) % 44
        ses += f'<ellipse fill="#FFF1C9" cx="{cx + r*math.cos(a):.0f}" cy="{cy + r*math.sin(a):.0f}" rx="5" ry="3" transform="rotate({(k*37)%180} {cx + r*math.cos(a):.0f} {cy + r*math.sin(a):.0f})"/>'
    return shadow(110) + f'''
<path class="t" stroke-width="8" d="M226,512 L220,630 M274,512 L280,630"/>
<ellipse class="o" fill="#D8463C" cx="210" cy="638" rx="25" ry="12"/>
<ellipse class="o" fill="#D8463C" cx="290" cy="638" rx="25" ry="12"/>
<path class="t" stroke-width="8" d="M126,400 Q100,440 104,490 M374,400 Q404,420 410,460"/>
<circle class="o" fill="#FFF7EC" stroke-width="5" cx="104" cy="496" r="14"/>
<circle class="o" fill="#FFF7EC" stroke-width="5" cx="410" cy="466" r="14"/>
<path class="o" fill="{B}" fill-rule="evenodd" d="M120,390 a130,130 0 1,0 260,0 a130,130 0 1,0 -260,0 Z M202,370 a48,48 0 1,1 96,0 a48,48 0 1,1 -96,0 Z"/>
<path fill="none" stroke="{D}" stroke-width="6" stroke-linecap="round" d="{tw}"/>
<path stroke="#fff" stroke-width="9" fill="none" stroke-linecap="round" opacity=".3" d="M150,330 Q170,286 214,270"/>
{ses}
{eyes_tired(222, 278, 466, B, w=16, h=15, look=(0,4), bags=False, lid=0.42)}
<path class="t" stroke-width="5" d="M204,438 Q220,432 236,438 M264,438 Q280,432 296,438"/>
<path class="t" d="M238,500 Q250,494 262,500"/>
'''

# ---------------------------------------------------------------- 16 BIDIK (büyük kafa, sade adam)
def bidik():
    S = '#F1C6A0'
    return shadow(105) + f'''
<path class="o" fill="#FFFFFF" d="M222,628 Q196,630 194,646 Q206,656 240,654 Q248,646 246,628 Z"/>
<path class="o" fill="#FFFFFF" d="M278,628 Q304,630 306,646 Q294,656 260,654 Q252,646 254,628 Z"/>
<path class="o" fill="#3B4252" d="M206,540 L294,540 L292,632 L256,632 L252,590 L248,590 L244,632 L208,632 Z"/>
<path class="o" fill="{S}" d="M204,440 Q186,480 188,526 L210,528 Q210,488 222,458 Z"/>
<path class="o" fill="{S}" d="M296,440 Q314,480 312,526 L290,528 Q290,488 278,458 Z"/>
<circle class="o" fill="{S}" cx="198" cy="532" r="14"/>
<circle class="o" fill="{S}" cx="302" cy="532" r="14"/>
<path class="o" fill="#9AA3AD" d="M206,414 Q208,392 232,388 L268,388 Q292,392 294,414 L300,550 Q250,560 200,550 Z"/>
<path class="o" fill="#9AA3AD" d="M208,400 Q188,420 184,456 L210,462 Q214,436 226,420 Z"/>
<path class="o" fill="#9AA3AD" d="M292,400 Q312,420 316,456 L290,462 Q286,436 274,420 Z"/>
<circle class="o" fill="{S}" cx="117" cy="252" r="20"/>
<circle class="o" fill="{S}" cx="383" cy="252" r="20"/>
<circle class="o" fill="{S}" cx="250" cy="240" r="135"/>
<path class="o" fill="#2E2A28" d="M117,232 Q110,104 250,102 Q390,104 383,232 Q372,168 330,158 Q300,184 250,168 Q210,186 170,158 Q128,168 117,232 Z"/>
<ellipse fill="{OUT}" cx="196" cy="262" rx="10" ry="13"/>
<ellipse fill="{OUT}" cx="304" cy="262" rx="10" ry="13"/>
<path class="t" stroke="#B07A5A" stroke-width="3" d="M182,286 Q196,292 210,286 M290,286 Q304,292 318,286"/>
<path class="t" stroke-width="6" d="M178,232 L214,234 M286,234 L322,232"/>
<ellipse fill="#F2938F" opacity=".3" cx="172" cy="300" rx="20" ry="10"/><ellipse fill="#F2938F" opacity=".3" cx="328" cy="300" rx="20" ry="10"/>
<path class="t" d="M236,318 L264,318"/>
'''

# ---------------------------------------------------------------- 17 YAŞAR (kaplumbağa)
def yasar():
    G = '#86B84A'; SH = '#8D6A3F'; P = '#E8D48A'
    return shadow(130) + f'''
<path class="o" fill="{SH}" d="M150,334 Q150,282 202,272 L298,272 Q350,282 350,334 L358,520 Q352,584 250,590 Q148,584 142,520 Z"/>
<path class="t" stroke="#6F5230" stroke-width="4" d="M150,400 L164,404 M146,470 L162,470 M350,400 L336,404 M354,470 L338,470"/>
<rect class="o" fill="{G}" x="196" y="560" width="40" height="72" rx="16"/>
<rect class="o" fill="{G}" x="264" y="560" width="40" height="72" rx="16"/>
<ellipse class="o" fill="{G}" cx="214" cy="636" rx="30" ry="13"/>
<ellipse class="o" fill="{G}" cx="286" cy="636" rx="30" ry="13"/>
<path class="o" fill="{G}" d="M190,338 Q156,384 158,452 L188,456 Q190,404 206,370 Z"/>
<path class="o" fill="{G}" d="M310,338 Q344,384 342,452 L312,456 Q310,404 294,370 Z"/>
<circle class="o" fill="{G}" cx="173" cy="462" r="18"/>
<circle class="o" fill="{G}" cx="327" cy="462" r="18"/>
<path class="o" fill="{G}" d="M226,252 L274,252 L276,318 L224,318 Z"/>
<path class="o" fill="{P}" d="M190,330 Q250,312 310,330 L316,520 Q300,566 250,568 Q200,566 184,520 Z"/>
<path class="t" stroke="#C2AE62" stroke-width="4" d="M250,322 L250,566 M190,392 Q250,404 310,392 M188,456 Q250,468 312,456 M190,516 Q250,528 310,516"/>
<path class="o" fill="#D8463C" d="M241,332 L262,332 L272,410 L256,430 L240,412 Z"/>
<path class="o" fill="#D8463C" d="M238,312 L262,312 L264,334 L236,334 Z"/>
<path class="o" fill="#F4F4F4" stroke-width="4" d="M222,306 L250,318 L238,330 L216,314 Z M278,306 L250,318 L262,330 L284,314 Z"/>
<path class="o" fill="{G}" d="M172,198 Q172,116 250,114 Q328,116 328,198 Q330,262 250,274 Q170,262 172,198 Z"/>
<path fill="#6E9A3A" opacity=".5" d="M196,140 Q210,130 222,140 Q210,150 196,140 Z M268,132 Q282,124 292,136 Q280,144 268,132 Z"/>
{eyes_tired(214, 286, 196, G, w=24, h=22, look=(0,6), bags=False, lid=0.62)}
<circle fill="{OUT}" cx="242" cy="232" r="3"/><circle fill="{OUT}" cx="258" cy="232" r="3"/>
<path class="t" d="M210,248 Q250,262 290,248"/>
'''

# ---------------------------------------------------------------- 18 BAKKAL HÜSNÜ
def husnu():
    S = '#E3AB82'; C = '#6F8EA6'
    return shadow(130) + f'''
<path class="o" fill="#22232A" d="M196,628 Q166,630 162,648 Q176,658 226,656 Q236,648 232,628 Z"/>
<path class="o" fill="#22232A" d="M304,628 Q334,630 338,648 Q324,658 274,656 Q264,648 268,628 Z"/>
<path class="o" fill="#4E3B30" d="M190,540 L310,540 L310,632 L264,632 L254,580 L246,580 L236,632 L190,632 Z"/>
<path class="o" fill="{S}" d="M228,264 L272,264 L274,300 L226,300 Z"/>
<path class="o" fill="{C}" d="M176,336 Q146,382 146,452 L178,456 Q180,404 198,366 Z"/>
<path class="o" fill="{C}" d="M168,338 Q172,302 210,294 L290,294 Q328,302 332,338 L342,574 Q250,590 158,574 Z"/>
<path class="o" fill="#C94C4C" d="M222,294 L278,294 L250,352 Z"/>
<path stroke="#fff" stroke-width="3" opacity=".7" d="M232,306 L268,306 M240,322 L260,322 M236,296 L250,340 M264,296 L250,340"/>
<path class="o" fill="#5E7D95" d="M212,294 L250,356 L232,366 L200,306 Z"/>
<path class="o" fill="#5E7D95" d="M288,294 L250,356 L268,366 L300,306 Z"/>
<path class="t" stroke-width="3" d="M250,356 L250,574"/>
<circle fill="{OUT}" cx="260" cy="400" r="4"/><circle fill="{OUT}" cx="260" cy="452" r="4"/><circle fill="{OUT}" cx="260" cy="504" r="4"/>
<path class="o" fill="#5E7D95" stroke-width="4" d="M276,384 L316,384 L316,412 L276,412 Z"/>
<path stroke="#D8463C" stroke-width="5" stroke-linecap="round" d="M286,384 L286,368"/>
<path stroke="#2F6FD1" stroke-width="5" stroke-linecap="round" d="M298,384 L298,370"/>
<path class="o" fill="#5E7D95" stroke-width="4" d="M184,500 L230,500 L230,532 L184,532 Z M270,500 L316,500 L316,532 L270,532 Z"/>
<path class="o" fill="{C}" d="M324,336 Q354,382 354,452 L322,456 Q320,404 302,366 Z"/>
<rect class="o" fill="#2F5D3A" x="124" y="420" width="56" height="72" rx="5" transform="rotate(-8 152 456)"/>
<rect fill="#F4EFE4" x="136" y="440" width="32" height="18" rx="2" transform="rotate(-8 152 456)"/>
<circle class="o" fill="{S}" cx="164" cy="462" r="18"/>
<circle class="o" fill="{S}" cx="338" cy="462" r="18"/>
<ellipse class="o" fill="{S}" cx="160" cy="206" rx="18" ry="24"/>
<ellipse class="o" fill="{S}" cx="340" cy="206" rx="18" ry="24"/>
<path class="o" fill="#F5C84C" stroke-width="4" d="M330,150 L342,156 L362,224 L352,228 Z"/>
<path class="o" fill="{S}" d="M166,196 Q164,108 250,104 Q336,108 334,196 Q336,260 298,282 Q250,302 202,282 Q164,260 166,196 Z"/>
<ellipse fill="#fff" opacity=".45" cx="232" cy="124" rx="22" ry="8" transform="rotate(-12 232 124)"/>
<path class="t" stroke="#4A3F38" stroke-width="5" d="M188,150 Q240,118 300,128 M196,140 Q246,108 306,120"/>
<path class="o" fill="#5A4E46" stroke-width="5" d="M166,204 Q160,168 178,152 Q190,170 186,200 Z"/>
<path class="o" fill="#5A4E46" stroke-width="5" d="M334,204 Q340,168 322,152 Q310,170 314,200 Z"/>
<ellipse class="o" fill="#fff" stroke-width="5" cx="218" cy="194" rx="17" ry="14"/>
<ellipse class="o" fill="#fff" stroke-width="5" cx="282" cy="194" rx="17" ry="14"/>
<circle fill="{OUT}" cx="220" cy="190" r="6"/><circle fill="{OUT}" cx="280" cy="190" r="6"/>
<path class="t" stroke-width="7" stroke="#4A3F38" d="M198,170 Q218,160 238,168 M262,168 Q282,160 302,170"/>
<path class="o" fill="#D99A72" d="M242,202 Q228,232 240,242 Q252,250 264,242 Q274,232 258,202 Z"/>
<path fill="none" stroke="#2A2A2A" stroke-width="4" d="M204,226 Q222,238 240,226 L240,222 L204,222 Z M260,222 L296,222 L296,226 Q278,238 260,226 Z M240,224 L260,224"/>
<path class="o" fill="#3E3631" d="M202,262 Q210,244 250,246 Q290,244 298,262 Q300,274 284,270 Q268,260 250,264 Q232,260 216,270 Q200,274 202,262 Z"/>
<path class="t" d="M236,284 Q250,280 264,284"/>
'''

# ---------------------------------------------------------------- 19 ZEYNEP (sınav öğrencisi)
def zeynep():
    S = '#EFC4A0'; H = '#3B2620'
    books = [('#D8463C', 186, 352, 128), ('#3F7CC0', 180, 380, 140), ('#4E9A6B', 190, 412, 122), ('#E8B33A', 182, 440, 136)]
    bk = ''.join(f'<rect class="o" fill="{c}" stroke-width="5" x="{x}" y="{y}" width="{w}" height="30" rx="4"/>' +
                 (f'<path stroke="#fff" stroke-width="3" opacity=".6" d="M{x+10},{y+15} L{x+w-10},{y+15}"/>' if y > 360 else '') for c, x, y, w in books)
    return shadow() + f'''
<path class="o" fill="#FFFFFF" d="M200,626 Q170,630 168,648 Q182,658 232,656 Q242,648 238,626 Z"/>
<path class="o" fill="#FFFFFF" d="M300,626 Q330,630 332,648 Q318,658 268,656 Q258,648 262,626 Z"/>
<path class="o" fill="#2A3350" d="M194,456 L306,456 L302,630 L262,630 L254,520 L246,520 L238,630 L198,630 Z"/>
<path class="o" fill="{H}" d="M300,132 Q372,140 366,236 Q360,294 330,314 Q342,246 316,190 Z"/>
<rect class="o" fill="#D8463C" stroke-width="4" x="304" y="130" width="22" height="18" rx="5" transform="rotate(20 315 139)"/>
<path class="o" fill="{S}" d="M232,262 L268,262 L270,300 L230,300 Z"/>
<path class="o" fill="#2E3F66" d="M176,334 Q180,302 214,294 L286,294 Q320,302 324,334 L330,466 Q250,482 170,466 Z"/>
<path class="o" fill="#F4F4F4" d="M226,292 L250,318 L274,292 L282,302 L250,334 L218,302 Z"/>
<path class="o" fill="#2E3F66" d="M178,330 Q150,370 164,428 L194,424 Q184,384 200,356 Z"/>
<path class="o" fill="#2E3F66" d="M322,330 Q350,370 336,428 L306,424 Q316,384 300,356 Z"/>
{bk}
<text x="250" y="374" font-family="P" font-size="20" fill="#fff" text-anchor="middle">YKS</text>
<circle class="o" fill="{S}" cx="182" cy="428" r="17"/>
<circle class="o" fill="{S}" cx="318" cy="428" r="17"/>
<ellipse class="o" fill="{S}" cx="172" cy="206" rx="15" ry="20"/>
<ellipse class="o" fill="{S}" cx="328" cy="206" rx="15" ry="20"/>
<path class="o" fill="{S}" d="M176,188 Q176,106 250,104 Q324,106 324,188 Q326,252 296,276 Q250,298 204,276 Q174,252 176,188 Z"/>
<path class="o" fill="{H}" d="M170,204 Q160,98 250,96 Q340,98 330,204 Q322,170 314,160 L186,160 Q178,170 170,204 Z"/>
<path fill="#7D6B9A" opacity=".45" d="M196,222 Q216,234 236,222 Q232,240 216,240 Q200,240 196,222 Z M264,222 Q284,234 304,222 Q300,240 284,240 Q268,240 264,222 Z"/>
{eyes_tired(216, 284, 198, '#E6B48E', w=21, h=19, look=(0,3), bags=False, lid=0.35)}
<path class="t" stroke-width="4" d="M195,190 l-8,-6 M305,190 l8,-6"/>
<path class="t" stroke-width="6" stroke="{H}" d="M196,172 Q214,164 234,170 M266,170 Q286,164 304,172"/>
<path class="t" d="M248,226 Q242,240 254,242"/>
<path class="t" d="M236,266 Q250,260 264,266"/>
'''

# ---------------------------------------------------------------- 20 PATSO (patates)
def patso():
    P = '#D9A95B'; PD = '#B98A44'
    return shadow(110) + f'''
<path class="t" stroke-width="8" d="M224,540 L220,630 M276,540 L280,630"/>
<ellipse class="o" fill="#3F7CC0" cx="210" cy="638" rx="24" ry="12"/>
<ellipse class="o" fill="#3F7CC0" cx="290" cy="638" rx="24" ry="12"/>
<path class="t" stroke-width="8" d="M168,400 Q140,440 144,486"/>
<circle class="o" fill="{P}" stroke-width="5" cx="144" cy="492" r="14"/>
<path class="o" fill="{P}" d="M172,322 Q160,238 238,226 Q302,214 332,264 Q358,302 346,382 Q354,462 322,522 Q282,566 220,554 Q160,542 156,462 Q150,402 172,322 Z"/>
<path fill="{PD}" opacity=".5" d="M318,300 Q348,360 336,440 Q330,500 296,540 Q320,470 322,400 Q324,340 318,300 Z"/>
<g fill="{PD}"><ellipse cx="206" cy="436" rx="7" ry="4"/><ellipse cx="290" cy="476" rx="6" ry="4"/><ellipse cx="224" cy="512" rx="6" ry="3"/><ellipse cx="300" cy="256" rx="6" ry="4"/><ellipse cx="190" cy="372" rx="5" ry="3"/></g>
<path class="t" stroke="#5E9E3A" stroke-width="5" d="M246,226 Q244,206 254,196"/>
<path class="o" fill="#7CBF4A" stroke-width="4" d="M254,198 Q270,180 288,190 Q272,206 254,198 Z"/>
{eyes_tired(222, 284, 320, P, w=21, h=18, look=(0,4), bags=True, lid=0.55)}
<path class="t" stroke-width="6" d="M200,288 Q220,282 240,288 M266,288 Q286,282 306,288"/>
<path class="t" d="M236,372 Q252,384 270,370"/>
<g fill="#F2C230"><circle cx="232" cy="392" r="3"/><circle cx="276" cy="388" r="3"/><circle cx="262" cy="398" r="2.5"/></g>
<path class="o" fill="#F2C230" d="M322,384 L384,372 Q392,404 388,440 Q392,470 384,496 L330,504 Q338,470 330,440 Q336,410 322,384 Z"/>
<path class="o" fill="#D8463C" stroke-width="4" d="M326,422 L388,414 L390,446 L332,454 Z"/>
<text x="358" y="442" font-family="P" font-size="17" fill="#fff" text-anchor="middle" transform="rotate(-7 358 438)">CİPS</text>
<path class="t" stroke-width="8" d="M330,420 Q318,440 330,456"/>
<circle class="o" fill="{P}" stroke-width="5" cx="330" cy="458" r="14"/>
'''

KARAKTERLER2 = [
    ('Kumbi', 'Son kuruşunu yutmaya çalışan kumbara.', kumbi),
    ('Boncuk', 'Her şeyi gören nazar boncuğu.', boncuk),
    ('Karabaş', 'Kulak küpeli mahalle köpeği.', karabas),
    ('Kurye Mert', 'Yağmurda çamurda sipariş yetiştiren.', kurye),
    ('Susam', 'Simit karakteri, sabahların yüzü.', susam),
    ('Bıdık', 'Koca kafalı, sade, herkesin kendisi.', bidik),
    ('Yavaş Yaşar', 'Kravatlı kaplumbağa, hayat çok hızlı.', yasar),
    ('Bakkal Hüsnü', 'Veresiye defteri elde mahalle bakkalı.', husnu),
    ('Zeynep', 'Kitap yığınının altında sınav öğrencisi.', zeynep),
    ('Patso', 'Koltuk patatesi (elinde cips!).', patso),
]
