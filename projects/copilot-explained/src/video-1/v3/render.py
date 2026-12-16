import sys, subprocess, numpy as np
sys.path.insert(0, '/root/work/v3/code')
from lib import *
from scenes import SCENES
DUR = {0: 4.0, 8: 6.0}
AUD = {1: 31.40, 2: 40.75, 3: 40.52, 4: 44.51 + 7.4, 5: 28.37, 6: 39.97, 7: 36.28}
for k, v in AUD.items():
    DUR[k] = v + LEAD + TAIL

SC = 0.8
CX, CY = W - int(W * SC) - 24, 22
BOX = (40, 646, 300, 330)   # x, y, w, h of the presenter video
PLACEHOLDER = False


def presenter_card(fr, a):
    x, y, w, h = BOX

    def fn(L, d, ox, oy):
        s_, m_ = shadow(w + 12, h + 12, 22)
        L.alpha_composite(s_, (ox - m_, oy - m_ + 8))
        d.rounded_rectangle((ox, oy, ox + w + 12, oy + h + 12), 22, fill=WHITE, outline=(214, 224, 234), width=2)
        if PLACEHOLDER:
            d.rounded_rectangle((ox + 6, oy + 6, ox + 6 + w, oy + 6 + h), 17, fill=(200, 208, 216))
            d.text((ox + 6 + w / 2, oy + 6 + h / 2), 'Emma', font=F(30, 's'), fill=WHITE, anchor='mm')
        pill(d, ox, oy + h + 24, 'Emma  ·  AI presenter', 20, 's', MUTED, (238, 241, 244))
    fr.layer(x - 6, y - 6, w + 12, h + 64, a, fn, pad=40)


def frame(k, T):
    fr = Fr()
    t = T - (LEAD if k in AUD else 0)
    SCENES[k](fr, t)
    im = fr.im.convert('RGB')
    if k not in (0, 8):
        sm = im.resize((int(W * SC), int(H * SC)), Image.LANCZOS)
        im = background().convert('RGB')
        im.paste(sm, (CX, CY))
        fr.im = im.convert('RGBA'); fr.d = ImageDraw.Draw(fr.im)
        cuh_logo(fr, 1.0)
        im = fr.im.convert('RGB')
    D = DUR[k]
    g = min(1, T / 0.3, (D - T) / 0.35)
    if g < 1:
        bg = background().convert('RGB')
        im = Image.blend(bg, im, max(0, g))
    if k <= 7:
        # the presenter box stays put across scene changes, and leaves with scene 7
        fr.im = im.convert('RGBA'); fr.d = ImageDraw.Draw(fr.im)
        presenter_card(fr, max(0, g) if (k == 7 and T > D / 2) else 1.0)
        im = fr.im.convert('RGB')
    return im

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'still':
        k = int(sys.argv[2])
        for ts in sys.argv[3:]:
            frame(k, float(ts) + (LEAD if k in AUD else 0)).save(f'/root/work/v3/code/stills/s{k}_{ts}.jpg', quality=85)
    else:
        k = int(sys.argv[2])
        n = int(round(DUR[k] * FPS))
        p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                              '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', f'/root/work/v3/code/out/scene{k}.mp4'], stdin=subprocess.PIPE)
        for i in range(n):
            p.stdin.write(frame(k, i / FPS).tobytes())
        p.stdin.close(); p.wait()
        print('done', k, n)
