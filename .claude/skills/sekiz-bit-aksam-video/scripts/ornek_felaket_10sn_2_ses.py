"""Felaketten 10 Saniye Önce #2 – Çernobil, sinematik efekt sesi (müziği kullanıcı ekler). Kullanım: python cernobil1_ses.py çıktı.wav"""
import sys
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.io import wavfile

SR, DUR = 48000, 40.8
N = int(SR * DUR)
rng = np.random.default_rng(7)
out = np.zeros(N)
dry_only = np.zeros(N)                                                      # yankısız (Mors, ortam)

PRESS0, BOOM0, REW, TEST = 0.7, 1.2, 2.8, 3.4
SAFE, RODS, T10 = 6.4, 9.4, 12.4
GAUGE, FACE, HAND = T10, T10 + 1.6, T10 + 3.0
ORDER, BOOST, SURGE, LID, BLUE = 16.0, 17.6, 20.0, 22.4, 25.0
CLOUD, TEAF, TV, QUOTE, BURY, END = 26.8, 29.2, 31.8, 33.4, 35.2, 37.6
SIG_T = 38.4


def T(d):
    return np.arange(int(d * SR)) / SR


def filt(x, kind, f, order=2):
    return sosfilt(butter(order, f, kind, fs=SR, output='sos'), x)


def add(buf, t0, sig, g=1.0):
    i = int(t0 * SR)
    if i >= N:
        return
    j = min(N, i + len(sig)); buf[i:j] += g * sig[:j - i]


def fade(sig, a=0.01, r=0.05):
    n = len(sig); e = np.ones(n)
    ia, ir = max(1, int(a * SR)), max(1, int(r * SR))
    e[:ia] = np.linspace(0, 1, ia); e[-ir:] *= np.linspace(1, 0, ir)
    return sig * e


# ---- ortam
t = np.arange(N) / SR
room = ((t < BOOM0) | ((t >= TEST) & (t < RODS)) | ((t >= T10) & (t < BOOST)) | (t >= END))
hum = (np.sin(2 * np.pi * 50 * t) + 0.4 * np.sin(2 * np.pi * 100 * t) + 0.2 * np.sin(2 * np.pi * 150 * t)) * room
dry_only += 0.018 * filt(hum, 'lowpass', 400)
bed = filt(np.cumsum(rng.standard_normal(N)) * 0.02, 'highpass', 30); bed = filt(bed, 'lowpass', 400); bed /= np.abs(bed).max()
lvl = np.interp(t, [0, BOOM0, BOOM0 + 0.1, REW, TEST, T10, ORDER - 0.25, ORDER - 0.2, ORDER, LID - 0.1, LID, LID + 0.1, CLOUD - 0.3, CLOUD - 0.25, CLOUD, TEAF, TV, BURY, END, DUR],
                   [0.2, 0.2, 0.9, 0.6, 0.15, 0.2, 0.35, 0.0, 0.35, 0.6, 0.0, 0.9, 0.7, 0.0, 0.6, 0.3, 0.15, 0.4, 0.3, 0.2])
dry_only += 0.12 * bed * lvl


def alarm(t0, d, g=1.0):
    """Sovyet kontrol odası alarmı: iki tonlu yumuşak siren."""
    x = T(d); f = np.where((x * 2.5) % 1 < 0.5, 660, 520)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * (0.6 + 0.4 * np.sin(2 * np.pi * 2.5 * x) ** 2)
    add(dry_only, t0, fade(filt(s, 'lowpass', 1800), 0.03, 0.15), 0.035 * g)


def geiger(t0, d, rate0, rate1, g=1.0):
    """Geiger sayacı: rastgele yumuşak tıkırtılar (hız artıyor)."""
    x = T(d); p = (rate0 + (rate1 - rate0) * x / d) / SR
    hits = rng.random(len(x)) < p
    clk = np.zeros(len(x)); clk[hits] = 1
    k = np.exp(-np.arange(int(0.004 * SR)) / (0.0008 * SR)) * np.sin(2 * np.pi * 3200 * np.arange(int(0.004 * SR)) / SR)
    s = np.convolve(clk, k)[:len(x)]
    add(dry_only, t0, fade(s, 0.01, 0.1), 0.07 * g)


