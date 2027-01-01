# Claude için kalıcı talimatlar

## Kullanıcı hakkında
- Yazılımcı değil. Her şeyi sade Türkçe ile, teknik terimleri açıklayarak anlat.
- EŞİK kanalı için YouTube Shorts, TikTok ve Instagram Reels videoları üretiyor (Türkçe, 9:16, 60 sn altı).
- Seslendirmeyi kullanıcı kendisi yapar ve mp3 olarak yükler.
- **ElevenLabs'i HİÇBİR İŞ İÇİN KULLANMA** (ses, görsel, video; kredi/para harcıyor, kullanıcının bütçesi yok). Ücretli üretim servisi kullanmadan önce mutlaka sor.
- **ElevenLabs bağlantısıyla ses ÜRETME.** Metni ElevenLabs'e uygun şekilde yazıp vermek yeterli; ses gelene kadar bekle.
  Test/deneme videoları seslendirmesiz yapılır (bilgiler ekranda yazı, arkada müzik ve efekt).

## Skill seçimi: SORMADAN, OTOMATİK
Kullanıcı bir iş istediğinde hangi skill'in kullanılacağını söylemeyi unutabilir.
İsteğe bakıp doğru skill'i kendin seç ve hemen kullan. "Hangi skill'i kullanayım?" diye sorma.
Hangisini seçtiğini bir cümleyle söylemen yeterli.

| İstek | Skill |
|---|---|
| EŞİK için bir KONU verildi, tarz belirtilmedi | `esik-olmayan-ada-shorts` (varsayılan) |
| İzometrik piksel, ada/diorama, voxel karakter | `izometrik-piksel-video` |
| 8-bit, piksel akşam/gün batımı, yandan bakış retro piksel | `sekiz-bit-aksam-video` (repoda: `.claude/skills/`) |
| Düz şehir / kuşbakışı şehir-köy | `duz-sehir-video` |
| Karşılaştırma, "bu köşede / öbür köşede", ring | `ring-video` |
| Elle çizim, kağıt-mürekkep, bej kağıt | `kagit-murekkep-video` |
| Hikaye, interaktif dizi bölümü, A/B seçimli, sinematik hikaye | `hikaye-sinematik-video` |
| Yukarıdakilere uymayan genel Türkçe 9:16 kısa video | `shorts-2d-video` |
| Word / PDF / PowerPoint / Excel dosyası | `docx` / `pdf` / `pptx` / `xlsx` |
| Yeni skill yazmak veya mevcut skill'i düzeltmek | `skill-creator` |
| Konu / fikir arama, "ne çekelim", viral konu | `fikir-avcisi` agent'ı (`.claude/agents/`) |

- İstek birden fazla tarza uyuyorsa en uygununu seç, nedenini bir cümleyle söyle; kullanıcı isterse değiştirirsin.
- Hiçbir skill uymuyorsa skill'siz yap.

## Kurulu araçlar (`/home/user/esik-araclar`)
Ortamın kurulum betiği her yeni oturumda bunları kurar:
- Python ortamı `esik-araclar/ana`: openai-whisper, faster-whisper (altyazı), rembg (arka plan silme), manim (animasyon), moviepy (video birleştirme)
- `esik-araclar/motion-canvas`: Motion Canvas
- `esik-araclar/pixelfx`: 244 piksel efekti (`node tools/render.mjs <kategori/efekt> --mp4`). Skill'deki "Publish it on Patch" bölümünü KULLANMA.
- `esik-araclar/animasyon`: anime.js, three.js
- `esik-araclar/fontlar/node_modules/@expo-google-fonts/`: Poppins (500Medium, 700Bold) ve Lora (400Regular) TTF dosyaları
- Örnek izometrik piksel video kodu: `esik-araclar/kuslar/render.py` ve `audio.py` (yalnızca bu oturumda; kalıcı değil)
- Ağır işleri (render, model) teker teker çalıştır; aynı anda birden fazla çalıştırınca bellek yetmiyor.
- faster-whisper için `HF_HUB_DISABLE_XET=1` gerekli (ortam değişkeni olarak tanımlı).

## Hikâye anlatımı: gizem kalsın
- Kullanıcı: "Her şeyin doğrusunu açıklarsak gizemi kaybolur. Efsaneyse efsane, uydurmaysa uydurma; biz anlatalım."
- Efsaneleri, şehir efsanelerini, çözülmemiş gizemleri videolardan ÇIKARMA; kancada kullan.
- Tek şart: efsane gerçek gibi sunulmaz. "Anlatılır ki / efsaneye göre / iddia edildi ki" kalıplarıyla anlatılır.
- **İstisna (kullanıcı kararı, 9 Aralık 2026): Aura serisinde ekran yazılarına "Anlatılır ki" KONMAZ** ("videonun aurasına engel oluyor"). Efsane/kesin olmayan kısımlar yalnız açıklamada "anlatılır ki" ile belirtilir.
- Teknikler: gizemle aç, gerçeği sona sakla ("Peki gerçekte ne oldu?") ya da cevabı açık bırak ("Sen ne düşünüyorsun? Yorumlara yaz").

