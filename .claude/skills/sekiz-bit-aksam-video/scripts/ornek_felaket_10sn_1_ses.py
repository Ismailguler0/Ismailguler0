"""Felaketten 10 Saniye Önce #1 – yumuşak, sinematik efekt sesi (müziği kullanıcı ekler).
Eski 8-bit efektler (yazı bipleri, kare dalga tık, cızırtılı çarpma) yerine: okyanus uğultusu, gerçek Mors (sinüs),
derin bum, yumuşak whoosh, gemi çanı, buz sürtünmesi, gövde inlemesi, su. Kullanım: python felaket1_ses.py çıktı.wav"""
import sys
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.io import wavfile

SR, DUR = 48000, 31.0
N = int(SR * DUR)
rng = np.random.default_rng(7)
out = np.zeros(N)
dry_only = np.zeros(N)                                                      # yankısız (Mors, ortam)

MSG, SUS, CAL, LOOK, ICE, TURN, HIT = 1.6, 3.4, 5.4, 7.6, 9.2, 11.0, 13.0
SOS, NOHEAR, WHY, ROCK, SINK, STAY, END = 14.6, 16.0, 18.0, 20.0, 22.4, 24.6, 27.0
SLAM, SIG_T = 0.8, 28.6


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


# ---- ortam: okyanus/rüzgâr uğultusu (her yerde, çok alçak), sahneye göre seviye
t = np.arange(N) / SR
bed = filt(np.cumsum(rng.standard_normal(N)) * 0.02, 'highpass', 30)
bed = filt(bed, 'lowpass', 500)
bed /= np.abs(bed).max()
swell = 0.6 + 0.4 * np.sin(2 * np.pi * 0.11 * t) * np.sin(2 * np.pi * 0.047 * t + 1)
lvl = np.interp(t, [0, CAL - 0.3, CAL, NOHEAR - 0.2, NOHEAR, ROCK - 0.2, ROCK, STAY - 0.2, STAY, END, DUR],
                   [0.25, 0.25, 0.7, 0.7, 0.25, 0.25, 0.7, 0.7, 0.45, 0.6, 0.3])
dry_only += 0.10 * bed * swell * lvl
hum = 0.012 * np.sin(2 * np.pi * 50 * t) * ((t < CAL) | ((t >= SOS) & (t < NOHEAR)) | ((t >= STAY) & (t < END)))
dry_only += filt(hum, 'lowpass', 200)


# ---- Mors: yumuşak sinüs bipleri, gerçek kod
MORSE = {'I': '..', 'C': '-.-.', 'E': '.', 'S': '...', 'O': '---', 'Q': '--.-', 'D': '-..', 'U': '..-', 'Y': '-.--',
         'B': '-...', 'A': '.-', 'R': '.-.', 'M': '--', 'P': '.--.'}


def morse(t0, text, wpm=22, f=720, g=0.10, until=None, decay=None):
    u = 1.2 / wpm; tt = t0
    for ch in text:
        if ch == ' ':
            tt += 4 * u; continue
        for s in MORSE[ch]:
            d = u if s == '.' else 3 * u
            if until is not None and tt + d > until:
                return
            amp = g if decay is None else g * max(0.0, 1 - (tt - t0) / decay)
            tone = np.sin(2 * np.pi * f * T(d)) + 0.15 * np.sin(2 * np.pi * 2 * f * T(d))
            add(dry_only, tt, fade(tone, 0.006, 0.008), amp)
            tt += d + u
        tt += 2 * u


morse(0.05, "CQ CQ ICE", 24, until=SLAM)                                     # gelen mesaj, tuşa vurunca kesiliyor
morse(MSG + 0.1, "ICE ICE ICE", 26, until=SUS - 0.1)                          # ısrarla: buz
morse(SUS + 0.3, "SUS SUS BUSY", 30, f=640, until=CAL - 0.2)                  # öfkeli, hızlı cevap
morse(SOS + 0.05, "CQD SOS SOS", 26, f=680, until=NOHEAR - 0.05)              # imdat
morse(NOHEAR + 0.3, "SOS SOS SOS SOS", 26, f=680, g=0.05, until=ROCK - 0.3, decay=3.5)   # kapalı cihazda sönüyor
morse(STAY + 0.1, "SOS SOS CQD SOS", 24, f=680, g=0.08, until=END + 0.8)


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


thud(SLAM, 1.2)
riser(SUS, 1.0); boom(SUS, 0.7, 55)
whoosh(CAL); whoosh(LOOK, 1.0)
riser(ICE, 1.4); boom(ICE, 1.0); bell(ICE + 0.25)
whoosh(TURN, 0.8, 0.7); groan(TURN, 2.0, 0.6, 70)
boom(HIT, 1.1, 42); scrape(HIT + 0.02)
whoosh(SOS, 0.7, 0.8)
riser(NOHEAR, 1.2); boom(NOHEAR, 0.9)
boom(WHY, 1.0, 40)
whoosh(ROCK, 0.9, 0.8); pop(ROCK + 0.55); pop(ROCK + 1.45, 0.8); pop(ROCK + 2.15, 0.7)
whoosh(SINK, 0.9); groan(SINK + 0.1, 3.0, 1.0, 58)
water(STAY - 0.2, 2.8, 1.0)
whoosh(END, 1.0, 0.8); groan(END + 0.3, 3.0, 0.6, 50)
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
