"""EŞİK – APARTMAN GRUBU · Bölüm 1 (sinematik). Ses: ../ses_final.wav ("Yorumlara…" cümlesi çıkarıldı, son kart ≤8 sn)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(1, '/home/user/esik-araclar/asansor/sin')
import numpy as np
from PIL import Image, ImageDraw
from common import *
import scenes_ap as S

DUR, FPS = 42.2, 30
END = S.END
LOOP = DUR + 1
SUBS = [(0.00, 0.85, "Gece 3."), (1.04, 2.04, "Apartman grubuna"), (2.04, 3.20, "bir fotoğraf düştü."),
        (3.38, 4.16, "Kapımın önünde…"), (4.16, 5.60, "…biri duruyordu."),
        (5.84, 6.68, "Gözetleme deliğinden"), (6.68, 7.30, "baktım."), (7.50, 8.45, "Koridor bomboş."),
        (8.64, 9.70, "Fotoğrafı büyüttüm."), (9.92, 10.60, "Kapıdaki adam…"), (10.60, 11.70, "…bendim."),
        (11.90, 12.70, "Aynı pijama."), (12.88, 14.10, "Elimde aynı sargı."),
        (14.34, 15.20, "Yeni mesaj geldi:"), (15.56, 16.80, "\"Neden içeri aldın onu?\""),
        (17.00, 17.62, "Ben kimseyi"), (17.62, 18.50, "içeri almadım…"),
        (18.66, 19.48, "Mesajları atan,"), (19.48, 21.10, "kapıcı Recep Efendi'ydi."),
        (21.34, 22.12, "Ama Recep Efendi…"), (22.12, 23.75, "…geçen kış öldü."),
        (23.90, 24.90, "O an mutfaktan"), (24.90, 26.20, "çaydanlığın sesi geldi."),
        (26.52, 26.90, "Biri…"), (26.90, 28.15, "…çay demliyordu."),
        (28.38, 29.20, "Telefonum titredi."), (29.20, 30.44, "Bu sefer mesaj…"), (30.44, 31.60, "…benim numaramdan:"),
        (31.76, 32.50, "\"Kapıyı aç.\""), (32.62, 34.05, "\"Mutfaktaki ben değilim.\"")]

F_T1 = font('lora/400Regular/Lora_400Regular.ttf', 128)
F_T2 = font('lora/400Regular/Lora_400Regular.ttf', 92)
F_T1B = font('lora/400Regular/Lora_400Regular.ttf', 104)
F_EP = font('poppins/500Medium/Poppins_500Medium.ttf', 34)
F_OPT = font('poppins/500Medium/Poppins_500Medium.ttf', 42)
F_WARN = font('lora/400Regular_Italic/Lora_400Regular_Italic.ttf', 40)
F_SIG = font('lora/400Regular/Lora_400Regular.ttf', 92)
CREAM = (246, 238, 226); AMBER = (232, 160, 80)
OPT_Q, OPT_A, OPT_B, WARN = 34.26, 35.74, 37.34, 39.16


def spaced(d, cx, y, txt, fnt, sp, fill):
    ws = [fnt.getlength(ch) for ch in txt]; tot = sum(ws) + sp * (len(txt) - 1); x = cx - tot / 2
    for ch, w in zip(txt, ws):
        d.text((x, y), ch, font=fnt, fill=fill, anchor='lm'); x += w + sp


def faded(c, a):
    return tuple(c) + (int(255 * max(0.0, min(1.0, a))),)


def _txt_layer(fr):
    base = Image.fromarray((np.clip(fr, 0, 1) * 255).astype(np.uint8)).convert('RGBA')
    ov = Image.new('RGBA', base.size, (0, 0, 0, 0))
    return base, ov, ImageDraw.Draw(ov)


def _merge(base, ov):
    return np.asarray(Image.alpha_composite(base, ov).convert('RGB')).astype(np.float32) / 255


def end_text(fr, t):
    u = t - END
    base, ov, d = _txt_layer(fr)
    def a(t0, dur=0.3):
        return max(0.0, min(1.0, (t - t0) / dur))
    spaced(d, 540, 400, "APARTMAN", F_T1B, 26, faded(CREAM, a(END)))
    spaced(d, 540, 520, "GRUBU", F_T2, 26, faded(CREAM, a(END)))
    d.text((540, 610), "GECE ÜÇ · BÖLÜM 1", font=F_EP, fill=faded(AMBER, a(END + 0.1)), anchor='mm')
    d.text((540, 700), "Sen olsan ne yapardın?", font=F_WARN, fill=faded(CREAM, a(OPT_Q)), anchor='mm')
    d.text((540, 785), "A — Kapıyı aç", font=F_OPT, fill=faded(CREAM, a(OPT_A)), anchor='mm')
    d.text((540, 860), "B — Mutfağa git", font=F_OPT, fill=faded(CREAM, a(OPT_B)), anchor='mm')
    d.text((540, 945), "Ama o seni bekliyor…", font=F_WARN, fill=faded(AMBER, a(WARN)), anchor='mm')
    d.text((540, 1030), "YORUMLARA YAZ · A mı, B mi?", font=F_EP, fill=faded(CREAM, a(39.6)), anchor='mm')
    d.text((540, 1090), "Bölüm 2 için takip et", font=F_EP, fill=faded(AMBER, a(40.0)), anchor='mm')
    return _merge(base, ov)


def signature(fr, t):
    sig = max(0.0, min(1.0, (t - (DUR - 2.4)) / 0.6))
    if sig <= 0:
        return fr
    y0 = 1380
    sub = fr[y0:1640].copy()
    sub *= (1 - 0.55 * sig * gauss(540, 1520 - y0, 360, 90, h=1640 - y0))[..., None]
    base, ov, d = _txt_layer(sub)
    spaced(d, 540, 1490 - y0, "EŞİK", F_SIG, 34, faded((246, 228, 196), sig))
    wl = int(164 * min(1.0, sig * 1.2))
    if wl > 1:
        d.rectangle([540 - wl // 2, 1570 - y0, 540 + wl // 2, 1575 - y0], fill=faded(AMBER, sig))
    fr[y0:1640] = _merge(base, ov)
    return fr


F_HEAD = font('poppins/700Bold/Poppins_700Bold.ttf', 54)
F_CLK = font('poppins/600SemiBold/Poppins_600SemiBold.ttf', 42)
_HEAD = None
HEAD_Y0 = 250                                     # üst güvenli bölge: başlık merkezi ≈320 (TikTok/Instagram üst çubuğunun altında)


def head_sprite():
    global _HEAD
    if _HEAD is None:
        parts = [("KAPIMDAKİ ADAM ", (246, 240, 230)), ("KİM?", (232, 160, 80))]
        f = F_HEAD
        while sum(f.getlength(p) for p, _ in parts) > 780:
            f = font('poppins/700Bold/Poppins_700Bold.ttf', f.size - 2)
        im = Image.new('RGBA', (W, 200), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        tot = sum(f.getlength(p) for p, _ in parts); x = W / 2 - tot / 2
        for p, c in parts:
            d.text((x, 70), p, font=f, fill=c + (255,), anchor='lm', stroke_width=5, stroke_fill=(8, 6, 6, 255)); x += f.getlength(p)
        _HEAD = np.asarray(im).astype(np.float32) / 255
    return _HEAD


_BIG = None
BIG_T = 3.30                                      # kanca boyunca büyük iki satır başlık (kapak cümlesi, ≥70 px)


def big_head():
    global _BIG
    if _BIG is None:
        im = Image.new('RGBA', (W, 260), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        f1 = font('poppins/700Bold/Poppins_700Bold.ttf', 84)
        while f1.getlength("KAPIMDAKİ ADAM") > 780:
            f1 = font('poppins/700Bold/Poppins_700Bold.ttf', f1.size - 2)
        f2 = font('poppins/700Bold/Poppins_700Bold.ttf', 104)
        d.text((W / 2, 70), "KAPIMDAKİ ADAM", font=f1, fill=(246, 240, 230, 255), anchor='mm', stroke_width=6, stroke_fill=(8, 6, 6, 255))
        d.text((W / 2, 170), "KİM?", font=f2, fill=(232, 160, 80, 255), anchor='mm', stroke_width=7, stroke_fill=(8, 6, 6, 255))
        _BIG = np.asarray(im).astype(np.float32) / 255
    return _BIG


def overlay_top(fr, t):
    if t < BIG_T:
        hs = big_head(); y0 = 250
        a = hs[..., 3:4]
        fr[y0:y0 + 260] = fr[y0:y0 + 260] * (1 - a) + hs[..., :3] * a
        return fr
    hs = head_sprite(); y0 = HEAD_Y0
    a = hs[..., 3:4]
    fr[y0:y0 + 200] = fr[y0:y0 + 200] * (1 - a) + hs[..., :3] * a
    im = Image.fromarray((np.clip(fr[y0 + 100:y0 + 170], 0, 1) * 255).astype(np.uint8)); d = ImageDraw.Draw(im)
    d.text((W / 2, 32), f"03:{7 + int(t) // 60:02d}:{int(t) % 60:02d}", font=F_CLK, fill=(232, 160, 80), anchor='mm', stroke_width=3, stroke_fill=(8, 6, 6))
    fr[y0 + 100:y0 + 170] = np.asarray(im).astype(np.float32) / 255
    return fr


def frame_at(t):
    fi = int(round(t * FPS))
    img = S.scene(t)
    for ft, amp in S.FLASH_T:
        if 0 <= t - ft < 0.4:
            img = img + amp * (1 - (t - ft) / 0.4) ** 2
    if t < 0.25:                                                                       # siyahtan kısa açılış
        img = img * sm(t / 0.25 + 0.35)
    if END - 0.2 <= t < END:
        img = img * (1 - sm((t - END + 0.2) / 0.2))
    fr = post(img, fi)
    if END <= t < LOOP:
        fr = end_text(fr, t)
    else:
        for a, b, txt in SUBS:
            if a <= t < b:
                al = max(0.0, min(1.0, (t - a) / 0.08 if a > 0 else 1.0, (b - t) / 0.08))
                fr = draw_sub(fr, txt, al)
        fr = overlay_top(fr, t)
    fr = signature(fr, t)
    return (np.clip(fr, 0, 1) * 255).astype(np.uint8)
