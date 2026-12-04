"""Chatterbox çok dilli (Türkçe) ses üretimi. Kullanım: klonla.py <metin.txt> <cikis.wav> [referans_ses.wav]"""
import sys, time, torch, torchaudio
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
torch.set_num_threads(max(1, torch.get_num_threads()))
t0 = time.time()
model = ChatterboxMultilingualTTS.from_pretrained(device="cpu")
print("model yüklendi", round(time.time() - t0, 1), "sn", flush=True)
text = open(sys.argv[1], encoding="utf-8").read().strip()
ref = sys.argv[3] if len(sys.argv) > 3 else None
parts = [p.strip() for p in text.replace("\n", " ").split(". ") if p.strip()]
wavs = []
for i, p in enumerate(parts):
    t1 = time.time()
    p = p if p.endswith((".", "?", "!")) else p + "."
    w = model.generate(p, language_id="tr", audio_prompt_path=ref, exaggeration=0.5, cfg_weight=0.5)
    wavs.append(w); wavs.append(torch.zeros(1, int(model.sr * 0.25)))
    print(f"[{i+1}/{len(parts)}] {round(time.time()-t1,1)} sn: {p}", flush=True)
torchaudio.save(sys.argv[2], torch.cat(wavs, 1), model.sr)
print("bitti", round(time.time() - t0, 1), "sn")