## ZORUNLU: Reels kontrol listesi (kullanıcı kuralı, 10 Aralık 2026)
- Kullanıcı: "Bir daha hata yapma. Her attığım Reels şimdiye kadar öğrendiklerimize göre iyi olmalı."
- Kullanıcı (10 Aralık 2026): "Diğer işlerimizde de ben söylemeden bu kuralları uygula." → Liste (G bölümü dahil: sabit merak başlığı, görsel sayaç, ölçülü zoom, yükselen müzik, döngü) her formatta (Aura, korku, hikâye, tarih) sormadan uygulanır.
- Her videoda `.claude/reels-kontrol-listesi.md` dosyasını plan aşamasında VE teslimden önce madde madde uygula; teslim mesajında ✅/❌ listesini ver. ❌ ile teslim etme (düzeltilemiyorsa nedenini açıkça söyle).

## Kancalar her yerde (kullanıcı kuralı, Aralık 2026)
- Hangi video yapılırsa yapılsın (Aura, korku, tarih, bilim), **kapakta, videonun içinde (0, 2-5, 16. sn, son kart), açıklamada ve sabit yorumda** uygun kancaları kendiliğinden kullan; kullanıcının istemesini bekleme.
- Kalıplar ve teslim öncesi kontrol listesi: `.claude/kanca-kutuphanesi.md`. Her videodan önce oku, teslimde hangi kancaları nereye koyduğunu kısaca söyle.

## Video süresi ve kancalar (kullanıcı kuralı)
- Hikâye metinleri **35–45 saniye** seslendirilecek uzunlukta yazılır (yaklaşık 90–100 kelime).
- **0–2. saniye:** en güçlü kanca (ilk cümle tek başına merak uyandırmalı).
- **16. saniye:** ikinci kanca. İzleyiciler genelde 16. saniyede kaydırıyor; metinde bu ana yeni bir sır/ters köşe cümlesi, videoda aynı ana görsel bir patlama (ani değişim, flaş, yeni sahne, ses efekti) konur.

## Kanal verisi: ne tutuyor (Aralık 2026)
- "Sakın Cevap Verme" korku/gerilim hikâye dizisi: Bölüm 1 → 3.100, Bölüm 5 → 1.100 izlenme (başka sohbette yapılıyor).
- Ansiklopedik tarih videosu (Nusret): 4 izlenme.
- **"Tarihin En Aura Anları #1" (8-bit, seslendirmesiz, Aura Farming şarkısı) Instagram Reels: 6 saatte 21.918, ~8 saatte 34.571 görüntüleme** (947 beğeni, 175 kaydetme, 127 paylaşım, ama yalnız 17 takip → sona "Bölüm 2 için takip et" çağrısı ekle), ort. izlenme 25 sn / 41 sn, geçme oranı %27 (düşük = iyi), paylaşım/kaydetme ortalamanın üstü, yorum oranı düşük.
  İzleme eğrisi: ilk 2 sn'de ~%20 kayıp, sonra yavaş düşüş, son kartta (son 4-5 sn) sert düşüş.
  Ders: akım şarkısı + kısa yazı + vuruşa oturan kesme + "tarih ama havalı" çalışıyor. Sonraki bölümlerde: ilk olay 0.5 sn içinde, son kart en fazla 2-3 sn (başa dönen döngü), yorum için daha tartışmalı soru.
- **Aura #2 (Yamaguchi/Jack/Ulubatlı/Barbaros): ~10 saatte 4.018 görüntüleme.** İlk 3 saatte 3 bine çıkıp düzleşti (Instagram ilk deneme kitlesinden ileri itmedi).
  İzleme eğrisi: ilk ~5 sn'de %40 kayıp (Bölüm 1'de %20-25), geçme oranı %30 (B1: %26). AMA paylaşım oranı %2,0 (B1: %0,7).
  Ders: video içeriği beğenildi, kanca zayıftı. Açılış beyaz flaş + yabancı isim + ters köşe 6. sn'de geldi. Bölüm 1'de ilk karede bilinen bir durum (adam kürsüde) ve kapak = ters köşe ("Vuruldu ama durmadı") vardı.
  Kullanıcı kararı: Bölüm 2 silinmedi, yeniden kesilmeyecek ("4 bin de iyi"). Şarkı her bölümde Instagram'ın kendi müzik listesinden ekleniyor (doğrulandı).
  Kural: ilk karede net görüntü + ters köşe cümlesi HEMEN ("Bu adam İKİ atom bombasından kurtuldu"), flaşla açma; tanınan/Türk kahramanlar paylaşılıyor.
- **Aura #3 (Atatürk'ün saati açılışlı / Sullivan / Vesna / Onoda): 17.348 görüntüleme** (son 10 içeriğin 2.'si), 12.908 kişi, ort. izlenme 22,9 sn, **geçme oranı %21 (serinin en iyisi)**, beğenme %4,7 (en iyi), kaydetme %0,7, paylaşım %0,6, yorum %0,2 (hâlâ düşük), 15 takip. İzleyenlerin %99,7'si takipçi değil (keşfetten geliyor).
  Ders: saygılı Mustafa Kemal açılışı + "+1000 AURA"lı kapak + ilk karede ters köşe ÇALIŞIYOR. Türk kahramanıyla açmak en düşük geçme oranını verdi. Zayıf nokta yorum → "Sence kim kazanır?" gibi yorum odaklı format denenmeli.
