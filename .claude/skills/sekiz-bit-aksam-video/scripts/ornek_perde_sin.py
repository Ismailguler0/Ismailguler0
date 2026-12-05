"""EŞİK – SAKIN PERDEYİ AÇMA · Bölüm 1 (sinematik). render8.py ile: DUR, FPS, frame_at(t)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image, ImageDraw
from common import *
import scenes as S

DUR, FPS = 46.7, 30
SUBS = [(0.0, 1.82, "Gece 3'te camın tıklarsa…"), (1.84, 3.95, "…sakın perdeyi açma."),
        (4.10, 5.18, "Çünkü senin odan…"), (5.20, 6.85, "…3. katta."),
        (7.00, 8.12, "Bir çocuk sesi duyar"), (8.14, 9.98, "ama perdeyi açmaz."),
        (10.18, 10.90, "Sabah camda"), (10.92, 12.08, "küçük bir el izi vardır…"),
        (12.10, 13.96, "…camın İÇ tarafında."),
        (14.00, 15.40, "Karadeniz'de bir köyde"), (15.42, 16.46, "anlatılır ki…"),
        (16.48, 18.72, "bu ses hep aynı saatte"), (18.74, 19.50, "gelirmiş."),
        (19.60, 20.46, "O gece çocuk"), (20.48, 21.40, "tek başına uyuyordu."), (21.42, 23.15, "Kapısı kilitliydi."),
        (23.30, 24.38, "Köylüler o geceyi"), (24.40, 25.40, "hiç konuşmaz."),
        (25.44, 26.38, "Sadece bir kural"), (26.40, 27.36, "bırakırlar:"),
        (27.40, 28.74, "Tıklama gelirse"), (28.76, 30.20, "cevap verme."), (30.24, 31.50, "Işığı yakma."),
        (31.52, 32.90, "Perdeyi açma."),
        (32.94, 33.88, "Çünkü cama vuran…"), (33.90, 34.98, "…dışarı çıkmak"), (35.00, 36.20, "isteyen olabilir."),
        (36.30, 37.64, "Bu gece saat 3."), (37.66, 38.74, "Ve az önce…"), (38.76, 39.90, "…senin camın tıkladı."),
        (39.94, 41.10, "Sen açar mıydın?"), (41.14, 42.20, "Evet mi, hayır mı?")]
FLASHES = [(12.94, 0.8), (34.62, 0.9)]
END = S.END

F_T1 = font('lora/400Regular/Lora_400Regular.ttf', 128)
F_T2 = font('lora/400Regular/Lora_400Regular.ttf', 92)
F_EP = font('poppins/500Medium/Poppins_500Medium.ttf', 34)
F_OPT = font('poppins/500Medium/Poppins_500Medium.ttf', 44)
F_WARN = font('lora/400Regular_Italic/Lora_400Regular_Italic.ttf', 40)
F_SIG = font('lora/400Regular/Lora_400Regular.ttf', 92)
CREAM = (246, 238, 226); AMBER = (232, 160, 80)


def spaced(d, cx, y, txt, fnt, sp, fill):
    ws = [fnt.getlength(ch) for ch in txt]; tot = sum(ws) + sp * (len(txt) - 1); x = cx - tot / 2
    for ch, w in zip(txt, ws):
        d.text((x, y), ch, font=fnt, fill=fill, anchor='lm'); x += w + sp


def faded(c, a):
    return tuple(int(v * a) for v in c)


def end_text(fr, t):
    u = t - END
    im = Image.fromarray((fr * 255).astype(np.uint8)); d = ImageDraw.Draw(im)
    def a(t0, dur=0.35):
        return max(0.0, min(1.0, (u - t0) / dur))
    spaced(d, 540, 330, "SAKIN", F_T1, 38, faded(CREAM, a(0)))
    spaced(d, 540, 455, "PERDEYİ AÇMA", F_T2, 26, faded(CREAM, a(0)))
    d.text((540, 545), "GECE ÜÇ · BÖLÜM 1", font=F_EP, fill=faded(AMBER, a(0.15)), anchor='mm')
    d.text((540, 660), "EVET — açardım", font=F_OPT, fill=faded(CREAM, a(0.35)), anchor='mm')
    d.text((540, 740), "HAYIR — asla açmam", font=F_OPT, fill=faded(CREAM, a(0.6)), anchor='mm')
    d.text((540, 830), "Ama o… açmanı bekliyor.", font=F_WARN, fill=faded(AMBER, a(1.0)), anchor='mm')
    d.text((540, 920), "YORUMLARA YAZ · EVET mi, HAYIR mı?", font=F_EP, fill=faded(CREAM, a(1.3)), anchor='mm')
    d.text((540, 985), "Bölüm 2 için takip et", font=F_EP, fill=faded(AMBER, a(1.5)), anchor='mm')
    sig = max(0.0, min(1.0, (t - (DUR - 2.4)) / 0.6))
    if sig > 0:
        spaced(d, 540, 1490, "EŞİK", F_SIG, 34, faded((246, 228, 196), sig))
        wl = int(164 * min(1.0, sig * 1.2))
        if wl > 1:
            d.rectangle([540 - wl // 2, 1570, 540 + wl // 2, 1575], fill=faded(AMBER, sig))
    return np.asarray(im).astype(np.float32) / 255


def frame_at(t):
    fi = int(round(t * FPS))
    img = S.scene(t)
    for ft, amp in FLASHES:
        if 0 <= t - ft < 0.4:
            f = amp * (1 - (t - ft) / 0.4) ** 2
            img = img + f
    fr = post(img, fi)
    if t < 0.3:
        fr *= t / 0.3
    if t < END:
        for a, b, txt in SUBS:
            if a <= t < b:
                al = max(0.0, min(1.0, (t - a) / 0.08, (b - t) / 0.08))
                fr = draw_sub(fr, txt, al)
    else:
        fr = end_text(fr, t)
    return (np.clip(fr, 0, 1) * 255).astype(np.uint8)
