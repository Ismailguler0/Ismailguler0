"""Maaş Günü memesi: ses efektleri (sentez, telifsiz). Müzik yok; müziği kullanıcı platformda ekler.
Kullanım: python sfx.py efekt.wav
Zamanlar sahne.py ile aynı (12 sn döngü)."""
import sys
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.io import wavfile

SR, DUR = 48000, 12.0
N = int(SR * DUR)
rng = np.random.default_rng(7)
L = np.zeros(N); R = np.zeros(N)


def tt(d): return np.arange(int(d * SR)) / SR


def put(sig, t0, gain=1.0, pan=0.0):
    """pan: -1 sol, +1 sağ (sabit güç)."""
    i = int(t0 * SR)
    if i >= N: return
    sig = sig[:N - i] * gain
    a = (pan + 1) * np.pi / 4
    L[i:i + len(sig)] += sig * np.cos(a)
    R[i:i + len(sig)] += sig * np.sin(a)


def put_pan(sig, t0, gain, pan_curve):
    i = int(t0 * SR); sig = sig[:N - i] * gain
    p = np.interp(np.arange(len(sig)), np.linspace(0, len(sig), len(pan_curve)), pan_curve)
    a = (p + 1) * np.pi / 4
    L[i:i + len(sig)] += sig * np.cos(a); R[i:i + len(sig)] += sig * np.sin(a)


def bp(x, lo, hi, order=2):
    return sosfilt(butter(order, [lo, hi], 'bandpass', fs=SR, output='sos'), x)


def hp(x, f): return sosfilt(butter(2, f, 'highpass', fs=SR, output='sos'), x)
def lp(x, f): return sosfilt(butter(2, f, 'lowpass', fs=SR, output='sos'), x)


def sweep_bp(x, f0, f1, q=3.0, block=256):
    """Merkez frekansı f0 -> f1 kayan bant geçiren (blok blok, durumlu)."""
    out = np.zeros_like(x); zi = None; n = len(x)
    for s in range(0, n, block):
        k = s / max(1, n - 1); fc = f0 * (f1 / f0) ** k
        bw = fc / q
        sos = butter(2, [max(30, fc - bw / 2), min(SR / 2 - 100, fc + bw / 2)], 'bandpass', fs=SR, output='sos')
        if zi is None: zi = np.zeros((sos.shape[0], 2))
        out[s:s + block], zi = sosfilt(sos, x[s:s + block], zi=zi)
    return out


def adsr(n, a=.005, r=.05, shape=1.0):
    e = np.ones(n); na = max(1, int(a * SR)); nr = max(1, int(r * SR))
    e[:na] = np.linspace(0, 1, na); e[-nr:] *= np.linspace(1, 0, nr) ** shape
    return e


def expdec(d, tau): t = tt(d); return np.exp(-t / tau)


def norm(x): m = np.max(np.abs(x)); return x / m if m > 0 else x


# ---------- sesler ----------
def kaching():
    """Maaş yattı: 'ka' tıkı + 'çing' zili."""
    click = hp(rng.standard_normal(int(.025 * SR)), 2500) * expdec(.025, .006)
    t = tt(1.1)
    bell = sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t / d) for f, a, d in
               [(2093, 1, .45), (2637, .7, .38), (3136, .45, .3), (5274, .25, .12), (1046.5, .3, .6)])
    bell *= adsr(len(t), .002, .1)
    out = np.zeros(int(1.2 * SR)); out[:len(click)] += norm(click) * .6
    o = int(.07 * SR); out[o:o + len(bell)] += norm(bell)
    return out


def pour(d=1.05):
    """Bardağa sıvı dolması: yükselen rezonans + kabarcıklar."""
    n = int(d * SR); x = rng.standard_normal(n)
    y = sweep_bp(x, 420, 1500, q=5)
    am = 0.6 + 0.4 * lp(np.abs(rng.standard_normal(n)), 18) * 3
    y *= np.clip(am, 0, 1.6) * adsr(n, .06, .18)
    y = norm(y) * .8
    for _ in range(26):  # kabarcık 'blup'ları
        t0 = rng.uniform(.05, d - .08); f0 = rng.uniform(500, 1400) * (1 + t0 / d * .6)
        bt = tt(.04); f = f0 * (1 + 2.2 * bt / .04)
        b = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-bt / .012)
        i = int(t0 * SR); y[i:i + len(b)] += b * rng.uniform(.2, .45)
    return y


