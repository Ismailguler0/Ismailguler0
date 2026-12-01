# Ücretsiz ses klonlama (Chatterbox, MIT)

- Paket: `chatterbox-tts==0.1.7` (Resemble AI, MIT, ~28k yıldız, Kasım 2026'da güncel). Kurulumdan önce tarandı: şüpheli kod yok, ağırlıklar `safetensors` / `weights_only=True` ile yükleniyor.
- Ayrı ortam: `python3 -m venv esik-araclar/ses && ses/bin/pip install "chatterbox-tts==0.1.7" "setuptools<81"` (setuptools, filigran modülünün `pkg_resources` ihtiyacı için).
- Kullanım: `HF_HUB_DISABLE_XET=1 esik-araclar/ses/bin/python araclar/ses_klonla.py metin.txt cikis.wav referans12.wav`
- Referans: kullanıcının kendi temiz kaydından ~12 sn (`afftdn` + `silenceremove` + `loudnorm`, mono 24 kHz).
- CPU hızı: cümle başına ~15–35 sn; 40 sn'lik metin ~10–12 dk.
- Kullanıcının ses kaydı ve klon çıktıları gizlilik için repoya KONMAZ (esik-araclar/ses_klon altında durur).
