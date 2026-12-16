from scenes_d1 import *
from scenes_d1 import s0, s3 as use_case, s4 as tools, s5 as steps, bar, sketch as _old_sketch

YEL = (255, 236, 160); GREEN_PEN = (40, 140, 90); TEAL_PEN = (20, 110, 140)

# ------------------------------------------------------------ the hand-drawn map, round by round
SK = [(200, 330, 'Forms come in'), (520, 480, 'Type up comments'), (840, 330, 'Group the themes'),
      (1160, 480, 'Write the summary'), (1480, 330, 'Educator decides')]
SKW, SKH = 270, 112


def box_c(i):
    x, y, _ = SK[i]
    return x + SKW / 2, y + SKH / 2


def sticky(L, d, ox, oy, x, y, w, h, lines, p, col=PEN, seed=1, fill=YEL, size=34):
    if p <= 0:
        return
    d.polygon([(ox + x, oy + y), (ox + x + w, oy + y - 6), (ox + x + w + 5, oy + y + h), (ox + x + 4, oy + y + h + 6)],
              fill=mix(PAPERC, fill, clamp(p * 2)))
    for j, ln in enumerate(lines):
        write(L, ox + x + 20, oy + y + 22 + j * 44, ln, size, clamp(p * 1.4 - 0.2 - 0.25 * j), col)


def tick(d, x, y, p, col=GREEN_PEN, s=22):
    draw_path(d, [(x - s, y), (x - s * 0.3, y + s * 0.7), (x + s, y - s * 0.8)], p, col, 6)


def base_sketch(L, d, ox, oy, P, relabel0=None):
    """Round one: five boxes drawn from memory."""
    paper(d, ox + 140, oy + 150, ox + 1780, oy + 930)
    write(L, ox + 200, oy + 190, 'Feedback after a teaching session: what I think happens', 50, P(12.0, 1.6), PEN, True)
    for i, (x, y, lab) in enumerate(SK):
        t0 = R1_T[i]
        draw_path(d, hand_rect_pts(ox + x, oy + y, ox + x + SKW, oy + y + SKH, i + 3), P(t0, 0.55), PEN, 4)
        if i == 0 and relabel0 is not None and relabel0 > 0:
            write(L, ox + x + SKW / 2, oy + y + SKH / 2, 'Paper forms', 40, relabel0, RED_PEN, False, 'mm')
        else:
            write(L, ox + x + SKW / 2, oy + y + SKH / 2, lab, 40, P(t0 + 0.3, 0.6), PEN, False, 'mm')
        if i < 4:
            nx, ny, _ = SK[i + 1]
            hand_arrow(d, (ox + x + SKW + 6, oy + y + SKH / 2), (ox + nx - 8, oy + ny + SKH / 2), P(R1_T[i + 1] - 0.2, 0.4), PEN, i + 11)


R1_T = [14.56, 15.76, 17.68, 18.8, 20.08]


# ----------------------------------------------------------------- scene 1: blank page
def m1(fr, t):
    header(fr, t, 'Step 1  ·  start on a blank page', 1, 1.0)
    o1 = 10.6
    fr.text(150, 170, 'A familiar task', 48, 'ds', INK, vis(t, 0.0, o1))
    xs = [150, 590, 1030, 1470]
    nd = [(1.92, 'cal', 'Teaching session', 'staff training', TEAL, TEAL_L), (5.52, 'doc', 'Feedback forms', 'collected', TEAL, TEAL_L),
          (4.8, 'person', 'Coordinator', 'writes a summary', BLUE, BLUE_L), (8.16, 'person', 'Practice educator', 'reads it', GREEN, GREEN_L)]
    nd = [nd[0], nd[2], nd[1], nd[3]]
    nd[1] = (4.8,) + nd[1][1:]
    nd[2] = (6.0,) + nd[2][1:]
    for i, (t0, ic, tt, sub, col, colL) in enumerate(nd):
        node(fr, xs[i], 430, vis(t, t0, o1, 0.4), ic, tt, sub, col, colL)
        if i:
            chev(fr, xs[i] - 85, 520, vis(t, t0 - 0.2, o1, 0.3))
    pa = ap(t, 11.0, 0.7)
    if pa > 0:
        P = lambda t0, dur=0.6: clamp((t - t0) / dur)

        def fn(L, d, ox, oy):
            base_sketch(L, d, ox, oy, P)
            write(L, ox + 1240, oy + 700, 'Two minutes. A good start.', 40, P(22.6, 1.0), (90, 100, 120))
            write(L, ox + 1240, oy + 780, 'But drawn from memory…', 40, P(26.6, 0.9), RED_PEN)
            write(L, ox + 1240, oy + 836, 'full of assumptions', 44, P(28.3, 0.9), RED_PEN, True)
            # dotted 'assumption' marks under every box
            for i, (x, y, _) in enumerate(SK):
                p = P(28.5 + i * 0.12, 0.4)
                if p > 0:
                    dashed(d, (ox + x + 10, oy + y + SKH + 14), (ox + x + SKW - 10, oy + y + SKH + 14), RED_PEN, 3, 10, 8, p)
        fr.layer(0, 0, W, H, pa, fn, pad=0)


