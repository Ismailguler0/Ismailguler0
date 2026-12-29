# EŞİK meme karakterleri: 10 aday (SVG, 500x700 kutu, zemin y≈650)
# Düz renk + kalın koyu kontur (referans videodaki gibi temiz çizgi film dili).

OUT = '#262222'
STYLE = f'''
.o{{stroke:{OUT};stroke-width:6;stroke-linejoin:round;stroke-linecap:round}}
.t{{stroke:{OUT};stroke-width:4;fill:none;stroke-linejoin:round;stroke-linecap:round}}
'''

def shadow(rx=120):
    return f'<ellipse cx="250" cy="652" rx="{rx}" ry="13" fill="#000" opacity=".08"/>'

def eyes_tired(lx, rx_, y, skin_lid, w=23, h=19, look=(0, 6), bags=True, lid=0.55):
    """Yorgun gözler: beyaz göz + göz bebeği + yarıya inmiş göz kapağı (+ torba)."""
    s = ''
    for cx in (lx, rx_):
        s += f'<ellipse class="o" fill="#fff" stroke-width="5" cx="{cx}" cy="{y}" rx="{w}" ry="{h}"/>'
        s += f'<circle fill="{OUT}" cx="{cx+look[0]}" cy="{y+look[1]}" r="{max(5,w*0.3):.0f}"/>'
        ly = y - h + 2 * h * lid  # kapak alt çizgisi
        s += (f'<path class="o" fill="{skin_lid}" stroke-width="5" '
              f'd="M{cx-w-1},{ly} L{cx-w-1},{y-2} Q{cx-w},{y-h-2} {cx},{y-h-2} '
              f'Q{cx+w},{y-h-2} {cx+w+1},{y-2} L{cx+w+1},{ly} Z"/>') if lid > 0 else ''
        if bags:
            s += f'<path class="t" stroke="#B07A5A" stroke-width="3" d="M{cx-17},{y+h+6} Q{cx},{y+h+13} {cx+17},{y+h+6}"/>'
    return s

# ---------------------------------------------------------------- 1 MEMO
def memo():
    S = '#F1C6A0'; L = '#E6B48C'
    return shadow() + f'''
<path class="o" fill="#5B3B26" d="M192,626 Q160,628 156,646 Q168,658 222,656 Q234,650 230,626 Z"/>
<path class="o" fill="#5B3B26" d="M308,626 Q340,628 344,646 Q332,658 278,656 Q266,650 270,626 Z"/>
<path class="o" fill="#4B5060" d="M178,440 L322,440 L318,632 L268,632 L254,505 L246,505 L232,632 L182,632 Z"/>
<path class="o" fill="{L}" d="M228,262 L272,262 L274,300 L226,300 Z"/>
<path class="o" fill="#A7CDEB" d="M176,330 Q146,372 144,442 L178,446 Q180,394 198,356 Z"/>
<path class="o" fill="#A7CDEB" d="M324,330 Q354,372 356,442 L322,446 Q320,394 302,356 Z"/>
<path class="o" fill="#A7CDEB" d="M172,335 Q176,302 214,294 L286,294 Q324,302 328,335 L334,452 Q250,468 166,452 Z"/>
<path class="t" stroke-width="3" d="M250,336 L250,436"/>
<circle fill="{OUT}" cx="257" cy="372" r="3"/><circle fill="{OUT}" cx="257" cy="404" r="3"/>
<path class="o" fill="#3A2B22" d="M168,436 Q250,450 332,436 L334,456 Q250,470 166,456 Z"/>
<rect class="o" fill="#D9B14E" stroke-width="4" x="238" y="444" width="24" height="18" rx="3"/>
<path class="o" fill="#D8463C" d="M241,338 L262,338 L274,408 L258,428 L242,410 Z"/>
<path class="o" fill="#D8463C" d="M240,320 L262,320 L264,338 L238,338 Z"/>
<path class="o" fill="#E3F1FB" d="M222,292 L250,322 L236,338 L210,302 Z"/>
<path class="o" fill="#E3F1FB" d="M278,292 L250,322 L264,338 L290,302 Z"/>
<circle class="o" fill="{S}" cx="161" cy="458" r="19"/>
<circle class="o" fill="{S}" cx="339" cy="458" r="19"/>
<ellipse class="o" fill="{S}" cx="164" cy="200" rx="17" ry="23"/>
<ellipse class="o" fill="{S}" cx="336" cy="200" rx="17" ry="23"/>
<path class="o" fill="{S}" d="M170,180 Q170,95 250,92 Q330,95 330,180 Q332,250 300,274 Q250,298 200,274 Q168,250 170,180 Z"/>
<path fill="#4E5E78" opacity=".14" d="M176,214 Q180,262 205,278 Q250,298 295,278 Q320,262 324,214 Q300,252 250,254 Q200,252 176,214 Z"/>
<path class="o" fill="#3A2A22" d="M167,186 Q156,112 208,92 Q250,76 294,90 Q344,108 333,186 Q324,152 314,134 Q288,142 262,128 Q238,144 204,136 Q182,152 167,186 Z"/>
{eyes_tired(216, 284, 188, '#E9B993')}
<path class="t" stroke-width="9" stroke="#3A2A22" d="M194,166 Q214,152 238,150"/>
<path class="t" stroke-width="9" stroke="#3A2A22" d="M306,166 Q286,152 262,150"/>
<path class="o" fill="#E8AE86" d="M244,200 Q230,228 240,238 Q252,246 264,238 Q272,228 256,200 Z"/>
<path class="o" fill="#2E211B" d="M204,258 Q212,238 250,240 Q288,238 296,258 Q298,270 282,266 Q266,256 250,261 Q234,256 218,266 Q202,270 204,258 Z"/>
<path class="t" d="M234,280 Q250,275 266,280"/>
'''

