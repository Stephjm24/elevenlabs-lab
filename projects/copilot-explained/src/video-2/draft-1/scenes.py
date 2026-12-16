from lib import *

PURPLE = (112, 78, 160); PURPLE_L = (232, 224, 244)
PEN = (38, 52, 80); RED_PEN = (200, 60, 50); PAPERC = (253, 252, 248); GRID = (226, 233, 240)
GREY_L = (236, 240, 244)


# ------------------------------------------------------------ hand-drawn helpers
def _noise(i, seed, k=0.37):
    return math.sin(i * k + seed * 1.7) * 0.6 + math.sin(i * k * 2.3 + seed * 3.1) * 0.4


def wobble(pts, seed, amp=2.2, step=10):
    out = []
    idx = 0
    for a, b in zip(pts, pts[1:]):
        L = math.dist(a, b)
        n = max(1, int(L / step))
        nx, ny = (-(b[1] - a[1]) / L, (b[0] - a[0]) / L) if L else (0, 0)
        for j in range(n):
            q = j / n
            off = amp * _noise(idx, seed)
            out.append((lerp(a[0], b[0], q) + nx * off, lerp(a[1], b[1], q) + ny * off))
            idx += 1
    out.append(pts[-1])
    return out


def hand_rect_pts(x0, y0, x1, y1, seed):
    return wobble([(x0 - 5, y0 + 3), (x1 + 4, y0 - 1), (x1 - 1, y1 + 4), (x0 + 3, y1 - 2), (x0 + 1, y0 - 7)], seed)


def hand_ellipse_pts(cx, cy, rx, ry, seed, turns=1.12):
    pts = []
    n = 90
    for i in range(n + 1):
        a = -2.2 + turns * 2 * math.pi * i / n
        r = 1 + 0.05 * _noise(i, seed, 0.21)
        pts.append((cx + rx * r * math.cos(a), cy + ry * r * math.sin(a)))
    return pts


def draw_path(d, pts, p, col, width=4):
    if p <= 0:
        return None
    return line_prog(d, pts, p, col, width)


def hand_arrow(d, a, b, p, col=PEN, seed=1, width=4):
    pts = wobble([a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - 10), b], seed, 1.6)
    draw_path(d, pts, p, col, width)
    if p >= 0.98:
        arrowhead(d, pts[-3], b, col, 18)


def write(L, x, y, text, size, p, col=PEN, bold=False, anchor='la'):
    """Handwritten text revealed left to right."""
    if p <= 0:
        return
    f = HF(size, bold)
    bb = f.getbbox(text, anchor=anchor)
    w, h = bb[2] - bb[0] + 8, bb[3] - bb[1] + 12
    T = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(T).text((-bb[0] + 4, -bb[1] + 4), text, font=f, fill=col, anchor=anchor)
    cw = int(w * clamp(p))
    if cw <= 0:
        return
    L.alpha_composite(T.crop((0, 0, cw, h)), (int(x + bb[0] - 4), int(y + bb[1] - 4)))


def paper(d, x0, y0, x1, y1):
    d.rounded_rectangle((x0, y0, x1, y1), 10, fill=PAPERC, outline=(226, 226, 218), width=2)
    for gy in range(int(y0) + 40, int(y1) - 10, 40):
        d.line((x0 + 16, gy, x1 - 16, gy), fill=GRID, width=1)


def typed(d, ox, oy, text, font, maxw, line_h, nchars, fill=INK):
    lines = wrap(text, font, maxw)
    c = 0
    for j, ln in enumerate(lines):
        if nchars is not None:
            if c >= nchars:
                break
            show = ln[:max(0, int(nchars - c))]
            c += len(ln) + 1
        else:
            show = ln
        d.text((ox, oy + j * line_h), show, font=font, fill=fill)
    return len(lines) * line_h


def node(fr, x, y, a, icon, title, sub=None, col=TEAL, colL=TEAL_L, w=320, h=180):
    def c(d, ox, oy, L):
        badge(d, ox + w / 2, oy + 56, 36, colL, icon, col, 34)
        d.text((ox + w / 2, oy + 112), title, font=F(26, 's'), fill=INK, anchor='mt')
        if sub:
            d.text((ox + w / 2, oy + 146), sub, font=F(20, 'm'), fill=MUTED, anchor='mt')
    fr.card(x, y, w, h, a, content=c)


