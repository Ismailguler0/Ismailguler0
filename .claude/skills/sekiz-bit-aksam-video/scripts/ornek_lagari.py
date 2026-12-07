"""EŞİK – Lagari Hasan Çelebi (8-bit akşam + katman yığma). Kız Kulesi videosunun İstanbul silüeti, denizi ve paleti kullanılır."""
import math, sys, importlib.util
import numpy as np, cv2
sys.path.insert(0, '/home/user/Ismailguler0/.claude/skills/sekiz-bit-aksam-video/scripts')
from pix8 import signature, captions

_sp = importlib.util.spec_from_file_location('kk', '/home/user/esik-araclar/kizkulesi/kizkulesi.py')
KK = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(KK)
Vox, superell, shade_bake, draw_stack, add_outline, glow, to_screen, press_text, pal8 = (
    KK.Vox, KK.superell, KK.shade_bake, KK.draw_stack, KK.add_outline, KK.glow, KK.to_screen, KK.press_text, KK.pal8)
CW, CH, HZ, BAY, ZS, SQ = KK.CW, KK.CH, KK.HZ, KK.BAY, KK.ZS, KK.SQ

DUR, FPS, SIG_T = 43.0, 30, 40.6
IGN, LIFT = 4.28, 5.96                 # "ama roket patlamadı" / "gökyüzüne yükseldi"
B_, C_, D_, E_, F_, G_, H_ = 7.32, 10.1, 15.54, 20.68, 24.4, 30.7, 36.34
HOOK2, TEK = 15.54, 18.2
FAIL = 35.16
MUSIC = dict(bpm=86, root=174.6)
CAPS = [(0.0, 2.6, "İstanbul, [1633]", 1608), (2.62, 4.25, "Bir adam [rokete] bindi", 1608),
        (4.28, 7.2, "Ama roket [gökyüzüne] yükseldi!", 1608), (7.32, 10.0, "Anlatılır ki adı: [Lagari Hasan Çelebi]", 1608),
        (10.1, 12.2, "[50 okka] barutla havalandı", 1608), (12.2, 15.4, "Denize düştü, [yüzerek] çıktı", 1608),
        (15.54, 19.3, "Ama bunu anlatan [tek bir kişi] var", 1608), (19.46, 20.6, "O da: [Evliya Çelebi]", 1608),
        (20.68, 24.3, "Başka kaynakta [tek satır yok]", 1608), (24.4, 27.5, "Padişah [bir kese akçe] verdi", 1608),
        (27.58, 30.6, "Sonra [Kırım]'a gitti, orada öldü", 1608), (30.7, 34.5, "Bir TV programı [yeniden denedi]", 1608),
        (34.6, 36.2, "Sonuç: [başarısız]", 1608), (36.34, 40.6, "[Gerçek mi], [masal mı?] Yorumlara yaz", 1608)]
SFX = ([(0.0, 'boom'), (0.05, 'glare'), (2.62, 'blip'), (IGN, 'crash'), (IGN + 0.1, 'rumble'), (LIFT, 'whoosh'), (LIFT + 0.2, 'boom'),
        (B_, 'whoosh'), (C_, 'whoosh'), (13.14, 'crash'), (HOOK2, 'boom'), (TEK, 'bell'), (19.46, 'chime'), (E_, 'whoosh'),
        (F_, 'whoosh'), (26.2, 'sparkle'), (27.58, 'whoosh'), (G_, 'whoosh'), (FAIL, 'boom'), (FAIL + 0.05, 'crash'),
        (H_, 'whoosh'), (SIG_T + 0.05, 'chime')] + [(IGN + 0.3 + k * 0.18, 'tick') for k in range(8)])