# ---------------------------------------------------------------- 2 CEMİL
def cemil():
    S = '#E7B188'; L = '#D99F76'
    return shadow(135) + f'''
<ellipse class="o" fill="#2F7FD1" cx="203" cy="650" rx="42" ry="11"/>
<ellipse class="o" fill="#2F7FD1" cx="297" cy="650" rx="42" ry="11"/>
<ellipse class="o" fill="{S}" cx="203" cy="640" rx="31" ry="12"/>
<ellipse class="o" fill="{S}" cx="297" cy="640" rx="31" ry="12"/>
<path class="o" fill="#3B8FE0" d="M180,634 Q203,622 226,634 L224,646 Q203,638 182,646 Z"/>
<path class="o" fill="#3B8FE0" d="M274,634 Q297,622 320,634 L318,646 Q297,638 276,646 Z"/>
<path class="o" fill="#8C919C" d="M166,470 L334,470 L326,628 L268,628 L256,545 L244,545 L232,628 L174,628 Z"/>
<path stroke="#F4F4F4" stroke-width="7" d="M176,486 L182,622 M324,486 L318,622"/>
<path class="o" fill="#7A7F8A" d="M172,616 L234,616 L232,632 L174,632 Z"/>
<path class="o" fill="#7A7F8A" d="M266,616 L328,616 L326,632 L268,632 Z"/>
<path class="o" fill="{L}" d="M222,262 L278,262 L282,306 L218,306 Z"/>
<path class="o" fill="{S}" d="M168,322 Q132,356 128,440 Q130,466 152,466 Q170,446 176,384 Z"/>
<path class="o" fill="{S}" d="M332,322 Q368,356 372,440 Q370,466 348,466 Q330,446 324,384 Z"/>
<path class="o" fill="{S}" d="M196,300 Q158,316 150,372 Q142,432 158,470 Q190,494 250,496 Q310,494 342,470 Q358,432 350,372 Q342,316 304,300 Z"/>
<path class="o" fill="#8C919C" d="M158,470 Q250,488 342,470 L340,492 Q250,508 160,492 Z"/>
<path class="t" stroke-width="3" d="M246,474 Q250,480 254,474"/>
<path class="o" fill="#F6F4EE" d="M206,302 L226,302 Q250,344 274,302 L294,302 Q306,342 332,366 Q348,408 342,446 Q330,462 250,464 Q170,462 158,446 Q152,408 168,366 Q194,342 206,302 Z"/>
<path fill="#C9873B" opacity=".55" d="M276,410 Q290,402 298,414 Q304,428 290,432 Q284,440 274,430 Q266,420 276,410 Z"/>
<path class="t" stroke-width="3" d="M238,318 q4,-6 8,0 q4,6 8,0 M244,328 q4,-5 8,0 q4,5 8,0"/>
<path class="t" stroke-width="2.5" stroke="#9C6B4C" d="M146,380 l6,-4 M142,400 l7,-3 M338,394 l7,4 M344,414 l7,3"/>
<circle class="o" fill="{S}" cx="152" cy="470" r="21"/>
<rect class="o" fill="#2A2A2E" x="334" y="440" width="30" height="62" rx="8" transform="rotate(-12 349 471)"/>
<circle fill="#E04B3C" cx="347" cy="452" r="5" transform="rotate(-12 349 471)"/>
<circle class="o" fill="{S}" cx="348" cy="474" r="21"/>
<ellipse class="o" fill="{S}" cx="158" cy="202" rx="18" ry="24"/>
<ellipse class="o" fill="{S}" cx="342" cy="202" rx="18" ry="24"/>
<path class="o" fill="{S}" d="M162,196 Q160,104 250,100 Q340,104 338,196 Q340,262 300,286 Q250,306 200,286 Q160,262 162,196 Z"/>
<path class="t" stroke-width="3" stroke="#B5805C" d="M214,300 Q250,314 286,300"/>
<path fill="#3A4660" opacity=".2" d="M166,226 Q172,272 205,290 Q250,308 295,290 Q328,272 334,226 Q306,262 250,264 Q194,262 166,226 Z"/>
<ellipse fill="#fff" opacity=".55" cx="226" cy="126" rx="26" ry="10" transform="rotate(-18 226 126)"/>
<path class="o" fill="#4A3B33" d="M162,200 Q156,160 176,146 Q190,160 188,190 Q178,184 162,200 Z"/>
<path class="o" fill="#4A3B33" d="M338,200 Q344,160 324,146 Q310,160 312,190 Q322,184 338,200 Z"/>
{eyes_tired(218, 282, 196, '#DCA47B', w=19, h=15, look=(0,4), bags=False, lid=0.5)}
<path class="t" stroke-width="10" stroke="#3B2E28" d="M196,170 L238,168 M262,168 L304,170"/>
<ellipse class="o" fill="#DD9F75" cx="250" cy="234" rx="24" ry="20"/>
<path class="t" d="M226,272 Q250,282 274,270"/>
'''