def chev(fr, x, y, a, col=(180, 196, 214)):
    def fn(L, d, ox, oy):
        d.line((ox, oy, ox + 40, oy), fill=col, width=5)
        arrowhead(d, (ox, oy), (ox + 44, oy), col, 16)
    fr.layer(x, y, 50, 2, a, fn, pad=20)


# ----------------------------------------------------------------- title card
def brand_frame(fr, a):
    if a <= 0:
        return

    def fn(L, d, ox, oy):
        paste_icon(L, 'cuh', ox + W - 220, oy + 130, 170)
        for i, (wd, col) in enumerate([('Together', TEAL), ('Safe', INK), ('Kind', INK), ('Excellent', INK)]):
            d.text((ox + W - 150, oy + 560 + i * 44), wd, font=F(34, 'b'), fill=col, anchor='ra')
        d.rectangle((ox, oy + 820, ox + W, oy + H), fill=(230, 238, 236))
        d.rectangle((ox + W - 560, oy + 820, ox + W - 380, oy + H), fill=TEAL)
    fr.layer(0, 0, W, H, a, fn, pad=0)


def s0(fr, t):
    a = ap(t, 0.2, 0.8)
    brand_frame(fr, a)
    fr.text(150, 270, 'From a blank page', 104, 'db', INK, a)
    fr.text(150, 390, 'to a use case', 104, 'db', TEAL, ap(t, 0.4, 0.8))
    fr.text(150, 530, 'Building an AI use case, step by step, for the', 38, 'm', INK, ap(t, 0.8, 0.8))
    fr.text(150, 580, 'Chief Nurse Directorate', 38, 's', TEAL, ap(t, 0.8, 0.8))

    def ic(L, d, ox, oy):
        paste_icon(L, 'copilot', ox + 70, oy + 70, 130)
    fr.layer(150, 110, 140, 140, ap(t, 0.4, 0.8), ic)
    fr.text(400, 990, 'Examples are illustrative. Copilot assists your admin work; you own the decisions.', 24, 'm', MUTED, ap(t, 1.2, 0.8))


# ----------------------------------------------------------------- scene 1: sketch
SK = [(200, 330, 'Forms come in', '5 min'), (520, 480, 'Type up comments', '45 min'), (840, 330, 'Group the themes', '60 min'),
      (1160, 480, 'Write the summary', '30 min'), (1480, 330, 'Educator decides', '15 min')]
SKW, SKH = 270, 112
SK_T = [15.04, 16.24, 18.08, 20.32, 21.6]
TIME_T = [25.6, 26.2, 26.8, 27.3, 27.8]