# ---------------------------------------------------------------- modeller
def rocket_model(rider=True, gray=False):
    V = Vox(34, 34, 64); x, y, z = V.x, V.y, V.z
    c = 16.5
    RED, DRED, GOLD, WOOD = ((150, 156, 176), (110, 112, 130), (214, 206, 196), (112, 74, 46)) if gray else ((186, 70, 52), (120, 46, 40), (255, 204, 140), (112, 74, 46))
    r = np.hypot(x - c, y - c)
    V.put((r <= 4.2) & (z >= 8) & (z < 46), RED)                                         # ana gövde
    for k in range(6):                                                                    # yedi kol: 1 ana + 6 yan
        a = k * math.pi / 3; px, py = c + 7.2 * math.cos(a), c + 7.2 * math.sin(a)
        rr = np.hypot(x - px, y - py)
        V.put((rr <= 2.4) & (z >= 6) & (z < 34), RED if k % 2 else DRED)
        V.put((rr <= 2.4) & (z >= 34) & (z < 37) & (rr <= 2.4 * (1 - (z - 34) / 3)), GOLD)
    for zb in (12, 22, 32, 42):                                                           # altın bilezikler
        V.put((r <= 4.4) & (r > 3.4) & (z >= zb) & (z < zb + 1), GOLD)
    V.put((r <= 4.2 * (1 - (z - 46) / 8)) & (z >= 46) & (z < 54), GOLD)                   # sivri uç
    V.put((r <= 1.0) & (z < 8), WOOD)                                                     # yön çubuğu
    if rider:                                                                             # üstte oturan Lagari
        V.put(superell(x, y, c, c + 1, 2.6, 2.2, 2.2) & (z >= 52) & (z < 59), (36, 90, 140))
        V.put((x - c) ** 2 + (y - c - 1.5) ** 2 + (z - 60.5) ** 2 <= 3.2, (206, 166, 110))
        V.put(((x - c) / 2.6) ** 2 + ((y - c - 1.2) / 2.6) ** 2 + ((z - 62.4) / 1.6) ** 2 <= 1, (240, 232, 218))
        for s in (-1, 1):
            V.put((np.abs(x - c - s * 2.4) < 0.9) & (y > c) & (y < c + 4) & (np.abs(z - 52) < 1), (36, 90, 140))
    return shade_bake(V.S)


def platform_model():
    V = Vox(40, 40, 10); x, y, z = V.x, V.y, V.z
    V.put(superell(x, y, 19.5, 19.5, 18, 18, 4) & (z < 4), (128, 124, 136))               # taş rıhtım
    V.put(superell(x, y, 19.5, 19.5, 18, 18, 4) & (z < 4) & (((x + y).astype(int)) % 6 == 0), (86, 82, 98))
    V.put(superell(x, y, 19.5, 19.5, 9, 9, 6) & (z >= 4) & (z < 6), (164, 116, 70))        # ahşap fırlatma kürsüsü
    for px, py in ((12, 12), (27, 12), (12, 27), (27, 27)):
        V.put((np.abs(x - px) < 1) & (np.abs(y - py) < 1) & (z >= 4) & (z < 10), (112, 74, 46))
    return shade_bake(V.S)


def kosk_model():
    V = Vox(36, 28, 30); x, y, z = V.x, V.y, V.z
    V.put(superell(x, y, 17.5, 13.5, 15, 11, 6) & (z < 12), (240, 232, 218))
    edge = superell(x, y, 17.5, 13.5, 15, 11, 6) & ~superell(x, y, 17.5, 13.5, 14, 10, 6)
    V.put(edge & (z >= 5) & (z < 10) & ((x.astype(int) + y.astype(int)) % 4 < 2), (36, 90, 140))
    V.put(superell(x, y, 17.5, 13.5, 17.5, 13.5, 6) & (z >= 12) & (z < 14), (186, 70, 52))   # saçak
    V.put((x - 17.5) ** 2 + (y - 13.5) ** 2 + ((z - 14) * 1.1) ** 2 <= 64, (150, 156, 176))   # kubbe
    V.put((np.hypot(x - 17.5, y - 13.5) < 0.8) & (z >= 22) & (z < 27), (255, 204, 140))     # alem
    return shade_bake(V.S)


def book_model():
    V = Vox(40, 30, 6); x, y, z = V.x, V.y, V.z
    V.put((np.abs(x - 19.5) <= 19) & (np.abs(y - 14.5) <= 14) & (z < 2), (120, 46, 40))
    for s in (-1, 1):
        pg = (np.abs(x - (19.5 + s * 9.5)) <= 9) & (np.abs(y - 14.5) <= 12.5) & (z >= 2) & (z < 3 + (9 - np.abs(x - (19.5 + s * 9.5))) / 6)
        V.put(pg, (240, 232, 218))
        V.put(pg & (y.astype(int) % 2 == 0) & (np.abs(x - (19.5 + s * 9.5)) < 7) & (z >= 3), (70, 44, 30))
    return shade_bake(V.S)


def barrel_model():
    V = Vox(16, 16, 18); x, y, z = V.x, V.y, V.z
    r = np.hypot(x - 7.5, y - 7.5)
    b = (r <= 7 - 1.2 * np.abs(z - 8.5) / 8.5) & (z < 17)
    V.put(b, (164, 116, 70)); V.put(b & ((z.astype(int) == 3) | (z.astype(int) == 13)), (52, 48, 62))
    V.put((r <= 5.4) & (z == 16), (70, 44, 30))
    return shade_bake(V.S)


