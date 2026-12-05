"""Kamp memesi müziği (v3): normal sahnelerde akan, mutlu piyano + akustik gitar + yaylı + zil melodisi;
siyah-beyaz ara sahnelerde KUDRETLİ destansı müzik (dev davullar, bakır nefesli akorlar, koro, zil). Kendi bestemiz.
Kullanım: muzik_kamp.py <efekt.wav> <çıktı.wav>"""
import sys, wave, subprocess
import numpy as np
SR = 48000
SH = 1.8
STROKES = [0.1 + 0.26 * i for i in range(6)]
R1, R2, BEND, R3, DRINK, R4, LOOP = [v + SH for v in (8.3, 9.0, 9.7, 11.3, 12.3, 14.7, 16.0)]
DUR = LOOP
EPIC = [(R1, R2, (2, 5, 9)), (R2, BEND, (-2, 2, 5)), (R3, DRINK, (2, 5, 9)), (R4, LOOP, (0, 3, 7))]   # Re minör, Si♭, Re minör, Do minör
HAPPY, EPICV = 1.0, 1.0
N = int(SR * DUR); rng = np.random.default_rng(5)
happy = np.zeros(N); epic = np.zeros(N); fx = np.zeros(N)
tt = lambda d: np.arange(int(d * SR)) / SR
D3 = 146.83
st = lambda k: D3 * 2 ** (k / 12)


def add(buf, t0, sig):
    i = int(t0 * SR)
    if 0 <= i < N:
        j = min(N, i + len(sig)); buf[i:j] += sig[:j - i]


def reverb(x, dur=1.6, mix=0.25, seed=1):
    r = np.random.default_rng(seed)
    n = int(dur * SR); ir = r.standard_normal(n) * np.exp(-np.arange(n) / SR / (dur / 5))
    ir = np.convolve(ir, np.ones(12) / 12, mode='same'); ir /= np.sqrt(np.sum(ir ** 2))
    L = 1 << int(np.ceil(np.log2(len(x) + n)))
    wet = np.fft.irfft(np.fft.rfft(x, L) * np.fft.rfft(ir, L), L)[:len(x)]
    return x * (1 - mix) + wet * mix * 0.5


def piano(f, d=1.6, vel=1.0):
    t = tt(d); s = np.zeros(len(t))
    for n in range(1, 9):
        fn = f * n * (1 + 0.0004 * n * n)
        s += (0.6 ** (n - 1)) * np.sin(2 * np.pi * fn * t) * np.exp(-t * (1.2 + n * 0.9))
    s += 0.02 * rng.standard_normal(len(t)) * np.exp(-t / 0.004)
    return vel * s * np.clip(t / 0.003, 0, 1) * np.clip((d - t) / 0.05, 0, 1)


def pluck(f, d, bright=0.5, decay=0.995):
    P = max(2, int(SR / f)); n = int(d * SR)
    y = np.zeros(n + P); y[:P] = rng.uniform(-1, 1, P); y[:P] -= y[:P].mean()
    y[:P] = np.convolve(y[:P], np.ones(3) / 3, mode='same') if bright < 0.5 else y[:P]
    for k in range(P, n + P, P):
        prev = y[k - P:k]; nxt = np.roll(prev, -1)
        y[k:k + P] = (decay * 0.5 * (prev + nxt))[:len(y[k:k + P])]
    return y[P:] * np.clip((d - np.arange(n) / SR) / 0.03, 0, 1)


def pad(freqs, d, att=0.4):
    t = tt(d); s = np.zeros(len(t))
    for f in freqs:
        for det in (-0.004, 0, 0.004):
            ph = 2 * np.pi * f * (1 + det) * t
            s += sum(np.sin(ph * n) / n for n in range(1, 6))                           # yumuşak testere (yaylı)
    s /= len(freqs) * 3
    return s * np.clip(t / att, 0, 1) * np.clip((d - t) / 0.4, 0, 1)


def glock(f, d=1.0):
    t = tt(d)
    s = np.sin(2 * np.pi * f * t) + 0.3 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t / 0.08)
    return s * np.exp(-t / 0.4) * np.clip(t / 0.002, 0, 1)


