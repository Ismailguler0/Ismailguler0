"""Apartman Grubu #1 – ses: kullanıcının sesi (kuru) + sinematik korku müziği + gerçek CC0 efektler.
Kullanım: score.py <ses.wav> <çıktı.wav>"""
import sys, subprocess, wave
import numpy as np
from scipy.signal import fftconvolve, butter, sosfilt

SR = 48000; DUR = 42.2; N = int(SR * DUR)
D = '/home/user/Ismailguler0/.claude/ses-kutuphanesi/'
rng = np.random.default_rng(5)
x = np.arange(N) / SR


def load(f, start=0.0, dur=None):
    cmd = ['ffmpeg', '-v', 'error', '-ss', str(start)] + (['-t', str(dur)] if dur else []) + ['-i', f if f.startswith('/') else D + f, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-']
    return np.frombuffer(subprocess.run(cmd, capture_output=True).stdout, np.float32).astype(float)


def fitN(a):
    return np.tile(a, int(np.ceil(N / len(a))) + 1)[:N]


def rms(a):
    return np.sqrt(np.mean(a ** 2) + 1e-12)


def norm(a, peak=None, r=None):
    return a / (rms(a) if r else np.max(np.abs(a)) + 1e-9) * (r if r else peak)


def fades(a, fi=0.05, fo=0.1):
    a = a.copy(); n = len(a); i = min(n, int(fi * SR)); o = min(n, int(fo * SR))
    a[:i] *= np.linspace(0, 1, i); a[n - o:] *= np.linspace(1, 0, o); return a


def add(buf, t0, sig, g=1.0):
    i = int(t0 * SR); j = min(len(buf), i + len(sig))
    if 0 <= i < len(buf):
        buf[i:j] += sig[:j - i] * g


def lp(a, f, order=2):
    return sosfilt(butter(order, f, 'low', fs=SR, output='sos'), a)


def ir(sec, seed):
    r = np.random.default_rng(seed); n = int(sec * SR)
    return r.standard_normal(n) * np.exp(-np.arange(n) / (SR * sec / 5))


IRL, IRR = ir(2.2, 1), ir(2.2, 2)


def verb(a, wet=0.3):
    l = fftconvolve(a, IRL)[:len(a)]; r = fftconvolve(a, IRR)[:len(a)]
    k = rms(a) / (rms(l) + 1e-9) * wet
    return a + l * k, a + r * k


# ---------------------------------------------------------------- müzik (yükselen: kanca → 16 sn → 23 sn → 33 sn)
def note(f, dur, amp=1.0, harm=(1, 0.5, 0.25, 0.12), det=0.004):
    t = np.arange(int(dur * SR)) / SR; s = np.zeros_like(t)
    for k, h in enumerate(harm, 1):
        for d in (-det, det):
            s += h * np.sin(2 * np.pi * f * k * (1 + d) * t + rng.uniform(0, 6))
    env = np.minimum(1, t / 1.2) * np.minimum(1, (dur - t) / 1.4)
    return s * env * amp


def hz(n):
    return 440 * 2 ** ((n - 69) / 12)


def tone(f, dur, decay, amp=1.0):
    tn = np.arange(int(dur * SR)) / SR
    return np.sin(2 * np.pi * f * tn) * np.exp(-tn * decay) * amp


music = np.zeros(N)
t = np.arange(N) / SR
drone = 0.5 * np.sin(2 * np.pi * 55 * t) + 0.35 * np.sin(2 * np.pi * 82.41 * t + 1) + 0.6 * lp(rng.standard_normal(N), 180) * 3
music += drone * 0.25
chords = [[57, 60, 64], [53, 57, 60], [50, 53, 57], [52, 56, 59]]
pad = np.zeros(N); k = 0; tt = 0.0
while tt < DUR:
    for n in chords[k % 4]:
        add(pad, tt, note(hz(n), 5.6, 0.18))
    tt += 5.2; k += 1
music += lp(pad, 1400)
motif = [69, 76, 72, 71]
piano = np.zeros(N)
for i, tt in enumerate(np.arange(1.3, 15.2, 2.6)):
    f = hz(motif[i % 4]); tn = np.arange(int(2.4 * SR)) / SR
    add(piano, tt, (np.sin(2 * np.pi * f * tn) + 0.3 * np.sin(4 * np.pi * f * tn)) * np.exp(-tn * 2.2) * 0.22)
for i, tt in enumerate(np.arange(16.2, 32.8, 1.15)):                                     # 16 sn sonrası: daha sık, yarım tonlu
    f = hz([69, 70, 69, 68][i % 4]); tn = np.arange(int(1.2 * SR)) / SR
    add(piano, tt, np.sin(2 * np.pi * f * tn) * np.exp(-tn * 3) * 0.18)
music += piano
cl = np.zeros(N)
for n in (64, 65, 70, 71):                                                                # yaylı küme: büyük anlardan önce
    for t0, L_ in ((8.6, 2.0), (20.0, 3.1), (30.0, 2.9)):
        add(cl, t0, note(hz(n), L_, 0.10, det=0.008) * np.linspace(0.2, 1.6, int(L_ * SR)))
music += lp(cl, 2600)
mus_env = np.interp(x, [0, 0.2, 8.0, 10.45, 10.58, 10.62, 12.0, 15.3, 15.36, 15.56, 15.6, 21.05, 21.1, 21.3, 23.1, 23.2, 26.0, 32.8, 32.95, 33.0, 34.1, 34.2, 38, DUR],
                    [0.0, 0.7, 0.8, 0.9, 0.08, 1.0, 0.85, 0.95, 0.08, 0.08, 1.0, 1.05, 0.08, 0.6, 0.9, 1.15, 0.95, 1.25, 0.05, 1.1, 1.0, 0.85, 0.65, 0.55])
music *= mus_env

# ---------------------------------------------------------------- efektler
amb = np.zeros(N); fx = np.zeros(N)
ug = fitN(norm(load('korku_ugultu.ogg'), r=1.0))
amb += ug * np.interp(x, [0, 8, 10.6, 16, 23.2, 28, 33, 34.2, DUR], [0.25, 0.3, 0.45, 0.45, 0.6, 0.5, 0.75, 0.45, 0.35])
deep = fitN(norm(load('derin_ugultu.ogg'), r=1.0))
amb += deep * np.interp(x, [0, 10.5, 10.6, 12, 22.9, 23.2, 25, 32.9, 33.0, 35, DUR], [0, 0, 0.55, 0.15, 0.15, 0.8, 0.25, 0.25, 0.8, 0.35, 0.25])
hum = (np.sin(2 * np.pi * 100 * t) + 0.5 * np.sin(2 * np.pi * 200 * t) + 0.25 * np.sin(2 * np.pi * 300 * t + 1)
       + 0.4 * lp(rng.standard_normal(N), 3000) * 0.3)
amb += hum * np.interp(x, [0, 5.74, 5.75, 7.94, 7.95, 24.2, 24.25, 28.29, 28.3, 33.0, 33.01, 34.19, 34.2, DUR],
                        [0, 0, 0.35, 0.35, 0, 0, 0.3, 0.3, 0, 0, 0.3, 0.3, 0, 0])


def ping(t0, g=1.0):
    """Mesaj bildirimi: iki kısa ton."""
    add(fx, t0, tone(1568, 0.14, 22, 0.30 * g)); add(fx, t0 + 0.08, tone(2349, 0.2, 18, 0.28 * g))


def buzz(t0, g=1.0, L=0.36):
    n = int(L * SR); tn = np.arange(n) / SR
    add(fx, t0, np.sin(2 * np.pi * 170 * tn) * (np.sin(2 * np.pi * 28 * tn) > 0) * 0.35 * g * np.minimum(1, (L - tn) / 0.05))


def click(t0, g=1.0, f=900):
    n = int(0.12 * SR); tn = np.arange(n) / SR
    add(fx, t0, (lp(rng.standard_normal(n), 3000) * np.exp(-tn * 90) * 0.6 + tone(f, 0.12, 60, 0.3)) * g)


def static(t0, L, g=1.0):
    n = int(L * SR); tn = np.arange(n) / SR
    s = sosfilt(butter(2, [900, 7000], 'band', fs=SR, output='sos'), rng.standard_normal(n))
    s *= (rng.random(n) > 0.6) * 0.6 + 0.4
    s *= (0.5 + 0.5 * (np.sin(2 * np.pi * 60 * tn) > 0))
    add(fx, t0, fades(norm(s, r=0.12), 0.01, 0.12), g)


ping(0.12, 1.0); ping(2.22, 0.9)                                                          # grup bildirimi + fotoğraf
n = int(0.32 * SR); tn = np.arange(n) / SR                                                # kapı deliği kapağı sürtünmesi
scr = sosfilt(butter(2, [1400, 4800], 'band', fs=SR, output='sos'), rng.standard_normal(n)) * (0.6 + 0.4 * np.sin(2 * np.pi * 31 * tn))
add(fx, 5.70, fades(norm(scr, r=0.05), 0.03, 0.08), 1.0); add(fx, 6.0, tone(2400, 0.2, 40, 0.12))
click(7.95, 1.2, 600)                                                                     # otomatik ışık sönüyor
for k in range(4):                                                                        # fotoğrafı büyütme: dijital tıkırtı
    add(fx, 8.7 + k * 0.35, tone(3200 + 200 * k, 0.05, 80, 0.10))
static(10.60, 0.45, 1.2)                                                                  # "bendim": kamera paraziti
static(23.16, 0.25, 0.6)
for k in range(9):                                                                        # "yazıyor…" 
    add(fx, 14.45 + k * 0.12 + rng.uniform(0, 0.03), lp(rng.standard_normal(int(0.02 * SR)), 4000) * 0.08)
ping(15.56, 1.1); buzz(15.56, 1.0); buzz(15.98, 0.8)
click(18.62, 0.6, 1400)                                                                   # profile dokunma
add(fx, 21.32, lp(rng.standard_normal(int(0.25 * SR)), 2500) * np.exp(-np.arange(int(0.25 * SR)) / SR * 20) * 0.15)   # yukarı kaydırma
click(24.22, 1.0, 900)                                                                    # mutfak ışığı
for k in range(3):
    click(24.32 + k * 0.07, 0.4, 700)
# kaynayan çaydanlık: alçak fokurtu + kabarcıklar + kapak tıkırtısı
nB = int((34.2 - 24.3) * SR); tb = np.arange(nB) / SR
boil = lp(rng.standard_normal(nB), 400) * 2.5
bub = np.zeros(nB)
for _ in range(260):
    i = int(rng.uniform(0, nB - 4000)); f0 = rng.uniform(250, 900); m = int(0.05 * SR); tm = np.arange(m) / SR
    bub[i:i + m] += np.sin(2 * np.pi * (f0 + 2500 * tm) * tm) * np.exp(-tm * 70) * rng.uniform(0.2, 0.6)
bw = norm(boil + bub, r=0.10) * np.interp(tb, [0, 1.5, 2.2, 4.0, 8.7, 8.71, 9.9], [0.4, 0.6, 1.1, 1.0, 1.0, 0.5, 0.5])
add(fx, 24.3, fades(bw, 0.6, 0.3), 1.0)
for k in range(14):                                                                       # kapak tıkırtısı
    add(fx, 26.5 + k * 0.13 + rng.uniform(0, 0.04), tone(rng.uniform(2200, 3400), 0.08, 60, 0.10))
add(fx, 27.45, tone(2793, 1.2, 4.5, 0.12) + tone(4186, 1.2, 7, 0.06))                    # bardakta kaşık
buzz(28.40, 1.0); buzz(28.85, 1.0); ping(28.45, 0.9)
ping(31.76, 1.0); ping(32.62, 1.0)
ping(DUR - 0.55, 0.9)                                                                     # döngü: başa dönen bildirim
rise = norm(load('kabarma.ogg'), peak=1.0)
for tt, L_, g in [(10.60, 1.6, 0.4), (15.56, 1.0, 0.3), (23.16, 1.8, 0.5), (33.0, 2.2, 0.5)]:
    add(fx, tt - L_, fades(rise[:int(L_ * SR)], 0.4, 0.03), g)
st = norm(load('korku_vurus.ogg'), peak=1.0); st2 = norm(load('korku_vurus_2.ogg'), peak=1.0)
add(fx, 10.60, st, 0.9); add(fx, 10.62, st2, 0.5)
add(fx, 15.56, st, 0.6)
add(fx, 23.16, st, 1.0); add(fx, 23.18, st2, 0.6)
add(fx, 33.00, st, 0.9); add(fx, 33.02, st2, 0.5)
add(fx, 34.20, st2, 0.35)
tail = norm(load('korku_kuyruk.ogg'), peak=1.0); add(fx, 23.6, fades(tail, 0.3, 0.8), 0.3)
hs = norm(load('kalp_yavas.ogg'), peak=1.0); hf = norm(load('kalp_hizli.ogg'), peak=1.0)
hb = np.zeros(N)
tt = 16.9
while tt < 21.0:
    add(hb, tt, hs, 0.5); tt += len(hs) / SR
tt = 29.4
while tt < 32.9:
    add(hb, tt, hf, 0.55); tt += len(hf) / SR
fx += hb
kn = np.zeros(N)

# ---------------------------------------------------------------- karışım
voice = load(sys.argv[1])[: int(40.55 * SR)]; voice[-int(0.05 * SR):] *= np.linspace(1, 0, int(0.05 * SR))
voice = np.concatenate([voice, np.zeros(max(0, N - len(voice)))])[:N]
vr = rms(voice[np.abs(voice) > 0.01])
env = np.convolve((np.abs(voice) > 0.02).astype(float), np.ones(int(0.25 * SR)) / int(0.25 * SR), 'same')
duck = 1 - 0.21 * np.clip(env * 3, 0, 1)                                                # konuşurken −2 dB
bed = music / (rms(music[: int(30 * SR)]) + 1e-9) * vr * 10 ** (-13.5 / 20)
amb = amb / (rms(amb) + 1e-9) * vr * 10 ** (-19 / 20)
kn = kn * vr * 3.2 * 0.45
fx = fx * vr * 3.2 * 0.5
bl, br = verb(bed * duck + amb * duck, 0.25)
kl, kr = verb(kn, 0.45); fl, fr = verb(fx, 0.3)
L = voice + bl + kl + fl; R = voice + br + kr + fr
fade = np.ones(N); fade[-int(0.6 * SR):] = np.linspace(1, 0, int(0.6 * SR))
L *= fade; R *= fade
pk = max(np.max(np.abs(L)), np.max(np.abs(R)))
L, R = L / pk * 0.95, R / pk * 0.95
tmp = sys.argv[2] + '.raw.wav'
with wave.open(tmp, 'wb') as f:
    f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR)
    f.writeframes((np.stack([L, R], 1) * 32767).astype(np.int16).tobytes())
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', tmp, '-af', 'loudnorm=I=-14:TP=-1.2:LRA=11', '-ar', str(SR), sys.argv[2]], check=True)
__import__('os').remove(tmp); print('ses hazır')