ROCKET, ROCKET0, GRAY = rocket_model(), rocket_model(False), rocket_model(False, True)
PLAT, KOSK, BOOK, BARREL = platform_model(), kosk_model(), book_model(), barrel_model()
SHORE = 60.0                                                        # rıhtım/kıyı: dünya y > SHORE kara


# ---------------------------------------------------------------- yardımcılar
def base(t, cam, K, night=False, flow=(0, 3)):
    img = np.zeros((CH, CW, 3), np.uint8)
    KK.draw_sky(img, t, night, cam[2])
    KK.draw_sea(img, cam, K, t, night, flow)
    return img


def smoke(img, X, Y, t, n=18, spread=12, up=40, col=(214, 206, 196)):
    rng = np.random.default_rng(int(t * 8))
    for k in range(n):
        a = (t * 0.9 + k / n) % 1
        px = int(X + rng.uniform(-spread, spread) * (0.4 + a)); py = int(Y + up * a)
        rr = int(2 + 5 * a)
        if 0 <= px < CW and 0 <= py < CH:
            cv2.circle(img, (px, py), rr, col if a < 0.5 else (176, 170, 172), -1)


def flame(img, X, Y, t, L=26):
    for k in range(22):
        a = k / 22
        jx = int(X + 3 * math.sin(t * 40 + k)); jy = int(Y + a * L)
        c = (255, 236, 180) if a < 0.25 else (255, 204, 140) if a < 0.5 else (226, 60, 58)
        if 0 <= jx < CW and 0 <= jy < CH:
            cv2.circle(img, (jx, jy), max(1, int(4 * (1 - a))), c, -1)
    glow(img, X, Y + 6, 30, (255, 204, 140), 0.45)


def shakev(t, t0, dur=0.4, amp=5):
    if t0 <= t < t0 + dur:
        return int(amp * (1 - (t - t0) / dur)) * (1 if int(t * 40) % 2 else -1)
    return 0


def flashc(img, col, k):
    img[:] = (img * (1 - k) + np.array(col) * k).astype(np.uint8)


def scene_launch(t):
    K = 2.4 if t < 2.62 else 2.9
    sh = shakev(t, IGN, 0.6, 5)
    rise = max(0.0, t - LIFT)
    alt = 34 * rise * rise + 40 * rise                                   # yükseklik (voksel)
    cam = (0, 2, 0.7 + t * 0.22, CW / 2 + sh, 236 + min(140, alt * K * ZS * 0.55))
    img = base(t, cam, K)
    sx_, sy_ = to_screen(0, SHORE - 30, cam, K)
    obj = np.zeros((CH, CW), bool)
    draw_stack(img, obj, PLAT, 0, 0, 0, cam, K)
    draw_stack(img, obj, KOSK, -34, -34, 0.4, cam, K * 0.9)
    draw_stack(img, obj, ROCKET, 0, 0, 0, cam, K, zoff=4 + alt)
    add_outline(img, obj)
    X, Y = to_screen(0, 0, cam, K); Yb = Y - (4 + alt) * K * ZS
    if t >= IGN:
        flame(img, X, Yb + 4, t, 26 if t < LIFT else 46)
        smoke(img, X, Y - 4, t, 22, 22, 30)
    if t < 0.25:
        flashc(img, (255, 236, 180), 0.5 * (1 - t / 0.25))
    if IGN <= t < IGN + 0.2:
        flashc(img, (255, 236, 180), 0.5)
    if t < 2.62:
        press_text(img, "1633", 90, 120, 18, (255, 236, 180))
    return img