def rain(t0, d, g=1.0):
    x = T(d); s = filt(rng.standard_normal(len(x)), 'bandpass', [900, 6000]) * (0.8 + 0.2 * rng.random(len(x)))
    add(dry_only, t0, fade(s, 0.3, 0.3), 0.035 * g)


def clink(t0, g=1.0):
    """İnce belli bardakta kaşık."""
    for k in range(2):
        x = T(0.6)
        s = sum(a * np.sin(2 * np.pi * f * x) * np.exp(-x / dc) for f, a, dc in ((2650, 1, .25), (4100, .5, .15), (5900, .3, .1)))
        add(out, t0 + k * 0.16, fade(s, 0.001, 0.1), 0.03 * g)


def engine(t0, d, g=1.0):
    x = T(d); f = 38 + 4 * np.sin(2 * np.pi * 0.7 * x)
    s = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * 0.3 + filt(rng.standard_normal(len(x)), 'lowpass', 300)
    add(out, t0, fade(filt(s, 'lowpass', 500), 0.3, 0.4), 0.10 * g)


def tvhiss(t0, d, g=1.0):
    x = T(d); s = filt(rng.standard_normal(len(x)), 'bandpass', [3000, 9000]) + 0.4 * np.sin(2 * np.pi * 15734 / 2 * x)
    add(dry_only, t0, fade(s, 0.1, 0.2), 0.006 * g)


# ---- vuruş ve efektler
def boom(t0, g=1.0, low=48):
    """Sinematik derin bum: alçak sinüs düşüşü + yumuşak gövde."""
    x = T(2.6); f = low + 40 * np.exp(-x / 0.12)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-x / 0.7)
    n = filt(rng.standard_normal(len(x)), 'lowpass', 180) * np.exp(-x / 0.25) * 0.6
    add(out, t0, fade(s + n, 0.004, 0.3), 0.55 * g)


def thud(t0, g=1.0):
    """Ahşap masaya/tuşa vuruş."""
    x = T(0.35); s = np.sin(2 * np.pi * (140 * np.exp(-x / 0.05) + 70) * x) * np.exp(-x / 0.06)
    c = filt(rng.standard_normal(len(x)), 'bandpass', [800, 3000]) * np.exp(-x / 0.008) * 0.5
    add(out, t0, fade(s + c, 0.001, 0.05), 0.5 * g)


def whoosh(t0, d=0.9, g=1.0, lo=300, hi=2500):
    x = T(d); n = rng.standard_normal(len(x))
    env = np.sin(np.pi * x / d) ** 2
    s = filt(n, 'bandpass', [lo, hi]) * env
    add(out, t0 - d * 0.6, fade(s, 0.02, 0.1), 0.10 * g)


def bell(t0, g=1.0):
    """Gözcü çanı: üç vuruş, gerçek çan harmonikleri, yumuşak."""
    for k in range(3):
        x = T(1.6)
        s = sum(a * np.sin(2 * np.pi * f * x) * np.exp(-x / dcy) for f, a, dcy in
                ((523, 1.0, 0.9), (1046, 0.4, 0.5), (1310, 0.3, 0.35), (1760, 0.15, 0.25)))
        add(out, t0 + k * 0.32, fade(s, 0.002, 0.2), 0.05 * g)


def scrape(t0, d=2.4, g=1.0):
    """Buz gövdeye sürtüyor: düşük gıcırtı + pürüzlü uğultu."""
    x = T(d); env = np.clip(x / 0.08, 0, 1) * np.exp(-x / 1.4)
    grit = filt(rng.standard_normal(len(x)), 'bandpass', [120, 900]) * (0.6 + 0.4 * (rng.random(len(x)) > 0.97))
    groan = np.sin(2 * np.pi * np.cumsum(85 + 12 * np.sin(2 * np.pi * 3 * x)) / SR)
    add(out, t0, fade((grit * 0.8 + groan * 0.35) * env, 0.005, 0.3), 0.22 * g)


