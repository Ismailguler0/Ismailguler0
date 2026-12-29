# Maaş Günü "Pipetler" (Memo, 12 sn döngü, sözsüz)

Çalışma klasörü: `/home/user/esik-araclar/maas/` (bu dosyaları oraya kopyala).
`sahne.py`, `/home/user/esik-araclar/karakter/kar.py` dosyasını kullanır (`araclar/karakter/`).

Font: Coiny (Google Fonts, OFL). Türkçe harfler için tam sürüm şart:
```
mkdir -p /home/user/esik-araclar/fontlar/gf
curl -sfL https://raw.githubusercontent.com/google/fonts/main/ofl/coiny/Coiny-Regular.ttf -o /home/user/esik-araclar/fontlar/gf/Coiny.ttf
```

Önizleme / kare üretimi:
```
python yaz.py on_svg 0 2.7 6.6      # belirli saniyeler
python yaz.py kare_svg hepsi        # 360 kare
node kareler.js kare_svg kare_png   # SVG -> PNG (Chromium)
```