def brass(freqs, d, swell=0.0):
    t = tt(d); s = np.zeros(len(t))
    bright = np.clip(t / 0.06, 0, 1) * (0.7 + 0.3 * np.exp(-t / 0.3))
    for f in freqs:
        vib = 1 + 0.004 * np.sin(2 * np.pi * 5 * t) * np.clip(t / 0.3, 0, 1)
        for n in range(1, 14):
            s += (1 / n) * np.clip(bright * 14 - n + 1, 0, 1) * np.sin(2 * np.pi * f * n * vib * t)
    env = np.clip(t / 0.02, 0, 1) * (0.75 + 0.25 * np.exp(-t / 0.15)) * np.clip((d - t) / 0.08, 0, 1)
    return s / len(freqs) * env * (1 + swell * t / d)


def choir(freqs, d):
    t = tt(d); s = np.zeros(len(t))
    form = [(730, 90, 1.0), (1090, 110, 0.5), (2440, 160, 0.25)]                         # "aaa"
    for f in freqs:
        for det in (-0.006, 0.0, 0.006):
            vib = 1 + 0.006 * np.sin(2 * np.pi * (5 + det * 100) * t)
            for n in range(1, 30):
                fn = f * n
                a = sum(g * np.exp(-((fn - fc) / bw) ** 2) for fc, bw, g in form) + 0.05 / n
                s += a * np.sin(2 * np.pi * fn * (1 + det) * vib * t)
    return s / (len(freqs) * 3) * np.clip(t / 0.12, 0, 1) * np.clip((d - t) / 0.1, 0, 1)


def taiko(big=1.0):
    t = tt(1.2); f = 46 + 70 * np.exp(-t / 0.05)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.35) * big
    s += 0.4 * rng.standard_normal(len(t)) * np.exp(-t / 0.02)
    return s


def crash(d=1.6):
    t = tt(d); n = rng.standard_normal(len(t)); n = n - np.convolve(n, np.ones(5) / 5, mode='same')
    return n * np.exp(-t / 0.6)


# ---------------- akan mutlu tema: Re majör, 96 bpm, piyano arpej + gitar + yaylı + zil melodisi
BPM = 96; B = 60 / BPM; BAR = 4 * B
CH = [(0, 4, 7), (7, 11, 14), (9, 12, 16), (5, 9, 12)]                                  # D  A  Bm  G
ARP = [0, 1, 2, 4, 2, 1, 0, 1]                                                          # 8'lik arpej sırası
MEL = [[(0, 16, 1.5), (1.5, 14, .5), (2, 12, 1), (3, 14, 1)],
       [(0, 11, 2), (2, 14, 1), (3, 16, 1)],
       [(0, 19, 1.5), (1.5, 16, .5), (2, 14, 1), (3, 12, 1)],
       [(0, 14, 2.5), (2.5, 12, .5), (3, 11, 1)]]
for b in range(int(np.ceil(DUR / BAR)) + 1):
    t0 = b * BAR; ch = CH[b % 4]
    notes = [ch[0] + 12, ch[1] + 12, ch[2] + 12, ch[0] + 24, ch[1] + 24]
    for i, a in enumerate(ARP):                                                         # piyano arpej
        add(happy, t0 + i * B / 2, 0.16 * piano(st(notes[a]), 1.4, 0.9 if i % 2 else 1.0))
    add(happy, t0, 0.22 * piano(st(ch[0] - 12), 2.4)); add(happy, t0 + 2 * B, 0.14 * piano(st(ch[0]), 1.6))   # bas
    for pos in (0, 1.5, 2, 3):                                                          # yumuşak gitar vuruşu
        for j, k in enumerate((ch[0], ch[1], ch[2], ch[0] + 12)):
            add(happy, t0 + pos * B + j * 0.014, 0.05 * pluck(st(k), 0.8, 0.3, 0.996))
    add(happy, t0, 0.07 * pad([st(k + 12) for k in ch], BAR + 0.3))                    # yaylı halı
    if b >= 1:
        for pos, k, ln in MEL[b % 4]:                                                   # zil + piyano melodisi
            add(happy, t0 + pos * B, 0.10 * glock(st(k + 12)))
            add(happy, t0 + pos * B, 0.10 * piano(st(k + 12), ln * B + 0.6))
    for i in range(8):                                                                  # hafif shaker + davul
        tt_ = tt(0.05); n = rng.standard_normal(len(tt_)); n = n - np.convolve(n, np.ones(4) / 4, mode='same')
        add(happy, t0 + i * B / 2, (0.02 if i % 2 else 0.012) * n * np.sin(np.pi * tt_ / tt_[-1]))
    for i in (0, 2):
        tt_ = tt(0.2); f = 80 * np.exp(-tt_ / 0.04) + 46
        add(happy, t0 + i * B, 0.16 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt_ / 0.1))
