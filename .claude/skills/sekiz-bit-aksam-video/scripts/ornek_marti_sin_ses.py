"""Sakın Martıya Simit Atma – ses: kullanıcının sesi (kuru) + sinematik korku müziği + gerçek CC0 efektler.
Kullanım: score.py <ses.wav (tam yol)> <çıktı.wav>"""
import sys, subprocess, wave, os
import numpy as np
from scipy.signal import fftconvolve, butter, sosfilt

SR = 48000; DUR = 45.2; N = int(SR * DUR)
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


def hp(a, f, order=2):
    return sosfilt(butter(order, f, 'high', fs=SR, output='sos'), a)


def env(pts, vals):
    return np.interp(x, pts, vals)


def ir(sec, seed):
    r = np.random.default_rng(seed); n = int(sec * SR)
    return r.standard_normal(n) * np.exp(-np.arange(n) / (SR * sec / 5))


IRL, IRR = ir(2.2, 1), ir(2.2, 2)


def verb(a, wet=0.3):
    l = fftconvolve(a, IRL)[:len(a)]; r = fftconvolve(a, IRR)[:len(a)]
    k = rms(a) / (rms(l) + 1e-9) * wet
    return a + l * k, a + r * k


# ---------------------------------------------------------------- müzik
def note(f, dur, amp=1.0, harm=(1, 0.5, 0.25, 0.12), det=0.004):
    t = np.arange(int(dur * SR)) / SR; s = np.zeros_like(t)
    for k, h in enumerate(harm, 1):
        for d in (-det, det):
            s += h * np.sin(2 * np.pi * f * k * (1 + d) * t + rng.uniform(0, 6))
    e = np.minimum(1, t / 1.2) * np.minimum(1, (dur - t) / 1.4)
    return s * e * amp


def hz(n):
    return 440 * 2 ** ((n - 69) / 12)


music = np.zeros(N)
t = x
music += (0.5 * np.sin(2 * np.pi * 55 * t) + 0.35 * np.sin(2 * np.pi * 82.41 * t + 1) + 1.8 * lp(rng.standard_normal(N), 180)) * 0.25
chords = [[57, 60, 64], [53, 57, 60], [50, 53, 57], [52, 56, 59]]
pad = np.zeros(N); k = 0; tt = 0.0
while tt < DUR:
    for n in chords[k % 4]:
        add(pad, tt, note(hz(n), 5.6, 0.18))
    tt += 5.2; k += 1
music += lp(pad, 1400)
motif = [69, 76, 72, 71]; piano = np.zeros(N)
for i, tt in enumerate(np.arange(2.4, 40.0, 2.6)):
    if 32.6 < tt < 34.4:
        continue
    f = hz(motif[i % 4]); tn = np.arange(int(2.4 * SR)) / SR
    add(piano, tt, (np.sin(2 * np.pi * f * tn) + 0.3 * np.sin(4 * np.pi * f * tn) + 0.1 * np.sin(6 * np.pi * f * tn)) * np.exp(-tn * 2.2) * 0.22)
music += piano
cl = np.zeros(N)                                                        # şimşekten önce kabaran tel kümesi
for n in (64, 65, 70, 71):
    add(cl, 14.4, note(hz(n), 2.8, 0.10, det=0.008) * np.linspace(0.2, 1.6, int(2.8 * SR)))
music += lp(cl, 2600)
music *= env([0, 0.05, 16.9, 17.06, 17.1, 20.2, 20.4, 32.6, 32.84, 34.2, 34.5, 40.0, 40.3, DUR],
             [0.6, 1, 1, 0.25, 0.7, 0.7, 0.9, 0.9, 0.1, 0.1, 0.85, 0.85, 0.6, 0.6])

# ---------------------------------------------------------------- efektler (gerçek kayıtlar)
amb = np.zeros(N); fx = np.zeros(N)
dalga = [norm(load(f'dalga_{i}.ogg'), peak=1.0) for i in (1, 2, 3)]
wv = np.zeros(N); tt = 0.0; i = 0
while tt < DUR:
    add(wv, tt, fades(dalga[i % 3], 0.3, 0.4), 0.8); tt += len(dalga[i % 3]) / SR * 0.8; i += 1
amb += wv * env([0, 4.3, 4.5, 8.0, 8.1, 11.7, 11.8, 14.5, 14.6, 17.0, 17.1, 20.3, 20.4, 24.5, 24.6, 34.2, 34.3, 37.5, 37.6, DUR],
                [0.7, 0.7, 0.4, 0.4, 0.9, 0.9, 0.5, 0.5, 0, 0, 0, 0, 0.45, 0.45, 0.2, 0.2, 0.9, 0.9, 0.2, 0.2])