def scene_sky(t):                                                        # gökyüzünde roket, şehir aşağıda kayboluyor
    tl = t - B_
    img = np.zeros((CH, CW, 3), np.uint8)
    stops = [(44, 38, 92), (110, 90, 160), (236, 120, 130), (252, 160, 120), (255, 204, 140)]
    for yy in range(CH):
        u = yy / CH * (len(stops) - 1); i = min(len(stops) - 2, int(u)); f = u - i
        lvl = KK.BAYER[yy % 4, np.arange(CW) % 4] < f
        img[yy] = np.where(lvl[:, None], stops[i + 1], stops[i])
    base_y = int(300 + tl * 40)                                          # uzak şehir aşağı kayar = yükseklik
    if base_y < CH + 30:
        M, lights, chim = KK.SKY_NEAR
        reg_y0 = base_y - 40
        for yy in range(40):
            Y = reg_y0 + yy
            if 0 <= Y < CH:
                row = M[yy, :CW]
                img[Y][row] = (70, 58, 128)
        if base_y < CH:
            img[max(0, base_y):] = (22, 58, 104)
    for j in range(7):                                                   # aşağı akan bulutlar
        cy = int((j * 52 + tl * 110) % 380) - 30; cx = 20 + (j * 61) % 150
        cv2.ellipse(img, (cx, cy), (28, 6), 0, 0, 360, (252, 160, 120), -1); cv2.ellipse(img, (cx + 6, cy - 2), (16, 4), 0, 0, 360, (255, 204, 140), -1)
    cam = (0, 0, tl * 0.8, CW / 2, 200)
    obj = np.zeros((CH, CW), bool)
    draw_stack(img, obj, ROCKET, 0, 0, 0, cam, 2.6, zoff=2 * math.sin(t * 9))
    add_outline(img, obj)
    X, Y = to_screen(0, 0, cam, 2.6)
    flame(img, X, Y + 2, t, 50)
    return img


def scene_barut(t):
    tl = t - C_
    if t < 12.18:                                                        # 50 okka barut
        cam = (0, 0, 0.5 + tl * 0.5, CW / 2, 230)
        img = base(t, cam, 3.0, flow=(0, 1))
        obj = np.zeros((CH, CW), bool)
        for i, (bx, by) in enumerate(((-12, 4), (10, 2), (0, -10), (-4, 14), (14, -12))):
            draw_stack(img, obj, BARREL, bx, by, i, cam, 2.4)
        add_outline(img, obj)
        n = min(50, int(tl / 1.6 * 50))
        press_text(img, f"{n} OKKA", 90, 110, 16, (255, 236, 180))
        return img
    # denize düşüş ve yüzerek kıyıya çıkış
    u = t - 12.18
    cam = (0, 30, 0.4, CW / 2, 200)
    K = 1.4
    img = base(t, cam, K)
    wx, wy = to_screen(0, SHORE, cam, K)
    img[HZ:int(min(CH, max(HZ, wy)))] = img[HZ:int(min(CH, max(HZ, wy)))]
    obj = np.zeros((CH, CW), bool)
    draw_stack(img, obj, KOSK, -30, SHORE + 20, 0.3, cam, K)
    add_outline(img, obj)
    if u < 0.96:                                                         # düşen adam
        X, Y = to_screen(10, 10, cam, K); Y = Y - (1 - u / 0.96) * 150
        cv2.ellipse(img, (int(X), int(Y)), (4, 7), 0, 0, 360, (36, 90, 140), -1); cv2.circle(img, (int(X), int(Y) - 9), 3, (206, 166, 110), -1)
        cv2.ellipse(img, (int(X), int(Y) - 12), (4, 2), 0, 0, 360, (240, 232, 218), -1)
        for k in range(3):
            cv2.line(img, (int(X) - 6 + k * 6, int(Y) - 16 - k), (int(X) - 6 + k * 6, int(Y) - 26 - k), (236, 246, 250), 1)
    else:
        X, Y = to_screen(10, 10 + (u - 0.96) * 14, cam, K)
        if u < 1.5:
            for k in range(14):
                a = k / 14 * 2 * math.pi; r = (u - 0.96) * 90
                px, py = int(X + r * math.cos(a)), int(Y + r * 0.4 * math.sin(a))
                if 0 <= px < CW and HZ <= py < CH:
                    img[py, px] = (236, 246, 250)
        if u < 1.4:
            cv2.ellipse(img, (int(X), int(Y) - 6), (6, int(18 * (1.4 - u))), 0, 0, 360, (236, 246, 250), -1)   # su sütunu
        cv2.circle(img, (int(X), int(Y)), 3, (206, 166, 110), -1); cv2.ellipse(img, (int(X), int(Y) - 3), (3, 2), 0, 0, 360, (240, 232, 218), -1)       # yüzen baş
        for k in range(4):
            px = int(X - 4 - k * 3); py = int(Y + (k % 2))
            if 0 <= px < CW:
                img[py, px] = (236, 246, 250)
    return img


