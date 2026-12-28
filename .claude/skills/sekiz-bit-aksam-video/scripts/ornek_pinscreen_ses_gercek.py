"""Pinscreen test sesi – GERÇEK KAYITLARLA (OpenGameArt, hepsi CC0 / telifsiz).
Rüzgâr + gece cırcır böcekleri + karanlık uğultu, ahşaba vurma (tıklama), geçişlerde rüzgâr savrulması,
yüz öncesi kabaran ses, yüz belirince korku vuruşu, kalp atışı. Kullanım: pin_audio_gercek.py <çıktı.wav>"""
import sys, wave, subprocess
import numpy as np
SR = 48000; DUR = 15.0; N = int(SR * DUR)
D = '/home/user/Ismailguler0/.claude/ses-kutuphanesi/'
KNOCKS = [0.35, 0.62, 0.89, 5.1, 5.35, 5.6, 7.6, 7.85]
MORPHS = [4.0, 8.0, 12.0, 14.4]
out = np.zeros(N); bed = np.zeros(N); x = np.arange(N) / SR


def load(f, start=0.0, dur=None):
    cmd = ['ffmpeg', '-v', 'error', '-ss', str(start)] + (['-t', str(dur)] if dur else []) + ['-i', D + f, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-']
    return np.frombuffer(subprocess.run(cmd, capture_output=True).stdout, np.float32).astype(float)


def norm(a, peak=None, rms=None):
    if rms is not None:
        return a / (np.sqrt(np.mean(a ** 2)) + 1e-9) * rms
    return a / (np.max(np.abs(a)) + 1e-9) * peak


def fades(a, fi=0.05, fo=0.1):
    n = len(a); i = min(n, int(fi * SR)); o = min(n, int(fo * SR))
    a = a.copy(); a[:i] *= np.linspace(0, 1, i); a[n - o:] *= np.linspace(1, 0, o); return a


def add(buf, t0, sig):
    i = int(t0 * SR); j = min(N, i + len(sig))
    if i < N:
        buf[i:j] += sig[:j - i]


# --- ortam yatağı
wind = norm(load('ruzgar_ortam.ogg', 6.0, DUR), rms=0.06)
add(bed, 0, wind)
cr = load('gece_circir.ogg'); cr = np.tile(cr, 2)[:int(5.0 * SR)]
cr = norm(cr, rms=0.03); cr[int(3.9 * SR):] *= np.linspace(1, 0, len(cr) - int(3.9 * SR))
add(bed, 0, cr)                                                                       # dışarıda gece
hor = norm(load('korku_ugultu.ogg', 2.0, 11.0), rms=1.0)
hor *= np.interp(np.arange(len(hor)) / SR, [0, 1.0, 7.5, 11.0], [0, 0.05, 0.13, 0.10])
add(bed, 4.2, hor)                                                                    # içeri girince karanlık uğultu
# yüz öncesi sessizlik boşluğu
duck = np.ones(N); a, b = int(8.45 * SR), int(8.95 * SR)
duck[a:b] = np.linspace(1, 0.12, b - a); duck[b:int(9.2 * SR)] = np.linspace(0.12, 1, int(9.2 * SR) - b)
out += bed * duck
# --- tıklamalar (ahşap vurma, sırayla farklı kayıtlar)
hits = ['tahta_vurma_05.ogg', 'tahta_vurma_09.ogg', 'tahta_vurma_07.ogg']
for i, k in enumerate(KNOCKS):
    h = norm(load(hits[i % 3]), peak=0.75 if k < 5 else 0.85)
    add(out, k - 0.01, h)
# --- geçişlerde rüzgâr savrulması
gust = load('ruzgar_savrulma.ogg')
for m in MORPHS:
    g = fades(norm(gust[:int(1.6 * SR)], rms=0.10), 0.5, 0.6)
    add(out, m - 0.8, g)
# --- yüz öncesi kabaran ses + yüz belirince vuruş
rise = norm(load('kabarma.ogg'), peak=0.45)
add(out, 8.45 - 1.5, fades(rise[:int(1.5 * SR)], 0.4, 0.05))
st = norm(load('korku_vurus.ogg'), peak=0.95)
st2 = norm(load('korku_vurus_2.ogg'), peak=0.55)
add(out, 9.0, st); add(out, 9.02, st2)
tail = norm(load('korku_kuyruk.ogg'), peak=0.35)
add(out, 10.2, fades(tail, 0.3, 0.6))
# --- kalp atışı (yavaş -> hızlı)
hs = norm(load('kalp_yavas.ogg'), peak=0.6); hf = norm(load('kalp_hizli.ogg'), peak=0.65)
t = 9.7
while t < 12.3:
    add(out, t, hs); t += len(hs) / SR
while t < 14.3:
    add(out, t, hf); t += len(hf) / SR
fade = np.ones(N); fade[:int(0.15 * SR)] = np.linspace(0, 1, int(0.15 * SR)); fade[-int(0.5 * SR):] = np.linspace(1, 0.35, int(0.5 * SR))
out *= fade
out = np.tanh(out / (np.max(np.abs(out)) + 1e-9) * 1.3) * 0.88
tmp = sys.argv[1] + '.raw.wav'
with wave.open(tmp, 'wb') as f:
    f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes((np.stack([out, out], 1) * 32767).astype(np.int16).tobytes())
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', tmp, '-af', 'loudnorm=I=-14:TP=-1.2:LRA=11', '-ar', str(SR), sys.argv[1]], check=True)
__import__('os').remove(tmp); print('ses hazır')
