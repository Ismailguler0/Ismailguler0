---
name: sekiz-bit-aksam-video
description: EŞİK kanalı için '8-bit akşam' tarzında Türkçe 9:16 kısa video (Shorts/Reels/TikTok) yapar - yandan bakış piksel sahneler, mor-pembe-turuncu noktalı (dither) akşam gökyüzü, katmanlı şehir silüetleri, yanan pencereler ve etraflarında noktalı parıltılar, çizgi bulutlar. Kullanıcı '8-bit', 'piksel akşam', 'gün batımı piksel', 'retro piksel', 'şu örnekteki gibi (roketli piksel video)' derse ya da piksel tarzı isteyip izometrik/ada demezse MUTLAKA bunu kullan. İzometrik ada/diorama istenirse izometrik-piksel-video kullanılır.
---

## ÖNCE İÇERİK: kanal verisi (Aralık 2026)
Korku/gerilim hikâye dizisi "Sakın Cevap Verme" 3.100 ve 1.100 izlendi; ansiklopedik tarih videosu (Nusret) 4 izlendi.
Bu skill ile video yapmadan önce metni şu kurala göre yaz:
- "Sen" dili: izleyici olayın içinde ("1958'de bir pilotsun…"), olay değil insan + tehdit anlatılır.
- Korku/gerilim/gizem duygusu; her 5-7 saniyede yeni bir merak ("ama sonra…").
- Başlık emir/uyarı: "Sakın…", "Bunu gece izleme", "Bu sesi duyarsan…". Mümkünse dizi ("Bölüm 1").
- Kanca formülü (3 vuruş, ilk 3 sn) + 16. saniyede ikinci kanca; görsel aynı anda vurur.


# 8-bit akşam – 9:16 kısa video

Kullanıcının beğendiği referans: yandan bakış, iri pikselli bir akşam sahnesi (roket rampası, şehir silüeti,
ışıklı pencere, mor-turuncu gökyüzü, noktalı parıltılar). Bu tarzı **kendi orijinal sahnelerimizle** kullan;
referans videonun roketini, sahnesini veya yazılarını kopyalama. Her zaman Türkçe çalış.

Kanal formatı aynen kalır: tek ekran, alt yazı hapı, en sonda EŞİK imzası. Bölünmüş ekran yapma.

## Ses
- Seslendirmeyi kullanıcı yapar ve mp3 yükler. ElevenLabs ile ses üretme.
- Önce metni yaz: ilk cümle merak uyandıran bir kanca, kısa cümleler, "..." ile duraklar, sayılar yazıyla.
  ElevenLabs metnini tek kod bloğunda ver.
- Kullanıcı "deneme/test" isterse seslendirmesiz yap: bilgiler ekranda yazı, arkada müzik ve efekt.
- Ses gelince: sessizlikleri kırp (-35 dB, ≥0.25 sn), highpass 70, hafif kompresör, loudnorm I=-16.
  Altyazıları silencedetect (-28 dB, d=0.08) ile bulunan konuşma parçalarına yerleştir.

## Hazır araçlar (`scripts/`)
Bu dosyaları baştan yazma, kullan:
- `pix8.py` – çizim motoru (540×960 tuval, x2 büyütme):
  - Hacim: `ellipsoid` (gövde, kafa, ay, ağaç tepesi), `cylinder` (direk, kule) – ışık yönüne göre rampa + noktalı ton geçişi + gölge tarafında kenar ışığı. `ramp_fill` ile her maskeye kendi ışık haritan.
  - Atmosfer: `glow_layers` (geniş 3 katmanlı parıltı), `halo`, `cloud_band` (kalın, alt kenarı ışık alan bulut), `stars`.
  - Ortam: `sky`/`dgrad`, `skyline`/`draw_skyline` (yanan pencere, kenar ışığı, sis), `sea` (dalga + güneş/ay/pencere yansımaları), `vgrad_rect`, `dither_rect`.
  - Karakter: `godwit` (gerçekçi kıyı kuşu; stand/fly, nefes, kanat fazı), `outlined` (1 px kontur), `mirrored` (sola baktırır), `tiny_bird`, `sparkle`.
  - 8-bit: `palettize` (sahne başına sabit ~40 renk), `HARD_W` (ton geçiş keskinliği).
  - Rampalar: `R_BIRD`, `R_WING`, `R_WOOD`, `R_STONE`, `R_MOON`. Paletler: `DUSK`, `NIGHT`, `DAWN`.
  - `upscale` (crop ile kamera), `captions`, `pill`, `signature`.
