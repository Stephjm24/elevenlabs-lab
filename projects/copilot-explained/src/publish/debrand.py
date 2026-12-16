import sys, subprocess, numpy as np
src, out1080, out720, log = sys.argv[1:5]
W, H = 1920, 1080
dec = subprocess.Popen(['ffmpeg','-v','error','-i',src,'-f','rawvideo','-pix_fmt','rgb24','-'], stdout=subprocess.PIPE)
enc = subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','25','-i','-','-i',src,
    '-filter_complex','[0:v]split=2[a][b];[b]scale=1280:720:flags=lanczos[s]',
    '-map','[a]','-map','1:a','-c:v','libx264','-preset','medium','-crf','20','-pix_fmt','yuv420p','-c:a','copy','-movflags','+faststart',out1080,
    '-map','[s]','-map','1:a','-c:v','libx264','-preset','medium','-crf','24','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-movflags','+faststart',out720],
    stdin=subprocess.PIPE)
CB = (1736, 934, 1862, 1038)   # corner logo box (x0,y0,x1,y1)
EB = (1575, 30, 1830, 745)     # end-card logo + values box
n = corner = endc = skipped = 0
fs = W*H*3
while True:
    buf = dec.stdout.read(fs)
    if len(buf) < fs: break
    f = np.frombuffer(buf, np.uint8).reshape(H, W, 3).copy()
    x0,y0,x1,y1 = CB
    ring = np.concatenate([f[y0-6:y0, x0-6:x1+6].reshape(-1,3), f[y1:y1+6, x0-6:x1+6].reshape(-1,3),
                           f[y0:y1, x0-6:x0].reshape(-1,3), f[y0:y1, x1:x1+6].reshape(-1,3)])
    inner = f[y0:y1, x0:x1]
    m = np.median(ring, 0).astype(int)
    plain = ring.min() > 200 and (ring.max(0).astype(int) - ring.min(0)).max() < 8
    white = m.min() >= 248
    panel = m.min() > 225 and m[1] - m[0] >= 3 and abs(m[1] - m[2]) <= 4   # the pale grey-green panel, any fade level
    if plain and (white or panel):
        # plain background around the logo (white, or the pale panel mid-fade): fill with that colour
        if inner.min() < 232: corner += 1
        f[y0:y1, x0:x1] = np.median(ring, 0).astype(np.uint8)
    elif inner.min() < 232:
        skipped += 1
    def tealish(p):
        a = (255 - p[0]) / 255
        return a > 0.02 and abs(p[1] - (255 - 152*a)) < 14 and abs(p[2] - (255 - 91*a)) < 14, a
    def paleish(p, a):
        return abs(p[0] - (255 - 25*a)) < 8 and abs(p[1] - (255 - 17*a)) < 8 and abs(p[2] - (255 - 19*a)) < 8
    t1, a1 = tealish(f[1000,1450].astype(int)); t2, _ = tealish(f[1060,1450].astype(int))
    if t1 and t2 and paleish(f[1000,1000].astype(int), a1) and paleish(f[1060,1700].astype(int), a1):
        x0,y0,x1,y1 = EB
        f[y0:y1, x0:x1] = 255
        endc += 1
    enc.stdin.write(f.tobytes()); n += 1
enc.stdin.close(); enc.wait(); dec.wait()
open(log,'w').write(f'frames={n} corner_painted={corner} endcard_painted={endc} corner_skipped_with_content={skipped}\n')