def groan(t0, d=3.5, g=1.0, f0=62):
    """Metal gövde inlemesi (batış)."""
    x = T(d); f = f0 + 18 * np.sin(2 * np.pi * x / d * 1.3) + 6 * np.sin(2 * np.pi * 5 * x)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.3 * np.sin(2 * np.pi * np.cumsum(2.01 * f) / SR)
    env = np.sin(np.pi * x / d)
    add(out, t0, fade(s * env, 0.1, 0.4), 0.18 * g)


def pop(t0, g=1.0):
    """Uzaktan roket patlaması."""
    x = T(0.9); s = filt(rng.standard_normal(len(x)), 'lowpass', 400) * np.exp(-x / 0.12)
    add(out, t0, fade(s, 0.002, 0.2), 0.25 * g)


def water(t0, d=2.6, g=1.0):
    x = T(d); n = rng.standard_normal(len(x))
    s = filt(n, 'bandpass', [200, 1600]) * (0.5 + 0.5 * np.sin(2 * np.pi * 1.7 * x) ** 2) * np.clip(x / 1.0, 0, 1)
    add(out, t0, fade(s, 0.2, 0.5), 0.07 * g)


def chime(t0, g=1.0):
    x = T(2.2)
    s = sum(a * np.sin(2 * np.pi * f * x) * np.exp(-x / 0.9) for f, a in ((660, 1.0), (990, 0.5), (1320, 0.25)))
    add(out, t0, fade(s, 0.005, 0.4), 0.06 * g)


def riser(t1, d=1.4, g=1.0):
    """Vuruştan önce yükselen gerilim (yumuşak gürültü + sinüs)."""
    x = T(d); e = (x / d) ** 2
    s = filt(rng.standard_normal(len(x)), 'bandpass', [400, 3000]) * e * 0.5 + np.sin(2 * np.pi * np.cumsum(200 + 500 * x / d) / SR) * e * 0.3
    add(out, t1 - d, s, 0.06 * g)


# ---- zaman çizelgesi
def heartbeat(t0, g=1.0):
    for k, gg in ((0, 1.0), (0.17, 0.7)):
        x = T(0.3); s_ = np.sin(2 * np.pi * (55 + 30 * np.exp(-x / 0.03)) * x) * np.exp(-x / 0.07)
        add(out, t0 + k, fade(s_, 0.002, 0.05), 0.5 * g * gg)


def tick(t0, g=1.0):
    x = T(0.08); s_ = filt(rng.standard_normal(len(x)), 'bandpass', [1500, 5000]) * np.exp(-x / 0.008)
    add(dry_only, t0, fade(s_, 0.001, 0.02), 0.12 * g)


alarm(0.0, BOOM0, 0.6)
riser(PRESS0, 0.6, 0.8); thud(PRESS0, 1.4); alarm(PRESS0, BOOM0 - PRESS0, 1.4)
boom(BOOM0, 1.3, 40); scrape(BOOM0 + 0.05, 1.6, 0.8); groan(BOOM0 + 0.3, 1.4, 0.5, 52)
x = T(1.0); r = filt(rng.standard_normal(len(x)), 'bandpass', [200, 3000]) * (x / 1.0) ** 2
add(out, REW - 0.1, fade(r, 0.05, 0.05), 0.16)                             # geri sarma
x = T(0.6); add(out, REW, fade(np.sin(2 * np.pi * np.cumsum(900 - 700 * x / 0.6) / SR) * 0.4, 0.01, 0.1), 0.05)
thud(TEST, 0.4); whoosh(SAFE, 0.6, 0.6)
for k in range(4):
    thud(SAFE + 0.4 + k * 0.4, 0.35)