# ----------------------------------------------------------------- scene 2: question your map
QS = [  # time, sticky x, lines, target box(es)
    (3.12, 180, ['Who actually does', 'each step?'], [1, 2, 3]),
    (5.76, 500, ['Where do forms', 'come from?'], [0]),
    (7.44, 820, ['Where do they', 'end up?'], [3]),
    (8.96, 1140, ['Feedback from', 'the late shift?'], [0]),
    (11.44, 1460, ['Who signs the', 'summary off?'], [4]),
]
QY, QW, QH = 690, 290, 150


def questions(L, d, ox, oy, P, fade=1.0, ticks=None, gone=None):
    for j, (t0, sx, lines, tg) in enumerate(QS):
        p = P(t0, 0.7)
        if gone and ticks and j in ticks:
            p *= 1 - gone
        sticky(L, d, ox, oy, sx, QY, QW, QH, lines, p, PEN, j)
        if p > 0:
            for b in tg:
                bx, by = box_c(b)
                x, y, _ = SK[b]
                write(L, ox + x + SKW - 6, oy + y - 10, '?', 64, P(t0 + 0.1, 0.3), RED_PEN, True)
        if ticks and j in ticks and p > 0:
            tick(d, ox + sx + QW - 30, oy + QY + 30, P(ticks[j], 0.4) * p)


def m2(fr, t):
    header(fr, t, 'Step 1  ·  question your own map', 1, 1.0)
    P = lambda t0, dur=0.6: clamp((t - t0) / dur)
    F1 = lambda t0, dur=0.6: 1.0

    def fn(L, d, ox, oy):
        base_sketch(L, d, ox, oy, F1)
        questions(L, d, ox, oy, P)
        p = P(16.4, 0.8)
        if p > 0:
            draw_path(d, hand_ellipse_pts(ox + 965, oy + QY + 80, 815, 120, 5, 1.08), p, RED_PEN, 4)
    fr.layer(0, 0, W, H, 1.0, fn, pad=0)
    fr.layer(150, 960, 1200, 60, ap(t, 13.28, 0.5),
             lambda L, d, ox, oy: pill(d, ox, oy, "Every question you can't answer goes on the page", 26, 's', WHITE, RED_PEN), pad=20)


# ----------------------------------------------------------------- scene 3: ask the owners
OWN = [(3.6, 'person', 'Coordinator', '“Forms come on paper and by email.”', BLUE, BLUE_L),
       (9.6, 'sp', 'Team SharePoint lead', '“Everything goes in one agreed folder.”', TEAL, TEAL_L),
       (15.12, 'person', 'Practice educator', '“Show me which comment each theme came from.”', GREEN, GREEN_L)]
MSC = 0.64
MX, MY = 610, 170


