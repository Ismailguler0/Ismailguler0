"""Kamp memesi müziği (v2): normal sahnelerde mutlu ukulele + zil (glockenspiel) + ıslık + el çırpma,
siyah-beyaz bakış sahnelerinde gergin müzik, açılışta bıçak/yontma sesleri. Kendi bestemiz, telif yok.
Kullanım: muzik_kamp.py <efekt.wav> <çıktı.wav>"""
import sys, wave, subprocess
import numpy as np
SR = 48000
SH = 1.8                                                 # açılış sivriltme sahnesi (meme_kamp_hd.py ile aynı)
STROKES = [0.1 + 0.26 * i for i in range(6)]
R1, R2, BEND, R3, DRINK, R4, LOOP = [v + SH for v in (8.3, 9.0, 9.7, 11.3, 12.3, 14.7, 16.0)]
DUR = LOOP
TENSE = [(R1, BEND), (R3, DRINK), (R4, LOOP)]
HAPPY = 1.7
N = int(SR * DUR); rng = np.random.default_rng(5)
happy = np.zeros(N); tense = np.zeros(N); fx = np.zeros(N)
tt = lambda d: np.arange(int(d * SR)) / SR


def add(buf, t0, sig):
    i = int(t0 * SR)
    if 0 <= i < N:
        j = min(N, i + len(sig)); buf[i:j] += sig[:j - i]


def sq(f, t, duty=0.5):
    ph = np.cumsum(f) / SR if np.ndim(f) else f * t
    return np.where((ph % 1) < duty, 1.0, -1.0)


def pluck(f, d, bright=0.5, decay=0.996):
    """Karplus-Strong telli çalgı (ukulele/gitar teli)."""
    P = max(2, int(SR / f)); n = int(d * SR)
    y = np.zeros(n + P)
    y[:P] = rng.uniform(-1, 1, P) * np.linspace(1, 1 - bright * 0.5, P)
    y[:P] -= y[:P].mean()
    for k in range(P, n + P, P):
        prev = y[k - P:k]; nxt = np.roll(prev, -1); nxt[-1] = y[k - 1] if k - 1 >= 0 else 0
        y[k:k + P] = (decay * 0.5 * (prev + nxt))[:len(y[k:k + P])]
    y = y[P:]
    return y * np.clip((d - np.arange(n) / SR) / 0.03, 0, 1)


def glock(f, d=0.9):
    t = tt(d)
    s = np.sin(2 * np.pi * f * t) + 0.35 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t / 0.08) + 0.15 * np.sin(2 * np.pi * f * 5.4 * t) * np.exp(-t / 0.03)
    return s * np.exp(-t / 0.35) * np.clip(t / 0.002, 0, 1)


def whistle(f, d):
    t = tt(d)
    fr = f * (1 + 0.012 * np.sin(2 * np.pi * 5.8 * t) * np.clip(t / 0.12, 0, 1))
    fr = fr * (1 - 0.03 * np.exp(-t / 0.03))                                    # notaya kayarak giriş
    s = np.sin(2 * np.pi * np.cumsum(fr) / SR) + 0.02 * rng.standard_normal(len(t))
    return s * np.clip(t / 0.03, 0, 1) * np.clip((d - t) / 0.05, 0, 1)


def clap():
    t = tt(0.16); s = np.zeros(len(t))
    for o in (0, 0.008, 0.017):
        i = int(o * SR); n = rng.standard_normal(len(t) - i) * np.exp(-np.arange(len(t) - i) / SR / 0.02)
        s[i:] += n
    s = s - np.convolve(s, np.ones(6) / 6, mode='same')                         # tiz kısım
    return s


# ---------------- mutlu kamp şarkısı: Re majör, 116 bpm, hafif "swing"
BPM = 116; B = 60 / BPM; BAR = B * 4; D4 = 293.66
st = lambda k: D4 * 2 ** (k / 12)
CH = [(0, 4, 7), (7, 11, 14), (9, 12, 16), (5, 9, 12)]                         # D  A  Bm  G
CHN = [0, 7, 9, 5]
STRUM = [(0, 'D'), (1, 'D'), (1.5, 'U'), (2.5, 'U'), (3, 'D'), (3.5, 'U')]      # D - D U - U D U
# melodi (vuruş, yarım ton, uzunluk vuruş) — 2 ölçülük cümleler
MEL = [[(0, 4, .5), (.5, 7, .5), (1, 9, 1), (2, 7, .5), (2.5, 4, .5), (3, 2, 1)],
       [(0, 4, .5), (.5, 4, .5), (1, 2, .5), (1.5, 4, .5), (2, 7, 1.5), (3.5, 9, .5)],
       [(0, 11, .5), (.5, 9, .5), (1, 7, 1), (2, 9, .5), (2.5, 7, .5), (3, 4, 1)],
       [(0, 2, .5), (.5, 4, .5), (1, 7, .5), (1.5, 4, .5), (2, 2, 2)]]