- `render8.py <sahne.py> sheet|frame|video <çıktı>` – kontrol görüntüsü / tek kare / sessiz video.
- `chipaudio.py <sahne.py> <çıktı.wav> [ses.mp3]` – sakin 8-bit müzik + efektler; ses verilirse müziği ~14 dB altında tutar, konuşmada kısar.
  - **Korku/gerilim/gizem konularında sakin müziği KULLANMA** (kullanıcı: "müzik sıkıcı"). Sahneye
    `MUSIC = dict(style='gerilim', bpm=96, root=..., parts=[(sn, seviye)...], hits=[sn...])` yaz:
    seviye 0 karanlık drone, 1 + kalp atışı/tik-tak, 2 + bas ostinatosu, 3 + yarım ton melodi; -1 = vuruş öncesi
    kısa sessizlik (16. sn kancasından ~0.25 sn önce koy). Seviye yükselmeden önce otomatik riser çalar.
    Müzik hikâyeyle birlikte inip çıkmalı: kanca 1→ olay 2-3 → 16. sn sessizlik+darbe → 0'dan tekrar tırman → final 0. Örnek: `ornek_tybee.py`.
- `ornek_fener.py` – ikinci örnek: fırtınada fener. Fırtına denizi = uzaktan yakına 12 dolu, üst üste binen dalga katmanı; her katman 3-4 dalganın karışımı (biri ters yönde) + dalga setleri + kabarma, dantel köpük, yatay su parlamaları, ufka yakın katmanlarda gök yansıması, tepelerde seyrek güneş parıltısı (ince çizgi dalga YETMEZ, kullanıcı "durgun su gibi" dedi), kayaya koşan kıvrık dev dalga (`breaker`), fenere kadar fışkıran köpük sütunu + su sisi + kayadan akan şelale, 360° dönen huzme, kameraya gelince göz kamaşması (`glare_fx`), çarpmada kamera sarsıntısı, yağmur.
- `ornek_kuslar.py` – tam örnek sahne dosyası (15 sn, 4 sahne). Yeni videoda kopyalayıp konuya göre değiştir.
  Sahne dosyası şunları tanımlar: `DUR`, `FPS`, `CAPS`, `SFX`, `SIG_T`, `frame_at(t)`.

Çalışma klasörü: `/home/user/esik-araclar/<konu>/`. Python: `/home/user/esik-araclar/ana/bin/python`.

## Görsel kurallar – çekiciliğin sırrı
Kullanıcının iki geri bildirimi bu tarzın sınırlarını çizer:
- İlk düz renkli deneme: "piksel ama çekici değil" → hacim, ışık ve atmosfer şart.
- Yumuşak gölgeli ikinci deneme: "3D gibi olmuş, 8-bit görsel dil olmazsa olmaz" → hacim **keskin, az tonlu**
  8-bit diliyle verilir; asla yumuşak 3D geçiş olmaz.

- Gerçekçi okyanus/3D çizici (Ultra-Water gibi FFT okyanus) denendi ve reddedildi: "8-bit tarzıma aykırı".
  Gerçekçi render alıp palete indirmek de olmaz. Deniz, dalga, ateş, duman gibi her şey 8-bit diliyle,
  kendi piksel kodumuzla çizilir; dışarıdan gerçekçi render motoru kullanılmaz.

**8-bit dili (olmazsa olmaz):**
- Her sahne `palettize(img, 'sahne_adı')` ile ~40 renklik sabit palete indirilir (büyütmeden önce).
  Göz kamaşması gibi beyaz patlamalar palete girmesin diye paletten SONRA çizilir.
- Gölge rampaları 3–4 ton; tonlar keskin sınırla ayrılır (`HARD_W` küçük). Noktalı (dither) geçiş yalnızca
  ton sınırındaki dar şeritte, gökyüzünde ve parıltılarda.
- Karakterler `outlined(...)` ile 1 px koyu konturlu çizilir (klasik sprite). Sola baktırmak için `mirrored(img, bird, ...)`.

**Çekicilik (dördü de her sahnede):**
1. **İnce piksel = detay.** 540×960 tuval. Kamera sadece tam piksel crop ile hareket eder (yakın plan 270×480).
   Yumuşak bulanıklık, döndürme, ölçekleme yok.
2. **Hacimli gölge (8-bit usulü).** Hiçbir önemli obje düz tek renk olmasın. Ana karakter, direkler, kuleler, ay,
   kayalar ışık yönüne göre 3–4 keskin tonla boyanır. Işık yönü sahnedeki güneş/ay ile tutarlı
   olsun (gün batımı soldaysa sol yüzler turuncu, sağ yüzler mor).
3. **Kenar ışığı.** Gölge tarafındaki kenarda 1 px parlak çizgi (gün batımında sıcak `RIM`, gecede soğuk mavi-beyaz).
   Silüet binaların üst kenarında da ince ışık çizgisi.
4. **Atmosfer.** Güneş/ay/lamba/pencere etrafında `glow_layers`; ufukta sis; kalın, alt kenarı ışık alan bulutlar;
   suda ışık yansımaları. Ön planda en az bir büyük sıcak ışık kaynağı (pencere, fener).

