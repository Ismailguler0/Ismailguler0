# Sinematik birleştirme: SVG katmanları (Playwright, şeffaf) → ışık haritası × renk, alan derinliği, kenar ışığı,
# parıltı/bokeh/ışık huzmesi → film efekti (bloom, ton eğrisi, gren, vinyet) → başlık + film bantları.
# Kullanım: python cek.py onizle cikti.jpg t1 t2 ...   |   python cek.py kapak cikti.jpg   |   python cek.py video cikti.mp4
import os, sys, math, shutil, subprocess, json
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import film as F
import sahne as S

W, H = 1080, 1920
YY, XX = F.YY, F.XX
TOP = 470                                     # başlık alanı (siyah) — altında resim
LORA = '/home/user/esik-araclar/fontlar/node_modules/@expo-google-fonts/lora/'

def w2s(sp, x, y):
    z, fx, fy = sp['cam']
    return 540 + (x - fx) * z, S.CY + (y - fy) * z

def gauss_fast(cx, cy, sx, sy):
    """Gauss ışık; yalnız etkili kutuda hesaplanır."""
    out = np.zeros((H, W), np.float32)
    x0, x1 = int(max(0, cx - 3 * sx)), int(min(W, cx + 3 * sx)); y0, y1 = int(max(0, cy - 3 * sy)), int(min(H, cy + 3 * sy))
    if x1 <= x0 or y1 <= y0: return out
    X = (XX[y0:y1, x0:x1] - cx) / sx; Y = (YY[y0:y1, x0:x1] - cy) / sy
    out[y0:y1, x0:x1] = np.exp(-X * X - Y * Y)
    return out

_LACE = None
def lace_tex():
    """Dantel perdeden düşen yumuşak gölge deseni (0.72..1): çiçek benzeri, düzensiz."""
    global _LACE
    if _LACE is None:
        n = F.noise_tex(W, H, 70, 21, 3)
        X, Y = XX / 62.0, YY / 62.0
        fl = (np.cos(X * 2 * math.pi + 1.3 * np.sin(Y * 2.1)) * np.cos(Y * 2 * math.pi + 1.1 * np.sin(X * 1.7))) * .5 + .5
        m = np.clip(fl * .55 + n * .45, 0, 1)
        m = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 5)
        m = (m - m.min()) / (m.max() - m.min())
        _LACE = (.72 + .28 * m).astype(np.float32)
    return _LACE

def light_map(sp, lace=True):
    z = sp['cam'][0]
    Lm = np.zeros((H, W, 3), np.float32) + np.array(sp['amb'], np.float32)
    for i, (x, y, sx, sy, col, k) in enumerate(sp.get('lights', [])):
        if k <= 0: continue
        cx, cy = w2s(sp, x, y)
        g = gauss_fast(cx, cy, sx * z, sy * z) * k
        if lace and i == 0 and sp.get('lace', 0) > 0:
            g = g * (1 - sp['lace'] * (1 - lace_tex()))
        Lm += g[..., None] * np.array(col, np.float32)
    return Lm

def premult_blur(rgba, s):
    a = rgba[..., 3:4]
    c = cv2.GaussianBlur(rgba[..., :3] * a, (0, 0), s); a2 = cv2.GaussianBlur(a, (0, 0), s)
    if a2.ndim == 2: a2 = a2[..., None]
    return np.concatenate([c / np.maximum(a2, 1e-4), a2], 2)

def add_disc(img, cx, cy, r, col, a):
    x0, x1 = int(max(0, cx - r - 4)), int(min(W, cx + r + 4)); y0, y1 = int(max(0, cy - r - 4)), int(min(H, cy + r + 4))
    if x1 <= x0 or y1 <= y0 or a <= 0: return
    d = np.hypot(XX[y0:y1, x0:x1] - cx, YY[y0:y1, x0:x1] - cy)
    m = np.clip((r - d) / 2.5, 0, 1) * (.75 + .25 * np.clip(d / r, 0, 1) ** 3)
    img[y0:y1, x0:x1] += m[..., None] * np.array(col, np.float32) * a