def twinkle(f=4200):
    t = tt(.45)
    s = (np.sin(2 * np.pi * f * t) + .5 * np.sin(2 * np.pi * f * 1.5 * t)) * np.exp(-t / .11)
    return s * adsr(len(t), .003, .05)


def slurp(d, f_lo=700, f_hi=2400, rattle=0.0, bright=1.0):
    """Pipetle çekme. rattle>0: boş pipetteki hava 'hırrr'ı (20-30 Hz kesik)."""
    n = int(d * SR); t = np.arange(n) / SR
    x = rng.standard_normal(n)
    y = bp(x, f_lo, f_hi * bright)
    turb = lp(np.abs(rng.standard_normal(n)), 30) * 4  # türbülans dalgalanması
    y *= np.clip(.35 + turb, 0, 2)
    if rattle > 0:
        rate = 22 + 6 * np.sin(2 * np.pi * 1.3 * t)
        gate = (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * np.cumsum(rate) / SR))) * rattle + (1 - rattle)
        y *= lp(gate, 160) + .15
        y += bp(rng.standard_normal(n), 250, 700) * gate * rattle * .8
    # yutkunma 'gulp'ları
    if rattle < .5:
        for t0 in np.arange(.12, d - .1, .23):
            gt = tt(.09); f = 190 - 70 * gt / .09
            g = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-gt / .03)
            i = int(t0 * SR); y[i:i + len(g)] += g * .9 * np.std(y) * 6
    return norm(y * adsr(n, .03, .09))


def whoosh(d=.38, f0=350, f1=2600):
    n = int(d * SR); x = rng.standard_normal(n)
    y = sweep_bp(x, f0, f1, q=1.6)
    env = np.sin(np.linspace(0, np.pi, n)) ** 1.6
    return norm(y * env)


def plop(f0=320, f1=950):
    """Pipet sıvıya girdi: 'blup' + minik sıçrama."""
    t = tt(.16); f = f0 + (f1 - f0) * np.clip(t / .05, 0, 1)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / .045)
    sp = hp(rng.standard_normal(len(t)), 3000) * np.exp(-t / .02) * .25
    return norm(s + sp)


def slide_down(d=.42):
    """Şok: aşağı kayan düdük ('eyvah')."""
    t = tt(d); f = 1250 * (420 / 1250) ** (t / d) * (1 + .012 * np.sin(2 * np.pi * 7 * t))
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) + .2 * np.sin(2 * np.pi * 2 * np.cumsum(f) / SR)
    return norm(s * adsr(len(t), .015, .12))


def drip(f0=900, f1=2400, d=.25, tail=.07):
    """Damla 'tıp'."""
    t = tt(d); f = f0 + (f1 - f0) * np.clip(t / .035, 0, 1) ** .7
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / tail)
    return norm(s * adsr(len(t), .001, .05))


def rip(d=.32):
    """Takvim yaprağı koparma: çatırtılı yırtılma."""
    n = int(d * SR); y = np.zeros(n)
    k = rng.random(n) < np.linspace(.015, .004, n)
    y[k] = rng.standard_normal(k.sum())
    y = bp(y, 900, 7000) + bp(rng.standard_normal(n), 1500, 5000) * .25
    return norm(y * adsr(n, .005, .12))


def flutter(d=.85, rate=34):
    """Hızlı sayfa çevirme."""
    n = int(d * SR); y = np.zeros(n)
    for t0 in np.arange(0, d - .02, 1 / rate):
        c = bp(rng.standard_normal(int(.012 * SR)), 1800, 6000) * expdec(.012, .003)
        i = int((t0 + rng.uniform(-.004, .004)) * SR)
        if 0 <= i < n - len(c): y[i:i + len(c)] += c * rng.uniform(.5, 1)
    y += bp(rng.standard_normal(n), 400, 2500) * .08
    return norm(y * adsr(n, .02, .1))


