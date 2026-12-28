"""Pinscreen test sesi: rüzgâr, uğultu, cam tıklamaları, dönüşüm nefesleri, yüz belirince gerilim vuruşu + kalp atışı."""
import sys, wave, subprocess
import numpy as np
SR = 48000; DUR = 15.0; N = int(SR * DUR)
rng = np.random.default_rng(7)
KNOCKS = [0.35, 0.62, 0.89, 5.1, 5.35, 5.6, 7.6, 7.85]
MORPHS = [4.0, 8.0, 12.0, 14.4]
out = np.zeros(N); x = np.arange(N) / SR
tt = lambda d: np.arange(int(d * SR)) / SR


def add(t0, sig):
    i = int(t0 * SR); j = min(N, i + len(sig)); out[i:j] += sig[:j - i]


def lp(s, k):
    return np.convolve(s, np.ones(k) / k, mode='same')


# rüzgâr: yavaş dalgalanan filtreli gürültü
w = lp(rng.standard_normal(N), 40) * (0.5 + 0.5 * np.sin(2 * np.pi * 0.17 * x) * np.sin(2 * np.pi * 0.07 * x + 1))
out += 0.6 * w / np.max(np.abs(w)) * 0.25
# alçak uğultu (Re + Mi♭ çatışması)
dr = np.sin(2 * np.pi * 36.7 * x) + 0.6 * np.sin(2 * np.pi * 38.9 * x) + 0.3 * np.sin(2 * np.pi * 73.4 * x * (1 + 0.002 * np.sin(x)))
out += 0.10 * dr * np.clip(x / 1.0, 0, 1) * (1 + 0.8 * np.clip((x - 8.5) / 4, 0, 1))
# cam tıklamaları: kuru tok vuruş + cam tınısı
for k in KNOCKS:
    t = tt(0.25); f = 180 * np.exp(-t / 0.01) + 90
    s = 0.7 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.04)
    s += 0.25 * rng.standard_normal(len(t)) * np.exp(-t / 0.006)
    s += 0.12 * (np.sin(2 * np.pi * 2350 * t) + np.sin(2 * np.pi * 3170 * t)) * np.exp(-t / 0.05)
    add(k, s)
# dönüşüm nefesleri (ters rüzgâr)
for m in MORPHS:
    t = tt(0.9); n = lp(rng.standard_normal(len(t)), 8)
    add(m - 0.4, 0.35 * n * np.sin(np.pi * t / t[-1]) ** 2)
# yükselen gerilim 6.5 -> 8.5
t = tt(2.0); f = 200 * 2 ** (2.2 * t / 2.0)
add(6.5, 0.10 * (t / 2.0) ** 2 * (np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.5 + lp(rng.standard_normal(len(t)), 3) * 0.5))
# yüz belirince: sessizlik boşluğu + vuruş (8.5'ten hemen sonra 9.0'da)
out[int(8.45 * SR):int(8.95 * SR)] *= np.linspace(1, 0.15, int(0.5 * SR))
t = tt(2.5); f = 52 * np.exp(-t / 0.25) + 30
hit = 0.9 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.7)
hit += 0.25 * sum(np.sin(2 * np.pi * fr * t) for fr in (220, 233.1, 311.1, 466.2)) / 4 * np.exp(-t / 0.9)        # uyumsuz akor
hit += 0.15 * rng.standard_normal(len(t)) * np.exp(-t / 0.08)
add(9.0, hit)
# kalp atışı 9.6 -> 14.4 (hızlanır)
tb = 9.6
while tb < 14.3:
    for o, g in ((0, 0.55), (0.17, 0.38)):
        t = tt(0.2); f = 62 * np.exp(-t / 0.04) + 36
        add(tb + o, g * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.08))
    tb += max(0.5, 0.8 - (tb - 9.6) * 0.06)
# fısıltı benzeri nefes 10.5–12.5
t = tt(2.0); n = rng.standard_normal(len(t)); n = n - lp(n, 6)
add(10.5, 0.06 * n * np.sin(np.pi * t / 2.0) * (0.6 + 0.4 * np.sin(2 * np.pi * 3 * t)))
fade = np.ones(N); fade[:int(0.2 * SR)] = np.linspace(0, 1, int(0.2 * SR)); fade[-int(0.4 * SR):] = np.linspace(1, 0.3, int(0.4 * SR))
out *= fade
out = np.tanh(out / np.max(np.abs(out)) * 1.4) * 0.85
tmp = sys.argv[1] + '.raw.wav'
with wave.open(tmp, 'wb') as f:
    f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes((np.stack([out, out], 1) * 32767).astype(np.int16).tobytes())
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', tmp, '-af', 'loudnorm=I=-14:TP=-1.2:LRA=11', '-ar', str(SR), sys.argv[1]], check=True)
__import__('os').remove(tmp); print('ses hazır')
