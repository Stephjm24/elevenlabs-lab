import math
from functools import lru_cache
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1920, 1080
FPS = 25
LEAD, TAIL = 0.35, 0.8

BG = (255, 255, 255); INK = (27, 36, 49); MUTED = (112, 121, 136); LINE = (214, 220, 226)
WHITE = (255, 255, 255); TEAL = (0, 103, 164); TEAL_L = (222, 236, 247)
BLUE = (0, 48, 135); BLUE_L = (226, 231, 243); AMBER = (184, 104, 8); AMBER_L = (252, 235, 198)
GREEN = (22, 128, 61); GREEN_L = (214, 240, 222); RED = (178, 58, 48); RED_L = (248, 224, 220)
PAPER = (246, 248, 250)

FD = '/usr/share/fonts/opentype/inter/'
WEIGHTS = {'r': 'Inter-Regular', 'm': 'Inter-Medium', 's': 'Inter-SemiBold', 'b': 'Inter-Bold',
           'dm': 'InterDisplay-Medium', 'ds': 'InterDisplay-SemiBold', 'db': 'InterDisplay-Bold', 'i': 'Inter-Italic'}


@lru_cache(None)
def F(size, w='r'):
    return ImageFont.truetype(FD + WEIGHTS[w] + '.otf', size)


def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def ease(x):
    x = clamp(x)
    return 1 - (1 - x) ** 3


def ease_io(x):
    x = clamp(x)
    return 3 * x * x - 2 * x * x * x


def ap(t, t0, d=0.5):
    return ease((t - t0) / d)


def fo(t, t1, d=0.4):
    return 1 - ease_io((t - t1) / d)


def vis(t, t0, t1=1e9, d=0.5, d2=0.4):
    return ap(t, t0, d) * fo(t, t1, d2)


def lerp(a, b, p):
    return a + (b - a) * p


def mix(c1, c2, p):
    return tuple(int(lerp(a, b, p)) for a, b in zip(c1, c2))


def tw(text, font):
    return font.getlength(text)


def wrap(text, font, maxw):
    words, lines, cur = text.split(' '), [], ''
    for w_ in words:
        cand = (cur + ' ' + w_).strip()
        if tw(cand, font) <= maxw or not cur:
            cur = cand
        else:
            lines.append(cur); cur = w_
    if cur:
        lines.append(cur)
    return lines


@lru_cache(None)
def _bg():
    im = Image.new('RGBA', (W, H), BG + (255,))
    return im


def background():
    return _bg().copy()