def round3(L, d, ox, oy, t, P):
    F1 = lambda t0, dur=0.6: 1.0
    base_sketch(L, d, ox, oy, F1, relabel0=P(5.0, 0.6))
    # answered questions stay visible but quieter
    q = Image.new('RGBA', L.size, (0, 0, 0, 0)); qd = ImageDraw.Draw(q)
    questions(q, qd, ox, oy, F1, ticks={1: 5.6, 2: 14.2, 0: 20.2}, gone=P(23.0, 0.8))
    arr = np.asarray(q).copy(); arr[..., 3] = (arr[..., 3] * 0.55).astype(np.uint8)
    L.alpha_composite(Image.fromarray(arr))
    # coordinator: a second way in
    p = P(6.4, 0.6)
    draw_path(d, hand_rect_pts(ox + 200, oy + 500, ox + 470, oy + 600, 31), p, RED_PEN, 4)
    write(L, ox + 335, oy + 550, 'Email forms', 40, P(6.8, 0.6), RED_PEN, False, 'mm')
    hand_arrow(d, (ox + 476, oy + 556), (ox + 512, oy + 540), P(7.4, 0.4), RED_PEN, 33)
    # SharePoint: one agreed folder (between the rows, under 'Group the themes')
    p = P(13.0, 0.6)
    draw_path(d, hand_rect_pts(ox + 860, oy + 540, ox + 1120, oy + 636, 41), p, RED_PEN, 4)
    write(L, ox + 990, oy + 588, 'One agreed folder', 36, P(13.4, 0.7), RED_PEN, False, 'mm')
    hand_arrow(d, (ox + 796, oy + 590), (ox + 852, oy + 592), P(14.0, 0.3), RED_PEN, 43)
    hand_arrow(d, (ox + 1158, oy + 590), (ox + 1128, oy + 592), P(14.3, 0.3), RED_PEN, 44)
    # educator: comment references on the summary
    write(L, ox + 1170, oy + 648, '+ comment refs', 36, P(19.0, 0.8), RED_PEN, True)
    # a new question
    p = P(25.4, 0.6)
    if p > 0:
        sticky(L, d, ox, oy, 180, QY + 10, 330, 130, ['Who scans the', 'paper forms?'], p, RED_PEN, 9, (255, 214, 200), 36)
        hand_arrow(d, (ox + 172, oy + QY + 40), (ox + 192, oy + 392), P(26.0, 0.6), RED_PEN, 45)


def m3(fr, t):
    header(fr, t, 'Step 1  ·  ask the people who own each part', 1, 1.0)
    for i, (t0, ic, who, said, col, colL) in enumerate(OWN):
        def c(d, ox, oy, L, ic=ic, who=who, said=said, col=col, colL=colL):
            if ic == 'sp':
                paste_icon(L, 'sharepoint', ox + 50, oy + 52, 46)
            else:
                badge(d, ox + 50, oy + 52, 30, colL, ic, col, 30)
            d.text((ox + 96, oy + 52), who, font=F(26, 's'), fill=INK, anchor='lm')
            for j, ln in enumerate(wrap(said, F(24, 'i'), 400)):
                d.text((ox + 30, oy + 100 + j * 32), ln, font=F(24, 'i'), fill=MUTED)
        fr.card(120, 210 + i * 200, 460, 176, ap(t, t0, 0.45), content=c)
    na = ap(t, 23.12, 0.5)

    def nq(d, ox, oy, L):
        badge(d, ox + 50, oy + 50, 30, (250, 226, 222), 'chat', RED_PEN, 30)
        d.text((ox + 96, oy + 50), 'New question?', font=F(26, 's'), fill=INK, anchor='lm')
        k = ap(t, 27.44, 0.4)
        d.text((ox + 30, oy + 96), 'So you ask again.', font=F(24, 's'), fill=mix(WHITE, RED_PEN, k))
    fr.card(120, 810, 460, 140, na, content=nq, border=(RED_PEN if ap(t, 27.44, 0.4) > 0.5 else None), bw=4)

    P = lambda t0, dur=0.6: clamp((t - t0) / dur)

    def fn(L, d, ox, oy):
        big = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        round3(big, ImageDraw.Draw(big), 0, 0, t, P)
        sm = big.crop((130, 140, 1790, 940)).resize((int(1660 * MSC * 1.15), int(800 * MSC * 1.15)), Image.LANCZOS)
        L.alpha_composite(sm, (ox, oy))
    fr.layer(MX, MY + 60, int(1660 * MSC * 1.15), int(800 * MSC * 1.15), 1.0, fn, pad=0)
    fr.text(MX + 10, 160, 'Every answer changes the map', 40, 'ds', INK, ap(t, 20.96, 0.5))


# ----------------------------------------------------------------- scene 4: the whole system
LANES = [('Coordinator', BLUE, BLUE_L, 'person'), ('Team SharePoint', TEAL, TEAL_L, 'sp'), ('Practice educator', GREEN, GREEN_L, 'person')]
LY0, LH, LX0, LX1 = 250, 190, 120, 1800
STEPS_A = ['Collect forms (paper scanned, email)', 'Type up comments', 'Group the themes', 'Draft summary with comment refs',
           'Check against the comments']
