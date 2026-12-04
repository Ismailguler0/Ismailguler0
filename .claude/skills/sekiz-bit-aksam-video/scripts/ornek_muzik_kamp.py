"""Kamp memesi müziği: normal sahnelerde neşeli 8-bit kamp melodisi, siyah-beyaz bakış sahnelerinde gergin müzik.
Kullanım: muzik_kamp.py <efekt.wav> <çıktı.wav>   (kendi bestemiz, telif yok)"""
import sys, wave, subprocess, importlib.util
import numpy as np
spec = importlib.util.spec_from_file_location('m', '/home/user/esik-araclar/meme/meme_kamp_hd.py')
SR = 48000
# zaman çizelgesi (meme_kamp_hd.py ile aynı)
R1, R2, BEND, R3, DRINK, R4, LOOP, DUR = 8.3, 9.0, 9.7, 11.3, 12.3, 14.7, 16.0, 16.5
HAPPY = 1.7                                          # neşeli melodinin sesi (0.85 = eski)
TENSE = [(R1, BEND), (R3, DRINK), (R4, LOOP)]
N = int(SR * DUR); rng = np.random.default_rng(5)
happy = np.zeros(N); tense = np.zeros(N)
tt = lambda d: np.arange(int(d * SR)) / SR


def add(buf, t0, sig):
    i = int(t0 * SR)
    if 0 <= i < N:
        j = min(N, i + len(sig)); buf[i:j] += sig[:j - i]


def sq(f, t, duty=0.5):
    ph = np.cumsum(f) / SR if np.ndim(f) else f * t
    return np.where((ph % 1) < duty, 1.0, -1.0)


def tri(f, t):
    return 2 * np.abs(2 * ((f * t) % 1) - 1) - 1


def env(t, a=0.004, d=0.12, s=0.2):
    e = np.where(t < a, t / a, s + (1 - s) * np.exp(-(t - a) / d))
    return e * np.clip((t[-1] - t) / 0.02, 0, 1)


# ---------------- neşeli: Do majör, 132 bpm, zıplayan "um-pa" bas + düdük gibi melodi
BPM = 132; B = 60 / BPM; E8 = B / 2; BAR = B * 4; C4 = 261.63
st = lambda k: C4 * 2 ** (k / 12)
MEL = [[4, 7, 12, 7, 9, 7, 4, -1], [2, 7, 11, 7, 14, 11, 7, -1], [0, 4, 9, 4, 12, 9, 4, 5], [5, 9, 12, 9, 7, 5, 2, -1]]
CH = [0, 7, 9, 5]                                   # C  G  Am  F
for b in range(int(np.ceil(DUR / BAR)) + 1):
    t0 = b * BAR; root = CH[b % 4]
    for i, k in enumerate(MEL[b % 4]):
        if k < 0: continue
        t = tt(E8 * 0.9)
        vib = st(k) * (1 + 0.004 * np.sin(2 * np.pi * 6 * t))
        add(happy, t0 + i * E8, 0.09 * sq(vib, t, 0.25) * env(t, d=0.14, s=0.3))
        add(happy, t0 + i * E8, 0.05 * np.sin(2 * np.pi * vib * 2 * t) * env(t, d=0.1, s=0.2))   # düdük parıltısı
    for i in range(4):                               # um-pa bas
        k = root - 24 if i % 2 == 0 else root - 17
        t = tt(B * 0.6); add(happy, t0 + i * B, 0.22 * tri(st(k), t) * env(t, d=0.18, s=0.4))
    for i in (1, 3):                                 # akor vuruşu (ukulele gibi)
        for j, k in enumerate((0, 4, 7) if root in (0, 7, 5) else (0, 3, 7)):
            t = tt(0.22); add(happy, t0 + i * B + j * 0.012, 0.035 * sq(st(root + k), t, 0.5) * np.exp(-t / 0.06))
    for i in range(8):                               # hafif davul
        t = tt(0.025); add(happy, t0 + i * E8, 0.02 * np.diff(rng.standard_normal(len(t) + 1)) * np.exp(-t / 0.008))
    for i in (0, 2):
        t = tt(0.14); f = 120 * np.exp(-t / 0.04) + 50
        add(happy, t0 + i * B, 0.25 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.07))
    for i in (1, 3):
        t = tt(0.1); add(happy, t0 + i * B, 0.05 * rng.standard_normal(len(t)) * np.exp(-t / 0.03))

