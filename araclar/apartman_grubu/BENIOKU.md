# Apartman Grubu · Bölüm 1: sinematik video kodu

Ses kaydı (kullanıcının sesi) bu klasörde YOK, repoya konmaz.

Çalıştırmak için dosyaları şu yerlere kopyala:
- `bagimlilik_asansor/*.py` → `/home/user/esik-araclar/asansor/sin/`
- `bagimlilik_asansor2/scenes2.py` → `/home/user/esik-araclar/asansor2/sin/`
- diğer `.py` dosyaları → `/home/user/esik-araclar/apartman/sin/` (`ses_isle.py`, `yazi.py` → `/home/user/esik-araclar/apartman/`)

Sıra: `ses_isle.py` (sessizlik kırpma) → temizlik zinciri (8-bit skill'deki ffmpeg komutu) → `yazi.py` (kelime zamanları)
→ `sheet.py <png> <saniyeler>` (kontrol kareleri) → `render_part.py 0 633 p1.mp4` + `render_part.py 633 1266 p2.mp4`
→ `score_ap.py <ses.wav> <karisim.wav>` → concat + ses ekle (libx264 9M, aac 256k).

Sahneler: telefon ışığında yüz + grup bildirimi, sohbet ekranı + kapı kamerası fotoğrafı, kapı deliği (balık gözü),
kamera fotoğrafına yakınlaşma (kızılötesi parlayan gözler), sargılı el, "Neden içeri aldın onu?", Recep Efendi profili,
14 Ocak vefat mesajı, mutfak ışığı, çaydanlık + duvarda gölge, kendi numaramdan mesaj, mutfak kapısında siluet, son kart.
