"""Meme #2 kanaviçe: ses efektleri (sentez, telifsiz). Müzik yok; şarkıyı kullanıcı platformda ekler.
Kullanım: python sfx.py efekt.wav   (zamanlar sahne.py ile aynı, 12 sn döngü)"""
import sys, numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.io import wavfile
SR, DUR = 48000, 12.0; N = int(SR * DUR)
rng = np.random.default_rng(11)
L = np.zeros(N); R = np.zeros(N)
def tt(d): return np.arange(int(d * SR)) / SR
def put(sig, t0, gain=1.0, pan=0.0):
    i = int(t0 * SR)
    if i >= N: return
    sig = sig[:N - i] * gain; a = (pan + 1) * np.pi / 4
    L[i:i + len(sig)] += sig * np.cos(a); R[i:i + len(sig)] += sig * np.sin(a)
def bp(x, lo, hi): return sosfilt(butter(2, [lo, hi], 'bandpass', fs=SR, output='sos'), x)
def norm(x): m = np.max(np.abs(x)); return x / m if m > 0 else x
def env(n, a, r):
    e = np.ones(n); na = max(1, int(a * SR)); nr = max(1, int(r * SR)); e[:na] = np.linspace(0, 1, na); e[-nr:] *= np.linspace(1, 0, nr); return e

def clink(f=3150, d=.9):
    """ince belli cam bardak: çınlama (uyumsuz kısmi tonlar)."""
    t = tt(d); s = np.zeros_like(t)
    for k, (m, a, tau) in enumerate(((1, 1, .22), (2.32, .55, .12), (3.91, .3, .07), (5.4, .18, .05))):
        s += a * np.sin(2 * np.pi * f * m * t + k) * np.exp(-t / tau)
    s += bp(rng.standard_normal(len(t)), 2000, 9000) * np.exp(-t / .004) * .6
    return norm(s * env(len(t), .0005, .1))
def wood_tick():
    t = tt(.12); s = np.sin(2 * np.pi * 820 * t) * np.exp(-t / .012) + .6 * np.sin(2 * np.pi * 1900 * t) * np.exp(-t / .006)
    s += bp(rng.standard_normal(len(t)), 1500, 6000) * np.exp(-t / .003) * .5
    return norm(s)
def door_click():
    t = tt(.35); s = np.sin(2 * np.pi * 160 * t) * np.exp(-t / .05) * .8 + np.sin(2 * np.pi * 620 * t) * np.exp(-t / .02)
    s += bp(rng.standard_normal(len(t)), 700, 3500) * np.exp(-t / .008) * .7
    return norm(sosfilt(butter(2, 2500, 'lowpass', fs=SR, output='sos'), s))
def needle_pop():
    """iğne kumaşa girip çıkıyor: minik 'tık'."""
    t = tt(.05); s = bp(rng.standard_normal(len(t)), 2500, 9000) * np.exp(-t / .0035)
    s += np.sin(2 * np.pi * 380 * t) * np.exp(-t / .008) * .35
    return norm(s)
def thread_pull(d=.22, up=True):
    """iplik çekilirken sürtünme: 'zıııp'."""
    n = int(d * SR); x = rng.standard_normal(n)
    out = np.zeros(n); blk = 256
    for s0 in range(0, n, blk):
        k = s0 / n; fc = (1400 + 2600 * k) if up else (4000 - 2400 * k)
        out[s0:s0 + blk] = bp(x[s0:s0 + blk + 512], fc * .7, fc * 1.3)[:len(out[s0:s0 + blk])]
    fl = 1 + .6 * np.sin(2 * np.pi * 38 * np.arange(n) / SR) * rng.uniform(.5, 1)
    return norm(out * fl * np.sin(np.linspace(0, np.pi, n)) ** 1.5)
def tray_slide(d=.35):
    n = int(d * SR); s = bp(rng.standard_normal(n), 300, 1800) * np.sin(np.linspace(0, np.pi, n)) ** 2
    return norm(s)
def drip(f0=900, f1=2400, d=.25, tail=.07):
    t = tt(d); f = f0 + (f1 - f0) * np.clip(t / .035, 0, 1) ** .7
    return norm(np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / tail) * env(len(t), .001, .05))

# ---------------- zaman çizelgesi (sahne.py ile aynı)
put(clink(3300), 0.75, .50, .35)          # annenin geri koyduğu misafir bardağı
put(wood_tick(), 1.125, .45, .45)          # büfe camı kapanıyor: "tık"
for i, t0 in enumerate(np.arange(5.0, 5.72, .12)):        # Kerem'in ilmekleri sökülüyor
    put(thread_pull(.13, up=False), t0, .30 - .02 * i, -.3); put(needle_pop(), t0 + .1, .16, -.3)
put(door_click(), 5.78, .32, -.6)          # uzakta kapı
for i, t0 in enumerate(np.arange(6.0, 6.72, .12)):        # bayramda geri işleniyor
    put(needle_pop(), t0, .2, -.2); put(thread_pull(.1, up=True), t0 + .03, .24, -.2)
put(tray_slide(), 7.5, .22, .5)            # tepsi geliyor
put(clink(3600, .7), 7.86, .30, .2)        # misafir bardağı tabağında
put(drip(850, 2300, .3, .08), 10.125, .50, -.1)   # gözyaşı bardağa

# oda yankısı (çok hafif)
ir_n = int(.5 * SR); ir = rng.standard_normal(ir_n) * np.exp(-np.arange(ir_n) / SR / .11); ir[0] = 0
L2 = L + fftconvolve(L, ir)[:N] * .018; R2 = R + fftconvolve(R, rng.permutation(ir))[:N] * .018
st = np.stack([L2, R2], 1); st = st / max(1e-9, np.abs(st).max()) * .8
wavfile.write(sys.argv[1], SR, (st * 32767).astype(np.int16))
print('ok')
