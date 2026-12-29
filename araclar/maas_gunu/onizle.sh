#!/bin/bash
# Kullanım: ./onizle.sh cikti.jpg t1 t2 ...  (5 sütunlu önizleme sayfası)
set -e
OUTF=$1; shift; TS="$*"
rm -rf on_svg on_png
/home/user/esik-araclar/ana/bin/python yaz.py on_svg $TS >/dev/null
node kareler.js on_svg on_png >/dev/null
/home/user/esik-araclar/ana/bin/python -c "
from PIL import Image, ImageDraw; import glob, sys
fs=sorted(glob.glob('on_png/f_*.png')); ts=[float(x) for x in '$TS'.split()]
c=5; r=(len(fs)+c-1)//c
ims=[Image.open(f).convert('RGB').resize((216,384)) for f in fs]
sh=Image.new('RGB',(218*c+2,386*r+2),'#888')
for i,im in enumerate(ims):
    d=ImageDraw.Draw(im); d.rectangle((0,0,64,22),fill='#000'); d.text((5,5),f'{ts[i]:.2f} sn',fill='#fff')
    sh.paste(im,(2+(i%c)*218,2+(i//c)*386))
sh.save('$OUTF',quality=88)"