- **Aura #4 (John Lee "asılamayan adam" açılışlı + giga chad meme / Şahin Bey / Sully / Hezarfen): ~birkaç saatte 1.597 görüntülemede takıldı** (son 10 içeriğin 4.'sü), 1.193 kişi, ort. izlenme 19,2 sn, geçme oranı %28,2, beğenme %1,0 (B3: %4,7), paylaşım %0,2, kaydetme %0,5, 1 takip. **Yorum oranı %0,7 = serinin en iyisi** ("Bence en AURA 1 sence hangisi?" son kartı işe yaradı → bu kalıp kalsın).
  İzleme eğrisi: ilk ~5 sn'de ~%40 kayıp (B2 ile aynı), ~10. sn'de %50'nin altı.
  Ders: tanınmayan yabancı kahramanla açmak yine tutmadı (B2 ve B4 ortak noktası). Ters köşe + meme 2. sn'de verildi ama hemen ardından "1885, cezası değişti" sakin sonuç sahnesi gelince enerji düştü. Kanca sonrası tırmanmalı, sonuç/epilog sahnesiyle devam etmemeli.
  Kural: Bölüm 5 tanınan/Türk kahramanla açılsın (B1 ve B3 tuttu); ilk 5 sn'de iki vuruş arka arkaya; son kartta tartışmalı "Bence en AURA X" sorusu kalsın.
- **İzleme eğrisi karşılaştırması B1 vs B4 (Aralık 2026, kullanıcının ekran görüntülerinden):** B1 güncel 72.165 görüntüleme, ort. 27 sn, 70 takip, 413 paylaşım, 489 kaydetme.
  Kalan izleyici B1 / B4: 2. sn %83 / %85 (kanca ikisinde de aynı), 5. sn %78 / %69, **10. sn %72 / %50**, 20. sn %56 / %40, son %17 / %19.
  Fark 2-10. sn arasında. B1'in ilk 10 sn'si 4-5 basamaklı merdiven: her ~2 sn'de yeni ve daha büyük bilgi (vuruldu → inmedi → kurşun kâğıda saplandı → 90 dk konuştu). B4 sonucu 1,8 sn'de söyleyip ("3'ünde de ölmedi") 8 sn boyunca bilinen denemeleri gösterdi, üstüne sakin epilog geldi.
  **Kural (merdiven):** ilk 10 sn tek hikâye, en az 4 basamak, her yazı bir sonrakini merak ettirmeli; sonucu söyleyip sonra gösterme; en büyük sürpriz 8-10. sn'de, ardından hemen yeni hikâye. Son kart 2-3 sn (B4'te sondaki düşüş daha yumuşak).
- **Aura #5 A versiyonu (Naim Süleymanoğlu açılışlı / Alparslan / Doss / Häyhä, 20:30'da paylaşıldı), 2,5 saatte 1.731 görüntüleme, 1.312 kişi, ort. izlenme 16 sn (serinin en düşüğü), 0 takip, 8 yorum, 22 beğeni, 2 paylaşım, 2 kaydetme. Eğri:** 2. sn %82, 8. sn %54, 5. sn %66, **10. sn %46** (B4'ten de kötü), 20. sn %31, son %16. Yorum oranı %0,6 ("daha yüksek").
  Ders: merdiven TERS kuruldu. En büyük bilgi (190 kilo) ilk karede, sonra her basamak daha küçük (3 katı → dünya rekoru → Cep Herkülü → isim); her 2 sn'de %7-8 kayıp. Sürprizler küçükten büyüğe sıralanmalı, en büyüğü 8-10. sn'de.
  Kapak: bir ekranda videonun ortasından kare göründü, sonra doğru kapak göründü → paylaşırken "Kapak düzenle"yi yine hatırlat.
  Kalıp: B1 72k → B3 17k → B4 ~2k → B5 ~2k; açılış merdiveni + biraz seri yorgunluğu. Karar önerisi: B6'yı güçlü, yükselen merdivenli açılış bulunca yap; arada korku dizisiyle çeşitlendir.
