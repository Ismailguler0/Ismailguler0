# EŞİK karakterleri

- `kar.py`: 10 karakter adayı (SVG, 500x700 kutu). Düz renk + kalın koyu kontur.
- `sheet.py`: seçim sayfası (HTML) üretir.
- `render.js`: HTML'i Playwright Chromium ile PNG'ye çevirir.

Çalıştırma (`/home/user/esik-araclar/karakter/` içinde):
```
/home/user/esik-araclar/ana/bin/python sheet.py sheet.html
node render.js sheet.html sheet.png 1080 2
```