def compose(sp, pngs, fi):
    z = sp['cam'][0]
    img = np.zeros((H, W, 3), np.float32) + np.array([.02, .017, .015], np.float32)
    Lm1 = light_map(sp); Lm0 = light_map(sp, lace=False) if sp.get('lace', 0) > 0 else Lm1
    for ly, p in zip(sp['layers'], pngs):
        Lm = Lm1 if ly.get('lace', True) else Lm0
        rgba = np.asarray(Image.open(p).convert('RGBA')).astype(np.float32) / 255.0
        if ly['blur'] > 0: rgba = premult_blur(rgba, ly['blur'] * max(1, z / 1.5))
        a = rgba[..., 3:4]
        rgb = rgba[..., :3] * Lm * ly['lit']
        if ly['rim']:
            sh, col, k = ly['rim']
            al = rgba[..., 3]
            rim = np.clip(al - np.roll(al, sh, axis=1), 0, 1)
            rim = cv2.GaussianBlur(rim, (0, 0), 3) * k
            rgb = rgb + rim[..., None] * np.array(col, np.float32)
        img = img * (1 - a) + rgb * a
    for (x, y, sx, sy, col, k) in sp.get('glows', []):
        cx, cy = w2s(sp, x, y)
        img += gauss_fast(cx, cy, sx * z, sy * z)[..., None] * np.array(col, np.float32) * k
    for (x, y, r, col, a) in sp.get('bokeh', []):
        cx, cy = w2s(sp, x, y); add_disc(img, cx, cy, r * z, col, a)
    if sp.get('beam'):
        bx0, by0, bx1, by1, bw = sp['beam']
        p0 = np.array(w2s(sp, bx0, by0)); p1 = np.array(w2s(sp, bx1, by1)); v = p1 - p0; Lv = np.hypot(*v)
        tt = np.clip(((XX - p0[0]) * v[0] + (YY - p0[1]) * v[1]) / (Lv * Lv), 0, 1)
        dx = XX - (p0[0] + tt * v[0]); dy = YY - (p0[1] + tt * v[1])
        wid = bw * z * (.55 + .45 * tt)
        beam = np.exp(-(dx * dx + dy * dy) / (wid * wid)) * (.35 + .65 * tt)
        img += beam[..., None] * np.array(S.DAY, np.float32) * .11
        m = sp['motes']; rng = np.random.default_rng(5)
        for i in range(m['n']):
            ph = rng.random(); sp_ = .03 + .05 * rng.random()
            mx = m['x0'] + (m['x1'] - m['x0']) * rng.random() + 14 * math.sin(sp['t'] * 1.3 + i)
            my = m['y0'] + (m['y1'] - m['y0']) * ((ph + sp['t'] * sp_) % 1)
            cx, cy = w2s(sp, mx, my)
            if 0 <= int(cy) < H and 0 <= int(cx) < W:
                k = float(beam[int(cy), int(cx)]) * (.6 + .4 * math.sin(sp['t'] * 5 + i * 2.3))
                if k > .05:
                    img += gauss_fast(cx, cy, 2.6 + (i % 3), 2.6 + (i % 3))[..., None] * np.array([1, .95, .85], np.float32) * k * 1.4
    for (x, y, r, k) in sp.get('glints', []):
        if k <= 0: continue
        cx, cy = w2s(sp, x, y); rr = r * max(1.0, z * .7)
        img += gauss_fast(cx, cy, rr, rr)[..., None] * np.array([1.0, .93, .8], np.float32) * k * 1.6
        img += gauss_fast(cx, cy, rr * 3.5, rr * .5)[..., None] * np.array([1.0, .9, .75], np.float32) * k * .35   # yatay ışık çizgisi
    if sp.get('grade') == 'gecmis':     # geçmiş: biraz daha sıcak ve soluk (anı)
        lum = (img * F.LUMW).sum(2, keepdims=True)
        img = (lum + (img - lum) * .86) * np.array([1.05, .99, .88], np.float32)
    out = F.post(img, fi)
    out[:TOP] = 0
    out[H - F.BARS:] = 0
    return out


# ================================================================== KARAGÖZ PERDESİ
VIG_KG = np.clip(1 - 0.62 * (((XX - W / 2) / (W / 2)) ** 2 * 0.6 + ((YY - 1136) / 700) ** 2 * 0.4), 0.18, 1)[..., None].astype(np.float32)

