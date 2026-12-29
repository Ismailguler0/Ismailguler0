import sys
from kar import KARAKTERLER, svg
from kar2 import KARAKTERLER2
TUR = sys.argv[2] if len(sys.argv) > 2 else '1'
LISTE, BAS = (KARAKTERLER2, 11) if TUR == '2' else (KARAKTERLER, 1)
F = '/home/user/esik-araclar/fontlar/node_modules/@expo-google-fonts'
cells = ''
for i, (ad, ac, fn) in enumerate(LISTE, BAS):
    cells += f'''<div class="c"><div class="no">{i}</div>{svg(fn, 400, 560)}
<div class="ad">{ad}</div><div class="ac">{ac}</div></div>'''
html = f'''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:P;src:url('file://{F}/poppins/700Bold/Poppins_700Bold.ttf')}}
@font-face{{font-family:PM;src:url('file://{F}/poppins/500Medium/Poppins_500Medium.ttf')}}
body{{margin:0;background:#fff;font-family:P;width:1080px}}
h1{{text-align:center;font-size:58px;margin:44px 0 0;color:#262222;letter-spacing:1px}}
p.s{{text-align:center;font-family:PM;font-size:28px;color:#777;margin:6px 0 24px}}
.g{{display:grid;grid-template-columns:1fr 1fr;gap:0}}
.c{{position:relative;height:690px;display:flex;flex-direction:column;align-items:center;border-top:2px solid #eee}}
.c:nth-child(odd){{border-right:2px solid #eee}}
.no{{position:absolute;left:26px;top:22px;width:84px;height:84px;border-radius:50%;background:#262222;color:#fff;
font-size:50px;display:flex;align-items:center;justify-content:center;line-height:1}}
.ad{{font-size:40px;color:#262222;margin-top:-6px}}
.ac{{font-family:PM;font-size:23px;color:#777;margin-top:2px}}
</style></head><body><h1>{"KARAKTERİMİZİ SEÇ" if BAS == 1 else "KARAKTERİMİZİ SEÇ · 2. TUR"}</h1><p class="s">Beğendiğin numarayı yaz</p><div class="g">{cells}</div></body></html>'''
open(sys.argv[1], 'w').write(html)