# ---------------------------------------------------------------- 3 ECE
def ece():
    S = '#F3CBA8'; H = '#7A4128'
    return shadow() + f'''
<path class="o" fill="#FFFFFF" d="M200,626 Q170,630 168,648 Q182,658 232,656 Q242,648 238,626 Z"/>
<path class="o" fill="#FFFFFF" d="M300,626 Q330,630 332,648 Q318,658 268,656 Q258,648 262,626 Z"/>
<path stroke="#F07A9A" stroke-width="5" d="M186,646 L226,646 M274,646 L314,646"/>
<path class="o" fill="#3F5F94" d="M192,446 L308,446 L304,630 L262,630 L254,520 L246,520 L238,630 L196,630 Z"/>
<path class="o" fill="{H}" d="M174,210 Q160,300 190,318 L310,318 Q340,300 326,210 Z"/>
<path class="o" fill="{S}" d="M232,262 L268,262 L270,300 L230,300 Z"/>
<path class="o" fill="#E3A73A" d="M180,332 Q152,376 152,446 L184,450 Q186,396 202,358 Z"/>
<path class="o" fill="#E3A73A" d="M176,334 Q180,302 214,294 L286,294 Q320,302 324,334 L332,456 Q250,474 168,456 Z"/>
<path class="o" fill="#CC912A" d="M170,440 Q250,458 330,440 L332,462 Q250,480 168,462 Z"/>
<path class="o" fill="#CC912A" d="M222,294 Q250,314 278,294 L282,302 Q250,326 218,302 Z"/>
<path class="t" stroke="#B87F22" stroke-width="3" d="M214,350 l8,8 l8,-8 M270,350 l8,8 l8,-8 M214,392 l8,8 l8,-8 M270,392 l8,8 l8,-8"/>
<path class="o" fill="#E3A73A" d="M320,332 Q348,376 348,446 L316,450 Q314,396 298,358 Z"/>
<circle class="o" fill="{S}" cx="167" cy="462" r="17"/>
<path class="o" fill="#FFFFFF" d="M318,430 L362,430 L356,496 L324,496 Z"/>
<path class="o" fill="#9A6440" d="M320,448 L360,448 L358,472 L322,472 Z"/>
<rect class="o" fill="#3A3A3A" x="314" y="420" width="52" height="12" rx="5"/>
<path class="t" stroke="#B9B9B9" stroke-width="3" d="M332,410 q-6,-12 0,-22 q6,-10 0,-22 M348,410 q-6,-12 0,-22"/>
<circle class="o" fill="{S}" cx="333" cy="472" r="16"/>
<path class="o" fill="{H}" d="M222,92 Q250,40 282,62 Q300,90 270,104 Q236,110 222,92 Z"/>
<path class="o" fill="#F5C84C" stroke-width="4" d="M286,40 L298,48 L256,108 L246,102 Z"/>
<path class="o" fill="#F08AA2" stroke-width="4" d="M286,40 L298,48 L304,40 L292,32 Z"/>
<ellipse class="o" fill="{S}" cx="172" cy="204" rx="15" ry="20"/>
<ellipse class="o" fill="{S}" cx="328" cy="204" rx="15" ry="20"/>
<circle fill="#E3B23C" stroke="{OUT}" stroke-width="3" cx="170" cy="230" r="6"/>
<circle fill="#E3B23C" stroke="{OUT}" stroke-width="3" cx="330" cy="230" r="6"/>
<path class="o" fill="{S}" d="M176,186 Q176,104 250,102 Q324,104 324,186 Q326,250 296,274 Q250,296 204,274 Q174,250 176,186 Z"/>
<path class="o" fill="{H}" d="M172,200 Q160,110 236,98 Q300,90 326,150 Q332,176 328,200 Q318,160 300,146 Q262,160 222,140 Q206,168 172,200 Z"/>
{eyes_tired(216, 284, 196, '#EDBC98', w=20, h=17, look=(0,4), bags=True, lid=0.45)}
<path class="t" stroke-width="4" d="M196,190 l-9,-7 M304,190 l9,-7"/>
<circle fill="none" stroke="#2A2A2A" stroke-width="6" cx="216" cy="198" r="34"/>
<circle fill="none" stroke="#2A2A2A" stroke-width="6" cx="284" cy="198" r="34"/>
<path stroke="#2A2A2A" stroke-width="6" fill="none" d="M248,196 Q250,190 252,196 M182,194 L174,190 M318,194 L326,190"/>
<path stroke="#fff" stroke-width="5" fill="none" opacity=".8" stroke-linecap="round" d="M196,180 Q202,172 212,170 M264,180 Q270,172 280,170"/>
<path class="t" stroke-width="7" stroke="{H}" d="M192,152 Q214,144 236,152 M264,152 Q286,144 308,152"/>
<path class="t" d="M248,226 Q244,240 254,242"/>
<g fill="#C98A64" opacity=".6"><circle cx="200" cy="240" r="2.5"/><circle cx="210" cy="246" r="2.5"/><circle cx="292" cy="246" r="2.5"/><circle cx="302" cy="240" r="2.5"/></g>
<ellipse fill="#F2938F" opacity=".35" cx="200" cy="250" rx="16" ry="9"/><ellipse fill="#F2938F" opacity=".35" cx="300" cy="250" rx="16" ry="9"/>
<path class="t" d="M236,266 Q250,262 264,266"/>
'''