yg = load('yagmur_gok_gurultusu.ogg')
rain = norm(fitN(yg[:int(20 * SR)]), r=1.0)
amb += rain * env([0, 14.4, 14.6, 17.0, 17.08, 20.3, 20.4, 24.5, DUR], [0, 0, 1.4, 1.4, 0, 0, 0.35, 0, 0])
wind = norm(fitN(load('ruzgar_ortam.ogg', 4.0)), r=1.0)
amb += wind * env([0, 11.7, 11.8, 14.5, 20.3, 24.5, 24.6, 29.6, 32.8, 34.2, DUR], [0.2, 0.2, 0.7, 0.7, 0.8, 0.8, 0.5, 0.5, 0.3, 0.1, 0.2])
ug = norm(load('derin_ugultu.ogg'), r=1.0)
add(amb, 17.06, lp(fades(ug[:int(3.3 * SR)], 0.05, 0.4), 500), 1.3)
amb += fitN(norm(load('korku_ugultu.ogg'), r=1.0)) * env([0, 24.5, 24.6, 29.6, 32.8, 34.2, 37.5, 40.1, DUR], [0, 0, 0.3, 0.4, 0.7, 0.2, 0.6, 0.4, 0.3])
# martılar
ma = [norm(load(f'marti_{i}.ogg'), peak=1.0) for i in range(1, 6)]
cig = norm(load('marti_ciglik.ogg'), peak=1.0)
for tt, k, g in [(0.4, 0, 0.25), (2.0, 2, 0.2), (8.1, 0, 0.5), (8.9, 3, 0.4), (9.6, 1, 0.45), (25.6, 4, 0.12), (27.0, 2, 0.1),
                 (34.3, 1, 0.5), (35.0, 4, 0.4), (37.0, 2, 0.35), (12.6, 3, 0.25), (15.6, 4, 0.3)]:
    add(fx, tt, ma[k], g)
add(fx, 6.36, cig, 0.7); add(fx, 30.84, cig, 1.0); add(fx, 31.95, cig, 0.9); add(fx, 36.5, cig, 0.6)
# vuruşlar, şimşekler
st = norm(load('korku_vurus.ogg'), peak=1.0); st2 = norm(load('korku_vurus_2.ogg'), peak=1.0)
rise = norm(load('kabarma.ogg'), peak=1.0)
thunder = norm(yg[int(20.9 * SR):int(31 * SR)], peak=1.0)
add(fx, 6.36, st, 0.4)
add(fx, 6.56, fades(norm(load('ruzgar_savrulma.ogg')[:int(0.3 * SR)], peak=1.0), 0.2, 0.05), 0.6)   # hızlı yaklaşma
add(fx, 6.80, st2, 0.7)
for k in range(3):
    add(fx, 10.30 + k * 0.10, norm(load('tahta_vurma_05.ogg'), peak=1.0), 0.18)
add(fx, 17.06 - 1.6, fades(rise[:int(1.6 * SR)], 0.6, 0.03), 0.45)
add(fx, 17.06, st, 0.95); add(fx, 17.08, st2, 0.5); add(fx, 17.02, fades(thunder, 0.01, 2.0), 0.9)
add(fx, 23.78, fades(thunder, 0.01, 2.0), 1.0); add(fx, 23.78, st2, 0.6)
add(fx, 15.25, lp(fades(thunder[:int(3 * SR)], 0.02, 1.5), 400), 0.35)
for tt in np.arange(17.3, 20.2, 0.13):                                    # su altı kabarcıkları
    f0 = rng.uniform(300, 900); tn = np.arange(int(0.05 * SR)) / SR
    add(fx, tt + rng.uniform(0, 0.08), np.sin(2 * np.pi * (f0 + 6000 * tn) * tn) * np.exp(-tn * 80), 0.06)
add(fx, 18.4, fades(rise[:int(1.0 * SR)][::-1], 0.3, 0.3), 0.18)
tail = norm(load('korku_kuyruk.ogg'), peak=1.0); add(fx, 19.1, fades(tail, 0.3, 0.8), 0.25)
gust = load('ruzgar_savrulma.ogg')
for tt, g in [(2.3, 0.3), (35.6, 0.5), (24.4, 0.3)]:
    add(fx, tt, fades(norm(gust[:int(1.2 * SR)], r=0.25), 0.3, 0.5), g)
hs = norm(load('kalp_yavas.ogg'), peak=1.0)
tt = 37.6
while tt < 40.0:
    add(fx, tt, hs, 0.45); tt += len(hs) / SR
add(fx, 40.12, st, 0.45)
cr = np.zeros(int(0.5 * SR))                                             # vinç zinciri tıkırtısı
for k in range(10):
    i0 = int(k * 0.05 * SR); cr[i0:i0 + 300] += rng.standard_normal(300) * np.exp(-np.arange(300) / 60)
for tt in (2.5, 3.1, 3.7):
    add(fx, tt, hp(cr, 1500), 0.25)

# ---------------------------------------------------------------- karışım
voice = load(sys.argv[1]); voice = np.concatenate([voice, np.zeros(max(0, N - len(voice)))])[:N]
vr = rms(voice[np.abs(voice) > 0.01])
e = np.convolve((np.abs(voice) > 0.02).astype(float), np.ones(int(0.25 * SR)) / int(0.25 * SR), 'same')
duck = 1 - 0.21 * np.clip(e * 3, 0, 1)
bed = music / (rms(music[: int(30 * SR)]) + 1e-9) * vr * 10 ** (-13.5 / 20)
amb = amb / (rms(amb) + 1e-9) * vr * 10 ** (-18 / 20)
fx = fx * vr * 3.2 * 0.5
bl, br = verb(bed * duck + amb * duck, 0.25)
fl, fr = verb(fx, 0.3)
L = voice + bl + fl; R = voice + br + fr
fade = np.ones(N); fade[-int(0.6 * SR):] = np.linspace(1, 0, int(0.6 * SR))
L *= fade; R *= fade
pk = max(np.max(np.abs(L)), np.max(np.abs(R)))
L, R = L / pk * 0.95, R / pk * 0.95
tmp = sys.argv[2] + '.raw.wav'
with wave.open(tmp, 'wb') as f:
    f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR)
    f.writeframes((np.stack([L, R], 1) * 32767).astype(np.int16).tobytes())
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', tmp, '-af', 'loudnorm=I=-14:TP=-1.2:LRA=11', '-ar', str(SR), sys.argv[2]], check=True)
os.remove(tmp); print('ses hazır')