def thud():
    t = tt(.12); s = np.sin(2 * np.pi * 140 * t) * np.exp(-t / .03)
    s += bp(rng.standard_normal(len(t)), 800, 3000) * np.exp(-t / .01) * .4
    return norm(s)


# ---------- zaman çizelgesi ----------
put(kaching(), 0.00, .55)
put(pour(), 0.15, .42)
for k, (t0, f, p) in enumerate([(0.62, 4200, -.4), (0.92, 5100, .45), (1.32, 4700, -.2), (1.72, 5600, .5)]):
    put(twinkle(f), t0, .16, p)
put(slurp(.26, 900, 2200), 1.32, .20)          # mutlu yudum 1
put(slurp(.26, 900, 2200), 1.78, .20)          # mutlu yudum 2

put_pan(whoosh(.36), 1.94, .40, [-1, -.4])     # KİRA geliyor (soldan)
put(slide_down(), 2.10, .20)                    # Memo şok
put(plop(), 2.24, .38, -.3)
put(slurp(1.05, 650, 2000), 2.28, .42, -.45)    # KİRA içiyor

put(drip(1600, 2700, .12, .03), 3.60, .14, .35)  # ter damlası

put_pan(whoosh(.36), 4.94, .40, [1, .4])        # KART (sağdan)
put(plop(300, 900), 5.20, .36, .3)
put_pan(whoosh(.34, 420, 3000), 5.44, .38, [-1, -.5])  # FATURA (soldan)
put(plop(360, 1050), 5.70, .34, -.35)
put(slurp(2.45, 700, 2300), 5.24, .36, .5)      # KART içiyor
put(slurp(2.0, 600, 1900), 5.74, .34, -.5)      # FATURA içiyor
put(slurp(.55, 500, 1800, rattle=.8), 7.40, .40, 0)  # bardağın dibi: hava çekme

put_pan(whoosh(.32, 600, 2800), 8.02, .30, [-.3, -1])   # pipetler çıkıyor
put_pan(whoosh(.32, 650, 3000), 8.12, .30, [.3, 1])
put_pan(whoosh(.32, 600, 2800), 8.22, .30, [-.3, -1])

put(slurp(.42, 350, 1500, rattle=1.0, bright=.9), 8.50, .64)   # Memo: boş pipet 'hırrr'
put(slurp(.36, 330, 1400, rattle=1.0, bright=.8), 8.95, .58)

put(twinkle(3300) * .6, 9.50, .07, -.2)       # göz yaşarıyor (çok hafif)
put(drip(850, 2300, .35, .09), 10.36, .55)     # gözyaşı bardağa 'tıp'

put(rip(), 10.48, .46, -.5)                     # takvim yaprağı kopuyor
put(flutter(), 10.90, .62, -.45)                # ay hızla geçiyor
put(thud(), 11.74, .30, -.5)                    # 15'e oturdu

# hafif oda yankısı (bütünlük için)
ir = rng.standard_normal(int(.35 * SR)) * np.exp(-np.arange(int(.35 * SR)) / SR / .08)
ir = lp(ir, 5000); ir /= np.sqrt(np.sum(ir ** 2))
mix = np.stack([L, R], 1)
wet = np.stack([fftconvolve(L, ir)[:N], fftconvolve(R, ir[::-1])[:N]], 1)
mix = mix + wet * .12
# döngü: sondaki yankı kuyruğunu başa ekle (kesinti olmasın)
tail = np.stack([fftconvolve(L, ir)[N:], fftconvolve(R, ir[::-1])[N:]], 1) * .12
mix[:len(tail)] += tail
mix = hp(mix.T, 60).T
peak = np.max(np.abs(mix)); mix = mix / peak * .89
wavfile.write(sys.argv[1], SR, (mix * 32767).astype(np.int16))
print('tamam', sys.argv[1], f'tepe {peak:.2f}')