Ayrıca:
- **Gerçekçi karakter:** gerçek hayvanın/objenin oranlarını kullan (ince boyun, uzun bacak, tüy deseni, gözde parlama
  pikseli). Önce karakteri boş gökyüzünde büyük çizip `frame` ile incele, "kardan adam" gibi üst üste toplar
  görünüyorsa oranları düzelt; sonra sahneye koy.
- **Ana karakter büyük:** genişliğin en az 1/5'i; yakın planda daha da büyük.
- **Derinlik:** uzak silüet (pembe-mor, sisli) → orta silüet (yanan pencereler) → ön plan (hacimli, detaylı).
- **Hep hareket:** bulut, dalga, pencere titremesi, yıldız, fener ışığı, karakterin nefesi/kafa hareketi.
- Karakter hikâyede anlamlı yöne baksın (varışta güneşe doğru gibi) – gerekirse `mirrored`.
- Ana görseller son karede y 200–1300; alt kısım koyu zemin (altyazı ve imza için).
- 3–5 sahne, düz kesme + whoosh. Bilgiler ekranda öğe olarak (sayaç hapları, parıltı).


## Katman yığma (sprite stacking) – dönen 3D piksel nesneler
Kullanıcı Instagram'da gördü, denendi ve beğenildi ("Güzel olmuş, beğendim"). Nesne yatay dilimlere bölünür; her dilim
tek bir resim olarak döndürülür ve 1 kat yukarı kaydırılıp üst üste konur → hiç 3D program olmadan her açıdan
görünen 8-bit nesne. Dönen nesne, uzay aracı, gemi, araç, bina, makine anlatımlarında kullan.
- Örnekler: `ornek_voyager.py` (uzay aracı, altın plak, Satürn halkaları; 25 sn) ve `ornek_kasaba.py`
  (dilimlerden kasaba, dönen takip kamerası, araba sürüşü; 13 sn). Gerekeni kopyala.
- Model: `Vox(nx, ny, nz)` + `put(maske, renk)`; şekilleri yuvarlak kur (superellipse, küre, silindir maskeleri) –
  kullanıcı köşeli kutuları "çok net" buldu. `shade_bake` gölgeyi **3 düz tona** pişirir.
- Çizim: `draw_stack(img, obj, S, px, py, açı, K, sq)` her dilimi `cv2.warpAffine(INTER_NEAREST)` ile döndürür.
  Noktaları tek tek döndürme (boşluk ve karıncalanma yapar). Aynı noktaya iki renk koyma (son konan kalmalı).
