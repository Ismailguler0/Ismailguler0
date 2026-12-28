"""Bölüm 7 – yeniden yükleme kesimi (v2): ilk iki sahne aynalı, açılış yazısı farklı (Instagram kopya saymasın). Zamanlama aynı."""
import importlib.util, os
import numpy as np
_sp = importlib.util.spec_from_file_location('a7', '/home/user/esik-araclar/aura/aura7.py')
M = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(M)
_orig = M.s_hamid
def _hamid(t):
    img = _orig(t)
    return np.ascontiguousarray(img[:, ::-1]) if t < M.CATCH else img
M.s_hamid = _hamid
M.CAPS[:] = [(a, b, ("[1905]. Sultan camiden çıkıyor..." if '1905' in txt else txt), y) for a, b, txt, y in M.CAPS]
if os.environ.get('TIKTOK'):
    MAP = {M.CY1: 1170, M.CY2: 1258}
    M.CAPS[:] = [(a, b, txt, MAP.get(y, y)) for a, b, txt, y in M.CAPS]
DUR, FPS, SFX, MUSIC, CAPS, SIG_T, frame_at = M.DUR, M.FPS, M.SFX, M.MUSIC, M.CAPS, M.SIG_T, M.frame_at