# ---------------------------------------------------------------- 4 KEREM
def kerem():
    S = '#E2AD86'
    return shadow() + f'''
<path class="o" fill="#FFFFFF" d="M196,624 Q164,628 160,648 Q176,660 230,656 Q240,646 236,624 Z"/>
<path class="o" fill="#FFFFFF" d="M304,624 Q336,628 340,648 Q324,660 270,656 Q260,646 264,624 Z"/>
<path stroke="#E04B3C" stroke-width="6" d="M168,650 L228,650 M272,650 L332,650"/>
<path class="o" fill="#44649A" d="M182,450 L318,450 L314,630 L266,630 L254,515 L246,515 L234,630 L186,630 Z"/>
<path class="t" stroke="#36527F" stroke-width="3" d="M214,560 l10,6 M286,560 l-10,6"/>
<path class="o" fill="{S}" d="M230,262 L270,262 L272,298 L228,298 Z"/>
<path class="o" fill="#4E9A6B" d="M178,330 Q150,376 150,446 L182,450 Q184,396 200,358 Z"/>
<path class="o" fill="#4E9A6B" d="M174,336 Q176,302 212,292 L288,292 Q324,302 326,336 L332,462 Q250,478 168,462 Z"/>
<path class="o" fill="#438A5D" d="M206,394 L294,394 L300,446 L200,446 Z"/>
<path class="o" fill="#438A5D" d="M196,296 Q250,338 304,296 Q316,318 300,326 Q250,354 200,326 Q184,318 196,296 Z"/>
<path class="t" stroke="#F4F4F4" stroke-width="4" d="M236,334 L232,378 M264,334 L268,378"/>
<path class="o" fill="#E9783A" d="M190,300 L206,304 L204,452 L188,452 Z"/>
<path class="o" fill="#E9783A" d="M310,300 L294,304 L296,452 L312,452 Z"/>
<path class="o" fill="#4E9A6B" d="M322,330 Q350,376 350,446 L318,450 Q316,396 300,358 Z"/>
<circle class="o" fill="{S}" cx="166" cy="462" r="17"/>
<rect class="o" fill="#1F2430" x="322" y="424" width="34" height="58" rx="6" transform="rotate(10 339 453)"/>
<rect fill="#7FC3F0" x="328" y="431" width="22" height="42" rx="3" transform="rotate(10 339 453)"/>
<circle class="o" fill="{S}" cx="334" cy="470" r="17"/>
<path class="o" fill="#22232A" d="M204,292 Q250,318 296,292 L300,302 Q250,332 200,302 Z"/>
<ellipse class="o" fill="#E04B3C" cx="206" cy="286" rx="16" ry="20"/>
<ellipse class="o" fill="#E04B3C" cx="294" cy="286" rx="16" ry="20"/>
<ellipse class="o" fill="{S}" cx="170" cy="204" rx="15" ry="21"/>
<ellipse class="o" fill="{S}" cx="330" cy="204" rx="15" ry="21"/>
<path class="o" fill="{S}" d="M174,188 Q174,108 250,104 Q326,108 326,188 Q328,248 298,270 Q250,290 202,270 Q172,248 174,188 Z"/>
<path class="o" fill="#1F1A1A" d="M168,196 Q150,150 170,118 L162,96 Q196,108 200,90 Q222,104 236,70 Q252,96 276,78 Q284,100 318,92 Q312,110 336,118 Q342,156 332,196 Q324,162 306,146 Q300,164 282,150 Q270,170 252,150 Q236,170 222,150 Q206,166 196,148 Q180,164 168,196 Z"/>
<path fill="#7D6B9A" opacity=".45" d="M196,214 Q216,226 236,214 Q232,232 216,232 Q200,232 196,214 Z M264,214 Q284,226 304,214 Q300,232 284,232 Q268,232 264,214 Z"/>
{eyes_tired(216, 284, 196, '#D9A27A', w=19, h=16, look=(0,5), bags=False, lid=0.4)}
<path class="t" stroke-width="7" stroke="#1F1A1A" d="M196,166 L236,170 M264,170 L304,166"/>
<path class="t" d="M250,214 Q240,236 252,240"/>
<path class="t" d="M238,262 L262,262"/>
'''

# ---------------------------------------------------------------- 5 TEKİR
def tekir():
    O = '#F2A048'; D = '#C4692A'; W = '#FFF4E6'
    return shadow(110) + f'''
<path class="o" fill="{O}" d="M312,600 Q400,590 404,500 Q406,440 380,420 Q368,416 366,430 Q386,470 378,520 Q368,566 304,572 Z"/>
<path class="t" stroke="{D}" stroke-width="7" d="M380,452 l18,-4 M386,490 l18,2 M374,532 l18,10"/>
<path class="o" fill="{O}" d="M196,540 L240,540 L238,636 L198,636 Z"/>
<path class="o" fill="{O}" d="M260,540 L304,540 L302,636 L262,636 Z"/>
<ellipse class="o" fill="{W}" cx="216" cy="640" rx="28" ry="14"/>
<ellipse class="o" fill="{W}" cx="284" cy="640" rx="28" ry="14"/>
<path class="o" fill="{O}" d="M196,330 Q160,380 164,470 Q170,560 250,566 Q330,560 336,470 Q340,380 304,330 Z"/>
<path class="o" fill="{W}" stroke-width="0" d="M222,350 Q200,420 210,500 Q226,548 250,548 Q274,548 290,500 Q300,420 278,350 Z"/>
<path class="t" stroke="{D}" stroke-width="7" d="M168,410 l22,6 M166,450 l24,4 M332,410 l-22,6 M334,450 l-24,4"/>
<path class="o" fill="{O}" d="M188,344 Q160,390 162,450 L192,456 Q194,404 210,372 Z"/>
<path class="o" fill="{O}" d="M312,344 Q340,390 338,450 L308,456 Q306,404 290,372 Z"/>
<ellipse class="o" fill="{W}" cx="176" cy="462" rx="19" ry="16"/>
<ellipse class="o" fill="{W}" cx="324" cy="462" rx="19" ry="16"/>
<path class="o" fill="{O}" d="M160,170 L170,70 Q178,62 186,68 L240,128 Z"/>
<path class="o" fill="{O}" d="M340,170 L330,70 Q322,62 314,68 L260,128 Z"/>
<path fill="#F4A6A0" d="M174,148 L180,92 L218,132 Z M326,148 L320,92 L282,132 Z"/>
<path fill="#fff" stroke="{OUT}" stroke-width="5" stroke-linejoin="round" d="M321,64 L313,86 L331,84 Z" />
<path class="o" fill="{O}" d="M150,230 Q148,128 250,122 Q352,128 350,230 Q356,262 338,270 Q348,290 320,296 Q290,322 250,322 Q210,322 180,296 Q152,290 162,270 Q144,262 150,230 Z"/>
<path class="t" stroke="{D}" stroke-width="8" d="M250,128 L250,168 M226,132 L232,162 M274,132 L268,162 M156,214 l26,4 M152,240 l24,0 M344,214 l-26,4 M348,240 l-24,0"/>
<path fill="{W}" d="M214,258 Q216,234 250,236 Q284,234 286,258 Q290,300 250,304 Q210,300 214,258 Z"/>
<ellipse class="o" fill="#B9DD6A" stroke-width="5" cx="208" cy="214" rx="26" ry="22"/>
<ellipse class="o" fill="#B9DD6A" stroke-width="5" cx="292" cy="214" rx="26" ry="22"/>
<ellipse fill="{OUT}" cx="210" cy="220" rx="5" ry="13"/><ellipse fill="{OUT}" cx="290" cy="220" rx="5" ry="13"/>
<path class="o" fill="{O}" stroke-width="5" d="M181,214 L181,210 Q182,190 208,190 Q234,190 235,210 L235,214 Z"/>
<path class="o" fill="{O}" stroke-width="5" d="M265,214 L265,210 Q266,190 292,190 Q318,190 319,210 L319,214 Z"/>
<path class="o" fill="#F08A96" stroke-width="4" d="M238,250 L262,250 Q262,262 250,266 Q238,262 238,250 Z"/>
<path class="t" d="M250,266 L250,276 M232,278 Q240,288 250,276 Q260,288 268,278"/>
<path class="t" stroke-width="3" d="M206,262 L150,252 M206,272 L148,278 M294,262 L350,252 M294,272 L352,278"/>
'''

