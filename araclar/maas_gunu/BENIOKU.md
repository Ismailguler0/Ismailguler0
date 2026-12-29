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

Video ve ses:
```
ffmpeg -framerate 30 -i kare_png/f_%04d.png -c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p sessiz.mp4
python sfx.py efekt_ham.wav     # sentez efektler (telifsiz), zamanlar sahne.py ile aynı
ffmpeg -i efekt_ham.wav -af "volume=1.9dB,alimiter=limit=0.76:level=false:attack=2:release=40" efekt.wav   # ≈ -14 LUFS, TP -1.4
ffmpeg -i sessiz.mp4 -i efekt.wav -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart maas_gunu_efektli.mp4
```
