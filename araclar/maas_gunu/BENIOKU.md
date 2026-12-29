# Maaş Günü (Memo, 12 sn döngü, sözsüz)

İki sürüm var:
- `sahne.py` + `sfx.py` → **"KENDİME" (v4, asıl sürüm)**: referans Reels'in (Homer "No time for gaming") anlatımı:
  8 kesmeli çekim (orta, geniş, bardak yakın, yüz yakın, "KENDİME" pipeti çok yakın, yüz çok yakın, bardak dibi, geniş),
  sakin oyunculuk, tek gözyaşı, yalnız 2 efekt (pipetten hava 6,6 sn, gözyaşı "tıp" 9,75 sn).
  Kesmeler Djo – End of Beginning'in temposuna göre (≈160 BPM, 1 ölçü = 1,5 sn, 12 sn = 8 ölçü; referans kaydın sesinden ölçüldü).
  Çıktı: `meme_1_maas_gunu_kendime_efektli.mp4`, kapak `kapak_maas_gunu_kendime.jpg`.
- `sahne_v1.py` + `sfx_v1.py` → ilk sürüm "Pipetler" (tek çekim, komik efektler). `sahne.py` çizimleri buradan alır.

Çalışma klasörü: `/home/user/esik-araclar/maas/` (bu dosyaları oraya kopyala).
`sahne_v1.py`, `/home/user/esik-araclar/karakter/kar.py` dosyasını kullanır (`araclar/karakter/`).

Font: Coiny (Google Fonts, OFL). Türkçe harfler için tam sürüm şart:
```
mkdir -p /home/user/esik-araclar/fontlar/gf
curl -sfL https://raw.githubusercontent.com/google/fonts/main/ofl/coiny/Coiny-Regular.ttf -o /home/user/esik-araclar/fontlar/gf/Coiny.ttf
```

Önizleme / kare üretimi:
```
./onizle.sh onizleme.jpg 0 1.7 3.2 4.7 6.2 7.7 9.7 10.8   # 5 sütunlu önizleme sayfası
python yaz.py kare_svg hepsi        # 360 kare
node kareler.js kare_svg kare_png   # SVG -> PNG (Chromium)
```
Kapak: `sahne.COVER = True` ile `frame_svg(0)` (geniş çekim, 3,4. sn anı, "MAAŞ GÜNÜ BEN:").

Video ve ses (v4):
```
ffmpeg -framerate 30 -i kare_png/f_%04d.png -c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p sessiz.mp4
python sfx.py efekt_ham.wav                                  # sentez, telifsiz
ffmpeg -i efekt_ham.wav -af "volume=-1.85dB" -ar 48000 efekt.wav   # loudnorm ölçümü -14,0 LUFS, TP -2,9
ffmpeg -i sessiz.mp4 -i efekt.wav -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart maas_kendime_efektli.mp4
```
v1 sesi: `python sfx_v1.py efekt_ham.wav` + `volume=1.9dB,alimiter=limit=0.76:level=false:attack=2:release=40`.