def perde_img(sp):
    c0, c1, hx, hy, R = sp['perde']; z, fx, fy = sp['cam']; t = sp['t']
    cx, cy = w2s(sp, hx, hy); Rs = R * z
    cx += 7 * math.sin(t * 3.1); cy += 5 * math.sin(t * 2.3)                     # kandil alevi oynar
    fl = 1 + .035 * math.sin(t * 11.3) + .02 * math.sin(t * 23.9 + 1) + .012 * math.sin(t * 41.0)
    d2 = ((XX - cx) ** 2 + (YY - cy) ** 2) / (Rs * Rs)
    g = np.exp(-np.power(d2, .85))[..., None]
    p = (np.array(c1, np.float32) + (np.array(c0, np.float32) - np.array(c1, np.float32)) * g) * fl
    wx = fx + (XX - 540) / z; wy = fy + (YY - S.CY) / z                          # bez dokusu (dünya koordinatında)
    weave = 1 - .045 * (np.sin(wx * (2 * math.pi / 6.5)) ** 8 + np.sin(wy * (2 * math.pi / 6.5)) ** 8)
    weave *= 1 - .03 * (np.sin(wx * .021 + np.sin(wy * .013) * 3) * .5 + .5)
    return p * weave[..., None], wx, wy

def leather(wx, wy):
    m = .5 + .25 * np.sin(wx * .11 + np.sin(wy * .07) * 2) + .25 * np.sin(wy * .13 + np.sin(wx * .05) * 2)
    v = .5 + .5 * np.sin(wx * .9 + np.sin(wy * .05) * 6) * np.sin(wy * .35 + wx * .02)        # ince deri lifleri
    return (.80 + .14 * m + .06 * v)[..., None].astype(np.float32)