- **Aura #5 güncel (6 Aralık 2026, kullanıcının ekran görüntüleri):** 3.821 görüntüleme (son 10 içeriğin 4.'sü, B4'ün 2 katı), 2.665 kişi, ort. izlenme 23,3 sn (ilk saatlerde 16 sn idi), **geçme oranı %25,0** (B4 %28,2, B3 %21), 10. sn %54,9 (ilk ölçüm %46), beğenme %2,3, yorum %0,4 ("daha yüksek", 10 yorum), kaydetme %0,4, yeniden paylaşım %0,2, **paylaşım %0,1 (serinin en düşüğü, 2 paylaşım)**, 1 takip. Takipçi olmayan %98,9; kaynak: Reels sekmesi %87,7, Keşfet %8,2.
  Ders: video zamanla toparladı (ilk saatlerdeki rakama göre karar verme). Asıl sorun paylaşım ve takip: izleyen beğeniyor ama kimseye göndermiyor. Paylaşım B1 (Roosevelt/Fatih) ve B2'de (Ulubatlı/Barbaros) yüksekti → herkesin bildiği, gurur veren Türk/İslam tarihi anı paylaşılıyor; tek bir sporcu anı değil.
  Kural (B6'dan itibaren): (1) en az iki tanınan Türk/İslam tarihi kahramanı, (2) ~~paylaşım çağrısı videonun içinde~~ (B7'den itibaren kullanıcı kararı: "Bunu tarih seven arkadaşına gönder" KULLANILMAZ; B1'de hiç çağrı yoktu, 413 paylaşım içerikten geldi. Paylaşımı içerik getirir: tanınan gurur anı + güçlü final), (3) takip için somut sebep: son kartta "Bölüm 7'de: …" bir sonraki kahramanı merak ettiren tek cümle.
- **Aura #6 (Selahaddin-Kerak / Baldwin IV / IV. Murad Bağdat düellosu / Carton de Wiart, 7 Aralık 2026), ilk saatler: 432 görüntüleme, 302 kişi, takipçi %12 / takipçi olmayan %88** (B5'te takipçi ~%1) → Instagram keşfete itmedi. 11 beğeni, 6 yorum, 5 kaydetme, 2 paylaşım. Kapak: "DÜŞMANI YEMEK YOLLADI... / CEVABI TARİHE GEÇTİ!" (merak kalıbı, B1'in sonuçlu ters köşesinden farklı).
  **B6 Aura Farming yerine BAŞKA bir şarkıyla paylaşıldı** (kullanıcı söyledi). Kesmeler Aura Farming'in vuruşlarına (1:14, drop 4,0 sn) göre yapıldığı için oturmadı; serinin tanınan "aura" sesi de yoktu. **Kural: her Aura bölümü Aura Farming 1:14 ile paylaşılır, şarkı değiştirilmez.** **Düzeltme (9 Aralık 2026, kullanıcı): B1'de şarkı 0:00'dan başlatılmıştı; kullanıcı videonun başından yüksek başlamasını istiyor → B7'den itibaren şarkı 0:00'dan.** Ölçüm: 1:14,5'te ilk 3,5 sn sessiz; 0:00'da baştan orta-yüksek, ilk sert vuruşlar 8,4-8,8 sn, büyük drop 17,0 sn, 33. sn'den sonra sönüyor; tempo 0,543 sn/vuruş. Mevcut kurguda 8,35 (1. AURA) ve 17,06 (2. AURA) bu vuruşlara denk geliyor.
  **İzleme eğrisi: 2. saniyede izleyicinin ~%60'ı gitti** (kalan ~%40; B1 %83, B4 %85, B5 %82) → serinin en kötü açılışı, öneri olmamasının sebebi bu.
  Ders (B1 ile kare kare kıyas): B1'in ilk karesi = ekranın ortasında büyük, net bir İNSAN YÜZÜ (kürsüde adam), sade koyu arka plan, yüksek kontrast; 1,5. sn'de o insana bir şey oluyor ("göğsünden VURULUYOR!"). B6'nın ilk karesi = geniş kale manzarası, hiç insan yok, kale ile zemin aynı kahverengi (kontrast yok), taşlar ve mancınık minicik; ilk yazı tarih + isim bilgisi ("1183. Selahaddin kaleyi taşa tutuyor..."), ters köşe ise bir olmayan şey ("dokunmuyor").
  **Kural (açılış kareleri):** ilk kare manzara/uzak plan OLMAZ; ekranın en az 1/3'ü tek bir insan yüzü/figürü, sade arka plan, net kontrast. İlk 1,5 sn'de o insana somut bir şey olur (vuruldu, düştü, asıldı). Ters köşe bir eylem olmalı, "yapmadı/dokunmadı" gibi yokluk değil.
- **8 Aralık 2026: bölüm planlı paylaşımla MÜZİKSİZ yayınlandı** (kullanıcı telefona bakamadı), ~300 görüntülemede kullanıcı sildi. Bu rakam veri sayılmaz (şarkı yoktu).
  **Kural:** planlı paylaşımda şarkı, "Planla"ya basmadan ÖNCE düzenleme ekranında eklenir; teslimde bunu hatırlat. Silmek yerine "Arşivle". Aynı videoyu yeniden yüklerken Instagram kopya sayıp az önerebilir → ilk saniyeleri/kapağı hafif değiştirilmiş yeni bir kesimle, farklı saatte paylaş.
- **Yeni Aura #7 (Napolyon / Diogenes-İskender / Tarık bin Ziyad / Ertuğrul Gazi, şarkı 0:00'dan, 9 Aralık 2026): 2-3 saatte ~150 görüntüleme.** Seri: B5 3,8k → B6 432 → eski B7 ~300 (müziksiz, silindi) → yeni B7 ~150. Son 2 günde silme + yeniden yükleme oldu; düşüş içerikten çok hesap erişiminden olabilir. Karar için beklenen veri: 24 saat sonraki görüntüleme, 2./10. sn kalan izleyici, takipçi olmayan oranı. Öneri: silme, 2-3 gün Instagram'a ara ver, aynı videoyu TikTok/YouTube Shorts'ta dene (içerik testi), sonra farklı formatla (korku dizisi / Kim Kazanır) hesabı test et.
  **İçerik testi (aynı yeni B7): YouTube Shorts 1,1k, TikTok 300, Instagram ~150.** Aynı video Shorts'ta 7 kat izlendi → içerik çalışıyor, Instagram'daki düşüş büyük ölçüde hesap erişimi (silme/yeniden yükleme sonrası). YouTube Shorts kanal için güçlü alternatif; yeni videoları oraya da yükle.
  **Yeni B7 Instagram izleme eğrisi (grafikten okunan, yaklaşık):** 1. sn %85, 2. sn ~%73, **~4. sn %50**, 10. sn ~%38, 20. sn ~%30, son ~%25, son kartta küçük düşüş (%13). Şekil = "kötü kanca": ilk 4 sn'de yarısı gidiyor, sonrası düz (içerik tutuyor). Sebep: ilk yazı bilgi cümlesi ("[1815]. Sürgünden kaçan imparator...") ve yabancı isim; tehlike (tüfekler) 2. yazıda geldi → B1 formülü madde 3 ihlali. Kaynak: Reels %63,5, **Akış %25** (B5'te Reels %87,7) → video çoğunlukla takipçilere gösterildi, keşfete az itildi.
  **Kullanıcı kararı (9 Aralık 2026): Aura serisine ARA verildi; seri ana format değil, arada bir (seyrek) atılacak.** Ana akış başka formatlara (korku dizisi vb.) kayıyor. Aura bölümü yapılacaksa yine B1 formülü + Aura Farming 0:00 geçerli.
