"""Kare aralığını çizer: render_part.py <ilk_kare> <son_kare_hariç> <çıktı.mp4>"""
import sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import perde_sin as P

a, b, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
tmp = out + '.tmp.mp4'
p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920', '-r', '30', '-i', '-',
                      '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '14', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
for i in range(a, b):
    p.stdin.write(P.frame_at(i / 30).tobytes())
    if (i - a) % 100 == 0:
        print(out, i, flush=True)
p.stdin.close(); p.wait()
os.replace(tmp, out); print('bitti', out)
