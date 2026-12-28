from faster_whisper import WhisperModel
import json
m = WhisperModel('small', device='cpu', compute_type='int8')
segs,_ = m.transcribe('ses.wav', language='tr', word_timestamps=True, beam_size=5)
W=[]
for s in segs:
    print(f"{s.start:6.2f}-{s.end:6.2f} {s.text}")
    for w in s.words: W.append((round(w.start,2),round(w.end,2),w.word.strip()))
json.dump(W,open('kelimeler.json','w'),ensure_ascii=False)