def sketch(L, d, ox, oy, t, full=False):
    """The hand-drawn map on paper. ox/oy are the layer offsets for frame coords (0,0)."""
    P = (lambda t0, dur=0.6: 1.0) if full else (lambda t0, dur=0.6: clamp((t - t0) / dur))
    paper(d, ox + 140, oy + 150, ox + 1780, oy + 930)
    write(L, ox + 200, oy + 190, 'Feedback after a teaching session: how it works today', 50, P(12.4, 1.6), PEN, True)
    for i, (x, y, lab, tm) in enumerate(SK):
        p = P(SK_T[i], 0.55)
        draw_path(d, hand_rect_pts(ox + x, oy + y, ox + x + SKW, oy + y + SKH, i + 3), p, PEN, 4)
        write(L, ox + x + SKW / 2, oy + y + SKH / 2, lab, 40, P(SK_T[i] + 0.3, 0.6), PEN, False, 'mm')
        if i < 4:
            nx, ny = SK[i + 1][0], SK[i + 1][1]
            a_ = (ox + x + SKW + 6, oy + y + SKH / 2)
            b_ = (ox + nx - 8, oy + ny + SKH / 2)
            hand_arrow(d, a_, b_, P(SK_T[i + 1] - 0.2, 0.4), PEN, i + 11)
        write(L, ox + x + SKW / 2, oy + y + SKH + 44, tm, 40, P(TIME_T[i], 0.4), (90, 100, 120), False, 'mm')
    # circles where it hurts
    for j, (i, t0) in enumerate([(1, 30.4), (2, 31.44)]):
        x, y = SK[i][0], SK[i][1]
        draw_path(d, hand_ellipse_pts(ox + x + SKW / 2, oy + y + SKH / 2 + 22, SKW * 0.68, SKH * 1.05, j + 7), P(t0, 0.7), RED_PEN, 5)
    # trap note
    na = P(32.4, 0.5)
    if na > 0:
        nx, ny = 1250, 700
        d.polygon([(ox + nx, oy + ny), (ox + nx + 420, oy + ny - 8), (ox + nx + 426, oy + ny + 150), (ox + nx + 6, oy + ny + 158)], fill=mix(PAPERC, (255, 236, 160), na))
        write(L, ox + nx + 26, oy + ny + 26, 'Trap: is this comment a', 38, P(33.0, 0.6), PEN)
        write(L, ox + nx + 26, oy + ny + 80, 'suggestion or a decision?', 38, P(34.0, 0.8), RED_PEN, True)
        hand_arrow(d, (ox + nx + 260, oy + ny - 14), (ox + 1418, oy + 598), P(35.2, 0.5), RED_PEN, 21, 4)


def s1(fr, t):
    header(fr, t, 'Step 1  ·  map the task as it is today', 1, 1.0)
    # the task in words, before the paper
    o1 = 10.4
    fr.text(150, 170, 'A familiar task', 48, 'ds', INK, vis(t, 0.0, o1))
    xs = [150, 590, 1030, 1470]
    nd = [(1.92, 'cal', 'Teaching session', 'staff training', TEAL, TEAL_L), (6.08, 'doc', 'Feedback forms', 'collected', TEAL, TEAL_L),
          (7.16, 'person', 'Coordinator', 'writes a summary', BLUE, BLUE_L), (8.48, 'person', 'Practice educator', 'reads it', GREEN, GREEN_L)]
    for i, (t0, ic, tt, sub, col, colL) in enumerate(nd):
        node(fr, xs[i], 430, vis(t, t0, o1, 0.4), ic, tt, sub, col, colL)
        if i:
            chev(fr, xs[i] - 85, 520, vis(t, t0 - 0.2, o1, 0.3))
    # the paper
    pa = ap(t, 11.2, 0.7)
    if pa > 0:
        fr.layer(0, 0, W, H, pa, lambda L, d, ox, oy: sketch(L, d, ox, oy, t), pad=0)


# ----------------------------------------------------------------- scene 2: tidy map
CM = [('Forms come in', 'doc', None), ('Type up comments', 'list', 'ai'), ('Group the themes', 'list', 'ai'),
      ('Draft the summary', 'doc', 'ai'), ('Check against the comments', 'check', 'check'), ('Educator decides', 'person', 'decide')]
CMX0, CMY, CMW, CMH, CMG = 120, 470, 250, 190, 28
TAGS = {'ai': ('Copilot could help', TEAL, TEAL_L), 'check': ('A person checks', AMBER, AMBER_L), 'decide': ('A person decides', GREEN, GREEN_L)}