def compose_kg(sp, pngs, fi):
    P, wx, wy = perde_img(sp)
    lt = leather(wx, wy)
    img = P.copy()
    for ly, p in zip(sp['layers'], pngs):
        rgba = np.asarray(Image.open(p).convert('RGBA')).astype(np.float32) / 255.0
        if ly['blur'] > 0: rgba = premult_blur(rgba, ly['blur'] * max(1, sp['cam'][0] / 1.5))
        a = rgba[..., 3:4] * ly.get('fade', 1.0)
        rgb = rgba[..., :3]
        lum = (rgb * F.LUMW).sum(2, keepdims=True)
        T = np.clip(lum + (rgb - lum) * 1.45, 0, 1) ** .78                       # boyalı deri: ışık renkli cam gibi geçer
        T = T * np.where(lum > .93, 1.0, lt)                                      # delikler (beyaz) tam ışık, deri benekli
        if ly.get('mode') == 'mul':
            img = img * ((1 - a) + a * (.25 + .75 * T))
        else:
            img = img * (1 - a) + P * T * a
    for (x, y, r, k) in sp.get('glints', []):
        if k <= 0: continue
        cx, cy = w2s(sp, x, y); rr = r * max(1.0, sp['cam'][0] * .7)
        img += gauss_fast(cx, cy, rr, rr)[..., None] * np.array([1.0, .93, .8], np.float32) * k * .8
    # bloom + ton + sıcak renk + vinyet + gren
    x = np.maximum(img, 0)
    q = cv2.resize(x, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
    br = np.clip(q - .72, 0, None)
    b = cv2.GaussianBlur(br, (0, 0), 3) * .5 + cv2.GaussianBlur(br, (0, 0), 9) * .7
    x = x + cv2.resize(b, (W, H), interpolation=cv2.INTER_LINEAR) * np.array([1.0, .8, .55], np.float32)
    x = (1 - np.exp(-1.25 * x)) / (1 - math.exp(-1.25 * 1.3))
    x = np.clip(x * np.array([1.03, 1.0, .95], np.float32), 0, 1)
    x = x * .85 + (x * x * (3 - 2 * x)) * .15
    x = x * VIG_KG + F.GRAIN[fi % 8] * .7
    x = np.clip(x, 0, 1)
    x[:TOP] = 0; x[H - F.BARS:] = 0
    return x

# ------------------------------------------------------------------ başlık + imza (efektten sonra: net, grensiz)
def spaced(draw, cx, y, txt, fnt, fill, sp):
    ws = [fnt.getlength(c) for c in txt]; tot = sum(ws) + sp * (len(txt) - 1)
    x = cx - tot / 2
    for c, w in zip(txt, ws):
        draw.text((x, y), c, font=fnt, fill=fill, anchor='lm'); x += w + sp
    return tot

_HEAD = None
def head_layer():
    global _HEAD
    if _HEAD is None:
        im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        f1 = ImageFont.truetype(LORA + '400Regular/Lora_400Regular.ttf', 46)
        f2 = ImageFont.truetype(LORA + '500Medium/Lora_500Medium.ttf', 68)
        spaced(d, 540, 314, 'ANNEMİN', f1, (246, 228, 196, 235), 16)
        w2 = spaced(d, 540, 386, 'MİSAFİR BARDAKLARI', f2, (246, 228, 196, 255), 2)
        assert w2 <= 780, w2
        d.rectangle([540 - 60, 444, 540 + 60, 448], fill=(232, 160, 80, 255))
        f3 = ImageFont.truetype(LORA + '400Regular/Lora_400Regular.ttf', 32)
        spaced(d, 540, 1861, 'EŞİK', f3, (246, 228, 196, 150), 14)
        _HEAD = np.asarray(im).astype(np.float32) / 255.0
    return _HEAD

def finish(out):
    hd = head_layer(); a = hd[..., 3:4]
    out = out * (1 - a) + hd[..., :3] * a
    return (np.clip(out, 0, 1) * 255 + .5).astype(np.uint8)

# ------------------------------------------------------------------ çizim
def render(times, fis, sink, tmp=os.path.join(HERE, '_tmp'), chunk=24):
    for c0 in range(0, len(times), chunk):
        ts = times[c0:c0 + chunk]; fs = fis[c0:c0 + chunk]
        shutil.rmtree(tmp, ignore_errors=True); os.makedirs(tmp + '/svg')
        specs = [S.frame_spec(t) for t in ts]
        for i, sp in enumerate(specs):
            for j, ly in enumerate(sp['layers']):
                open(f'{tmp}/svg/f{i:03d}_{j}.svg', 'w').write(ly['svg'])
        subprocess.run(['node', os.path.join(HERE, 'katman.js'), tmp + '/svg', tmp + '/png'], check=True)
        for i, (sp, fi) in enumerate(zip(specs, fs)):
            pngs = [f'{tmp}/png/f{i:03d}_{j}.png' for j in range(len(sp['layers']))]
            sink(finish((compose_kg if S.KG else compose)(sp, pngs, fi)))
    shutil.rmtree(tmp, ignore_errors=True)

if __name__ == '__main__':
    mode, outp = sys.argv[1], sys.argv[2]
    if mode == 'onizle':
        ts = [float(x) for x in sys.argv[3:]]; frames = []
        render(ts, [int(t * 30) for t in ts], frames.append)
        c = 5; r = (len(frames) + c - 1) // c
        sh = Image.new('RGB', (218 * c + 2, 386 * r + 2), '#444')
        for i, (fr, t) in enumerate(zip(frames, ts)):
            im = Image.fromarray(fr).resize((216, 384), Image.LANCZOS); d = ImageDraw.Draw(im)
            d.rectangle((0, 0, 64, 22), fill='#000'); d.text((5, 5), f'{t:.2f} sn', fill='#fff')
            sh.paste(im, (2 + (i % c) * 218, 2 + (i // c) * 386))
        sh.save(outp, quality=88)
        if len(sys.argv) > 3 and os.environ.get('TEK'):
            for fr, t in zip(frames, ts): Image.fromarray(fr).save(outp.replace('.jpg', f'_{t:.2f}.jpg'), quality=90)
    elif mode == 'kapak':
        S.COVER = True; frames = []
        render([0.0], [0], frames.append)
        Image.fromarray(frames[0]).save(outp, quality=93)
    elif mode == 'video':
        n = int(S.DUR * S.FPS)
        a, b = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (0, n)
        tmpo = outp + '.yarim.mp4'
        p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '30', '-i', '-',
                              '-c:v', 'libx264', '-preset', 'slow', '-crf', '16', '-pix_fmt', 'yuv420p', tmpo], stdin=subprocess.PIPE)
        render([i / 30 for i in range(a, b)], list(range(a, b)), lambda fr: p.stdin.write(fr.tobytes()),
               tmp=os.path.join(HERE, f'_tmp{a}'))
        p.stdin.close(); p.wait(); os.replace(tmpo, outp)