nb = int(np.ceil(DUR / BAR)) + 1
for b in range(nb):
    t0 = b * BAR; ch = CH[b % 4]
    for pos, dr in STRUM:                                                      # ukulele (re-entrant akort hissi)
        notes = [ch[1], ch[0] + 12, ch[1] + 12, ch[2]] if dr == 'D' else [ch[2], ch[1] + 12, ch[0] + 12, ch[1]]
        sw = 0.04 * B if pos % 1 else 0                                         # swing
        for j, k in enumerate(notes):
            add(happy, t0 + pos * B + sw + j * 0.011, (0.11 if dr == 'D' else 0.075) * pluck(st(k), 0.5, 0.6, 0.993))
    for i in range(4):                                                         # bas (parmakla çekilen)
        k = CHN[b % 4] - 24 + (7 if i % 2 else 0)
        add(happy, t0 + i * B, 0.28 * pluck(st(k), B * 0.95, 0.2, 0.997))
    for pos, k, ln in MEL[b % 4]:                                              # zil melodisi
        add(happy, t0 + pos * B, 0.10 * glock(st(k + 12)))
        if b >= 2:                                                             # 3. ölçüden sonra ıslık da katılır
            add(happy, t0 + pos * B, 0.07 * whistle(st(k + 12), ln * B * 0.92))
    for i in (1, 3):                                                           # el çırpma
        add(happy, t0 + i * B, 0.09 * clap())
    for i in range(8):                                                         # çalkalama (shaker)
        t = tt(0.06); n = rng.standard_normal(len(t)); n = n - np.convolve(n, np.ones(4) / 4, mode='same')
        add(happy, t0 + i * B / 2 + (0.04 * B if i % 2 else 0), (0.035 if i % 2 else 0.022) * n * np.sin(np.pi * t / t[-1]))
    for i in (0, 2):                                                           # yumuşak davul
        t = tt(0.18); f = 90 * np.exp(-t / 0.04) + 48
        add(happy, t0 + i * B, 0.22 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.09))

# ---------------- gergin: siyah-beyaz sahnelerde
for a, z in TENSE:
    d = z - a; t = tt(d)
    fl = 65.4 * (1 + 0.003 * np.sin(2 * np.pi * 0.7 * t))
    drone = (sq(fl, t, 0.5) * 0.5 + sq(fl * 1.059, t, 0.5) * 0.5 + np.sin(2 * np.pi * 32.7 * t))
    drone = np.convolve(drone, np.ones(60) / 60, mode='same')
    trem = 0.6 + 0.4 * np.sign(np.sin(2 * np.pi * 14 * t))
    vio = (np.sin(2 * np.pi * 659.3 * t) + np.sin(2 * np.pi * 698.5 * t)) * trem * np.clip(t / 0.25, 0, 1)
    rise = 1 + 0.6 * t / d
    sig = (0.16 * drone + 0.045 * vio) * rise * np.clip(t / 0.01, 0, 1) * np.clip((d - t) / 0.04, 0, 1)
    add(tense, a, sig)
    hit = tt(0.9); f = 55 * np.exp(-hit / 0.2) + 30
    add(tense, a, 0.5 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-hit / 0.4))
    add(tense, a, 0.07 * sum(sq(65.4 * 2 ** (k / 12), hit, 0.5) for k in (0, 1, 6, 12)) / 4 * np.exp(-hit / 0.3))
    for kb in np.arange(a + 0.35, z - 0.1, 0.42):
        for o, g in ((0, 0.34), (0.16, 0.24)):
            h = tt(0.16); f = 70 * np.exp(-h / 0.04) + 38
            add(tense, kb + o, g * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-h / 0.07))

# ---------------- açılış: bıçakla yontma sesleri (şırt şırt)
for s0 in STROKES:
    t = tt(0.17); n = rng.standard_normal(len(t))
    n = n - np.convolve(n, np.ones(3) / 3, mode='same')
    grain = 0.6 + 0.4 * np.sign(np.sin(2 * np.pi * 90 * t))                     # tahta lifleri
    add(fx, s0, 0.22 * n * grain * np.sin(np.pi * t / t[-1]) ** 0.7)

gate = np.ones(N); x = np.arange(N) / SR
for a, z in TENSE:
    gate[(x >= a) & (x < z)] = 0
gate = np.convolve(gate, np.ones(int(0.012 * SR)) / int(0.012 * SR), mode='same')
intro = np.clip(x / 0.15, 0, 1) * (0.8 + 0.2 * np.clip((x - SH + 0.2) / 0.2, 0, 1))   # açılışta müzik biraz kısık
fade = np.ones(N); fade[-int(0.5 * SR):] = np.linspace(1, 0.6, int(0.5 * SR))
music = (happy * gate * intro * HAPPY + tense) * fade

raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', sys.argv[1], '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout
sfx = np.zeros(N); v = np.frombuffer(raw, np.float32).astype(float)[:N]; sfx[:len(v)] = v
mr = np.sqrt(np.mean((happy * gate) ** 2)) + 1e-9; srm = np.sqrt(np.mean(sfx ** 2)) + 1e-9
mix = music * (srm / mr) * 10 ** (1 / 20) + sfx + fx * (srm / 0.025)
mix = mix / (np.max(np.abs(mix)) + 1e-9) * 0.8
tmp = sys.argv[2] + '.raw.wav'
with wave.open(tmp, 'wb') as f:
    f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes((np.stack([mix, mix], 1) * 32767).astype(np.int16).tobytes())
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', tmp, '-af', 'loudnorm=I=-14:TP=-1.2:LRA=11', '-ar', str(SR), sys.argv[2]], check=True)
__import__('os').remove(tmp); print('müzik hazır:', sys.argv[2])