happy = reverb(happy, 1.4, 0.22)

# ---------------- kudretli ara sahneler
for a, z, ch in EPIC:
    d = z - a
    freqs = [st(k) for k in ch]
    add(epic, a, 0.9 * taiko(1.3)); add(epic, a, 0.25 * crash(1.8))
    add(epic, a, 0.30 * brass([f / 2 for f in freqs] + freqs, d + 0.4, swell=0.3))
    add(epic, a, 0.22 * choir([f * 2 for f in freqs], d + 0.4))
    add(epic, a, 0.18 * pad([f / 4 for f in freqs[:1]] + [f / 2 for f in freqs], d + 0.4, att=0.05))
    for k, tk in enumerate(np.arange(a + 0.31, z - 0.05, 0.155)):                       # yükselen davul ritmi
        add(epic, tk, (0.35 + 0.25 * k / 6) * taiko(0.8 if k % 2 else 1.0))
    t = tt(d); add(epic, a, 0.05 * rng.standard_normal(len(t)) * (t / d) ** 2)          # zil kabarması
epic = reverb(epic, 2.2, 0.35, 3)

# ---------------- açılış: yontma sesleri
for s0 in STROKES:
    t = tt(0.17); n = rng.standard_normal(len(t)); n = n - np.convolve(n, np.ones(3) / 3, mode='same')
    grain = 0.6 + 0.4 * np.sign(np.sin(2 * np.pi * 90 * t))
    add(fx, s0, 0.22 * n * grain * np.sin(np.pi * t / t[-1]) ** 0.7)

x = np.arange(N) / SR
gate = np.ones(N)
for a, z, _ in EPIC:
    gate[(x >= a) & (x < z)] = 0
gate = np.convolve(gate, np.ones(int(0.015 * SR)) / int(0.015 * SR), mode='same')
egate = np.convolve(1 - gate, np.ones(int(0.01 * SR)) / int(0.01 * SR), mode='same')
egate = np.maximum(egate, np.clip(1 - np.minimum.reduce([np.abs(x - z) for _, z, _ in EPIC]) / 0.12, 0, 1) * 0)  # ara sahne bitince keskin kesilir
intro = np.clip(x / 0.15, 0, 1)
fade = np.ones(N); fade[-int(0.3 * SR):] = np.linspace(1, 0.7, int(0.3 * SR))
hr = np.sqrt(np.mean((happy * gate) ** 2)) + 1e-9; er = np.sqrt(np.mean(epic[egate > 0.5] ** 2)) + 1e-9
music = (happy / hr * gate * intro * 0.12 * HAPPY + epic / er * egate * 0.30 * EPICV) * fade

raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', sys.argv[1], '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout
sfx = np.zeros(N); v = np.frombuffer(raw, np.float32).astype(float)[:N]; sfx[:len(v)] = v
srm = np.sqrt(np.mean(sfx ** 2)) + 1e-9
mix = music + sfx * (0.06 / srm) + fx * 0.9
mix = np.tanh(mix / (np.max(np.abs(mix)) + 1e-9) * 1.6) * 0.85                          # yumuşak sınırlayıcı
tmp = sys.argv[2] + '.raw.wav'
with wave.open(tmp, 'wb') as f:
    f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes((np.stack([mix, mix], 1) * 32767).astype(np.int16).tobytes())
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', tmp, '-af', 'loudnorm=I=-14:TP=-1.2:LRA=11', '-ar', str(SR), sys.argv[2]], check=True)
__import__('os').remove(tmp); print('müzik hazır:', sys.argv[2])
