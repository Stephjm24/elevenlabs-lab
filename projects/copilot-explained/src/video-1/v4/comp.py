"""Composite Emma into v3.
Usage: comp.py intro   -> renders intro.mp4 (full-screen Emma, shrinks into the box)
       comp.py track   -> renders box.mp4 (box-sized Emma track for scenes 0-7)
       comp.py final   -> final.mp4
Avatar clips: av/intro.mp4, av/s1.mp4 ... av/s7.mp4 (any size, 16:9). Falls back to the still portrait."""
import sys, os, subprocess, numpy as np
sys.path.insert(0, '/root/work/v4/code')
from lib import *
from PIL import Image, ImageDraw
import render as R

C = '/root/work/v4/comp/'
AV = C + 'av/'
PORTRAIT = os.environ.get('PORTRAIT', '/root/work/v3/emma/e1.png')
INTRO, ILEAD = 14.5, 0.4
BX, BY, BW, BH = R.BOX
LEAD = R.LEAD
S4CUT, S4P = 32.05, 7.4


def probe_dur(p):
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p]))


def read_frames(path, w, h):
    """All frames of a clip, scaled to w x h, as uint8 arrays."""
    if not os.path.exists(path):
        im = np.asarray(Image.open(PORTRAIT).convert('RGB').resize((w, h), Image.LANCZOS))
        return [im] * 2, None
    raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', path, '-vf', f'fps={FPS},scale={w}:{h}', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'])
    a = np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3)
    return list(a), probe_dur(path)


def crop_box(fr):
    """Head-and-shoulders crop of a 16:9 frame to the box aspect."""
    h, w = fr.shape[:2]
    ch = int(h * 0.86); cw = int(ch * BW / BH)
    x0 = (w - cw) // 2
    return Image.fromarray(fr[0:ch, x0:x0 + cw]).resize((BW, BH), Image.LANCZOS)


def boomerang(frames, n, from_end=True):
    """n idle frames bounced from the quiet end of a clip."""
    k = min(len(frames), 12)
    seg = frames[-k:][::-1] + frames[-k:] if from_end else frames[:k][::-1] + frames[:k]
    if not from_end:
        seg = frames[:k] + frames[:k][::-1]
    out = []
    while len(out) < n:
        out += seg
    return out[:n]


def mask():
    m = Image.new('L', (BW, BH), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, BW - 1, BH - 1), 17, fill=255)
    return m


def read_box(path):
    """Frames already cropped to the presenter box (keeps memory small)."""
    vf = f'fps={FPS},crop=w=ih*0.86*{BW}/{BH}:h=ih*0.86:x=(iw-ow)/2:y=0,scale={BW}:{BH}:flags=lanczos'
    raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', path, '-vf', vf, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'])
    return list(np.frombuffer(raw, np.uint8).reshape(-1, BH, BW, 3))


def rest_frame(w, h, box):
    """Emma at rest: the approved portrait, framed exactly like the avatar clips."""
    im = Image.open(PORTRAIT).convert('RGB').resize((w, h), Image.LANCZOS)
    return np.asarray(im)