def clean_map(fr, t, a, tag_t=None, y=CMY, swap=None, outline=None):
    """Clean six-step process map. tag_t: dict index -> time tag appears. swap: (index, label, alpha) replaces a box label."""
    for i, (lab, ic, kind) in enumerate(CM):
        x = CMX0 + i * (CMW + CMG)
        lab2 = lab
        sw = 0
        if swap and swap[0] == i:
            sw = swap[2]

        def c(d, ox, oy, L, lab=lab, ic=ic, kind=kind, i=i, sw=sw):
            col, colL = (TEAL, TEAL_L)
            badge(d, ox + CMW / 2, oy + 52, 32, GREY_L if sw < 0.5 else GREEN_L, ic if sw < 0.5 else 'check', MUTED if sw < 0.5 else GREEN, 30)
            txt = lab if sw < 0.5 else swap[1]
            lines = wrap(txt, F(25, 's'), CMW - 30)
            for j, ln in enumerate(lines):
                d.text((ox + CMW / 2, oy + 104 + j * 32), ln, font=F(25, 's'), fill=INK, anchor='mt')
            if sw > 0 and sw < 1:
                pass
        border = None
        if outline and i in outline and outline[i] > 0:
            border = outline[i][1] if isinstance(outline[i], tuple) else None
        fr.card(x, y, CMW, CMH, a, content=c, border=border, bw=5)
        if i:
            chev(fr, x - CMG + 2, y + CMH / 2, a, (190, 200, 214))
        if tag_t and i in tag_t and kind:
            ta = ap(t, tag_t[i], 0.4) * a
            nm, col, colL = TAGS[kind]
            def tg(L, d, ox, oy, nm=nm, col=col, colL=colL):
                pill(d, ox + CMW / 2, oy, nm, 20, 's', col, colL, anchor='c')
            fr.layer(x, y + CMH + 22, CMW, 40, ta, tg, pad=30)


def s2(fr, t):
    header(fr, t, 'Step 1  ·  tidy it into a process map', 1, 1.0)
    fa = 1 - ap(t, 0.6, 0.8)
    if fa > 0:
        fr.layer(0, 0, W, H, fa, lambda L, d, ox, oy: sketch(L, d, ox, oy, 99, full=True), pad=0)
    ca = ap(t, 1.5, 0.6)
    fr.text(120, 200, 'One question for every box', 48, 'ds', INK, ap(t, 4.0, 0.6))
    qs = [(6.72, 'Repetitive text work?', TEAL, TEAL_L), (8.72, 'A check?', AMBER, AMBER_L), (10.08, 'A decision?', GREEN, GREEN_L)]
    x = 120
    for t0, q, col, colL in qs:
        w_ = pill_w(q, 26, 's') + 10
        fr.layer(x, 290, w_, 50, ap(t, t0, 0.4), lambda L, d, ox, oy, q=q, col=col, colL=colL: pill(d, ox, oy, q, 26, 's', col, colL), pad=20)
        x += w_ + 20
    tag_t = {1: 11.4, 2: 12.0, 3: 15.04, 4: 16.9, 5: 21.4}
    clean_map(fr, t, ca, tag_t)
    # middle bracket
    ba = ap(t, 25.44, 0.6)
    if ba > 0:
        x0 = CMX0 + 1 * (CMW + CMG); x1 = CMX0 + 3 * (CMW + CMG) + CMW
        def br(L, d, ox, oy):
            d.line((ox, oy, ox, oy + 24), fill=TEAL, width=5)
            d.line((ox, oy + 24, ox + x1 - x0, oy + 24), fill=TEAL, width=5)
            d.line((ox + x1 - x0, oy, ox + x1 - x0, oy + 24), fill=TEAL, width=5)
            paste_icon(L, 'copilot', ox + (x1 - x0) / 2 - 150, oy + 80, 54)
            d.text((ox + (x1 - x0) / 2 - 110, oy + 80), 'Copilot assists in the middle', font=F(30, 's'), fill=TEAL, anchor='lm')
        fr.layer(x0, CMY + CMH + 90, x1 - x0, 130, ba, br, pad=40)
    ea = ap(t, 28.32, 0.5)
    if ea > 0:
        for i in (0, 4, 5):
            x = CMX0 + i * (CMW + CMG)
            fr.layer(x, CMY - 70, CMW, 40, ea, lambda L, d, ox, oy: pill(d, ox + CMW / 2, oy, 'People', 20, 's', WHITE, INK, anchor='c'), pad=20)


# ----------------------------------------------------------------- scene 3: use case card
FIELDS = [('As someone in…', 'the practice education team, I collect feedback after every teaching session.', 4.72),
          ('I want to…', 'turn the comments into a short summary of themes, showing which comment each theme came from.', 9.92),
          ("I'll know this is successful when…", "it takes less time, nothing is missed, and nothing is promised that wasn't agreed.", 15.68),
          ('Using…', 'We’ll choose the tools in step 3.', 21.0)]


