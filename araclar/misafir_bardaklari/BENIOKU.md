# Meme #2: Annemin Misafir Bardakları (Kerem, 12 sn döngü, sözsüz)

**Görsel dil: KANAVİÇE (çarpı işi).** Kullanıcı "görsel dilimiz özgün olsun" dedi; Karagöz denemesi aynı çizimin
yeniden renklendirilmesi sayıldı ve reddedildi. İki sıfırdan teknik denendi (A oyma baskı, B kanaviçe), kullanıcı B'yi seçti.

- Sahne/hikâye: `sahne.py` (+ `sahne_bas.py`, `kerem.py`, `esya.py`). `KG = True` düzeni kullanılır (duvar yok, yalnız eşyalar).
  Karakter çizimleri `/home/user/esik-araclar/karakter/kar.py` dosyasını kullanır (`araclar/karakter/`).
- `kan/kan.py`: kanaviçe işleyici. Her kareyi Chromium'da iki kez çizdirir (kontur rengi macenta ile tam çizim + konturları
  silinmiş dolgu), dolgu -> 10 px hücrelere sahnedeki gerçek renklerden iplik rengi -> çarpı ilmeği; konturlar -> iskelet ->
  5 px yarım delik ızgarası -> en kısa ağaç -> geri iğne ilmekleri. Örümcek ağı gri iplik. Kamera: çekim başına sabit hücre
  ızgarası, yakınlaşma işlemenin fotoğrafına uygulanır (ilmekler kaynamaz). 15 kare/sn stop-motion.
  Kerem evden giderken ilmekleri sökülür (5,0-5,75 sn), bayramda geri işlenir (6,0-6,75 sn).
  ```
  python kan/kan.py sheet onizleme.jpg 0 0.55 1.2 2.2 3.8 ...   # 5 sütunlu önizleme
  python kan/kan.py video sessiz.mp4                             # 12 sn (~6 dk)
  python kan/sfx.py ham.wav && ffmpeg -i ham.wav -af loudnorm=I=-14:TP=-1.5:LRA=11 efekt.wav
  ffmpeg -i sessiz.mp4 -i efekt.wav -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart meme_2_misafir_bardaklari_efektli.mp4
  ```
- `stil/`: kapak anının biçimsiz geometrisi (`geo.py` -> parça maskeleri, `node katman.js parts_svg parts_png`) ve iki stil
  çizicisi: `kanavice.py` (kapak, 12 px hücre) ve `oyma.py` (A seçeneği, linol baskı).
- `cek.py` + `film.py`: önceki sinematik / Karagöz perdesi birleştiricisi (reddedildi, kayıt için).

Çalışma klasörü: `/home/user/esik-araclar/misafir/` (kan/ ve stil/ alt klasörleriyle). Python: `esik-araclar/ana`.
Font: Coiny tam sürüm (`araclar/maas_gunu/BENIOKU.md`), Lora, Poppins.