# ---------------- gergin: her siyah-beyaz sahnede alçak gürültü + titreyen keman + kalp atışı + darbe
for a, z in TENSE:
    d = z - a; t = tt(d)
    fl = 65.4 * (1 + 0.003 * np.sin(2 * np.pi * 0.7 * t))
    drone = (sq(fl, t, 0.5) * 0.5 + sq(fl * 1.059, t, 0.5) * 0.5 + np.sin(2 * np.pi * 32.7 * t))   # Do-Do# çatışması
    drone = np.convolve(drone, np.ones(60) / 60, mode='same')
    trem = 0.6 + 0.4 * np.sign(np.sin(2 * np.pi * 14 * t))
    vio = (np.sin(2 * np.pi * 659.3 * t) + np.sin(2 * np.pi * 698.5 * t)) * trem * np.clip(t / 0.25, 0, 1)   # Mi-Fa titreme
    rise = 1 + 0.6 * t / d
    sig = 0.16 * drone * rise + 0.045 * vio * rise
    sig *= np.clip(t / 0.01, 0, 1) * np.clip((d - t) / 0.04, 0, 1)
    add(tense, a, sig)
    hit = tt(0.9); f = 55 * np.exp(-hit / 0.2) + 30                        # giriş darbesi (düüüm)
    add(tense, a, 0.5 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-hit / 0.4))
    add(tense, a, 0.07 * sum(sq(65.4 * 2 ** (k / 12), hit, 0.5) for k in (0, 1, 6, 12)) / 4 * np.exp(-hit / 0.3))
    for kb in np.arange(a + 0.35, z - 0.1, 0.42):                          # kalp atışı güm-güm
        for o, g in ((0, 0.34), (0.16, 0.24)):
            h = tt(0.16); f = 70 * np.exp(-h / 0.04) + 38
            add(tense, kb + o, g * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-h / 0.07))

# neşeli müzik bakış sahnelerinde kesilir (meme kesmesi), sonra devam eder
gate = np.ones(N); x = np.arange(N) / SR
for a, z in TENSE:
    gate[(x >= a) & (x < z)] = 0
gate = np.convolve(gate, np.ones(int(0.012 * SR)) / int(0.012 * SR), mode='same')
fade = np.ones(N); fade[-int(0.5 * SR):] = np.linspace(1, 0, int(0.5 * SR))
ref = (happy * gate * 0.85 + tense) * fade                 # seviye referansı (eski karışım)
music = (happy * gate * HAPPY + tense) * fade

raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', sys.argv[1], '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout
sfx = np.zeros(N); v = np.frombuffer(raw, np.float32).astype(float)[:N]; sfx[:len(v)] = v
mr = np.sqrt(np.mean(ref ** 2)) + 1e-9; srm = np.sqrt(np.mean(sfx ** 2)) + 1e-9
mix = music * (srm / mr) * 10 ** (-4 / 20) + sfx
mix = mix / (np.max(np.abs(mix)) + 1e-9) * 0.8
tmp = sys.argv[2] + '.raw.wav'
with wave.open(tmp, 'wb') as f:
    f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes((np.stack([mix, mix], 1) * 32767).astype(np.int16).tobytes())
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', tmp, '-af', 'loudnorm=I=-14:TP=-1.2:LRA=11', '-ar', str(SR), sys.argv[2]], check=True)
__import__('os').remove(tmp); print('müzik hazır:', sys.argv[2])