@lru_cache(None)
def shadow(w, h, r, strength=30, blur=14):
    m = blur * 3
    s = Image.new('L', ((w + 2 * m) // 4, (h + 2 * m) // 4), 0)
    ImageDraw.Draw(s).rounded_rectangle((m // 4, m // 4, (m + w) // 4, (m + h) // 4), r // 4, fill=strength)
    s = s.filter(ImageFilter.GaussianBlur(blur / 4)).resize((w + 2 * m, h + 2 * m), Image.BILINEAR)
    im = Image.new('RGBA', s.size, (20, 28, 40, 0))
    im.putalpha(s)
    return im, m


def composite(base, L, x, y):
    x, y = int(round(x)), int(round(y))
    sx, sy = max(0, -x), max(0, -y)
    if sx >= L.width or sy >= L.height:
        return
    if sx or sy:
        L = L.crop((sx, sy, L.width, L.height)); x += sx; y += sy
    if x >= W or y >= H:
        return
    if x + L.width > W or y + L.height > H:
        L = L.crop((0, 0, min(L.width, W - x), min(L.height, H - y)))
    base.alpha_composite(L, (x, y))


def fade_layer(L, a):
    if a >= 0.999:
        return L
    arr = np.asarray(L).copy()
    arr[..., 3] = (arr[..., 3].astype(np.uint16) * int(a * 256) >> 8).astype(np.uint8)
    return Image.fromarray(arr, 'RGBA')


class Fr:
    def __init__(self):
        self.im = background()
        self.d = ImageDraw.Draw(self.im)

    def layer(self, x, y, w, h, a, fn, pad=60):
        """Draw fn(d, ox, oy) into a temp layer at (x,y) with alpha a."""
        if a <= 0.004:
            return
        w, h = int(w), int(h)
        L = Image.new('RGBA', (w + 2 * pad, h + 2 * pad), (0, 0, 0, 0))
        d = ImageDraw.Draw(L)
        fn(L, d, pad, pad)
        composite(self.im, fade_layer(L, a), x - pad, y - pad)

    def card(self, x, y, w, h, a=1.0, dy=None, fill=WHITE, r=22, border=None, shadow_on=True, content=None, bw=2):
        if a <= 0.004:
            return
        if dy is None:
            dy = (1 - a) * 26
        w, h = int(w), int(h)

        def fn(L, d, ox, oy):
            if shadow_on:
                s, m = shadow(w, h, r)
                L.alpha_composite(s, (ox - m, oy - m + 8))
            ob = border if border else ((226, 231, 236) if fill == WHITE else None)
            d.rounded_rectangle((ox, oy, ox + w, oy + h), r, fill=fill, outline=ob, width=bw if border else (2 if ob else 0))
            if content:
                content(d, ox, oy, L)
        self.layer(x, y + dy, w, h, a, fn)

    def text(self, x, y, s, size=32, w='r', fill=INK, a=1.0, anchor='la', dy=None):
        if a <= 0.004:
            return
        if dy is None:
            dy = (1 - a) * 18
        f = F(size, w)
        bb = self.d.textbbox((0, 0), s, font=f, anchor=anchor)
        bw, bh = bb[2] - bb[0], bb[3] - bb[1]

        def fn(L, d, ox, oy):
            d.text((ox - bb[0], oy - bb[1]), s, font=f, fill=fill, anchor=anchor)
        self.layer(x + bb[0], y + bb[1] + dy, bw + 4, bh + 4, a, fn, pad=10)


# ---------- icon primitives drawn on an ImageDraw at (cx, cy) ----------
def ic_mail(d, cx, cy, s, col):
    w, h = s, s * 0.7
    d.rounded_rectangle((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), 4, outline=col, width=3)
    d.line((cx - w / 2 + 3, cy - h / 2 + 3, cx, cy + 2, cx + w / 2 - 3, cy - h / 2 + 3), fill=col, width=3, joint='curve')


def ic_chat(d, cx, cy, s, col):
    w, h = s, s * 0.72
    d.rounded_rectangle((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2 - 4), 8, outline=col, width=3)
    d.polygon([(cx - w / 4, cy + h / 2 - 6), (cx - w / 4, cy + h / 2 + 8), (cx - w / 8 + 4, cy + h / 2 - 6)], fill=col)


def ic_doc(d, cx, cy, s, col):
    w, h = s * 0.76, s
    x0, y0 = cx - w / 2, cy - h / 2
    d.polygon([(x0, y0), (x0 + w - 10, y0), (x0 + w, y0 + 10), (x0 + w, y0 + h), (x0, y0 + h)], outline=col, width=3)
    for i in range(3):
        yy = y0 + h * (0.35 + i * 0.2)
        d.line((x0 + 7, yy, x0 + w - 7, yy), fill=col, width=3)


def ic_cal(d, cx, cy, s, col):
    w = s
    d.rounded_rectangle((cx - w / 2, cy - w / 2 + 4, cx + w / 2, cy + w / 2), 5, outline=col, width=3)
    d.line((cx - w / 2, cy - w / 2 + 14, cx + w / 2, cy - w / 2 + 14), fill=col, width=3)
    d.line((cx - w / 4, cy - w / 2, cx - w / 4, cy - w / 2 + 8), fill=col, width=3)
    d.line((cx + w / 4, cy - w / 2, cx + w / 4, cy - w / 2 + 8), fill=col, width=3)


def ic_person(d, cx, cy, s, col, fillc=None):
    r = s * 0.22
    d.ellipse((cx - r, cy - s / 2, cx + r, cy - s / 2 + 2 * r), fill=fillc or col)
    d.pieslice((cx - s * 0.42, cy - s * 0.02, cx + s * 0.42, cy + s * 0.8), 180, 360, fill=fillc or col)


def ic_check(d, cx, cy, s, col, width=5):
    d.line((cx - s * 0.32, cy + 0.02 * s, cx - s * 0.08, cy + s * 0.26, cx + s * 0.36, cy - s * 0.26), fill=col, width=width, joint='curve')


def ic_lock(d, cx, cy, s, col):
    d.rounded_rectangle((cx - s * 0.36, cy - s * 0.05, cx + s * 0.36, cy + s * 0.45), 4, fill=col)
    d.arc((cx - s * 0.24, cy - s * 0.42, cx + s * 0.24, cy + s * 0.1), 180, 360, fill=col, width=4)


def ic_shield(d, cx, cy, s, col):
    pts = [(cx, cy - s / 2), (cx + s * 0.42, cy - s * 0.32), (cx + s * 0.36, cy + s * 0.15), (cx, cy + s / 2), (cx - s * 0.36, cy + s * 0.15), (cx - s * 0.42, cy - s * 0.32)]
    d.polygon(pts, fill=col)


def ic_spark(d, cx, cy, s, col):
    r, r2 = s / 2, s * 0.13
    pts = []
    for i in range(8):
        ang = math.pi / 4 * i - math.pi / 2
        rr = r if i % 2 == 0 else r2
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    d.polygon(pts, fill=col)


def ic_flag(d, cx, cy, s, col):
    d.line((cx - s * 0.3, cy - s / 2, cx - s * 0.3, cy + s / 2), fill=col, width=3)
    d.polygon([(cx - s * 0.3, cy - s / 2), (cx + s * 0.35, cy - s * 0.3), (cx - s * 0.3, cy - s * 0.08)], fill=col)


def ic_list(d, cx, cy, s, col):
    for i in range(3):
        yy = cy - s * 0.3 + i * s * 0.3
        d.ellipse((cx - s / 2, yy - 3, cx - s / 2 + 6, yy + 3), fill=col)
        d.line((cx - s / 2 + 12, yy, cx + s / 2, yy), fill=col, width=3)


ICONS = dict(mail=ic_mail, chat=ic_chat, doc=ic_doc, cal=ic_cal, person=ic_person, check=ic_check,
             lock=ic_lock, shield=ic_shield, spark=ic_spark, flag=ic_flag, list=ic_list)


def badge(d, cx, cy, r, fill, icon=None, icol=WHITE, isz=None):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=fill)
    if icon:
        ICONS[icon](d, cx, cy, isz or r * 1.0, icol)


def pill(d, x, y, text, size=24, w='s', fg=INK, bg=TEAL_L, padx=16, pady=8, anchor='l'):
    f = F(size, w)
    tw_ = tw(text, f)
    hh = size + pady * 2
    if anchor == 'c':
        x = x - (tw_ + 2 * padx) / 2
    d.rounded_rectangle((x, y, x + tw_ + 2 * padx, y + hh), hh / 2, fill=bg)
    d.text((x + padx, y + hh / 2), text, font=f, fill=fg, anchor='lm')
    return tw_ + 2 * padx


def pill_w(text, size=24, w='s', padx=16):
    return tw(text, F(size, w)) + 2 * padx


def line_prog(d, pts, p, col, width=4):
    """Draw a polyline up to fraction p of its length."""
    if p <= 0:
        return None
    segs = [(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]
    lens = [math.dist(a, b) for a, b in segs]
    total = sum(lens); target = total * clamp(p); acc = 0
    end = pts[0]
    for (a, b), L in zip(segs, lens):
        if acc + L >= target:
            q = (target - acc) / L if L else 1
            end = (lerp(a[0], b[0], q), lerp(a[1], b[1], q))
            d.line((a, end), fill=col, width=width)
            break
        d.line((a, b), fill=col, width=width); acc += L
        end = b
    return end


def arrowhead(d, a, b, col, size=14):
    ang = math.atan2(b[1] - a[1], b[0] - a[0])
    p1 = (b[0] - size * math.cos(ang - 0.45), b[1] - size * math.sin(ang - 0.45))
    p2 = (b[0] - size * math.cos(ang + 0.45), b[1] - size * math.sin(ang + 0.45))
    d.polygon([b, p1, p2], fill=col)


def dashed(d, a, b, col, width=3, dash=14, gap=10, p=1.0):
    L = math.dist(a, b)
    if L == 0:
        return
    n = L * clamp(p)
    s = 0
    while s < n:
        e = min(s + dash, n)
        q0, q1 = s / L, e / L
        d.line(((lerp(a[0], b[0], q0), lerp(a[1], b[1], q0)), (lerp(a[0], b[0], q1), lerp(a[1], b[1], q1))), fill=col, width=width)
        s += dash + gap


def dashed_rect(d, box, col, width=3, r=0, dash=16, gap=10):
    x0, y0, x1, y1 = box
    for a, b in [((x0 + r, y0), (x1 - r, y0)), ((x1, y0 + r), (x1, y1 - r)), ((x1 - r, y1), (x0 + r, y1)), ((x0, y1 - r), (x0, y0 + r))]:
        dashed(d, a, b, col, width, dash, gap)
    if r:
        for (cx, cy, s0) in [(x0 + r, y0 + r, 180), (x1 - r, y0 + r, 270), (x1 - r, y1 - r, 0), (x0 + r, y1 - r, 90)]:
            for k in range(0, 90, 30):
                d.arc((cx - r, cy - r, cx + r, cy + r), s0 + k, s0 + k + 18, fill=col, width=width)


def layout_rich(segs, font, maxw, line_h):
    """segs: list of (text, tag). Returns list of (word, x, y, tag) and total height."""
    out, x, y = [], 0, 0
    space = tw(' ', font)
    for text, tag in segs:
        for wd in text.split(' '):
            if not wd:
                continue
            ww = tw(wd, font)
            if x > 0 and x + ww > maxw:
                x, y = 0, y + line_h
            out.append((wd, x, y, tag, ww))
            x += ww + space
    return out, y + line_h


def draw_rich(d, ox, oy, laid, font, fill, nchars=None, hl=None, line_h=40, cursor=False):
    """hl: dict tag -> (color, alpha 0..1). nchars: typing progress (characters)."""
    count = 0
    last = None
    for k, (wd, x, y, tag, ww) in enumerate(laid):
        if hl and tag in hl and hl[tag][1] > 0.01:
            col, a = hl[tag]
            c = mix(WHITE, col, a)
            x1 = x + ww + 5
            if k + 1 < len(laid) and laid[k + 1][3] == tag and laid[k + 1][2] == y:
                x1 = laid[k + 1][1]
            d.rectangle((ox + x - 5, oy + y - 3, ox + x1, oy + y + line_h - 9), fill=c)
    for wd, x, y, tag, ww in laid:
        if nchars is not None:
            if count >= nchars:
                break
            show = wd[:max(0, int(nchars - count))]
            count += len(wd) + 1
        else:
            show = wd
        d.text((ox + x, oy + y), show, font=font, fill=fill)
        last = (ox + x + tw(show, font), oy + y)
    if cursor and last:
        d.line((last[0] + 4, last[1] + 2, last[0] + 4, last[1] + line_h - 12), fill=TEAL, width=3)


def chars_of(laid):
    return sum(len(w[0]) + 1 for w in laid)


SECTIONS = ['Map it', 'Write it', 'Build it', 'Test it']


def header(fr, t, label, active, a=1.0):
    """Top strip: scene label chip on left, 3-question tracker on right."""
    if a <= 0:
        return

    def fn(L, d, ox, oy):
        pill(d, ox, oy, label, size=22, w='s', fg=TEAL, bg=TEAL_L)
        x = ox + W - 160 - sum(pill_w(f'{i+1}  {s}', 20, 'm') + 12 for i, s in enumerate(SECTIONS))
        for i, s in enumerate(SECTIONS):
            on = (i + 1) == active
            ww = pill(d, x, oy + 2, f'{i+1}  {s}', size=20, w='s' if on else 'm',
                      fg=WHITE if on else MUTED, bg=TEAL if on else (236, 240, 244))
            x += ww + 12
    fr.layer(80, 46, W - 160, 50, a, fn, pad=10)


ICON_DIR = '/tmp/v2/code/icons/'


@lru_cache(None)
def _icon_src(name):
    im = Image.open(ICON_DIR + name + '.png').convert('RGBA')
    return im.crop(im.getbbox())


@lru_cache(None)
def icon_img(name, h):
    im = _icon_src(name)
    w = max(1, round(im.width * h / im.height))
    return im.resize((w, int(h)), Image.LANCZOS)


def paste_icon(L, name, cx, cy, h):
    im = icon_img(name, int(h))
    L.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))


def cuh_logo(fr, a=1.0, h=84):
    if a <= 0.004:
        return
    im = icon_img('cuh', h)
    composite(fr.im, fade_layer(im, a), W - 70 - im.width, H - 52 - im.height)


@lru_cache(None)
def HF(size, bold=False):
    f = ImageFont.truetype('/tmp/v2/fonts/Caveat.ttf', size)
    try:
        f.set_variation_by_name('Bold' if bold else 'Regular')
    except Exception:
        pass
    return f