# ---------------------------------------------------------------- 6 MARTI
def marti():
    Y = '#F5C431'; G = '#AEB8C2'
    return shadow(100) + f'''
<path class="t" stroke="#E8957A" stroke-width="10" d="M226,560 L222,636 M276,560 L280,636"/>
<path class="o" fill="#E8957A" stroke-width="5" d="M222,636 L190,650 L214,646 L222,654 L232,646 L254,650 Z"/>
<path class="o" fill="#E8957A" stroke-width="5" d="M280,636 L248,650 L272,646 L280,654 L290,646 L312,650 Z"/>
<path class="o" fill="#2B2B2B" d="M330,520 L404,600 L382,604 L392,622 L346,590 Z"/>
<path class="o" fill="#FFFFFF" d="M250,300 Q160,330 152,440 Q150,560 252,572 Q350,570 356,450 Q358,330 250,300 Z"/>
<path class="o" fill="{G}" d="M300,340 Q366,380 372,470 Q376,540 400,590 Q340,580 318,520 Q298,470 300,400 Z"/>
<path class="o" fill="#2B2B2B" d="M372,520 Q380,560 400,590 Q360,584 340,556 Z"/>
<circle fill="#fff" cx="372" cy="566" r="5"/><circle fill="#fff" cx="386" cy="580" r="4"/>
<path class="t" stroke="#8E99A4" stroke-width="3" d="M320,400 Q344,420 352,452 M316,440 Q338,458 346,490"/>
<path class="o" fill="#FFFFFF" d="M164,250 Q166,170 244,164 Q322,166 326,244 Q328,318 248,328 Q166,326 164,250 Z"/>
<path class="o" fill="#C9813A" d="M70,330 a54,54 0 1,0 108,0 a54,54 0 1,0 -108,0 Z M98,330 a26,26 0 1,1 52,0 a26,26 0 1,1 -52,0 Z" fill-rule="evenodd"/>
<g fill="#FFF1C9"><ellipse cx="88" cy="304" rx="5" ry="3" transform="rotate(-30 88 304)"/><ellipse cx="80" cy="338" rx="5" ry="3" transform="rotate(80 80 338)"/><ellipse cx="96" cy="368" rx="5" ry="3" transform="rotate(40 96 368)"/><ellipse cx="128" cy="380" rx="5" ry="3"/><ellipse cx="160" cy="362" rx="5" ry="3" transform="rotate(-40 160 362)"/><ellipse cx="168" cy="326" rx="5" ry="3" transform="rotate(80 168 326)"/><ellipse cx="114" cy="290" rx="5" ry="3" transform="rotate(10 114 290)"/></g>
<path class="o" fill="{Y}" d="M196,262 L104,276 Q92,282 104,288 L118,292 L196,292 Z"/>
<path class="t" stroke-width="3" d="M104,284 L190,280"/>
<circle fill="#E0412F" cx="124" cy="291" r="7"/>
<circle class="o" fill="#F3D33C" stroke-width="5" cx="208" cy="226" r="17"/>
<circle class="o" fill="#F3D33C" stroke-width="5" cx="268" cy="226" r="17"/>
<circle fill="{OUT}" cx="206" cy="229" r="7"/><circle fill="{OUT}" cx="266" cy="229" r="7"/>
<path class="o" fill="{OUT}" stroke-width="3" d="M182,200 L236,218 L234,226 L184,210 Z"/>
<path class="o" fill="{OUT}" stroke-width="3" d="M294,200 L240,218 L242,226 L292,210 Z"/>
'''