SAX, SAW, SAG = 420, 252, 26
AI_TAGS = {1: 13.04, 2: 13.64, 3: 16.72}


def sysmap(fr, t, a, cue, tags=True, mods=None):
    """Swimlane map. cue: dict of reveal times (lanes, store, handoff, check). mods: test-round changes."""
    mods = mods or {}
    if a <= 0:
        return
    la = ap(t, cue['lanes'], 0.5) * a
    for i, (nm, col, colL, ic) in enumerate(LANES):
        y = LY0 + i * LH

        def lane(L, d, ox, oy, nm=nm, col=col, colL=colL, ic=ic):
            d.rounded_rectangle((ox, oy, ox + LX1 - LX0, oy + LH - 14), 18, fill=(248, 250, 252), outline=(226, 231, 236), width=2)
            d.rounded_rectangle((ox, oy, ox + 270, oy + LH - 14), 18, fill=colL)
            if ic == 'sp':
                paste_icon(L, 'sharepoint', ox + 44, oy + (LH - 14) / 2, 40)
            else:
                badge(d, ox + 44, oy + (LH - 14) / 2, 24, WHITE, ic, col, 24)
            for j, ln in enumerate(wrap(nm, F(24, 's'), 170)):
                d.text((ox + 80, oy + (LH - 14) / 2 - 14 + j * 30 - (12 if len(wrap(nm, F(24, 's'), 170)) > 1 else 0)), ln, font=F(24, 's'), fill=INK, anchor='lm')
        fr.layer(LX0, y, LX1 - LX0, LH - 14, la, lane, pad=10)
    # coordinator steps
    for i, lab in enumerate(STEPS_A):
        x = SAX + i * (SAW + SAG)
        y = LY0 + 18
        ca = ap(t, cue['lanes'] + 0.15 * i, 0.4) * a
        sw = mods.get('swap', 0) if i == 0 else 0
        st = mods.get('strike', 0) if i == 1 else 0
        lab2 = 'Online form (no typing)' if (i == 0 and sw > 0.5) else lab
        is_check = i == 4
        bord = AMBER if (is_check and ap(t, cue['check'], 0.4) > 0.5) else (GREEN if sw > 0.5 and i == 0 else None)

        def c(d, ox, oy, L, lab2=lab2, st=st):
            lines = wrap(lab2, F(22, 's'), SAW - 28)
            for j, ln in enumerate(lines):
                d.text((ox + SAW / 2, oy + 72 - (len(lines) - 1) * 14 + j * 28), ln, font=F(22, 's'), fill=mix(INK, (180, 186, 196), st), anchor='mm')
            if st > 0:
                line_prog(d, [(ox + 16, oy + 120), (ox + SAW - 16, oy + 24)], st, RED_PEN, 6)
        fr.card(x, y, SAW, 144, ca, content=c, border=bord, bw=5)
        if i:
            chev(fr, x - SAG + 1, y + 72, ca * 0.9, (190, 200, 214))
        if tags and i in AI_TAGS:
            ta = ap(t, AI_TAGS[i], 0.4) * a * (1 - st)
            fr.layer(x, y - 22, SAW, 40, ta, lambda L, d, ox, oy: pill(d, ox + SAW / 2, oy, 'Copilot can help', 18, 's', WHITE, TEAL, anchor='c'), pad=20)
    # the store
    sa = ap(t, cue['store'], 0.5) * a
    sx, sy = 420, LY0 + LH + 34

    def store(d, ox, oy, L):
        paste_icon(L, 'sharepoint', ox + 46, oy + 56, 44)
        d.text((ox + 90, oy + 40), 'One agreed folder', font=F(24, 's'), fill=INK, anchor='lm')
        d.text((ox + 90, oy + 74), 'forms in, summary saved', font=F(20, 'm'), fill=MUTED, anchor='lm')
    fr.card(sx + 180, sy, 420, 112, sa, content=store)
    # hand-offs
    ha = ap(t, cue['handoff'], 0.5) * a

    def ho(L, d, ox, oy):
        cx = lambda i: SAX + i * (SAW + SAG) + SAW / 2
        yb = LY0 + 18 + 144 + 6
        fy0 = LY0 + LH + 34
        dashed(d, (cx(0), yb), (700, fy0 - 6), TEAL, 4, 12, 8)
        arrowhead(d, (cx(0) + (700 - cx(0)) * 0.8, yb + (fy0 - 6 - yb) * 0.8), (700, fy0 - 4), TEAL, 16)
        dashed(d, (cx(3), yb), (1026, fy0 + 56), TEAL, 4, 12, 8)
        arrowhead(d, (cx(3) + (1026 - cx(3)) * 0.8, yb + (fy0 + 56 - yb) * 0.8), (1024, fy0 + 56), TEAL, 16)
        d.text((1080, fy0 + 70), 'saved', font=F(20, 's'), fill=TEAL, anchor='la')
        dashed(d, (cx(4), yb), (cx(4), LY0 + 2 * LH + 2), GREEN, 4, 12, 8)
        arrowhead(d, (cx(4), LY0 + 2 * LH - 20), (cx(4), LY0 + 2 * LH + 4), GREEN, 16)
        d.text((cx(4) + 16, LY0 + LH + 50), 'hand-off', font=F(20, 's'), fill=GREEN, anchor='la')
    fr.layer(0, 0, W, H, ha, ho, pad=0)
    # the educator
    ea = ap(t, cue['handoff'] + 0.3, 0.5) * a
    ex = SAX + 4 * (SAW + SAG) - 190

    def edu(d, ox, oy, L):
        d.text((ox + 28, oy + 40), 'Signs off and decides', font=F(24, 's'), fill=INK, anchor='lm')
        d.text((ox + 28, oy + 76), 'what to change', font=F(24, 's'), fill=INK, anchor='lm')
    fr.card(ex, LY0 + 2 * LH + 30, 440, 116, ea, content=edu)
    if tags:
        ck = ap(t, 18.16, 0.4) * a
        x4 = SAX + 4 * (SAW + SAG)
        fr.layer(x4, LY0 - 4, SAW, 40, ck, lambda L, d, ox, oy: pill(d, ox + SAW / 2, oy, 'A person checks', 18, 's', WHITE, AMBER, anchor='c'), pad=20)
        dk = ap(t, 20.0, 0.4) * a
        fr.layer(ex, LY0 + 2 * LH + 8, 440, 40, dk, lambda L, d, ox, oy: pill(d, ox + 220, oy, 'The educator decides', 18, 's', WHITE, GREEN, anchor='c'), pad=20)


