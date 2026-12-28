"""Kamp memesi kapağı (izometrik ada): sivri kazığın yanında çaylı kampçı + kanca yazısı."""
import importlib.util, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
sp = importlib.util.spec_from_file_location('m', '/home/user/esik-araclar/meme/meme_kamp_iso.py')
M = importlib.util.module_from_spec(sp); sp.loader.exec_module(M)
t = M.SH + 13.5
man = dict(x=M.STK[0] + 10, y=M.STK[1] - 8, pose='stand', arm='hold', tea=True, face='happy')
img = M.world(t, man, stake_disc=False, disc_pos=(*M.DISC_FALL, 1.6, 0), cooler_glass=False)
cx, cy = M.STAKE_SCR[0] + 12, M.STAKE_SCR[1] - 24
win = M.crop(img, 3, cx, cy)
s = M.C // 3; x0 = int(min(M.C - s, max(0, cx - s // 2))); y0 = int(min(M.C - s, max(0, cy - s // 2)))
tx, ty = M.P(*M.STK, M.STK_H + 3); tx, ty = (tx - x0) * 9 + 4, (ty - y0) * 9 + 4          # sivri ucun pencere konumu
fr = np.zeros((1920, 1080, 3), np.uint8); WY = 470; fr[WY:WY + 1080] = win
im = Image.fromarray(fr); d = ImageDraw.Draw(im)
# kırmızı halka + ok (sivri uca)
px, py = tx, ty + WY
d.ellipse((px - 70, py - 70, px + 70, py + 90), outline=(255, 40, 40), width=14)
d.line((px - 260, py - 250, px - 80, py - 70), fill=(255, 40, 40), width=22)
d.polygon([(px - 62, py - 52), (px - 128, py - 82), (px - 92, py - 118)], fill=(255, 40, 40))
B = ImageFont.truetype('/home/user/esik-araclar/fontlar/node_modules/@expo-google-fonts/poppins/700Bold/Poppins_700Bold.ttf', 96)
Sm = ImageFont.truetype('/home/user/esik-araclar/fontlar/node_modules/@expo-google-fonts/poppins/700Bold/Poppins_700Bold.ttf', 58)
def center(txt, y, f, col):
    w = f.getlength(txt); d.text((540 - w / 2, y), txt, font=f, fill=col, stroke_width=6, stroke_fill=(0, 0, 0))
center("PLASTİK SANDALYEYE", 200, B, (255, 255, 255))
center("PARA VERMEDİ", 312, B, (255, 214, 60))
sk = M.N.SKULL.resize((96, 96))
w = B.getlength("PARA VERMEDİ"); im.paste(sk, (int(540 + w / 2 + 14), 326), sk)
center("Kendi kamp sandalyesini yaptı...", 1590, Sm, (255, 255, 255))
im.convert('RGB').save('/home/user/Ismailguler0/kapak_meme_kamp.jpg', quality=93)
print('kapak hazır')