def hold(frames, n_lead, n_total, rest, nb=4):
    """Clip placed after n_lead frames, with Emma at rest in the silent gaps either side.
    The first and last nb frames of the clip blend to and from the rest pose."""
    fr = [f for f in frames]
    k = min(nb, len(fr) // 2)
    R_ = rest.astype(np.float32)
    for i in range(k):
        w = (i + 1) / (k + 1)
        fr[i] = (R_ * (1 - w) + fr[i].astype(np.float32) * w).astype(np.uint8)
        j = len(fr) - 1 - i
        fr[j] = (R_ * (1 - w) + fr[j].astype(np.float32) * w).astype(np.uint8)
    seg = [rest] * n_lead + fr
    if len(seg) < n_total:
        seg += [rest] * (n_total - len(seg))
    return seg[:n_total]


def track():
    """Box-sized Emma track covering scene 0 .. end of scene 7 (scene 8 has no presenter).
    In every silent gap Emma rests on the same still, so there are no loops or jumps."""
    rest = np.asarray(Image.fromarray(rest_frame(1920, 1080, True)).crop(
        ((1920 - int(1080 * 0.86 * BW / BH)) // 2, 0, (1920 + int(1080 * 0.86 * BW / BH)) // 2, int(1080 * 0.86))).resize((BW, BH), Image.LANCZOS))
    out = [rest] * int(round(R.DUR[0] * FPS))
    for k in range(1, 8):
        fr = read_box(AV + f's{k}.mp4')
        out += hold(fr, int(round(LEAD * FPS)), int(round(R.DUR[k] * FPS)), rest)
    m = mask()
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{BW}x{BH}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'qtrle', C + 'box.mov'], stdin=subprocess.PIPE)
    for f in out:
        im = Image.fromarray(f).convert('RGBA'); im.putalpha(m)
        p.stdin.write(im.tobytes())
    p.stdin.close(); p.wait()
    print('track frames', len(out), len(out) / FPS)


def intro():
    """Full-screen Emma, then she shrinks into the presenter box as the title card fades in."""
    fr, d = read_frames(AV + 'intro.mp4', W, H)
    n = int(round(INTRO * FPS)); nl = int(round(ILEAD * FPS))
    seq = hold(fr, nl, n, rest_frame(W, H, False))
    title0 = R.frame(0, 0.0).convert('RGBA')   # first settled-ish frame of the title card
    m = mask()
    shrink = 1.0
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', C + 'intro.mp4'], stdin=subprocess.PIPE)
    for i, f in enumerate(seq):
        T = i / FPS
        img = Image.fromarray(f).convert('RGBA')
        # lower third, from 0.8 s to 6 s
        la = min(ap(T, 0.8, 0.5), 1 - ap(T, 6.0, 0.5))
        if la > 0:
            L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
            d.rounded_rectangle((90, 880, 760, 1000), 20, fill=(255, 255, 255, 235))
            d.rectangle((90, 880, 100, 1000), fill=TEAL)
            d.text((130, 912), 'Emma', font=F(40, 's'), fill=INK, anchor='lm')
            d.text((130, 962), 'AI presenter  ·  a fictional, AI-generated guide', font=F(26, 'm'), fill=MUTED, anchor='lm')
            img = Image.alpha_composite(img, fade_layer(L, la))
        g = clamp((T - (INTRO - shrink)) / shrink)
        if g > 0:
            e = ease_io(g)
            # Emma's crop rectangle in full-frame coords, morphing to the box
            ch = int(H * 0.86); cw = int(ch * BW / BH); cx0 = (W - cw) // 2
            x0 = lerp(0, BX, e); y0 = lerp(0, BY, e)
            w_ = lerp(W, BW, e); h_ = lerp(H, BH, e)
            # source region morphs from full frame to the head crop
            sx0 = lerp(0, cx0, e); sw = lerp(W, cw, e); sh = lerp(H, ch, e)
            src = img.crop((int(sx0), 0, int(sx0 + sw), int(sh))).resize((max(1, int(w_)), max(1, int(h_))), Image.LANCZOS)
            base = Image.blend(Image.new('RGBA', (W, H), (255, 255, 255, 255)), title0, e)
            mm = Image.new('L', src.size, 0)
            ImageDraw.Draw(mm).rounded_rectangle((0, 0, src.size[0] - 1, src.size[1] - 1), int(17 * e), fill=255)
            base.paste(src, (int(x0), int(y0)), mm)
            img = base
        p.stdin.write(img.convert('RGB').tobytes())
    p.stdin.close(); p.wait()
    print('intro frames', len(seq))


def final():
    sc = '/root/work/v4/code/out/'
    lst = C + 'list.txt'
    open(lst, 'w').write(f"file '{C}intro.mp4'\n" + ''.join(f"file '{sc}scene{k}.mp4'\n" for k in range(9)))
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', C + 'body.mp4'], check=True)
    end7 = INTRO + sum(R.DUR[k] for k in range(8))
    # box fades in place with scene 7's fade-out
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', C + 'body.mp4', '-itsoffset', str(INTRO), '-i', C + 'box.mov', '-i', '/root/work/v4/audio/audio.wav',
                    '-filter_complex', f"[1:v]format=rgba,fade=t=out:st={end7 - 0.35}:d=0.35:alpha=1[b];[0:v][b]overlay={BX}:{BY}:eof_action=pass:enable='between(t,{INTRO},{end7})'[v]",
                    '-map', '[v]', '-map', '2:a', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest',
                    C + 'final.mp4'], check=True)
    print('final', probe_dur(C + 'final.mp4'))


if __name__ == '__main__':
    {'intro': intro, 'track': track, 'final': final}[sys.argv[1]]()