# ---------------------------------------------------------------- 7 İNCE BELLİ (çay bardağı)
def ince_belli():
    GLASS = 'M158,250 Q168,322 194,382 Q160,432 168,500 Q176,562 250,564 Q324,562 332,500 Q340,432 306,382 Q332,322 342,250 Z'
    return shadow(105) + f'''
<defs>
 <clipPath id="cb"><path d="{GLASS}"/></clipPath>
 <linearGradient id="tea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E0682F"/><stop offset=".55" stop-color="#B8361E"/><stop offset="1" stop-color="#8A2213"/></linearGradient>
</defs>
<path class="t" stroke-width="8" d="M224,560 L216,634 M276,560 L284,634"/>
<ellipse class="o" fill="#D8463C" cx="208" cy="640" rx="26" ry="12"/>
<ellipse class="o" fill="#D8463C" cx="292" cy="640" rx="26" ry="12"/>
<path class="t" stroke="#AEB4BA" stroke-width="7" d="M310,168 L282,330"/>
<ellipse class="o" fill="#C9CED3" stroke-width="4" cx="312" cy="160" rx="10" ry="16" transform="rotate(10 312 160)"/>
<path fill="#EAF6FA" d="{GLASS}"/>
<g clip-path="url(#cb)"><rect x="140" y="272" width="220" height="300" fill="url(#tea)"/></g>
<path class="t" stroke="#AEB4BA" stroke-width="7" d="M288,296 L282,330" opacity=".6"/>
<ellipse fill="#EB8450" cx="250" cy="273" rx="86" ry="11"/>
<path class="o" fill="none" d="{GLASS}"/>
<ellipse fill="none" stroke="{OUT}" stroke-width="5" cx="250" cy="250" rx="92" ry="13"/>
<path stroke="#D9AE3E" stroke-width="5" fill="none" d="M162,256 Q250,272 338,256"/>
<path stroke="#fff" stroke-width="9" stroke-linecap="round" fill="none" opacity=".75" d="M178,276 Q186,330 206,372 M182,440 Q178,480 190,520"/>
<path stroke="#fff" stroke-width="5" stroke-linecap="round" fill="none" opacity=".6" d="M316,430 Q324,470 316,510"/>
<path class="t" stroke="#C9CED3" stroke-width="5" opacity=".9" d="M226,236 q-12,-22 0,-44 q12,-22 0,-44 M262,232 q-10,-18 0,-36 q10,-18 0,-36"/>
<ellipse class="o" fill="#fff" stroke-width="5" cx="222" cy="444" rx="18" ry="20"/>
<ellipse class="o" fill="#fff" stroke-width="5" cx="278" cy="444" rx="18" ry="20"/>
<circle fill="{OUT}" cx="224" cy="450" r="8"/><circle fill="{OUT}" cx="276" cy="450" r="8"/>
<circle fill="#fff" cx="227" cy="446" r="2.5"/><circle fill="#fff" cx="279" cy="446" r="2.5"/>
<path class="t" stroke="#FFE1C4" stroke-width="5" d="M236,494 Q250,502 264,494"/>
<ellipse fill="#FF9F8A" opacity=".45" cx="198" cy="480" rx="13" ry="7"/><ellipse fill="#FF9F8A" opacity=".45" cx="302" cy="480" rx="13" ry="7"/>
<path class="t" stroke-width="7" d="M186,420 Q150,440 140,480 M314,420 Q350,430 362,404"/>
<circle class="o" fill="#FFF7EC" stroke-width="5" cx="138" cy="488" r="15"/>
<rect class="o" fill="#FFFFFF" stroke-width="4" x="352" y="368" width="34" height="30" rx="4" transform="rotate(-10 369 383)"/>
<circle class="o" fill="#FFF7EC" stroke-width="5" cx="364" cy="400" r="15"/>
'''

# ---------------------------------------------------------------- 8 PIT (fasulye)
def pit():
    C = '#2EC4B6'
    return shadow(95) + f'''
<path class="t" stroke-width="8" d="M226,548 L222,630 M274,548 L278,630"/>
<ellipse class="o" fill="{OUT}" cx="214" cy="638" rx="22" ry="11"/>
<ellipse class="o" fill="{OUT}" cx="286" cy="638" rx="22" ry="11"/>
<path class="t" stroke-width="8" d="M178,400 Q150,440 148,486 M322,400 Q350,440 352,486"/>
<circle class="o" fill="{C}" stroke-width="5" cx="148" cy="492" r="13"/>
<circle class="o" fill="{C}" stroke-width="5" cx="352" cy="492" r="13"/>
<path class="o" fill="{C}" d="M182,290 Q176,180 254,176 Q330,178 326,280 Q322,340 332,410 Q344,520 252,560 Q164,562 168,450 Q170,380 182,290 Z"/>
<path fill="#fff" opacity=".35" d="M204,232 Q210,196 240,192 Q220,208 214,240 Z"/>
<path class="t" stroke-width="6" d="M254,176 Q246,148 262,134 Q278,124 284,140 Q286,154 270,152"/>
<ellipse fill="{OUT}" cx="224" cy="282" rx="14" ry="20"/><ellipse fill="{OUT}" cx="284" cy="282" rx="14" ry="20"/>
<circle fill="#fff" cx="229" cy="274" r="5"/><circle fill="#fff" cx="289" cy="274" r="5"/>
<ellipse fill="#FF7A8A" opacity=".5" cx="204" cy="318" rx="15" ry="8"/><ellipse fill="#FF7A8A" opacity=".5" cx="306" cy="318" rx="15" ry="8"/>
<path class="t" stroke-width="5" d="M242,322 Q254,330 266,322"/>
'''

