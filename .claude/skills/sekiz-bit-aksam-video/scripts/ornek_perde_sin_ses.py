"""Sakın Perdeyi Açma #1 – ses: kullanıcının sesi (kuru) + sinematik korku müziği + gerçek CC0 efektler.
Kullanım: score.py <ses.wav> <çıktı.wav>"""
import sys, subprocess, wave
import numpy as np
from scipy.signal import fftconvolve, butter, sosfilt

SR = 48000; DUR = 46.7; N = int(SR * DUR)
D = '/home/user/Ismailguler0/.claude/ses-kutuphanesi/'
KNOCKS = [1.30, 1.52, 1.74, 6.40, 6.62, 6.84, 7.60, 7.82, 8.04, 27.45, 27.70, 27.95, 39.30, 39.55, 39.80]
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


# ---------------------------------------------------------------- müzik
def note(f, dur, amp=1.0, harm=(1, 0.5, 0.25, 0.12), det=0.004):
    t = np.arange(int(dur * SR)) / SR; s = np.zeros_like(t)
    for k, h in enumerate(harm, 1):
        for d in (-det, det):
            s += h * np.sin(2 * np.pi * f * k * (1 + d) * t + rng.uniform(0, 6))
    env = np.minimum(1, t / 1.2) * np.minimum(1, (dur - t) / 1.4)
    return s * env * amp


def hz(n):
    return 440 * 2 ** ((n - 69) / 12)


music = np.zeros(N)
t = np.arange(N) / SR
drone = 0.5 * np.sin(2 * np.pi * 55 * t) + 0.35 * np.sin(2 * np.pi * 82.41 * t + 1) + 0.6 * lp(rng.standard_normal(N), 180) * 3
music += drone * 0.25
chords = [[57, 60, 64], [53, 57, 60], [50, 53, 57], [52, 56, 59]]                      # Am F Dm E
pad = np.zeros(N); k = 0; tt = 0.0
while tt < DUR:
    for n in chords[k % 4]:
        add(pad, tt, note(hz(n), 5.6, 0.18))
    tt += 5.2; k += 1
music += lp(pad, 1400)
motif = [69, 76, 72, 71]
piano = np.zeros(N)
for i, tt in enumerate(np.arange(2.6, 32.0, 2.6)):
    f = hz(motif[i % 4]); tn = np.arange(int(2.4 * SR)) / SR
    s = (np.sin(2 * np.pi * f * tn) + 0.3 * np.sin(4 * np.pi * f * tn) + 0.1 * np.sin(6 * np.pi * f * tn)) * np.exp(-tn * 2.2)
    add(piano, tt, s * 0.22)
music += piano
# yüzden önce kabaran tel kümesi
cl = np.zeros(N)
for n in (64, 65, 70, 71):
    add(cl, 31.6, note(hz(n), 3.0, 0.10, det=0.008) * np.linspace(0.2, 1.6, int(3.0 * SR)))
music += lp(cl, 2600)
mus_env = np.interp(x, [0, 0.4, 33.9, 34.25, 34.62, 34.63, 35.4, 36.2, 42.0, 42.4, DUR],
                    [0.0, 1, 1, 0.12, 0.12, 0.9, 0.9, 0.75, 0.75, 0.55, 0.55])
music *= mus_env

# ---------------------------------------------------------------- efektler (gerçek kayıtlar)
amb = np.zeros(N); fx = np.zeros(N)
wind = norm(np.tile(load('ruzgar_ortam.ogg', 4.0), 3)[:N], r=1.0)
amb += wind[:N] * np.interp(x, [0, 6.8, 7.1, 12.9, 13.1, 13.9, 14.1, 16.3, 16.6, 19.5, 23.2, 27.3, 32.9, 36.3, DUR], [1, 1, 0.35, 0.35, 0.2, 0.2, 0.9, 0.9, 0.35, 0.2, 0.8, 0.35, 0.6, 0.3, 0.6])
cr = fitN(load('gece_circir.ogg'))
crk = norm(cr[:N], r=0.6) * np.interp(x, [0, 3.8, 4.2, 6.8, 7.1, 13.9, 14.2, 16.3, 16.7, DUR], [1, 1, 0.3, 0.3, 0.1, 0.1, 1, 1, 0, 0])
amb += crk
ug = fitN(norm(load('korku_ugultu.ogg'), r=1.0))
amb += ug * np.interp(x, [0, 6.9, 19.5, 23.0, 27.3, 33.0, 34.6, 36.3, 42.2, DUR], [0, 0.2, 0.3, 0.5, 0.35, 0.6, 0.2, 0.55, 0.3, 0.2])
hits = ['tahta_vurma_05.ogg', 'tahta_vurma_09.ogg', 'tahta_vurma_07.ogg']
kn = np.zeros(N)
for i, k in enumerate(KNOCKS):
    add(kn, k - 0.01, norm(load(hits[i % 3]), peak=1.0), 1.0 if k > 39 else 0.75)
gust = load('ruzgar_savrulma.ogg')
for tt, g in [(12.8, 0.5), (30.62, 0.35), (31.45, 0.4), (42.05, 0.6)]:
    add(fx, tt - 0.5, fades(norm(gust[:int(1.4 * SR)], r=0.25), 0.5, 0.6), g)
rise = norm(load('kabarma.ogg'), peak=1.0)
add(fx, 34.62 - 1.6, fades(rise[:int(1.6 * SR)], 0.6, 0.03), 0.45)
add(fx, 12.94 - 1.0, fades(rise[:int(1.0 * SR)], 0.4, 0.03), 0.3)
st = norm(load('korku_vurus.ogg'), peak=1.0); st2 = norm(load('korku_vurus_2.ogg'), peak=1.0)
add(fx, 34.62, st, 0.95); add(fx, 34.64, st2, 0.55)
add(fx, 12.94, st, 0.6)
add(fx, 42.2, st, 0.4)
tail = norm(load('korku_kuyruk.ogg'), peak=1.0); add(fx, 35.3, fades(tail, 0.3, 0.8), 0.3)
hs = norm(load('kalp_yavas.ogg'), peak=1.0); hf = norm(load('kalp_hizli.ogg'), peak=1.0)
hb = np.zeros(N); tt = 36.3
while tt < 38.6:
    add(hb, tt, hs, 0.55); tt += len(hs) / SR
while tt < 39.25:
    add(hb, tt, hf, 0.6); tt += len(hf) / SR
for s0 in np.arange(16.5, 19.5, 1.0):                                                 # saat tıkırtısı
    tk = rng.standard_normal(int(0.02 * SR)) * np.exp(-np.arange(int(0.02 * SR)) / 120)
    add(fx, s0, tk, 0.25)
fx += hb

# ---------------------------------------------------------------- karışım
voice = load(sys.argv[1]); voice = np.concatenate([voice, np.zeros(max(0, N - len(voice)))])[:N]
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
