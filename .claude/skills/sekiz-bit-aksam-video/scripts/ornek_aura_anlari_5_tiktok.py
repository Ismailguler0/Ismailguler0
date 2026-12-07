"""Bölüm 5 – TikTok versiyonu: altyazılar TikTok'un güvenli alanına (daha yukarı) taşındı. STIL ortam değişkeni aura5.py'ye geçer."""
import importlib.util
_sp = importlib.util.spec_from_file_location('a5', '/home/user/esik-araclar/aura/aura5.py')
M = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(M)
MAP = {M.CY1: 1170, M.CY2: 1258}
M.CAPS[:] = [(a, b, txt, MAP.get(y, y)) for a, b, txt, y in M.CAPS]
DUR, FPS, SFX, MUSIC, CAPS, frame_at = M.DUR, M.FPS, M.SFX, M.MUSIC, M.CAPS, M.frame_at