def m4(fr, t):
    header(fr, t, 'Step 1  ·  map the whole system', 1, 1.0)
    fr.text(120, 160, 'The whole system, not just the task', 44, 'ds', INK, ap(t, 0.0, 0.6))
    sysmap(fr, t, 1.0, {'lanes': 4.72, 'store': 6.24, 'handoff': 7.84, 'check': 9.4})
    fr.layer(120, 880, 1700, 60, ap(t, 10.16, 0.5),
             lambda L, d, ox, oy: pill(d, ox, oy, 'Only now: where does AI fit?', 28, 's', WHITE, TEAL), pad=20)


# ----------------------------------------------------------------- scene 8: test, then back to the map
def m8(fr, t):
    header(fr, t, 'Step 4  ·  test it small, then update the map', 4, 1.0)
    o1 = 9.1
    fr.text(150, 160, 'Try it small, and time the whole job', 48, 'ds', INK, vis(t, 0.0, o1))
    x = 150
    for t0, txt in [(2.24, 'One coordinator'), (3.6, 'One set of made-up comments')]:
        w_ = pill_w(txt, 26, 's')
        fr.layer(x, 250, w_, 50, vis(t, t0, o1, 0.4), lambda L, d, ox, oy, txt=txt: pill(d, ox, oy, txt, 26, 's', TEAL, TEAL_L), pad=20)
        x += w_ + 20
    bar(fr, 150, 400, 'The usual way', [(45, (150, 160, 175), 'Type up 45m', ap(t, 5.8, 0.8)), (60, (150, 160, 175), 'Group themes 60m', ap(t, 6.1, 0.8)),
                                       (30, (150, 160, 175), 'Write 30m', ap(t, 6.4, 0.8))], vis(t, 5.6, o1, 0.4))
    bar(fr, 150, 520, 'With Copilot', [(10, TEAL, '', ap(t, 6.9, 0.6)), (30, AMBER if ap(t, 7.84, 0.4) > 0.5 else TEAL, 'Checking 30m', ap(t, 7.2, 0.8)),
                                      (15, TEAL, 'Edit 15m', ap(t, 7.6, 0.6))], vis(t, 6.72, o1, 0.4))
    fr.text(150, 640, 'Checking is part of the job, so it counts.', 30, 'm', INK, vis(t, 7.9, o1, 0.4))
    fr.text(150, 700, 'Illustrative timings', 22, 'm', MUTED, vis(t, 6.8, o1, 0.4))
    ma = ap(t, 9.5, 0.6)
    fr.text(120, 160, 'Back to the map', 44, 'ds', INK, ma)
    sysmap(fr, t, ma, {'lanes': -9, 'store': -9, 'handoff': -9, 'check': -9},
           mods={'swap': ap(t, 12.4, 0.5), 'strike': ap(t, 13.6, 0.5)})
    if ma > 0:
        x4 = SAX + 4 * (SAW + SAG)
        fr.layer(x4 - 20, LY0 + 170, SAW + 40, 40, ap(t, 15.44, 0.4),
                 lambda L, d, ox, oy: pill(d, ox + SAW / 2 + 20, oy, 'Takes longer than expected', 17, 's', AMBER, AMBER_L, anchor='c'), pad=20)
    fr.layer(120, 880, 1700, 60, ap(t, 17.68, 0.5),
             lambda L, d, ox, oy: pill(d, ox, oy, "The map keeps changing, and that's the point", 28, 's', WHITE, TEAL), pad=20)
    fr.text(120, 960, 'Every round of questions makes it a little more accurate.', 30, 's', TEAL, ap(t, 20.72, 0.5))