def scene_tek(t):                                                        # 2. kanca: donma + TEK KAYNAK + Evliya Çelebi'nin kitabı
    tl = t - D_
    sh = shakev(t, TEK, 0.45, 6)
    if t < 19.46:
        img = scene_launch(LIFT + 0.6)                                   # uçuş anı donar
        g = img.mean(-1, keepdims=True)
        img[:] = np.clip(g * np.array([1.1, 0.9, 0.7]) * 0.75, 0, 255).astype(np.uint8)
        if HOOK2 <= t < HOOK2 + 0.25:
            flashc(img, (255, 252, 236), 0.6)
        if t >= TEK:
            img[:] = np.roll(img, sh, axis=1)
            press_text(img, "TEK KAYNAK", 90 + sh, 120, 14, (226, 60, 58))
        else:
            press_text(img, "?", 90, 120, 24, (226, 60, 58))
        return img
    cam = (0, 0, 0.3 + tl * 0.3, CW / 2, 220)
    img = np.zeros((CH, CW, 3), np.uint8); img[:] = (28, 24, 60)
    img[:] = np.clip(img + (BAY[..., None] - 0.5) * 18, 0, 255).astype(np.uint8)
    obj = np.zeros((CH, CW), bool)
    draw_stack(img, obj, BOOK, 0, 0, 0, cam, 3.2)
    add_outline(img, obj)
    glow(img, 40, 120, 50, (255, 204, 140), 0.3)
    cv2.rectangle(img, (36, 120), (42, 150), (240, 232, 218), -1); cv2.circle(img, (39, 116), 3, (255, 204, 140), -1)
    press_text(img, "SEYAHATNAME", 90, 80, 10, (255, 236, 180))
    return img


def scene_yok(t):                                                        # başka kaynakta tek satır yok
    tl = t - E_
    img = np.zeros((CH, CW, 3), np.uint8); img[:] = (28, 24, 60)
    img[:] = np.clip(img + (BAY[..., None] - 0.5) * 18, 0, 255).astype(np.uint8)
    cam = (0, 0, 0.6 + tl * 0.2, CW / 2, 230)
    obj = np.zeros((CH, CW), bool)
    for i in range(5):
        draw_stack(img, obj, BOOK, (i - 2) * 6, (i % 2) * 4, i * 0.6, cam, 1.6, zoff=i * 5)
    add_outline(img, obj)
    press_text(img, "0 SATIR", 90, 100, 18, (226, 60, 58) if int(t * 3) % 2 else (255, 236, 180))
    return img


def scene_odul(t):
    tl = t - F_
    if t < 27.58:                                                        # köşk önünde kese akçe
        cam = (0, 0, 0.8 + tl * 0.2, CW / 2, 230)
        img = base(t, cam, 2.2, flow=(0, 1))
        obj = np.zeros((CH, CW), bool)
        draw_stack(img, obj, KOSK, 0, 0, 0, cam, 2.2)
        add_outline(img, obj)
        if t > 26.0:
            X, Y = 90, 150 - int(min(1.0, (t - 26) / 0.5) * 20)
            cv2.circle(img, (X, Y), 7, (164, 116, 70), -1); cv2.circle(img, (X, Y - 7), 3, (112, 74, 46), -1)
            glow(img, X, Y, 24, (255, 204, 140), 0.4)
            for k in range(6):
                a = t * 3 + k; img[int(Y + 12 * math.sin(a)), int(X + 14 * math.cos(a))] = (255, 236, 180)
        return img
    u = t - 27.58                                                        # Kırım'a yolculuk, sonra karanlık
    cam = (0, u * 10, 0.0, CW / 2, 220)
    img = base(t, cam, 1.5, night=True, flow=(0, 0))
    X, Y = to_screen(0, u * 10, cam, 1.5)
    cv2.ellipse(img, (int(X), int(Y)), (10, 3), 0, 0, 360, (112, 74, 46), -1)
    cv2.line(img, (int(X), int(Y) - 2), (int(X), int(Y) - 18), (112, 74, 46), 1)
    cv2.fillPoly(img, [np.array([(int(X) + 1, int(Y) - 17), (int(X) + 9, int(Y) - 8), (int(X) + 1, int(Y) - 6)], np.int32)], (240, 232, 218))
    press_text(img, "KIRIM", 90, 90, 18, (255, 236, 180))
    if u > 1.9:
        k = min(1.0, (u - 1.9) / 0.8)
        img[:] = (img * (1 - 0.75 * k)).astype(np.uint8)
        glow(img, 90, 200, 30, (255, 204, 140), 0.35 * k)
    return img


