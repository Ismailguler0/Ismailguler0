"""Bölüm 4 – TikTok versiyonu: altyazılar TikTok'un güvenli alanına (daha yukarı) taşındı."""
import importlib.util
_sp = importlib.util.spec_from_file_location('a4', '/home/user/esik-araclar/aura/aura4.py')
M = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(M)
MAP = {M.CY1: 1170, M.CY2: 1258, 1150: 1000, 1240: 1090, 1330: 1180}
M.CAPS[:] = [(a, b, txt, MAP.get(y, y)) for a, b, txt, y in M.CAPS]
DUR, FPS, SFX, MUSIC, CAPS, frame_at = M.DUR, M.FPS, M.SFX, M.MUSIC, M.CAPS, M.frame_at