# ---------------------------------------------------------------- 9 RIFKI DEDE
def rifki():
    S = '#E2AC86'
    return shadow(130) + f'''
<path class="o" fill="#22232A" d="M196,628 Q166,630 162,648 Q176,658 226,656 Q236,648 232,628 Z"/>
<path class="o" fill="#22232A" d="M304,628 Q334,630 338,648 Q324,658 274,656 Q264,648 268,628 Z"/>
<path class="o" fill="#7A7F86" d="M182,452 L318,452 L314,632 L266,632 L254,520 L246,520 L234,632 L186,632 Z"/>
<path class="t" stroke="#666B72" stroke-width="3" d="M210,470 L208,626 M290,470 L292,626"/>
<path class="o" fill="{S}" d="M230,268 L270,268 L272,306 L228,306 Z"/>
<path class="o" fill="#F2EBD9" d="M210,300 L290,300 L296,450 L204,450 Z"/>
<path class="o" fill="#9A6A43" d="M180,340 Q150,384 150,452 L182,456 Q184,404 200,366 Z"/>
<path class="o" fill="#9A6A43" d="M176,344 Q180,308 214,300 L240,300 L246,470 Q210,474 168,462 Z"/>
<path class="o" fill="#9A6A43" d="M324,344 Q320,308 286,300 L260,300 L254,470 Q290,474 332,462 Z"/>
<circle fill="#5C3B22" cx="236" cy="362" r="5"/><circle fill="#5C3B22" cx="236" cy="404" r="5"/><circle fill="#5C3B22" cx="236" cy="446" r="5"/>
<path class="o" fill="#86592F" d="M196,400 L228,400 L228,426 L196,426 Z"/>
<path class="o" fill="#9A6A43" d="M320,340 Q350,384 350,452 L318,456 Q316,404 300,366 Z"/>
<path class="t" stroke="#7A4A2A" stroke-width="11" d="M340,470 L352,648"/>
<path class="t" stroke="#7A4A2A" stroke-width="11" d="M340,470 Q338,440 312,446"/>
<circle class="o" fill="{S}" cx="338" cy="466" r="18"/>
<path fill="none" stroke="#3D8B5A" stroke-width="8" stroke-dasharray="1 9" stroke-linecap="round" d="M166,470 Q150,520 170,540 Q190,520 172,470"/>
<path class="t" stroke="#3D8B5A" stroke-width="3" d="M170,540 L170,566"/>
<circle class="o" fill="{S}" cx="166" cy="466" r="18"/>
<ellipse class="o" fill="{S}" cx="164" cy="214" rx="19" ry="27"/>
<ellipse class="o" fill="{S}" cx="336" cy="214" rx="19" ry="27"/>
<path class="o" fill="{S}" d="M172,196 Q172,118 250,116 Q328,118 328,196 Q330,262 298,284 Q250,304 202,284 Q170,262 172,196 Z"/>
<path class="o" fill="#E8E6E1" d="M170,214 Q160,176 178,156 L196,170 Q186,190 190,222 Z"/>
<path class="o" fill="#E8E6E1" d="M330,214 Q340,176 322,156 L304,170 Q314,190 310,222 Z"/>
<path class="o" fill="#6F6A62" d="M162,166 Q160,100 252,96 Q336,98 340,160 Q300,150 250,152 Q200,152 162,166 Z"/>
<path class="o" fill="#5F5A53" d="M150,170 Q160,150 250,148 Q340,150 352,170 Q336,182 250,178 Q164,182 150,170 Z"/>
<path class="t" stroke="#58534C" stroke-width="3" d="M196,118 L204,146 M236,104 L238,146 M276,106 L272,146"/>
<path class="t" stroke-width="3" stroke="#B5805C" d="M222,190 Q250,184 278,190"/>
<ellipse fill="#fff" stroke="{OUT}" stroke-width="4" cx="218" cy="212" rx="12" ry="9"/>
<ellipse fill="#fff" stroke="{OUT}" stroke-width="4" cx="282" cy="212" rx="12" ry="9"/>
<circle fill="{OUT}" cx="218" cy="214" r="5"/><circle fill="{OUT}" cx="282" cy="214" r="5"/>
<path class="t" stroke-width="3" d="M190,210 l-10,-4 M190,218 l-10,4 M310,210 l10,-4 M310,218 l10,4"/>
<rect fill="none" stroke="#8C8C8C" stroke-width="4" x="196" y="196" width="44" height="34" rx="10"/>
<rect fill="none" stroke="#8C8C8C" stroke-width="4" x="260" y="196" width="44" height="34" rx="10"/>
<path stroke="#8C8C8C" stroke-width="4" fill="none" d="M240,208 L260,208"/>
<path class="t" stroke-width="8" stroke="#E8E6E1" d="M200,188 L236,190 M264,190 L300,188"/>
<path class="o" fill="#D99A72" d="M240,214 Q224,246 236,258 Q250,266 264,258 Q276,246 260,214 Z"/>
<path class="o" fill="#F4F2EE" d="M200,274 Q206,254 250,258 Q294,254 300,274 Q306,292 288,288 Q268,276 250,280 Q232,276 212,288 Q194,292 200,274 Z"/>
<path class="t" d="M238,296 Q250,300 262,296"/>
'''