- Çizim sırası: önce arkadaki nesne (ekran y'si küçük), sonra öndeki; her nesnede alttan üste dilim.
- Kamera: her şey dilimlerden olursa kamera dönebilir (`ornek_kasaba.py`: zemin de aynı açıyla `warpAffine`,
  sonsuz çimen için `BORDER_WRAP`). Eğik bakış `SQ≈0.62`, kat yüksekliği `ZS≈0.85`.
- **8-bit ayarı (kullanıcı "daha 8-bit, basit" dedi):** tuval 180×320, x6 büyütme (iri piksel); **elle seçilmiş
  sabit palet** (24–32 renk, `pal8` LUT) – otomatik palet önemli renkleri atabiliyor (cam mavisi pembeye döndü);
  gökyüzü geçişlerine Bayer noktası ekle; dış kontur 1 px koyu.

## Altyazı ve imza
- Net yazı (büyütmeden sonra): koyu yuvarlak hap (30,26,26, %84), Poppins Medium 46 px, sıcak beyaz; anahtar kelime
  turuncu (255,150,60) – metinde `[köşeli parantez]` ile işaretle. Merkez y≈1608.
- Ekranda sayılar rakamla (13.560), isimler gerçek yazılışıyla.
- **EŞİK imzası** (her videoda): `signature(frame, t, SIG_T)` – Lora 92 px krem, harf arası 34 px, y≈1490, altında
  5 px çizgi (y≈1572) ortadan büyür. Bitişten ~2.4 sn önce başlar. İmza açıkken altyazıyı y≈1350'ye al.

## Ses tasarımı
- Müzik: sakin 8-bit, A minör pentatonik, ~92 BPM (`MUSIC = dict(bpm=..., root=...)` ile değiştirilebilir).
- Efektler `SFX` listesinde: `crash` (dalga çarpması), `wind` (rüzgar, 3 sn), `glare` (göz kamaşması), `chirp` (kuş), `whoosh` (kesme), `tick` (sayaç), `sparkle` (varış/ödül),
  `flutter` (kanat), `chime` (imza), `blip` (yazı belirmesi – altyazılarda otomatik). Her efekti olayın tam karesine koy.
- Son karışım loudnorm I=-14, TP=-1.2.
- **Kullanıcı (11 Aralık 2026): 8-bit efektler (yazı bipleri, kare dalga tık, cızırtılı çarpma) "rahatsız ediyor".** Gerilim/tarih
  videolarında `chipaudio.py` efektleri yerine sinematik efekt sesi kullan: `ornek_felaket_10sn_1_ses.py` (okyanus uğultusu,
  sinüs Mors, derin bum, yumuşak whoosh, çan, sürtünme, gövde inlemesi, hafif yankı; yazı bipi YOK). Sahne zamanlarını değiştirip çalıştır.

## İş akışı
1. Konuyu web'de doğrula (sayı, tarih). Emin olunamayan bilgiyi metne koyma.
2. Metin + ElevenLabs metni (test ise atla).
3. `ornek_kuslar.py`'yi kopyala, sahneleri konuya göre yeniden tasarla.
4. `render8.py ... sheet` ile 9 karelik kontrol görüntüsü al ve bak: karakter yeterince büyük mü, yazılar bir şeyle
   çakışıyor mu, imza okunuyor mu? Karakterlere `frame` ile büyük boyutta bak. Düzelt.
5. `render8.py ... video` → `chipaudio.py` → birleştir:
   `ffmpeg -i video.mp4 -i ses.wav -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart son.mp4`
6. Ağır işleri teker teker çalıştır (bellek sınırlı).
7. SendUserFile ile gönder; kısa Türkçe özet: süre, sahne sayısı, sesle ne yapıldı, müzik seviyesi, düzeltme teklifi.

## Ses temizleme (kullanıcı kaydı için standart zincir)
Kullanıcı "cızırtı, hışırtı kaldır" dediğinden beri her seste bu zincir kullanılır (önce sessizlik kısaltma `kesik.wav`):
```
ffmpeg -i kesik.wav -af "adeclick=w=55:o=75,adeclip,highpass=f=85,lowpass=f=11000,afftdn=nr=24:nf=-40:tn=1,afftdn=nr=10:nf=-46,agate=threshold=0.01:ratio=6:range=0.06:attack=4:release=140,deesser=i=0.4,equalizer=f=250:t=q:w=1:g=-2,equalizer=f=3000:t=q:w=1.2:g=1.5,acompressor=threshold=-20dB:ratio=3:attack=6:release=90:makeup=2,alimiter=limit=0.95,loudnorm=I=-16:TP=-1.5:LRA=9" -ar 44100 ses_islenmis.wav
```
Sonuç (Lagari kaydı): konuşma aralarındaki gürültü -49 dB'den -80 dB'ye indi, konuşma seviyesi aynı kaldı. Temizlikten sonra faster-whisper ile kelimelerin kesilmediğini kontrol et.


## "Tarihin En Aura Anları" serisi (seslendirmesiz, müzikli) – veriden çıkan kurallar
Örnekler: `ornek_aura_anlari.py` (B1, 34.5B izlenme), `ornek_aura_anlari_2.py` (B2, 4B).
- Zamanlama `aura.py`'deki gibi şarkı vuruşlarına oturur (Aura Farming 1:14.5: drop 4.0 sn, ara 22.4 sn, 2. drop 30.12 sn, ölçü 2.176 sn).
- **İlk kare:** net, anlaşılır bir sahne + ters köşe cümlesi hemen ("Vuruldu... ama durmadı", "Bu adam İKİ atom bombasından kurtuldu"). Beyaz flaşla açma, yabancı isimle açma.
- Kapak = ters köşe cümlesi (B1 kapağı: "VURULDU... / AMA DURMADI!").
- Türk kahramanları (Ulubatlı, Barbaros, Seyit Onbaşı) paylaşım getiriyor; her bölümde en az biri olsun.
- Son kart en fazla 2-3 sn: "Bence en aura N'dir. Peki sence hangisi?" + "Bölüm X için takip et".
- Kullanıcı şarkıyı Instagram'dan ekler; müziksiz (efektli) versiyon asıl teslimdir. Müzikli versiyon yalnız kullanıcıya (repoya koyma).
- **Karakter çizim kuralı (kullanıcı, B7: "suikastçılar, korsanlar kötü olmuş"):** konuşan/olaya katılan HER insan
  (yan karakterler dahil: muhafız, suikastçı, korsan, elçi, eş) ana kahraman gibi **omuzdan yukarı yakın plan** (`*_bust`:
  `head` + `eyes` + gölgeli giysi + şapka/sakal detayı) çizilir. `figure()` ile kutu gövdeli küçük boydan figür KULLANMA;
  yalnız uzak kalabalık (ordu, süvari dalgası) için olur. Örnek: `ornek_aura_anlari_7.py` → `guard_bust`, `anarchist_bust`,
  `pirate_bust`, `envoy_bust`, `wife_bust`.
