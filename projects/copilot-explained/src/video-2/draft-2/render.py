import sys, os, subprocess
sys.path.insert(0, '/tmp/v2/code')
from lib import *
from scenes import SCENES

DUR = {0: 4.0, 10: 6.0}
AUD = {1: 29.47, 2: 19.49, 3: 28.60, 4: 22.05, 5: 35.63, 6: 36.21, 7: 24.61, 8: 23.80, 9: 20.27}
for k, v in AUD.items():
    DUR[k] = v + LEAD + TAIL

SC = 0.8
CX, CY = W - int(W * SC) - 24, 22
BOX = (40, 646, 300, 330)
STILL_IN_BOX = os.environ.get('STILL','1') == '1'   # review cut: Emma's portrait sits in the box (replaced by the lip-synced track later)
PORTRAIT = '/tmp/v2/emma-portrait.png'


@lru_cache(None)
def box_still():
    bw, bh = BOX[2], BOX[3]
    im = Image.open(PORTRAIT).convert('RGB')
    w, h = im.size
    ch = int(h * 0.86); cw = int(ch * bw / bh)
    x0 = (w - cw) // 2
    im = im.crop((x0, 0, x0 + cw, ch)).resize((bw, bh), Image.LANCZOS).convert('RGBA')
    m = Image.new('L', (bw, bh), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, bw - 1, bh - 1), 17, fill=255)
    im.putalpha(m)
    return im


def presenter_card(fr, a):
    x, y, w, h = BOX

    def fn(L, d, ox, oy):
        s_, m_ = shadow(w + 12, h + 12, 22)
        L.alpha_composite(s_, (ox - m_, oy - m_ + 8))
        d.rounded_rectangle((ox, oy, ox + w + 12, oy + h + 12), 22, fill=WHITE, outline=(214, 224, 234), width=2)
        if STILL_IN_BOX:
            L.alpha_composite(box_still(), (ox + 6, oy + 6))
        pill(d, ox, oy + h + 24, 'Emma  ·  AI presenter', 20, 's', MUTED, (238, 241, 244))
    fr.layer(x - 6, y - 6, w + 12, h + 64, a, fn, pad=40)


def frame(k, T):
    fr = Fr()
    t = T - (LEAD if k in AUD else 0)
    SCENES[k](fr, t)
    im = fr.im.convert('RGB')
    if k not in (0, 10):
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
    if k <= 9:
        fr.im = im.convert('RGBA'); fr.d = ImageDraw.Draw(fr.im)
        presenter_card(fr, max(0, g) if (k == 9 and T > D / 2) else 1.0)
        im = fr.im.convert('RGB')
    return im


if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'still':
        k = int(sys.argv[2])
        for ts in sys.argv[3:]:
            frame(k, float(ts) + (LEAD if k in AUD else 0)).save(f'/tmp/v2/code/stills/s{k}_{ts}.jpg', quality=85)
    else:
        k = int(sys.argv[2])
        n = int(round(DUR[k] * FPS))
        p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                              '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', f'/tmp/v2/code/out/scene{k}.mp4'], stdin=subprocess.PIPE)
        for i in range(n):
            p.stdin.write(frame(k, i / FPS).tobytes())
        p.stdin.close(); p.wait()
        print('done', k, n)