# ---------------------------------------------------------------- 10 HATİCE ANNE
def hatice():
    S = '#E6AF88'; H = '#8B3A26'
    curls = ''.join(f'<circle class="o" fill="{H}" stroke-width="5" cx="{x}" cy="{y}" r="{r}"/>'
                    for x, y, r in [(176,190,24),(172,150,26),(196,116,28),(232,98,28),(270,98,28),(306,114,28),(328,148,26),(326,188,24)])
    return shadow() + f'''
<path class="o" fill="#8A5A34" d="M196,630 Q166,632 162,648 Q176,658 228,656 Q238,648 234,630 Z"/>
<path class="o" fill="#8A5A34" d="M304,630 Q334,632 338,648 Q324,658 272,656 Q262,648 266,630 Z"/>
<path class="o" fill="{S}" d="M210,600 L236,600 L236,634 L208,634 Z M264,600 L290,600 L292,634 L264,634 Z"/>
<path class="o" fill="#7E5AA8" d="M176,336 Q180,304 214,296 L286,296 Q320,304 324,336 L346,606 Q250,624 154,606 Z"/>
<path class="o" fill="{S}" d="M232,264 L268,264 L270,300 L230,300 Z"/>
<path class="o" fill="#F49AB2" d="M200,340 L300,340 L320,590 Q250,604 180,590 Z"/>
<g fill="#fff"><circle cx="222" cy="380" r="5"/><circle cx="270" cy="402" r="5"/><circle cx="236" cy="446" r="5"/><circle cx="288" cy="470" r="5"/><circle cx="214" cy="512" r="5"/><circle cx="262" cy="530" r="5"/><circle cx="296" cy="556" r="5"/><circle cx="226" cy="566" r="5"/></g>
<path class="o" fill="#F49AB2" d="M178,404 Q250,420 322,404 L324,422 Q250,438 176,422 Z"/>
<path class="o" fill="#F49AB2" d="M222,304 L236,340 M278,304 L264,340"/>
<path class="o" fill="#7E5AA8" d="M184,324 Q134,352 130,392 Q138,424 184,438 L192,410 Q164,402 164,390 Q170,372 204,352 Z"/>
<circle class="o" fill="{S}" cx="190" cy="428" r="16"/>
<path class="o" fill="#7E5AA8" d="M316,320 Q350,290 360,238 L392,248 Q382,312 338,346 Z"/>
<g transform="rotate(24 398 186)"><ellipse class="o" fill="#8A5A34" cx="398" cy="186" rx="25" ry="56"/>
<ellipse fill="#A8744A" cx="398" cy="186" rx="15" ry="44"/>
<path class="o" fill="#C0392B" d="M370,150 Q398,138 426,150 L426,176 Q398,166 370,176 Z"/></g>

<circle class="o" fill="{S}" cx="378" cy="236" r="18"/>
<ellipse class="o" fill="{S}" cx="172" cy="214" rx="15" ry="21"/>
<ellipse class="o" fill="{S}" cx="328" cy="214" rx="15" ry="21"/>
<circle fill="#E3B23C" stroke="{OUT}" stroke-width="3" cx="170" cy="240" r="7"/>
<circle fill="#E3B23C" stroke="{OUT}" stroke-width="3" cx="330" cy="240" r="7"/>
{curls}
<path class="o" fill="{S}" d="M178,196 Q178,128 250,126 Q322,128 322,196 Q324,256 294,278 Q250,298 206,278 Q176,256 178,196 Z"/>
<path class="o" fill="{H}" stroke-width="5" d="M190,170 Q196,138 228,136 Q236,152 250,140 Q262,154 274,138 Q304,140 310,170 Q290,152 250,156 Q210,152 190,170 Z"/>
<ellipse class="o" fill="#fff" stroke-width="5" cx="218" cy="210" rx="17" ry="14"/>
<ellipse class="o" fill="#fff" stroke-width="5" cx="282" cy="210" rx="17" ry="14"/>
<circle fill="{OUT}" cx="222" cy="212" r="6"/><circle fill="{OUT}" cx="278" cy="212" r="6"/>
<path class="o" fill="{S}" stroke-width="5" d="M200,210 L200,206 Q202,194 218,194 Q234,194 236,206 L236,210 Z"/>
<path class="t" stroke-width="4" d="M200,206 l-8,-6 M300,204 l8,-8 M302,210 l9,-2"/>
<path class="t" stroke-width="7" stroke="{H}" d="M198,184 Q216,184 238,192 M262,180 Q282,168 304,176"/>
<path class="t" d="M248,222 Q240,240 254,242"/>
<ellipse fill="#E2707F" opacity=".35" cx="204" cy="246" rx="15" ry="8"/><ellipse fill="#E2707F" opacity=".35" cx="296" cy="246" rx="15" ry="8"/>
<path class="o" fill="#C8455A" stroke-width="4" d="M236,262 Q250,256 266,260 Q262,270 250,270 Q238,270 236,262 Z"/>
'''

KARAKTERLER = [
    ('Memo', 'Yorgun beyaz yaka. Mesai, kira, fatura.', memo),
    ('Cemil', 'Atletli, terlikli ev adamı.', cemil),
    ('Ece', 'Kahvesiz çalışamayan genç kadın.', ece),
    ('Kerem', 'Uykusuz öğrenci, telefon elinde.', kerem),
    ('Tekir', 'Hayattan bıkmış sokak kedisi.', tekir),
    ('Martı', 'Simit çalan İstanbul martısı.', marti),
    ('İnce Belli', 'Hayatı dert eden çay bardağı.', ince_belli),
    ('Pıt', 'Tek parça, sade, her duygu yüzünde.', pit),
    ('Rıfkı Dede', 'Kasketli, tespihli, her şeyi görmüş.', rifki),
    ('Hatice Anne', 'Terlik elde, her şeyi bilen anne.', hatice),
]

import re
_DEF = {'o': dict(stroke=OUT, **{'stroke-width': '6', 'stroke-linejoin': 'round', 'stroke-linecap': 'round'}),
        't': dict(stroke=OUT, fill='none', **{'stroke-width': '4', 'stroke-linejoin': 'round', 'stroke-linecap': 'round'})}

def _expand(body):
    """class="o"/"t" yerine öznitelik yaz: elemandaki kendi stroke/kalınlık değeri öncelikli kalsın."""
    def rep(m):
        tag, attrs, end = m.group(1), m.group(2), m.group(3)
        c = re.search(r'\sclass="([ot])"', attrs)
        if not c:
            return m.group(0)
        attrs = attrs.replace(c.group(0), '')
        for k, v in _DEF[c.group(1)].items():
            if not re.search(r'\s' + k + r'="', attrs):
                attrs += f' {k}="{v}"'
        return f'<{tag}{attrs}{end}>'
    return re.sub(r'<(\w+)([^<>]*?)(/?)>', rep, body)

def svg(fn, w=None, h=None):
    wh = f' width="{w}" height="{h}"' if w else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 700"{wh}>{_expand(fn())}</svg>'
