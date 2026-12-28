"""EŞİK – SAKIN MARTIYA SİMİT ATMA (sinematik). render8.py ile: DUR, FPS, frame_at(t)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image, ImageDraw
from common import *
import scenes as S

DUR, FPS = 45.2, 30
SUBS = [(0.00, 1.02, "Galata'ya dev"), (1.02, 2.30, "bir martı kondu."),
        (2.38, 3.48, "Hemen kaldırılmasına"), (3.48, 4.32, "karar verildi."),
        (4.34, 5.40, "Ama asıl…"), (5.42, 6.34, "korkman gereken…"), (6.36, 7.90, "…gerçek martılar."),
        (8.04, 9.34, "Vapurda simit attığın"), (9.36, 10.20, "o martılar…"), (10.22, 11.70, "…seni izliyor."),
        (11.78, 12.72, "Eski denizciler"), (12.74, 14.56, "onlara asla dokunmazdı."),
        (14.58, 15.92, "Çünkü anlatılır ki"), (15.94, 17.04, "her martı…"),
        (17.06, 18.24, "…denizde boğulan"), (18.26, 20.10, "bir denizcinin ruhuymuş."),
        (20.32, 21.44, "Bir martıyı inciten"), (21.46, 22.46, "denize açılır…"),
        (22.48, 23.46, "…ve bir daha"), (23.48, 24.56, "geri dönmezmiş."),
        (24.58, 25.66, "Ama asıl"), (25.68, 27.00, "ürkütücü olan bu değil."),
        (27.18, 27.98, "Gece yarısı,"), (28.00, 29.66, "bütün şehir uyurken…"),
        (29.68, 31.38, "İstanbul'da martılar"), (31.40, 32.70, "hâlâ bağırır."),
        (32.84, 34.10, "Kimi çağırıyorlar?"),
        (34.24, 35.14, "Bir dahaki sefere"), (35.16, 36.44, "vapurda simit atarken"), (36.46, 37.40, "iyi bak."),
        (37.54, 38.50, "Belki o martı…"), (38.52, 40.04, "…seni tanıyordur.")]
FLASHES = [(6.80, 0.7), (17.06, 0.9), (23.78, 0.9)]
END = S.END

F_T1 = font('lora/400Regular/Lora_400Regular.ttf', 128)
F_T2 = font('lora/400Regular/Lora_400Regular.ttf', 58)
F_EP = font('poppins/500Medium/Poppins_500Medium.ttf', 34)
F_Q = font('lora/400Regular_Italic/Lora_400Regular_Italic.ttf', 54)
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

    def a(t0, dur=0.3):
        return max(0.0, min(1.0, (u - t0) / dur))
    spaced(d, 540, 320, "SAKIN", F_T1, 38, faded(CREAM, a(0)))
    spaced(d, 540, 440, "MARTIYA SİMİT ATMA", F_T2, 9, faded(CREAM, a(0)))
    d.text((540, 528), "İSTANBUL EFSANELERİ", font=F_EP, fill=faded(AMBER, a(0.1)), anchor='mm')
    d.text((540, 640), "Sen yine de atar mıydın?", font=F_Q, fill=faded(CREAM, a(0.05)), anchor='mm')
    d.text((540, 740), "EVET — atardım", font=F_OPT, fill=faded(CREAM, a(41.90 - END, 0.2)), anchor='mm')
    d.text((540, 815), "HAYIR — asla atmam", font=F_OPT, fill=faded(CREAM, a(42.78 - END, 0.2)), anchor='mm')
    d.text((540, 905), "Ama o… seni tanıyor.", font=F_WARN, fill=faded(AMBER, a(43.25 - END)), anchor='mm')
    d.text((540, 990), "YORUMLARA YAZ · EVET mi, HAYIR mı?", font=F_EP, fill=faded(CREAM, a(43.5 - END)), anchor='mm')
    d.text((540, 1050), "Yeni efsane için takip et", font=F_EP, fill=faded(AMBER, a(43.7 - END)), anchor='mm')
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
            img = img + f * C(220, 230, 255)
    fr = post(img, fi)
    if t < END:
        for a, b, txt in SUBS:
            if a <= t < b:
                al = max(0.0, min(1.0, (t - a) / 0.08, (b - t) / 0.08))
                fr = draw_sub(fr, txt, al)
    else:
        fr = end_text(fr, t)
    return (np.clip(fr, 0, 1) * 255).astype(np.uint8)