# ----------------------------------------------------------------- scene 9: share
def share(fr, t):
    header(fr, t, 'Share it', 0, 1.0)
    o1 = 13.1
    fr.text(150, 160, 'Share what you found', 48, 'ds', INK, vis(t, 1.84, o1))
    items = [(2.8, 'doc', 'Use case card'), (4.08, 'list', 'Your process map'), (4.8, 'check', 'What the test showed')]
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
    fr.text(W / 2, 330, 'Copilot assists.', 80, 'db', INK, ap(t, 13.36, 0.6), anchor='mt')
    fr.text(W / 2, 440, 'You own the decisions.', 80, 'db', TEAL, ap(t, 14.8, 0.6), anchor='mt')

    def pg(L, d, ox, oy):
        paper(d, ox, oy, ox + 140, oy + 180)
        write(L, ox + 22, oy + 40, 'one task', 34, ap(t, 18.6, 0.8), PEN)
    fr.layer(560, 620, 150, 190, ap(t, 16.8, 0.5), pg, pad=30)
    fr.text(760, 690, 'Start with a blank page,', 40, 's', INK, ap(t, 16.8, 0.5))
    fr.text(760, 746, 'and one task you know well.', 40, 's', INK, ap(t, 18.48, 0.5))


def endcard(fr, t):
    brand_frame(fr, ap(t, 0.0, 0.6))
    fr.text(150, 150, 'Build your own use case', 64, 'db', INK, ap(t, 0.2, 0.7))
    items = [(TEAL, TEAL_L, 'doc', 'Map it on a blank page, then keep asking questions'),
             (BLUE, BLUE_L, 'list', 'Write the use case card'),
             (AMBER, AMBER_L, 'check', 'Pick the smallest tool, test it, update the map')]
    for i, (col, colL, icon, txt) in enumerate(items):
        def c(d, ox, oy, L, col=col, colL=colL, icon=icon, txt=txt):
            badge(d, ox + 70, oy + 65, 40, colL, icon, col, 38)
            d.text((ox + 140, oy + 65), txt, font=F(30, 's'), fill=INK, anchor='lm')
        fr.card(150, 290 + i * 160, 1200, 130, ap(t, 0.7 + 0.45 * i), content=c)
    fr.text(150, 900, 'From a blank page to a use case  ·  Video 2', 26, 's', INK, ap(t, 2.0, 0.7))


SCENES = {0: s0, 1: m1, 2: m2, 3: m3, 4: m4, 5: use_case, 6: tools, 7: steps, 8: m8, 9: share, 10: endcard}
