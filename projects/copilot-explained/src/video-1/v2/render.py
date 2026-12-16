import sys, subprocess, numpy as np
sys.path.insert(0, '/root/work/v2')
from lib import *
from scenes import SCENES
DUR = {0: 4.0, 8: 6.0}
AUD = {1: 31.40, 2: 40.75, 3: 40.52, 4: 44.51, 5: 28.37, 6: 39.97, 7: 36.28}
for k, v in AUD.items():
    DUR[k] = v + LEAD + TAIL

def frame(k, T):
    fr = Fr()
    t = T - (LEAD if k in AUD else 0)
    SCENES[k](fr, t)
    if k not in (0, 8):
        cuh_logo(fr, 1.0)
    im = fr.im.convert('RGB')
    D = DUR[k]
    g = min(1, T / 0.3, (D - T) / 0.35)
    if g < 1:
        bg = background().convert('RGB')
        im = Image.blend(bg, im, max(0, g))
    return im

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'still':
        k = int(sys.argv[2])
        for ts in sys.argv[3:]:
            frame(k, float(ts) + (LEAD if k in AUD else 0)).save(f'/root/work/v2/stills/s{k}_{ts}.jpg', quality=85)
    else:
        k = int(sys.argv[2])
        n = int(round(DUR[k] * FPS))
        p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                              '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', f'/root/work/v2/out/scene{k}.mp4'], stdin=subprocess.PIPE)
        for i in range(n):
            p.stdin.write(frame(k, i / FPS).tobytes())
        p.stdin.close(); p.wait()
        print('done', k, n)