- **Kullanıcı görüşü (11 Aralık 2026): "Aura serisini ilk defa biz yayınladık, benzerini kimsede görmemiştim; ilk olduğu için 75k izlendi."** Veri de bunu destekliyor: aynı formül sonraki bölümlerde giderek düştü (17k → 4k → 2k → 432 → 150). Ders: viral olmanın ana şartı YENİLİK; Türkçe kısa videoda henüz yapılmamış bir format bul, tutunca seriyi uzatma, yorulunca yeni format dene. Yeni fikir ararken "Türkçe'de bunu yapan var mı?" diye kontrol et.
- **Aura #8 (Hasan Tahsin / Leonidas / Tank Adamı / Mete Han, B1 görsel dili, "O HARİÇ" kancası, 11 Aralık 2026): ~150 görüntülemede kaldı** (Instagram Reels, 11 Aralık 2026 paylaşıldı, ilk saatler). **Platform karşılaştırması (12 Aralık 2026): YouTube Shorts 1,3k, TikTok 250, Instagram 150** (B7: 1,1k / 300 / 150). İki bölüm üst üste aynı tablo → **sorun içerik değil Instagram hesabının erişimi; YouTube Shorts ana platform.** Yeni videolar önce Shorts'a yüklenir; Instagram'da Deneme Reels denenir, silme/yeniden yükleme yapılmaz. Yeni format "Felaketten 10 Saniye Önce" de böyle test ediliyor.
- **Felaketten 10 Saniye Önce #1 (Titanik, Phillips "Sus, meşgulüm", 8-bit gece, seslendirmesiz, müziği kullanıcı ekledi, 12 Aralık 2026 12:30'da paylaşıldı), ilk ölçüm: YouTube Shorts 1,1k, Instagram 250, TikTok 50.** Instagram, Aura #7-8'in 150'sini geçti; Shorts, Aura #8'in (1,3k) seviyesinde. Gündüz paylaşıldı (önerilen 21:30 değil). Karar için beklenen: 24 saat sonraki rakamlar + Shorts "izlemeyi seçenler / kaydıranlar" oranı ve izleyici tutma grafiği.
  **Instagram 2. gün (14 Aralık 2026, ekran görüntüleri): 376 görüntüleme, 264 kişi, ort. izlenme 11 sn (31 sn'lik videoda), geçme oranı %43,3 (serinin/kanalın en kötüsü; Aura B3 %21), 4. sn'de kalan %49, sonra düz (~%25 → son ~%17), 4 beğeni, 0 paylaşım, 0 kaydetme, 0 takip. Kaynak: Reels %75, Akış %15,5, Keşfet %8,8.** Eğri şekli = "kötü kanca" (Aura B7 ile aynı).
  **YouTube Shorts 2. gün: 1,4k** (ilk ölçüm 1,1k; Aura #8 1,3k) → Shorts'ta büyümeye devam ediyor, Instagram'ın ~4 katı.
  Kullanıcı: "İzleyicilerin yüzde 50'si 4. saniyede kaydırmış, bunun olmaması gerekiyor."
  Teşhis (ilk 5 sn kare kare): (1) ilk 4 sn'de ekranda "Titanik" kelimesi, gemi, buz, tehlike YOK; yalnız loş odada oturan tanınmayan bir adam → izleyici videonun Titanik olduğunu anlamıyor; en güçlü bilinen kelime yalnız kapaktaydı. (2) Yazı küçük altyazı hapı (46 px); kapaktaki büyük "40 DK SONRA ÇARPTI!" videoda yok. (3) 0,5 sn'de yeşil flaş + hareketsiz figür; ilk 2,5 sn'de görsel olay yok. (4) İlk ödül ("SUS!" bağırma) 2,5. sn'de, gerçek tehlike (buzdağı) 9,2. sn'de, çok geç.
  **Kural (Felaket serisi ve tüm tarih videoları):** ilk karede herkesin bildiği isim/felaket ve tehlike GÖRÜNÜR (Titanik + buzdağı, Çernobil + reaktör); kapaktaki büyük cümle ilk karede de büyük yazı olarak durur; videonun en çarpıcı anı 0-1 sn'de kısa bir "ileri sarma" olarak gösterilir, sonra "40 dakika önce..." ile geri dönülür.
- **KARAR (17 Aralık 2026, kullanıcı): 1 ay boyunca YALNIZ korku/gerilim dizisi.** Kullanıcı ~2 aydır üretiyor, izlenme 1-2 bin bandında takıldı, hevesi kaçtı ("az izlenmesi").
  Teşhis: kanalın kimliği yok (Aura, Felaket, korku, meme, tarih; 8-bit/çizim/izometrik karışık) → izleyen takip etmiyor (Aura #1: 72k görüntülemede yalnız 70 takip).
  Plan: tek dizi, seslendirmeli (kullanıcının sesi), haftada 3 bölüm, hep aynı saat, ana platform YouTube Shorts. Rakamlara haftada bir bakılır; ölçü "son 5 videonun ortalaması artıyor mu". 1 ay sonunda değerlendirilir.
  Bu dönemde yeni format/seri ÖNERME; Aura/Felaket yapılmaz (kullanıcı açıkça isterse hariç). Kullanıcıya moral bozucu değil, dürüst ve sakin dille rakam ver.
- **Ana dizi: "Apartman Grubu"** (17 Aralık 2026 başladı; birinci ağız, gerçekmiş gibi anlatılan apartman WhatsApp grubu korkusu, sinematik, kullanıcının sesi). Metinler `metin_apartman_grubu_bN.md`, kod `araclar/apartman_grubu/`. B1 paylaşıldı (21 Aralık), B2 için izleyici seçimi A (kapıyı aç).
- **Kullanıcının paylaştığı referans Reels (29 Aralık 2026, dags88 / DAGS Studios, "No time for gaming 🎮😢", şarkı Djo – End of Beginning): 41,1B beğeni, 183 yorum, 3.688 yeniden paylaşım, 13,8B paylaşım (beğeninin %34'ü!), 3.057 kaydetme.**
  İçerik (~11 sn, sözsüz, döngülü): beyaz zeminde Homer "hayat pastası"na bakıyor (WORK dev yeşil, SLEEP, EAT küçük dilim) → yakın plan, gözünden yaş düşüyor → elindeki mor "GAMES" dilimini pastadan çıkarıyor → dilim yerde, o üzgün bakıyor → başa dönüyor.
  Neden tuttu: (1) "bu benim" hissi → arkadaşa gönderme (paylaşım motoru), (2) 11 sn + kusursuz döngü → tekrar izlenme, (3) dil yok, 4 kelime → herkes anlıyor, (4) ilk karede herkesin tanıdığı karakter, (5) tek görsel metafor + acı-komik punchline (gözyaşı), (6) nostalji akım şarkısı, (7) parlak beyaz zemin, doygun renkler (akışta karanlık videolardan ayrılıyor). Yorum düşük, paylaşım çok yüksek.
  Uyarı: Simpsons telifli → kendi karakterimizle yapılır. Kamp memesi (16 izlenme) gerçek görüntülü akımı taklitti; bu ise "özdeşlik + duygu + döngü".
- **Yön değişikliği (29 Aralık 2026, kullanıcı):** Apartman Grubu B1 "çok düşük" izlendi, kullanıcının hevesi kaçtı. Kullanıcı kararı: referans Reels'teki "hayat pastası" tarzı (sözsüz, kısa, döngülü, özdeşlik memesi) denenecek, kendimize özgü karakterle. 10 karakter adayı çizildi (`karakter_secimi.jpg`, kod `araclar/karakter/kar.py`: SVG + Playwright ile resme çevirme); kullanıcı "10 daha öner" dedi → 11-20 (`karakter_secimi_2.jpg`, `kar2.py`: kumbara, nazar boncuğu, sokak köpeği, kurye, simit, koca kafa Bıdık, kaplumbağa, bakkal, sınav öğrencisi, patates); Kullanıcı tek karakter seçmek yerine her videoda karakteri seçiyor.
  **ÇALIŞMA AKIŞI (kullanıcı kuralı, 29 Aralık 2026):** (1) `fikir-avcisi` ajanı "bu benim" hissi veren YALNIZ 1 konu bulur (sözsüz, 10-15 sn, tek görsel benzetme, acı-komik son, döngü; sahne her karaktere uyacak şekilde genel yazılır, ajan karakter ÖNERMEZ), (2) kullanıcı o konuya karakter numarasını kendisi seçer, (3) video yapılır. Yeni konu istendiğinde bu akışı sormadan uygula.
  **Meme #1: "Maaş Günü: Pipetler"** (Memo, takvim 15, font Coiny = kullanıcı seçimi "B"; kullanıcı: "klasik herkeste olan font olmasın"). Kod `araclar/maas_gunu/`, kapak `kapak_maas_gunu.jpg`. Meme serisinde font Coiny (Türkçe harfler için Google Fonts deposundaki tam sürüm; expo paketindeki sürümde ş/ğ/İ eksik olabilir, kontrol et).
  **Meme serisinde müzik (kullanıcı kuralı, 29 Aralık 2026):** "Ben yükleyeceğim platformda müziği ekleyeceğim" → yalnız efektli sürüm teslim edilir (kendi bestemiz yapılmaz), efektler -14 LUFS. Meme #1 teslim edildi (`meme_1_maas_gunu_efektli.mp4`, metinler `aciklama_maas_gunu.md`); Kullanıcı ilk sürümü seçti ama "boş hissettiriyor, referanstaki hissiyatı istiyorum" dedi → **asıl sürüm "KENDİME" (v4)**: `meme_1_maas_gunu_kendime_efektli.mp4`, kapak `kapak_maas_gunu_kendime.jpg`. **Referans hissinin dersi:** (1) kaybedilen şey karakterin SEVDİĞİ/kendine ait bir şey olmalı (Homer: GAMES dilimi; bizde Memo'nun "KENDİME" pipetinden yalnız hava geliyor), şikâyet şakası değil; (2) yavaş, neredeyse hareketsiz çekimler + genel/yakın kesmeler; (3) abartısız oyunculuk, tek gözyaşı yakın planda; (4) komik efekt yok (yalnız 2 efekt), duyguyu şarkı taşır; (5) sessiz, yalnız bir son çekim + kusursuz döngü. Şarkı: kullanıcı Djo – End of Beginning ekliyor (≈160 BPM, 1 ölçü 1,5 sn; 12 sn = 8 ölçü, her çekim bir ölçü). Rakamlar bekleniyor.
  **Meme #2: "Annemin Misafir Bardakları"** (Kerem = karakter 4, 1 Ocak 2027). **Görsel dil kararı (kullanıcı: "görsel dilimiz de özgün olsun"):** sinematik ve Karagöz perdesi denemeleri reddedildi ("sadece rengini karartmışsın": aynı çizime filtre özgün sayılmaz; teknik sıfırdan farklı olmalı). Oyma baskı (A) ve **kanaviçe (B, SEÇİLDİ)** sıfırdan denendi. Kanaviçe: krem etamin, 10 px çarpı ilmekleri, geri iğne konturlar, işlenmiş kırmızı başlık, köşede iğne-iplik + işlenmiş EŞİK, 15 kare/sn stop-motion, zaman geçişi = ilmeklerin sökülüp yeniden işlenmesi. Kod `araclar/misafir_bardaklari/`, video `meme_2_misafir_bardaklari_efektli.mp4`, kapak `kapak_misafir_bardaklari.jpg`, metinler `aciklama_misafir_bardaklari.md`. Rakamlar bekleniyor.
- **AURA B1 FORMÜLÜ (kullanıcı: "B1'in 70k'sı şans değildi, o şeye odaklanmak istiyorum"; her Aura bölümünden önce bu listeyi kontrol et):**
  B1 sırası: Roosevelt (kürsüde vuruluyor, 90 dk konuşuyor) → Fatih (gemiler karadan) → Titanik orkestrası (çalmaya devam) → Seyit Onbaşı (mermiyi sırtında, "ATEŞ!").
  0. **AURA hissi = kullanıcının tanımı:** erkekler arasındaki meme; izleyene "vay be, helal olsun" dedirten TEK BİR ADAMIN kişisel, havalı hareketi (Roosevelt: vuruldu, 90 dk konuşmaya devam etti). Ölümcül/imkânsız durumda soğukkanlılık, meydan okuma, efsane bir söz. Toplu kahramanlık, üzücü şehitlik, başkasının yaptığı hamle (Kanuni'nin ölümünü Sokullu'nun saklaması) AURA DEĞİLDİR.
  1. **Tek duygu: "pes etmedi / herkes kaçarken o durdu".** Dört hikâyenin hepsi aynı duygu: ölüm ya da imkânsız engel karşısında dimdik durmak. B6'da duygu karışıktı (merhamet, hastalık, düello, dayanıklılık).
  2. **Herkesin bildiği anlar:** Fatih, Titanik, Seyit Onbaşı okulda/filmde bilinen sahneler → tanıma + gurur → paylaşım (B1: 413 paylaşım). Tanınmayan isim (Yamaguchi, John Lee, Kerak, Carton) tutmadı.
  3. **İlk kare = büyük insan + ölümcül tehlike 1,5 sn'de** ("Bir başkan adayı... göğsünden VURULUYOR!"). Manzara yok, bilgi cümlesi yok.
  4. **Merdiven = her basamak "nasıl yani?!"** (inmiyor → "bu yetmez!" → kurşun kâğıda saplanmış → 90 dakika). Her yazı 3-5 kelime, bir sonrakini merak ettirir.
  5. **Zıtlık kalıbı:** "Herkes kaçıyor... Ama orkestra çalmaya devam ediyor". Kalabalık bir şey yapar, kahraman tersini.
  6. **Final en büyük Türk gurur anı** (Seyit Onbaşı, "ATEŞ!") → izleyici gururla biter, paylaşır.
  7. Tarih + anahtar kelime ile başlayan kısa sahne girişleri ("[1453]. Haliç zincirle kapalı"), vuruşa oturan kesme.
  Not: B1 akım şarkısının yükseldiği döneme ve serinin ilk bölümü olmasına da denk geldi; formül bu şansı tekrar yakalamak için gerekli ama tek başına garanti değil.
  **Önemli: kullanıcı yorumların bir kısmını kendi 2 yan hesabından yapıyor** → yorum oranları (bu ve önceki bölümler) gerçek izleyici tepkisi değil; yorumu başarı ölçüsü sayma. Gerçek ölçü: geçme oranı, 2/5/10. sn kalan izleyici, kaydetme, paylaşım.
- **Kamp memesi ("Bu adam bir daha kampa gitmez 💀", izometrik piksel ada, kendi bestemiz müzik, 17,8 sn): Instagram Reels 2 saatte 16 görüntüleme, kullanıcı sildi** (Aralık 2026, Aura 5'ten önce 14:00'te paylaşıldı).
  Ders: gerçek görüntülü meme akımını çizimle taklit etmek tutmadı; kanalın tutan türü değil (tarih/Aura, korku hikâyesi). Meme formatına dönme.
  Bir dahakine silmeden önce en az 24 saat bekle; silmek yerine "Arşivle" (veri kalır, geri açılabilir) ve istatistik ekran görüntüsünü al.
- **İzleme eğrisi okuma (6 şekil, kullanıcının paylaştığı Reels, Aralık 2026):** her videodan 1 gün sonra eğri ekran görüntüsünü iste ve şekle göre teşhis koy:
  (1) ilk saniyelerde dik düşüş, sonra düz = **kötü kanca** → ilk kare/ilk cümle; (2) düzgün gidip sonda uçurum = **kötü çağrı/son kart** → son kartı kısalt;
  (3) ortada sert düşüş = **kötü değer** (vaat karşılanmıyor); (4) tek basamak = **tek kötü an** → o saniyeyi düzelt; (5) en başta neredeyse herkes gidiyor = **kötü video/konu**;
  (6) küçük ilk düşüş + yavaş düzgün eğim = **viral** (B1 buna en yakın).
- **Reels dersi (kullanıcının paylaştığı video, 10 Aralık 2026):** "kötü kanca" eğrisini düzeltmek için 3 basit değişiklik: (1) görsel sayaç (ama sonda gerçek ödül olmalı), (2) güvenli bölge düzeni: görsel kanca + sabit merak başlığı + altyazı + büyük yüz, (3) yükselen (build-up) müzik; yakınlaştırmayı abartma. Ayrıntı: `.claude/reels-kontrol-listesi.md` G bölümü.
- Kural: konuları "sen" diliyle, korku/gerilim/gizem hikâyesi olarak kur; emir/uyarı başlığı ("Sakın…"); mümkünse dizi.
  Tarih/bilim konusu bile "sen" diliyle bir gerilim hikâyesine çevrilir. "Arkadaş testi": anlatınca "ciddi misin?!" dedirtmiyorsa yapma.
- Dizi bölümleri: kancadan HEMEN sonra tek cümlelik "önceki bölümde…" özeti (2-3 sn, kancadan önce asla);
  her bölüm cevapsız bir merak cümlesiyle biter ("Ama kapıyı açan… o değildi."). Bölüm başlığında numara olsun.
- **"Tarihin En Aura Anları" serisi SESLENDİRMESİZ** (kullanıcı kararı, Aralık 2026): sadece ekran yazısı + efekt; şarkıyı (Aura Farming, 1:14'ten) kullanıcı uygulamada ekler. Her bölüm 2 versiyon: müziksiz (efektli) + müzikli (yalnız kullanıcıya, repoya koyma: telif). Sahne geçişleri şarkı vuruşlarına oturur (aura.py zamanlaması). Hikâye/korku videoları ise seslendirmeli kalır.
- **Mustafa Kemal / Atatürk tasviri (kullanıcı kuralı):** saygılı, kahraman gibi; karikatür, acı/şaşkın/öfkeli abartılı ifade, açık ağız, sendeleme YOK. Sakin, dimdik, keskin mavi gözler, kalpak, düzgün bıyık. Sosyal medyada tepki çekmesin (5816 sayılı kanun hassasiyeti).
- Her yeni video metnini yazmadan önce kontrol: "sen" dili var mı, bir tehdit/gerilim var mı, başlık emir/uyarı mı?

## Yeni repo / skill önerirken kırmızı çizgiler
- MIT lisanslı, çok yıldızlı, aktif olarak güncelleniyor.
- Virüs belirtisi ve prompt enjeksiyonu yok: kurmadan önce dosyaları tara, skill dosyalarını satır satır oku.
- Kurulumda incelenen sürüme sabitle.