def tvframe(img, t):
    cv2.rectangle(img, (6, 40), (CW - 7, 250), (14, 12, 22), 4)
    img[40:250:3] = (img[40:250:3] * 0.75).astype(np.uint8)
    if int(t * 2) % 2 == 0:
        cv2.circle(img, (CW - 22, 54), 3, (226, 60, 58), -1)


def scene_tv(t):                                                         # TV denemesi: gri kopya roket patlar
    tl = t - G_
    sh = shakev(t, FAIL, 0.5, 6)
    cam = (0, 0, 0.9 + tl * 0.15, CW / 2 + sh, 210)
    img = np.zeros((CH, CW, 3), np.uint8)
    KK.vgrad(img, [(110, 112, 130), (176, 170, 172), (214, 206, 196)]) if hasattr(KK, 'vgrad') else img.fill(150)
    img[170:] = (120, 124, 120)
    obj = np.zeros((CH, CW), bool)
    if t < FAIL + 0.1:
        draw_stack(img, obj, PLAT, 0, 0, 0, cam, 2.2)
        draw_stack(img, obj, GRAY, 0, 0, 0, cam, 2.2, zoff=4 + max(0.0, t - 34.2) * 8)
        add_outline(img, obj)
        if t > 33.9:
            X, Y = to_screen(0, 0, cam, 2.2); flame(img, X, Y - 10, t, 20)
    else:
        draw_stack(img, obj, PLAT, 0, 0, 0, cam, 2.2); add_outline(img, obj)
        u = t - FAIL
        X, Y = to_screen(0, 0, cam, 2.2)
        r = int(8 + 40 * min(1.0, u / 0.4))
        for rr, col in ((r, (120, 46, 40)), (int(r * 0.75), (226, 60, 58)), (int(r * 0.5), (255, 204, 140)), (int(r * 0.25), (255, 236, 180))):
            if u < 0.9 or col == (120, 46, 40):
                cv2.circle(img, (int(X), int(Y) - 40), max(1, rr), col, -1)
        glow(img, X, Y - 40, 70, (255, 204, 140), 0.4)
        rng = np.random.default_rng(2)
        for k in range(24):
            a = rng.uniform(0, 6.28); sp = rng.uniform(40, 110)
            px, py = int(X + math.cos(a) * sp * u), int(Y - 40 + math.sin(a) * sp * u + 60 * u * u)
            if 0 <= px < CW - 2 and 0 <= py < CH - 2:
                img[py:py + 2, px:px + 2] = (150, 156, 176)
        smoke(img, X, Y - 40, t, 20, 30, -50, (110, 112, 130))
        press_text(img, "BAŞARISIZ", 90, 72, 14, (226, 60, 58))
    tvframe(img, t)
    return img


def scene_end(t):
    tl = t - H_
    cam = (0, 2, 2.4 + tl * 0.15, CW / 2, 250)
    img = base(t, cam, 2.0)
    obj = np.zeros((CH, CW), bool)
    draw_stack(img, obj, PLAT, 0, 0, 0, cam, 2.0)
    draw_stack(img, obj, KOSK, -34, -34, 0.4, cam, 1.8)
    add_outline(img, obj)
    X, Y = 120, 60 + int(6 * math.sin(t * 2))                             # gökyüzünde uzak roket izi
    cv2.circle(img, (X, Y), 2, (255, 236, 180), -1)
    for k in range(10):
        img[min(CH - 1, Y + 3 + k * 3), X + int(2 * math.sin(k + t * 5))] = (255, 204, 140)
    glow(img, X, Y, 14, (255, 204, 140), 0.4)
    press_text(img, "?", 90, 120, 26, (255, 236, 180))
    return img


def frame_at(t):
    if t < B_:
        img = scene_launch(t)
    elif t < C_:
        img = scene_sky(t)
    elif t < D_:
        img = scene_barut(t)
    elif t < E_:
        img = scene_tek(t)
    elif t < F_:
        img = scene_yok(t)
    elif t < G_:
        img = scene_odul(t)
    elif t < H_:
        img = scene_tv(t)
    else:
        img = scene_end(t)
    img = pal8(img)
    fr = np.ascontiguousarray(cv2.resize(img, (1080, 1920), interpolation=cv2.INTER_NEAREST))
    if t > SIG_T - 0.3:
        k = min(1.0, (t - SIG_T + 0.3) / 0.6); yy = np.arange(1920)[:, None, None]
        fr[:] = (fr * (1 - 0.55 * k * np.clip((yy - 1250) / 300, 0, 1))).astype(np.uint8)
    captions(fr, t, CAPS)
    signature(fr, t, SIG_T)
    return fr