x = T(1.6); add(out, SAFE + 1.0, fade(np.sin(2 * np.pi * np.cumsum(300 - 220 * x / 1.6) / SR), 0.01, 0.3), 0.05)
whoosh(RODS, 0.8); groan(RODS + 0.1, 2.4, 0.5, 90)
# son 10 saniye: gerçek zamanlı saniye tıkırtısı + hızlanan kalp
whoosh(T10, 0.8, 0.8)
for k in range(10):
    tick(T10 + k, 1.0 + 0.1 * k)
hb, tt = 0.95, T10 + 0.2
while tt < LID - 0.3:
    if not (ORDER - 0.25 <= tt < ORDER):
        heartbeat(tt, 0.6 + 0.6 * (tt - T10) / 10)
    tt += hb; hb = max(0.42, hb * 0.93)
alarm(FACE, ORDER - 0.25 - FACE, 0.8)
riser(ORDER - 0.2, 1.4, 1.0); boom(ORDER, 1.0, 55); alarm(ORDER, BOOST - ORDER, 1.6); thud(ORDER + 0.5, 1.5)
groan(BOOST, LID - BOOST, 1.0, 45); geiger(BOOST, LID - BOOST, 8, 160, 1.0)
alarm(SURGE, LID - SURGE, 2.0); riser(LID, 2.4, 1.4)
boom(LID, 1.5, 36); boom(LID + 0.25, 0.8, 50); scrape(LID + 0.05, 2.0, 1.0)
for k in range(6):
    pop(LID + 0.5 + k * 0.4, 0.5)
geiger(LID + 0.6, CLOUD - 0.25 - LID - 0.6, 60, 30, 0.8)
x = T(1.8); add(out, BLUE, fade(np.sin(2 * np.pi * 110 * x) * 0.5 + np.sin(2 * np.pi * 165.5 * x) * 0.3, 0.6, 0.4), 0.05)
riser(CLOUD - 0.25, 1.4, 1.2); boom(CLOUD, 1.2, 42); whoosh(CLOUD + 0.2, 1.4, 1.2, 150, 1500)
geiger(CLOUD + 0.4, TEAF - CLOUD - 0.4, 20, 60, 0.6)
whoosh(TEAF, 0.7, 0.7); rain(TEAF, TV - TEAF + 0.2, 1.0); geiger(TEAF + 0.3, TV - TEAF - 0.3, 10, 18, 0.4)
whoosh(TV, 0.6, 0.6); tvhiss(TV, BURY - TV); clink(TV + 0.5); clink(TV + 1.4, 0.8); thud(QUOTE, 0.5)
whoosh(BURY, 0.7, 0.7); engine(BURY, END - BURY + 0.3, 1.0)
whoosh(END, 0.8, 0.8); alarm(END + 0.2, 1.4, 0.3); geiger(END, DUR - END - 0.5, 6, 3, 0.4)
chime(SIG_T + 0.05)

# ---- yumuşak yankı (gemi içi hissi), son karışım
ir_t = T(0.9); ir = rng.standard_normal(len(ir_t)) * np.exp(-ir_t / 0.25); ir = filt(ir, 'lowpass', 3000); ir /= np.sqrt((ir ** 2).sum())
wet = fftconvolve(out, ir)[:N]
mix = out + 0.35 * wet + dry_only + 0.12 * fftconvolve(dry_only, ir)[:N]
mix = filt(mix, 'highpass', 25)
e = np.ones(N); e[:int(0.05 * SR)] = np.linspace(0, 1, int(0.05 * SR)); e[-int(1.0 * SR):] = np.linspace(1, 0, int(1.0 * SR))
mix *= e
mix = np.tanh(mix / (np.abs(mix).max() + 1e-9) * 1.3) * 0.8
wavfile.write(sys.argv[1], SR, (np.stack([mix, mix], 1) * 32767).astype(np.int16))
print('ses hazır', sys.argv[1])