def s3(fr, t):
    header(fr, t, 'Step 2  ·  write the use case', 2, 1.0)
    fr.text(150, 160, 'Use case card', 48, 'ds', INK, ap(t, 2.6, 0.5))
    fr.text(520, 176, 'based on the NHS Promptathon template', 26, 'm', MUTED, ap(t, 3.0, 0.5))
    cw, ch = 790, 200
    for i, (lab, txt, t0) in enumerate(FIELDS):
        x = 150 + (i % 2) * (cw + 40)
        y = 250 + (i // 2) * (ch + 30)
        a_ = ap(t, max(2.8, t0 - 0.6) if i < 3 else 3.4, 0.5)
        last = i == 3
        f = F(28, 'm')
        n = (t - t0) * 32

        def c(d, ox, oy, L, lab=lab, txt=txt, n=n, last=last, f=f):
            d.text((ox + 32, oy + 28), lab, font=F(28, 's'), fill=TEAL)
            typed(d, ox + 32, oy + 80, txt, F(28, 'i' if last else 'm'), cw - 64, 38, max(0, n), MUTED if last else INK)
        fr.card(x, y, cw, ch, a_, fill=WHITE if not last else PAPER, content=c)
    # value strip
    va = ap(t, 22.24, 0.5)
    tiles = [(24.32, 'Hours a week', '2'), (25.6, 'Saved', '50%'), (27.44, 'People', '10'), (29.36, 'Value', '10 hrs/week')]
    x = 150
    ops = ['×', '×', '=']
    for i, (t0, lab, val) in enumerate(tiles):
        w_ = 330 if i < 3 else 470
        hi = i == 3

        def c(d, ox, oy, L, lab=lab, val=val, hi=hi):
            d.text((ox + 28, oy + 24), lab, font=F(24, 'm'), fill=WHITE if hi else MUTED)
            d.text((ox + 28, oy + 62), val, font=F(56, 'db'), fill=WHITE if hi else INK)
        fr.card(x, 740, w_, 150, ap(t, t0, 0.4) * va if va else 0, fill=TEAL if hi else WHITE, content=c)
        if i < 3:
            fr.text(x + w_ + 18, 790, ops[i], 48, 'b', MUTED, ap(t, tiles[i + 1][0] - 0.2, 0.3))
        x += w_ + 60
    fr.layer(150, 920, 900, 50, ap(t, 32.8, 0.5), lambda L, d, ox, oy: pill(d, ox, oy, 'Small, and used often, soon adds up', 24, 's', TEAL, TEAL_L), pad=20)
    fr.text(1300, 930, 'Illustrative figures', 22, 'm', MUTED, ap(t, 29.4, 0.5))


# ----------------------------------------------------------------- scene 4: what we have
RES = [(5.08, 'doc', 'The approved feedback form'), (6.92, 'sp', 'The SharePoint folder where forms are saved'),
       (9.48, 'person', 'A coordinator who will try it out'), (11.64, 'person', 'The educator who reviews the result')]
TOOLS = [(16.72, 'copilot', 'Copilot Chat', 'Paste the comments in. Works today.', TEAL),
         (20.32, 'copilot_m365', 'Copilot Premium', 'Pulls them from the folder', TEAL),
         (22.88, None, 'Agent Builder', 'Packages the method for everyone', PURPLE),
         (27.6, 'PowerAutomate', 'Power Automate', 'Steps that run by themselves', BLUE),
         (28.72, 'CopilotStudio', 'Copilot Studio', 'Agents that take actions', AMBER)]


def s4(fr, t):
    header(fr, t, 'Step 3  ·  what we have to build with', 3, 1.0)
    fr.text(150, 160, 'In the department', 44, 'ds', INK, ap(t, 2.64, 0.5))
    for i, (t0, ic, txt) in enumerate(RES):
        def c(d, ox, oy, L, ic=ic, txt=txt, t0=t0):
            if ic == 'sp':
                paste_icon(L, 'sharepoint', ox + 56, oy + 60, 48)
            else:
                badge(d, ox + 56, oy + 60, 30, TEAL_L, ic, TEAL, 28)
            lines = wrap(txt, F(27, 's'), 470)
            for j, ln in enumerate(lines):
                d.text((ox + 110, oy + 60 - (len(lines) - 1) * 17 + j * 34), ln, font=F(27, 's'), fill=INK, anchor='lm')
            k = ap(t, t0 + 0.5, 0.4)
            if k > 0:
                badge(d, ox + 640, oy + 60, 22, mix(WHITE, GREEN, k))
                ic_check(d, ox + 640, oy + 60, 26, WHITE, 4)
        fr.card(150, 240 + i * 150, 700, 120, ap(t, t0, 0.4), content=c)
    fr.text(960, 160, 'Tools, smallest first', 44, 'ds', INK, ap(t, 14.32, 0.5))
    for i, (t0, ic, nm, sub, col) in enumerate(TOOLS):
        start = i == 0 and ap(t, 33.92, 0.4) > 0

        def c(d, ox, oy, L, ic=ic, nm=nm, sub=sub, col=col, start=start):
            if ic:
                paste_icon(L, ic, ox + 54, oy + 56, 56)
            else:
                badge(d, ox + 54, oy + 56, 30, PURPLE_L, 'spark', PURPLE, 30)
            d.text((ox + 104, oy + 38), nm, font=F(28, 's'), fill=INK, anchor='lm')
            d.text((ox + 104, oy + 76), sub, font=F(22, 'm'), fill=MUTED, anchor='lm')
            if start:
                pill(d, ox + 640, oy + 34, 'Start here', 22, 's', WHITE, TEAL)
        fr.card(960, 240 + i * 128, 810, 108, ap(t, t0, 0.4), content=c, border=(TEAL if start else None), bw=5)
    fr.text(960, 900, 'Pick the smallest tool that does the job.', 34, 's', TEAL, ap(t, 32.8, 0.5))


# ----------------------------------------------------------------- scene 5: steps and prompts
STEPS = [(5.04, 'Group the themes', 'Find what comes up more than once',
          'Group these comments into themes. For each theme, give the comment numbers that support it.'),
         (10.0, 'Separate suggestions', 'Stop a request becoming a promise',
          'Keep suggestions separate from anything that was agreed. If nothing was agreed, say so.'),
         (14.96, 'Check the draft', 'Catch anything unsupported',
          'Compare the draft with the original comments. List any statement that isn’t supported.')]


def s5(fr, t):
    header(fr, t, 'Step 3  ·  break it into steps', 3, 1.0)
    fr.text(150, 160, 'One step, one prompt', 48, 'ds', INK, ap(t, 0.2, 0.5))
    cw = 520
    for i, (t0, ttl, purpose, prompt) in enumerate(STEPS):
        x = 150 + i * (cw + 40)
        n = (t - t0 - 0.6) * 40

        def c(d, ox, oy, L, i=i, ttl=ttl, purpose=purpose, prompt=prompt, n=n):
            badge(d, ox + 50, oy + 50, 26, TEAL)
            d.text((ox + 50, oy + 50), str(i + 1), font=F(28, 'b'), fill=WHITE, anchor='mm')
            paste_icon(L, 'copilot', ox + cw - 60, oy + 50, 44)
            d.text((ox + 92, oy + 50), ttl, font=F(30, 's'), fill=INK, anchor='lm')
            d.text((ox + 32, oy + 106), purpose, font=F(22, 'm'), fill=MUTED)
            d.rounded_rectangle((ox + 24, oy + 160, ox + cw - 24, oy + 480), 16, fill=PAPER)
            d.text((ox + 48, oy + 180), 'Prompt', font=F(20, 's'), fill=TEAL)
            typed(d, ox + 48, oy + 220, prompt, F(26, 'm'), cw - 96, 36, max(0, n))
        fr.card(x, 260, cw, 510, ap(t, t0, 0.45), content=c)
        if i:
            chev(fr, x - 36, 515, ap(t, t0, 0.3))
    fr.layer(150, 830, 1600, 60, ap(t, 20.88, 0.5),
             lambda L, d, ox, oy: pill(d, ox, oy, 'Small steps are easier to check than one giant prompt', 28, 's', WHITE, TEAL), pad=20)


# ----------------------------------------------------------------- scene 6: test and redraw
def bar(fr, x, y, label, segs, a, scale=7.2):
    def c(L, d, ox, oy):
        d.text((ox, oy + 30), label, font=F(28, 's'), fill=INK, anchor='lm')
        xx = ox + 280
        for (w_, col, lab, k) in segs:
            if k <= 0:
                continue
            ww = w_ * scale * k
            d.rounded_rectangle((xx, oy + 4, xx + ww, oy + 56), 10, fill=col)
            if k > 0.95 and lab:
                d.text((xx + 14, oy + 30), lab, font=F(22, 's'), fill=WHITE, anchor='lm')
            xx += ww + 4
    fr.layer(x, y, 1500, 60, a, c, pad=20)


def s6(fr, t):
    header(fr, t, 'Step 4  ·  test it small', 4, 1.0)
    o1 = 10.6
    fr.text(150, 160, 'Try it small, and time the whole job', 48, 'ds', INK, vis(t, 0.0, o1))
    x = 150
    for t0, txt in [(2.16, 'One coordinator'), (3.52, 'One set of made-up comments')]:
        w_ = pill_w(txt, 26, 's')
        fr.layer(x, 250, w_, 50, vis(t, t0, o1, 0.4), lambda L, d, ox, oy, txt=txt: pill(d, ox, oy, txt, 26, 's', TEAL, TEAL_L), pad=20)
        x += w_ + 20
    ua = vis(t, 5.44, o1, 0.4)
    bar(fr, 150, 400, 'The usual way', [(45, (150, 160, 175), 'Type up 45m', ap(t, 5.6, 0.8)), (60, (150, 160, 175), 'Group themes 60m', ap(t, 6.0, 0.8)),
                                       (30, (150, 160, 175), 'Write 30m', ap(t, 6.4, 0.8))], ua)
    ca = vis(t, 6.92, o1, 0.4)
    bar(fr, 150, 520, 'With Copilot', [(10, TEAL, '', ap(t, 7.2, 0.6)), (30, AMBER if ap(t, 9.44, 0.4) > 0.5 else TEAL, 'Checking 30m', ap(t, 7.6, 0.8)),
                                      (15, TEAL, 'Edit 15m', ap(t, 8.0, 0.6))], ca)
    fr.text(150, 640, 'Draft in minutes. Checking is part of the job, so it counts.', 28, 'm', INK, vis(t, 9.6, o1, 0.4))
    fr.text(150, 700, 'Illustrative timings', 22, 'm', MUTED, vis(t, 7.0, o1, 0.4))
    # redraw the map
    ma = ap(t, 10.8, 0.6)
    lab = 'Version 1' if t < 23.28 else 'Version 2'
    fr.text(120, 170, 'Back to the map', 48, 'ds', INK, ma)
    fr.layer(560, 176, 300, 50, ma, lambda L, d, ox, oy: pill(d, ox, oy, lab, 26, 's', WHITE, TEAL if lab == 'Version 2' else MUTED), pad=20)
    sw = ap(t, 16.6, 0.5)
    clean_map(fr, t, ma, {1: 99, 2: 0, 3: 0, 4: 0, 5: 0}, y=360, swap=(1, 'Online form (no typing)', sw))
    # strike through box 1 before it swaps
    sa = ap(t, 13.44, 0.5) * (1 - sw)
    if sa > 0:
        x = CMX0 + 1 * (CMW + CMG)
        fr.layer(x, 360, CMW, CMH, sa, lambda L, d, ox, oy: line_prog(d, [(ox + 20, oy + CMH - 30), (ox + CMW - 20, oy + 30)], ap(t, 13.44, 0.5), RED_PEN, 7), pad=20)
    na = ap(t, 18.48, 0.5)
    if na > 0:
        x = CMX0 + 4 * (CMW + CMG)
        fr.layer(x, 360 + CMH + 90, CMW, 60, na, lambda L, d, ox, oy: pill(d, ox + CMW / 2, oy, 'Takes longer than expected', 18, 's', AMBER, AMBER_L, anchor='c'), pad=20)
    fr.text(120, 800, 'Version two is often better than version one, with or without AI.', 34, 's', TEAL, ap(t, 23.6, 0.6))


# ----------------------------------------------------------------- scene 7: where to take it
def s7(fr, t):
    header(fr, t, 'Share it', 0, 1.0)
    o1 = 13.1
    fr.text(150, 160, 'Share what you found', 48, 'ds', INK, vis(t, 1.84, o1))
    items = [(2.8, 'doc', 'Use case card'), (4.08, 'list', 'Process map, version 2'), (4.8, 'check', 'What the test showed')]
    for i, (t0, ic, tt) in enumerate(items):
        node(fr, 150 + i * 380, 260, vis(t, t0, o1, 0.4), ic, tt, None, TEAL, TEAL_L, w=340, h=160)
    route = [(7.84, 'Your department', 'support', TEAL, TEAL_L, 'person'), (8.6, 'Innovation team', 'review', PURPLE, PURPLE_L, 'spark'),
             (11.72, 'AI Steering Group', 'for bigger builds', BLUE, BLUE_L, 'shield')]
    ra = vis(t, 7.6, o1)
    if ra > 0:
        def rl(L, d, ox, oy):
            for i in range(2):
                p = ap(t, route[i + 1][0] - 0.5, 0.6)
                dashed(d, (ox + 520 * i + 110, oy), (ox + 520 * (i + 1) - 110, oy), (190, 184, 174), 4, 14, 10, p)
        fr.layer(400, 640, 1040, 1, ra, rl, pad=40)
    for i, (t0, tt, sub, col, colL, icon) in enumerate(route):
        def rc(L, d, ox, oy, tt=tt, sub=sub, col=col, colL=colL, icon=icon):
            badge(d, ox + 200, oy + 70, 66, colL, icon, col, 56)
            d.text((ox + 200, oy + 160), tt, font=F(30, 's'), fill=INK, anchor='mt')
            d.text((ox + 200, oy + 202), sub, font=F(22, 'm'), fill=MUTED, anchor='mt')
        fr.layer(200 + i * 520, 570, 400, 250, vis(t, t0, o1, 0.45), rc)
    # close
    fr.text(W / 2, 330, 'Copilot assists.', 80, 'db', INK, ap(t, 13.36, 0.6), anchor='mt')
    fr.text(W / 2, 440, 'You own the decisions.', 80, 'db', TEAL, ap(t, 14.8, 0.6), anchor='mt')

    def pg(L, d, ox, oy):
        paper(d, ox, oy, ox + 140, oy + 180)
        write(L, ox + 22, oy + 40, 'one task', 34, ap(t, 18.6, 0.8), PEN)
    fr.layer(560, 620, 150, 190, ap(t, 16.8, 0.5), pg, pad=30)
    fr.text(760, 690, 'Start with a blank page,', 40, 's', INK, ap(t, 16.8, 0.5))
    fr.text(760, 746, 'and one task you know well.', 40, 's', INK, ap(t, 18.48, 0.5))


# ----------------------------------------------------------------- end card
def s8(fr, t):
    brand_frame(fr, ap(t, 0.0, 0.6))
    fr.text(150, 150, 'Build your own use case', 64, 'db', INK, ap(t, 0.2, 0.7))
    items = [(TEAL, TEAL_L, 'doc', 'Map the task as it is today, on paper'),
             (BLUE, BLUE_L, 'list', 'Write the use case card'),
             (AMBER, AMBER_L, 'check', 'Pick the smallest tool, and test it small')]
    for i, (col, colL, icon, txt) in enumerate(items):
        def c(d, ox, oy, L, col=col, colL=colL, icon=icon, txt=txt):
            badge(d, ox + 70, oy + 65, 40, colL, icon, col, 38)
            d.text((ox + 140, oy + 65), txt, font=F(30, 's'), fill=INK, anchor='lm')
        fr.card(150, 290 + i * 160, 1200, 130, ap(t, 0.7 + 0.45 * i), content=c)
    fr.text(150, 900, 'From a blank page to a use case  ·  Video 2', 26, 's', INK, ap(t, 2.0, 0.7))


SCENES = {0: s0, 1: s1, 2: s2, 3: s3, 4: s4, 5: s5, 6: s6, 7: s7, 8: s8}
