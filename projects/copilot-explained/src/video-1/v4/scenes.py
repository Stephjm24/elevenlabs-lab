from lib import *

PURPLE = (112, 78, 160); PURPLE_L = (232, 224, 244)
STEP_ICONS = {'Copilot ChatBasic': 'copilot', 'CopilotPremium': 'copilot_m365', 'Power AutomateSet steps': 'PowerAutomate',
              'Copilot StudioAgents that act': 'CopilotStudio'}
APP_ICONS = {'Teams': 'teams', 'Excel': 'excel', 'SharePoint': 'sharepoint', 'Outlook': 'outlook', 'Word': 'word', 'OneDrive': 'onedrive'}


def app_chip(d, ox, oy, L, name):
    ico = APP_ICONS.get(name)
    if ico:
        paste_icon(L, ico, ox + 52, oy + 50, 48)
        d.text((ox + 90, oy + 50), name, font=F(28, 's'), fill=INK, anchor='lm')
    else:
        d.text((ox + 145, oy + 50), name, font=F(30, 's'), fill=INK, anchor='mm')


def title_in(d, ox, oy, text, size=30, w='s', col=INK):
    d.text((ox, oy), text, font=F(size, w), fill=col)


# ----------------------------------------------------------------- intro
def s0(fr, t):
    a = ap(t, 0.2, 0.8)
    brand_frame(fr, a)
    fr.text(150, 300, 'Copilot, explained', 110, 'db', INK, a)
    fr.text(150, 450, 'Three practical questions for the', 40, 'm', INK, ap(t, 0.7, 0.8))
    fr.text(150, 504, 'Chief Nurse Directorate', 40, 's', TEAL, ap(t, 0.7, 0.8))

    def ic(L, d, ox, oy):
        paste_icon(L, 'copilot', ox + 70, oy + 70, 130)
    fr.layer(150, 120, 140, 140, ap(t, 0.4, 0.8), ic)
    fr.text(400, 990, 'Examples are illustrative. Admin use only, never patient data.', 24, 'm', MUTED, ap(t, 1.2, 0.8))


def brand_frame(fr, a):
    """CUH template look: logo top right, values line, blue square + pale panel along the bottom."""
    if a <= 0:
        return

    def fn(L, d, ox, oy):
        paste_icon(L, 'cuh', ox + W - 220, oy + 130, 170)
        for i, (wd, col) in enumerate([('Together', TEAL), ('Safe', INK), ('Kind', INK), ('Excellent', INK)]):
            d.text((ox + W - 150, oy + 560 + i * 44), wd, font=F(34, 'b'), fill=col, anchor='ra')
        d.rectangle((ox, oy + 820, ox + W, oy + H), fill=(230, 238, 236))
        d.rectangle((ox + W - 560, oy + 820, ox + W - 380, oy + H), fill=TEAL)
    fr.layer(0, 0, W, H, a, fn, pad=0)


# ----------------------------------------------------------------- scene 1
def s1(fr, t):
    out1 = 18.7
    # inbox
    a = vis(t, -0.2, out1)
    rows = [('Rota team', 'Service update: changes to rota requests', '08:31'),
            ('Learning & development', 'Reminder: mandatory training dates', 'Yesterday'),
            ('Estates', 'Car park resurfacing next week', 'Yesterday'),
            ('Ward 12 team', 'Thank you for Friday!', 'Fri')]

    def inbox(d, ox, oy, L):
        ic_mail(d, ox + 52, oy + 50, 34, TEAL)
        d.text((ox + 86, oy + 50), 'Inbox', font=F(32, 's'), fill=INK, anchor='lm')
        d.text((ox + 780, oy + 50), 'Monday 08:47', font=F(22, 'm'), fill=MUTED, anchor='rm')
        for i, (who, subj, when) in enumerate(rows):
            y = oy + 100 + i * 108
            if i == 0:
                hp = ap(t, 2.16, 0.6)
                d.rounded_rectangle((ox + 20, y, ox + 800, y + 96), 14, fill=mix(WHITE, TEAL_L, hp))
                d.rounded_rectangle((ox + 20, y, ox + 26, y + 96), 3, fill=mix(WHITE, TEAL, hp))
            d.text((ox + 48, y + 22), who, font=F(24, 's' if i == 0 else 'm'), fill=INK if i == 0 else MUTED)
            d.text((ox + 48, y + 56), subj, font=F(24, 'r'), fill=INK if i == 0 else MUTED)
            d.text((ox + 780, y + 22), when, font=F(20, 'm'), fill=MUTED, anchor='ra')
            if i < 3:
                d.line((ox + 30, y + 104, ox + 790, y + 104), fill=(236, 240, 243), width=2)
    fr.card(150, 170, 820, 560, a, content=inbox)

    # "3 pages" pill
    pa = vis(t, 4.64, out1, 0.35)

    def pages(L, d, ox, oy):
        pill(d, ox, oy, '3 pages', 22, 's', AMBER, AMBER_L)
    fr.layer(820, 290, 140, 44, pa, pages, pad=10)

    # sticky note
    fr.card(560, 650, 440, 130, vis(t, 6.16, out1), fill=AMBER_L, r=12,
            content=lambda d, ox, oy, L: [d.text((ox + 28, oy + 28), 'Ward managers need', font=F(28, 's'), fill=AMBER),
                                           d.text((ox + 28, oy + 70), 'the gist by lunchtime', font=F(28, 's'), fill=AMBER)])

    # calendar
    def cal(d, ox, oy, L):
        ic_cal(d, ox + 56, oy + 85, 44, BLUE)
        d.text((ox + 104, oy + 48), 'Thursday 10:00', font=F(24, 'm'), fill=MUTED)
        d.text((ox + 104, oy + 84), 'Staff induction review', font=F(34, 's'), fill=INK)
    fr.card(1040, 170, 730, 170, vis(t, 9.04, out1), content=cal)

    frags = [(13.28, 'mail', 'Email', '"I\'ll pick up the handbook refresh."'),
             (14.08, 'chat', 'Teams chat', '"Can supervision slots move to the 17th?"'),
             (15.28, 'doc', 'Shared document', 'Actions v3  ·  Owner: ?')]
    for i, (t0, icon, src, txt) in enumerate(frags):
        def fc(d, ox, oy, L, icon=icon, src=src, txt=txt):
            if icon == 'chat':
                paste_icon(L, 'teams', ox + 50, oy + 55, 44)
            else:
                ICONS[icon](d, ox + 50, oy + 55, 34, MUTED)
            d.text((ox + 92, oy + 22), src, font=F(20, 'm'), fill=MUTED)
            d.text((ox + 92, oy + 52), txt, font=F(26, 'r'), fill=INK)
        fr.card(1040 + (i % 2) * 40, 380 + i * 128, 690, 108, vis(t, t0, out1), content=fc)

    # question badge
    def qb(L, d, ox, oy):
        badge(d, ox + 34, oy + 34, 34, AMBER)
        d.text((ox + 34, oy + 34), '?', font=F(40, 'b'), fill=WHITE, anchor='mm')
    fr.layer(1730, 520, 68, 68, vis(t, 15.9, out1, 0.4), qb, pad=10)

    fr.text(W / 2, 860, 'Sound familiar?', 46, 'ds', INK, vis(t, 17.52, out1), anchor='mt')

    # not "what is AI"
    out2 = 21.6
    fr.text(W / 2, 330, "This isn't a video about", 40, 'm', MUTED, vis(t, 18.95, out2), anchor='mt')
    wa = vis(t, 19.2, out2)
    fr.text(W / 2, 430, '"What is AI?"', 110, 'db', INK, wa, anchor='mt')
    sp = ap(t, 20.9, 0.45) * fo(t, out2)
    if sp > 0:
        def strike(L, d, ox, oy):
            line_prog(d, [(ox, oy + 24), (ox + 740, oy + 10)], ap(t, 20.9, 0.45), RED, 10)
        fr.layer(590, 452, 740, 34, fo(t, out2), strike)

    # three questions
    fr.text(W / 2, 220, "It's about three practical questions", 48, 'ds', INK, ap(t, 21.9), anchor='mt')
    qs = [(24.96, TEAL, 'What can I open today?'), (26.72, BLUE, 'What could I actually use it for?'),
          (28.88, AMBER, 'Where do I go when my team needs more?')]
    for i, (t0, col, q) in enumerate(qs):
        def qc(d, ox, oy, L, i=i, col=col, q=q):
            d.rounded_rectangle((ox, oy, ox + 500, oy + 14), 7, fill=col)
            d.rectangle((ox, oy + 7, ox + 500, oy + 14), fill=WHITE)
            badge(d, ox + 70, oy + 100, 40, col)
            d.text((ox + 70, oy + 100), str(i + 1), font=F(40, 'b'), fill=WHITE, anchor='mm')
            for j, ln in enumerate(wrap(q, F(40, 'ds'), 420)):
                d.text((ox + 40, oy + 170 + j * 52), ln, font=F(40, 'ds'), fill=INK)
        fr.card(150 + i * 560, 360, 500, 340, ap(t, t0), content=qc)


# ----------------------------------------------------------------- scene 2
def s2(fr, t):
    header(fr, t, 'Question 1', 1, ap(t, -0.3))
    o1 = 5.75
    # account -> copilot
    def acct(d, ox, oy, L):
        badge(d, ox + 80, oy + 100, 44, BLUE_L, 'mail', BLUE, 40)
        d.text((ox + 150, oy + 100), 'NHS email account', font=F(36, 's'), fill=INK, anchor='lm')
    fr.card(260, 420, 600, 200, vis(t, 1.9, o1), content=acct)
    pa = ap(t, 3.8, 0.7) * fo(t, o1)
    if pa > 0:
        def arr(L, d, ox, oy):
            e = line_prog(d, [(ox, oy + 20), (ox + 190, oy + 20)], ap(t, 3.8, 0.7), TEAL, 6)
            if e and ap(t, 3.8, 0.7) > 0.3:
                arrowhead(d, (ox, oy + 20), e, TEAL, 22)
        fr.layer(885, 500, 200, 40, fo(t, o1), arr)

    def cop(d, ox, oy, L):
        paste_icon(L, 'copilot', ox + 80, oy + 100, 84)
        d.text((ox + 150, oy + 100), 'Copilot', font=F(40, 's'), fill=INK, anchor='lm')
        pc = ap(t, 5.0, 0.4)
        if pc > 0:
            badge(d, ox + 520, oy + 100, 30 * pc, GREEN, 'check' if pc > 0.6 else None, isz=40)
    fr.card(1110, 420, 600, 200, vis(t, 4.8, o1), content=cop)
    fr.text(W / 2, 700, "You've already got it.", 42, 'ds', TEAL, vis(t, 4.9, o1), anchor='mt')

    # two doors
    o2 = 12.15
    def browser(d, ox, oy, L):
        paste_icon(L, 'copilot', ox + 56, oy + 52, 44)
        d.text((ox + 92, oy + 32), 'In your browser', font=F(30, 's'), fill=INK)
        d.rounded_rectangle((ox + 36, oy + 96, ox + 604, oy + 150), 27, fill=(240, 243, 246))
        ic_lock(d, ox + 66, oy + 118, 20, MUTED)
        d.text((ox + 90, oy + 123), 'copilot.cloud.microsoft', font=F(26, 'm'), fill=INK, anchor='lm')
        for k in range(3):
            d.rounded_rectangle((ox + 36, oy + 180 + k * 34, ox + 36 + [420, 520, 300][k], oy + 198 + k * 34), 9, fill=(233, 237, 241))
    fr.card(240, 260, 640, 320, vis(t, 6.0, o2), content=browser)

    def teams(d, ox, oy, L):
        paste_icon(L, 'teams', ox + 56, oy + 52, 46)
        d.text((ox + 92, oy + 32), 'In Teams', font=F(30, 's'), fill=INK)
        d.rounded_rectangle((ox + 36, oy + 90, ox + 170, oy + 290), 14, fill=(240, 243, 246))
        for k, lab in enumerate(['Chat', 'Calendar', 'Copilot']):
            y = oy + 108 + k * 58
            on = lab == 'Copilot'
            if on:
                d.rounded_rectangle((ox + 44, y - 8, ox + 162, y + 40), 10, fill=mix((240, 243, 246), TEAL_L, ap(t, 8.4, 0.5)))
            d.text((ox + 58, y + 16), lab, font=F(20, 's' if on else 'm'), fill=TEAL if on else MUTED, anchor='lm')
        for k in range(4):
            d.rounded_rectangle((ox + 200, oy + 110 + k * 40, ox + 200 + [360, 300, 380, 220][k], oy + 128 + k * 40), 9, fill=(233, 237, 241))
    fr.card(1040, 260, 640, 320, vis(t, 7.96, o2), content=teams)

    sa = vis(t, 9.5, o2)
    if sa > 0:
        def conv(L, d, ox, oy):
            p = ap(t, 9.5, 0.6)
            line_prog(d, [(ox + 320, oy), (ox + 320, oy + 60), (ox + 700, oy + 60), (ox + 700, oy + 110)], p, LINE, 4)
            line_prog(d, [(ox + 1120, oy), (ox + 1120, oy + 60), (ox + 700, oy + 60)], p, LINE, 4)
        fr.layer(240, 590, 1440, 120, sa, conv)

        def signin(L, d, ox, oy):
            d.rounded_rectangle((ox, oy, ox + 600, oy + 90), 45, fill=TEAL)
            ic_person(d, ox + 60, oy + 46, 36, WHITE)
            d.text((ox + 100, oy + 45), 'Sign in with your work account', font=F(30, 's'), fill=WHITE, anchor='lm')
        fr.layer(660, 710, 600, 90, sa, signin)
    fr.text(W / 2, 850, "That's it.", 36, 'ds', INK, vis(t, 11.44, o2), anchor='mt')

    # tenant
    o3 = 28.75
    ta = vis(t, 12.4, o3)
    tp = ap(t, 15.0, 0.7)
    fr.text(W / 2, lerp(330, 150, tp), '"tenant"', int(lerp(110, 60, tp)), 'db', BLUE, ta, anchor='mt', dy=0)
    fr.text(W / 2, 250, 'just means the Microsoft work environment you step into with your NHS account', 30, 'm', MUTED, vis(t, 15.4, o3), anchor='mt')
    ra = vis(t, 15.6, o3)

    def you(L, d, ox, oy):
        badge(d, ox + 60, oy + 60, 58, BLUE_L)
        ic_person(d, ox + 60, oy + 62, 56, BLUE)
        d.text((ox + 60, oy + 140), 'You', font=F(28, 's'), fill=INK, anchor='mt')
    fr.layer(150, 500, 120, 180, ra, you)

    def key(L, d, ox, oy):
        p = ap(t, 16.2, 0.8)
        line_prog(d, [(ox, oy + 60), (ox + 400, oy + 60)], p, BLUE, 4)
        if p > 0.95:
            arrowhead(d, (ox, oy + 60), (ox + 400, oy + 60), BLUE, 18)
        if p > 0.2:
            pill(d, ox + 200, oy + 4, 'NHS account', 22, 's', BLUE, BLUE_L, anchor='c')
    fr.layer(290, 500, 410, 90, ra, key)

    def region(L, d, ox, oy):
        d.rounded_rectangle((ox, oy, ox + 1080, oy + 470), 30, fill=(230, 238, 236))
        dashed_rect(d, (ox, oy, ox + 1080, oy + 470), TEAL, 3, r=30)
        d.text((ox + 36, oy + 30), 'Your work environment', font=F(28, 's'), fill=TEAL)
    fr.layer(720, 360, 1080, 470, ra, region)
    apps = ['Outlook', 'Teams', 'Word', 'Excel', 'SharePoint', 'OneDrive']
    for i, name in enumerate(apps):
        cx, cy = 780 + (i % 3) * 330, 450 + (i // 3) * 140
        fr.card(cx, cy, 290, 100, vis(t, 16.6 + 0.28 * i, o3), r=16,
                content=lambda d, ox, oy, L, name=name: app_chip(d, ox, oy, L, name))
    pa2 = vis(t, 20.9, o3)

    def prot(L, d, ox, oy):
        badge(d, ox + 40, oy + 40, 40, TEAL, 'shield', isz=40)
        ic_check(d, ox + 40, oy + 38, 26, TEAL, 4)
        pill(d, ox + 96, oy + 18, 'Enterprise data protection', 24, 's', WHITE, TEAL)
    fr.layer(1260, 740, 500, 80, pa2, prot)
    fr.text(1260, 878, "What you type isn't used to train the underlying AI models", 26, 'm', INK, vis(t, 25.9, o3), anchor='mt')

    # licence label tip
    o4 = 99
    fr.layer(160, 190, 200, 50, vis(t, 28.96, o4), lambda L, d, ox, oy: pill(d, ox, oy, 'Quick tip', 24, 's', AMBER, AMBER_L), pad=10)
    prem = ap(t, 38.56, 0.4)

    def home(d, ox, oy, L):
        d.rectangle((ox, oy + 90, ox + 760, oy + 92), fill=(236, 240, 243))
        paste_icon(L, 'copilot', ox + 56, oy + 45, 40)
        d.text((ox + 90, oy + 45), 'Copilot  ·  Home', font=F(24, 's'), fill=MUTED, anchor='lm')
        badge(d, ox + 100, oy + 190, 52, BLUE_L)
        ic_person(d, ox + 100, oy + 192, 50, BLUE)
        d.text((ox + 180, oy + 136), 'Your name', font=F(34, 's'), fill=INK)
        lab = 'M365 Copilot (Premium)' if prem > 0.5 else 'M365 Copilot (Basic)'
        col, bg = (AMBER, AMBER_L) if prem > 0.5 else (TEAL, TEAL_L)
        pill(d, ox + 180, oy + 202, lab, 22, 's', col, bg)
        ring = ap(t, 31.2, 0.6)
        if ring > 0:
            pw = pill_w(lab, 22, 's')
            pul = 4 + 3 * math.sin(t * 4)
            d.rounded_rectangle((ox + 170 - pul, oy + 192 - pul, ox + 190 + pw + pul, oy + 250 + pul), 30, outline=mix(WHITE, AMBER, ring), width=4)
        d.text((ox + 380, oy + 340), 'How can I help today?', font=F(30, 'ds'), fill=INK, anchor='mm')
        d.rounded_rectangle((ox + 60, oy + 400, ox + 700, oy + 470), 35, outline=LINE, width=2)
        d.text((ox + 96, oy + 435), 'Ask anything…', font=F(22, 'r'), fill=MUTED, anchor='lm')
    fr.card(160, 270, 760, 520, vis(t, 29.2, o4), content=home)

    def basic(d, ox, oy, L):
        paste_icon(L, 'copilot', ox + 640, oy + 100, 90)
        pill(d, ox + 36, oy + 34, 'Basic', 26, 's', TEAL, TEAL_L)
        d.text((ox + 36, oy + 110), 'Comes with your NHS account', font=F(32, 's'), fill=INK)
    fr.card(1020, 300, 720, 200, ap(t, 35.36), content=basic)

    def premium(d, ox, oy, L):
        paste_icon(L, 'copilot_m365', ox + 640, oy + 100, 100)
        pill(d, ox + 36, oy + 34, 'Premium', 26, 's', AMBER, AMBER_L)
        d.text((ox + 36, oy + 110), 'The paid licence', font=F(32, 's'), fill=INK)
    fr.card(1020, 560, 720, 200, ap(t, 38.56), content=premium)


# ----------------------------------------------------------------- scene 3
PROMPT1 = [('Using', None), ('this update,', 'mat'), ('write a', None), ('100-word', 'len'), ('briefing for', None),
           ('ward managers.', 'who'), ('Keep the', None), ('dates, actions and contact details exactly as written.', 'keep'),
           ('And', None), ("flag anything that's unclear.", 'gap')]
TAGS1 = [('mat', 19.36, BLUE, 'The material'), ('who', 20.88, (0, 150, 160), "Who's reading"), ('len', 22.48, PURPLE, 'How long'),
         ('keep', 23.68, AMBER, "What mustn't change"), ('gap', 25.2, RED, 'Point out the gaps')]


def s3(fr, t):
    header(fr, t, 'Question 2  ·  trying Basic', 2, 1.0)
    o1 = 27.3
    f = F(30, 'm'); lh = 44
    sent = ap(t, 17.15, 0.6)

    # source doc
    def doc(d, ox, oy, L):
        ic_doc(d, ox + 52, oy + 56, 40, BLUE)
        d.text((ox + 92, oy + 38), 'Service update', font=F(30, 's'), fill=INK)
        pill(d, ox + 36, oy + 104, 'Approved  ·  no patient data', 20, 's', GREEN, GREEN_L)
        for k in range(10):
            d.rounded_rectangle((ox + 36, oy + 180 + k * 38, ox + 36 + [420, 380, 440, 300, 410, 430, 360, 400, 250, 390][k], oy + 194 + k * 38), 7, fill=(233, 237, 241))
        d.text((ox + 36, oy + 580), 'Page 1 of 3', font=F(20, 'm'), fill=MUTED)
    fr.card(120, 170, 500, 640, vis(t, -0.2, 17.4), content=doc)

    # annotations list (replaces doc)
    for i, (tag, t0, col, lab) in enumerate(TAGS1):
        def an(L, d, ox, oy, col=col, lab=lab):
            d.ellipse((ox, oy + 6, ox + 28, oy + 34), fill=col)
            d.text((ox + 48, oy + 20), lab, font=F(34, 's'), fill=INK, anchor='lm')
        fr.layer(150, 260 + i * 100, 480, 44, vis(t, t0, o1), an)
    fr.text(150, 190, 'What you gave it', 26, 's', MUTED, vis(t, 17.6, o1))

    # chat window
    laid, th = layout_rich(PROMPT1, f, 900, lh)
    nch = chars_of(laid) * clamp((t - 6.8) / (16.6 - 6.8))
    hl = {tag: (col, 0.55 * ap(t, t0, 0.4)) for tag, t0, col, lab in TAGS1}

    def chat(d, ox, oy, L):
        paste_icon(L, 'copilot', ox + 66, oy + 62, 54)
        d.text((ox + 110, oy + 36), 'Copilot Chat', font=F(28, 's'), fill=INK)
        d.text((ox + 110, oy + 76), 'Signed in with your work account', font=F(20, 'm'), fill=MUTED)
        d.line((ox, oy + 120, ox + 1060, oy + 120), fill=(236, 240, 243), width=2)
        # input box
        by = oy + 520
        d.rounded_rectangle((ox + 30, by, ox + 1030, by + 230), 22, outline=mix(LINE, TEAL, ap(t, 6.6, 0.4) * (1 - sent)), width=3)
        if ap(t, 3.4, 0.4) > 0:
            pill(d, ox + 56, by + 20, 'service-update.docx', 20, 's', BLUE, mix(WHITE, BLUE_L, ap(t, 3.4, 0.4)))
        if sent < 1:
            if t > 6.6:
                draw_rich(d, ox + 56, by + 74, laid, f, mix(INK, WHITE, sent), nchars=nch, line_h=lh, cursor=(t < 17.0 and int(t * 3) % 2 == 0))
        if sent > 0:
            yb = lerp(by + 60, oy + 150, sent)
            bub_h = th + 50
            d.rounded_rectangle((ox + 100, yb, ox + 1030, yb + bub_h), 22, fill=mix(WHITE, (234, 243, 250), sent))
            draw_rich(d, ox + 130, yb + 26, laid, f, mix(WHITE, INK, sent), hl=hl, line_h=lh)
        # send arrow button
        d.ellipse((ox + 960, by + 160, ox + 1010, by + 210), fill=mix(LINE, TEAL, ap(t, 16.6, 0.3)))
        d.polygon([(ox + 975, by + 172), (ox + 998, by + 185), (ox + 975, by + 198)], fill=WHITE)
    fr.card(700, 150, 1060, 790, vis(t, -0.2, o1), content=chat)

    # compare phase
    tags2 = {'date': (35.12, 'Dates'), 'name': (35.84, 'Names'), 'contact': (36.68, 'Contact details')}
    hl2 = {k: (GREEN, 0.5 * ap(t, v[0], 0.4)) for k, v in tags2.items()}
    orig = [('From', None), ('Monday 6 January', 'date'), ('all rota requests will move to the new online form and the paper form will be withdrawn.', None),
            ('Ward managers', 'name'), ('are asked to share this with their teams by', None), ('Friday 20 December.', 'date'),
            ('Queries to the rota team on', None), ('ext. 4471.', 'contact'), ('Arrangements for bank staff will follow in a separate update.', None)]
    draft = [('From', None), ('Monday 6 January,', 'date'), ('rota requests move to the new online form, and the paper form goes.', None),
             ('Ward managers:', 'name'), ('please share with your teams by', None), ('Friday 20 December.', 'date'),
             ('Questions: rota team,', None), ('ext. 4471.', 'contact')]
    f2 = F(28, 'r'); lh2 = 42
    lo, _ = layout_rich(orig, f2, 660, lh2)
    ld, _ = layout_rich(draft, f2, 660, lh2)

    def oc(d, ox, oy, L):
        ic_doc(d, ox + 50, oy + 50, 34, BLUE)
        d.text((ox + 84, oy + 50), 'Original update', font=F(28, 's'), fill=INK, anchor='lm')
        draw_rich(d, ox + 40, oy + 110, lo, f2, INK, hl=hl2, line_h=lh2)
    fr.card(120, 200, 740, 600, ap(t, 31.8), content=oc)

    def dc(d, ox, oy, L):
        paste_icon(L, 'copilot', ox + 50, oy + 50, 40)
        d.text((ox + 84, oy + 50), 'Draft briefing', font=F(28, 's'), fill=INK, anchor='lm')
        pill(d, ox + 520, oy + 32, '~100 words', 18, 's', PURPLE, PURPLE_L)
        n = chars_of(ld) * clamp((t - 28.0) / 1.6)
        draw_rich(d, ox + 40, oy + 110, ld, f2, INK, nchars=n, hl=hl2, line_h=lh2)
        if t > 29.6:
            fa = ap(t, 29.6, 0.4)
            d.rounded_rectangle((ox + 30, oy + 430, ox + 710, oy + 560), 16, fill=mix(WHITE, RED_L, fa))
            ic_flag(d, ox + 66, oy + 470, 28, mix(WHITE, RED, fa))
            d.text((ox + 96, oy + 455), 'Unclear: the update doesn\'t say', font=F(24, 's'), fill=mix(WHITE, RED, fa))
            d.text((ox + 96, oy + 492), 'whether bank staff are included.', font=F(24, 's'), fill=mix(WHITE, RED, fa))
    fr.card(1060, 200, 740, 600, ap(t, 27.7), content=dc)

    ca = ap(t, 31.9, 0.6)
    if ca > 0:
        def cmp_(L, d, ox, oy):
            pill(d, ox + 100, oy, 'Check it side by side', 24, 's', INK, (230, 235, 240), anchor='c')
        fr.layer(860, 150, 200, 50, ca, cmp_, pad=200)
    x = 560
    for k, (t0, lab) in tags2.items():
        def ck(L, d, ox, oy, lab=lab):
            badge(d, ox + 24, oy + 24, 22, GREEN, 'check', isz=30)
            d.text((ox + 58, oy + 24), lab, font=F(28, 's'), fill=GREEN, anchor='lm')
        fr.layer(x, 840, 320, 50, ap(t, t0, 0.35), ck)
        x += {'date': 220, 'name': 230, 'contact': 300}[k]

    ba = ap(t, 37.84)

    def ban(L, d, ox, oy):
        d.rounded_rectangle((ox, oy, ox + 760, oy + 76), 38, fill=INK)
        ic_person(d, ox + 50, oy + 40, 32, WHITE)
        d.text((ox + 88, oy + 38), "Your briefing. You're the one sending it.", font=F(28, 's'), fill=WHITE, anchor='lm')
    fr.layer(580, 940, 760, 76, ba, ban)


# ----------------------------------------------------------------- scene 4
S4OFF = 21.76   # the closing lines of scene 4 start this much later than in v1


def shift4(t):
    if t < 31.0:
        return t
    return max(31.0, t - S4OFF)


D_A = dict(open=32.1, close=42.95, scan=35.4, scan_d=1.6, hl=37.0, spot=38.5, fly=40.75, land=41.75, row=1, col=2,
           tag='Original source  ·  Meeting notes', title='Staff induction review: meeting notes',
           meta='Meeting notes  ·  Tue 2 Dec  ·  Ward 12 seminar room',
           lines=['Present: ward manager, practice educator, team lead, two staff nurses',
                  '1.  Induction handbook: practice educator to refresh by 14 Jan',
                  ('2.  Supervision slots: ward manager to book. 10 Jan moved to ', '17 Jan', ''),
                  '3.  New-starter checklist: draft on the team site',
                  '4.  Next review: Thursday 10:00'],
           keyline=2, strike=(0, ('2.  Supervision slots: ward manager to book. ', '10 Jan')))
D_B = dict(open=42.9, close=48.9, scan=44.5, scan_d=0.9, hl=45.45, spot=46.2, fly=47.1, land=47.95, row=2, col=1,
           tag='Original source  ·  Shared document', title='New-starter checklist (draft)',
           meta='Shared document  ·  Ward team site  ·  edited 5 Dec',
           lines=['Purpose: one page for a new starter\'s first two weeks',
                  ('Owner:  ', 'Team lead', ''),
                  'Due: 24 Jan',
                  'Status: draft v0.3, comments welcome',
                  '[ ]  Welcome and building tour',
                  '[ ]  IT accounts and email'],
           keyline=1)


PROMPT2 = [('Find the actions agreed for the staff induction review. List the owner and due date for each, and link me to where it came from.', None)]


def s4(fr, t):
    header(fr, t, 'Question 2  ·  going further with Premium', 2, 1.0)
    o1 = 16.85

    def cal(d, ox, oy, L):
        ic_cal(d, ox + 46, oy + 55, 36, BLUE)
        d.text((ox + 86, oy + 30), 'Thursday 10:00', font=F(20, 'm'), fill=MUTED)
        d.text((ox + 86, oy + 58), 'Staff induction review', font=F(28, 's'), fill=INK)
    fr.card(120, 130, 480, 110, vis(t, -0.2, o1), content=cal)
    fr.layer(640, 150, 480, 74, vis(t, 2.3, o1), lambda L, d, ox, oy: [paste_icon(L, 'copilot_m365', ox + 34, oy + 37, 70), pill(d, ox + 84, oy + 12, 'Premium  ·  the paid licence', 24, 's', AMBER, AMBER_L)], pad=10)

    cx, cy = 960, 610
    srcs = [(10.08, 'mail', 'Emails', 480, 450), (10.76, 'chat', 'Chats', 1440, 450),
            (11.48, 'cal', 'Meetings', 480, 770), (12.24, 'doc', 'Files', 1440, 770)]
    ha = vis(t, 6.6, o1)
    if ha > 0:
        def bound(L, d, ox, oy):
            ba = ap(t, 12.76, 0.6)
            if ba > 0:
                col = mix(BG, TEAL, ba)
                d.rounded_rectangle((ox, oy, ox + 1320, oy + 560), 34, fill=mix(BG, (230, 238, 236), ba))
                dashed_rect(d, (ox, oy, ox + 1320, oy + 560), col, 3, r=34)
            for t0, icon, lab, sx, sy in srcs:
                p = ap(t, t0 + 0.2, 0.6)
                if p > 0:
                    a_ = (sx - 300 + (140 if sx < cx else -140), sy - 320)
                    b_ = (cx - 300, cy - 320)
                    line_prog(d, [(ox + a_[0], oy + a_[1]), (ox + b_[0], oy + b_[1])], p, (176, 204, 226), 4)
                    if t > 13.0:
                        q = ((t - 13.0) * 0.6 + srcs.index((t0, icon, lab, sx, sy)) * 0.25) % 1
                        px, py = lerp(ox + a_[0], ox + b_[0], q), lerp(oy + a_[1], oy + b_[1], q)
                        d.ellipse((px - 7, py - 7, px + 7, py + 7), fill=TEAL)
        fr.layer(300, 320, 1320, 560, ha, bound)
    fr.layer(960 - 260, 296, 520, 50, vis(t, 12.9, o1), lambda L, d, ox, oy: pill(d, ox + 260, oy, 'Only what you can already open', 24, 's', WHITE, TEAL, anchor='c'), pad=40)

    def hub(L, d, ox, oy):
        d.ellipse((ox + 4, oy + 4, ox + 176, oy + 176), fill=WHITE, outline=(214, 224, 234), width=3)
        paste_icon(L, 'copilot', ox + 90, oy + 92, 104)
        d.text((ox + 90, oy + 200), 'Copilot', font=F(28, 's'), fill=INK, anchor='mt')
    fr.layer(cx - 90, cy - 90, 180, 240, ha, hub)
    for t0, icon, lab, sx, sy in srcs:
        fr.card(sx - 140, sy - 50, 280, 100, vis(t, t0, o1, 0.4), r=18,
                content=lambda d, ox, oy, L, icon=icon, lab=lab: [ICONS[icon](d, ox + 60, oy + 50, 38, TEAL), d.text((ox + 100, oy + 50), lab, font=F(30, 's'), fill=INK, anchor='lm')])
    for sx in (60, 1660):
        fr.card(sx, 560, 200, 110, vis(t, 14.7, o1) * 0.85, r=16, fill=(233, 237, 241), shadow_on=False,
                content=lambda d, ox, oy, L: [ic_lock(d, ox + 40, oy + 52, 34, MUTED), d.text((ox + 72, oy + 34), "Not yours", font=F(22, 's'), fill=MUTED),
                                               d.text((ox + 72, oy + 62), 'to open', font=F(22, 's'), fill=MUTED)])

    # prompt + table
    o2 = 35.15
    ts = shift4(t)
    f = F(32, 'm'); lh = 46
    laid, th = layout_rich(PROMPT2, f, 1300, lh)
    n = chars_of(laid) * clamp((t - 17.8) / (24.4 - 17.8))
    TY = 140 + th + 100

    def pr(d, ox, oy, L):
        draw_rich(d, ox + 40, oy + 32, laid, f, INK, nchars=n, line_h=lh, cursor=(t < 24.6 and int(t * 3) % 2 == 0))
    fr.card(260, 140, 1400, th + 64, vis(t, 16.65, 31.9, d2=0.3), fill=(234, 243, 250), content=pr)

    rows = [['Refresh the induction handbook', 'Practice educator', '14 Jan', 'Email'],
            ['Book supervision slots', 'Ward manager', '10 or 17 Jan?', 'Meeting notes'],
            ['Draft new-starter checklist', 'No owner', '24 Jan', 'Shared doc']]
    fixA = ap(t, D_A['land'], 0.3)
    fixB = ap(t, D_B['land'], 0.3)
    if fixA > 0.5:
        rows[1][2] = '17 Jan'
    if fixB > 0.5:
        rows[2][1] = 'Team lead'
    flags = {(1, 2): (27.7, fixA), (2, 1): (29.1, fixB)}

    # demo: 0 = full table, 1 = source document on the left, compact table on the right
    dm = vis(t, 31.9, 48.9, 0.6, 0.6)

    def cell_style(d, r, k, val, x, y, size):
        fill = INK
        if (r, k) in flags and ap(t, flags[(r, k)][0], 0.4) > 0:
            fa = ap(t, flags[(r, k)][0], 0.4); fx = flags[(r, k)][1]
            bgc = mix(mix(WHITE, AMBER_L, fa), GREEN_L, fx)
            fill = mix(mix(INK, AMBER, fa), GREEN, fx)
            tw_ = tw(val, F(size, 's'))
            d.rounded_rectangle((x - 12, y - 29 * size / 28, x + tw_ + 14, y + 29 * size / 28), 12, fill=bgc)
        d.text((x, y), val, font=F(size, 's' if k else 'm'), fill=fill, anchor='lm')

    colx = [40, 560, 860, 1080]
    pulse = {0: 49.2, 1: 49.8, 2: 50.4}

    def table(d, ox, oy, L):
        for k, h in enumerate(['Action', 'Owner', 'Due', 'Source']):
            if k == 3 and ap(t, 26.3, 0.4) <= 0:
                continue
            d.text((ox + colx[k], oy + 36), h, font=F(22, 's'), fill=MUTED)
        d.line((ox + 30, oy + 80, ox + 1370, oy + 80), fill=(230, 235, 240), width=2)
        for r, row in enumerate(rows):
            y = oy + 96 + r * 100
            if ap(t, 25.2 + r * 0.25, 0.4) <= 0:
                continue
            for k, val in enumerate(row):
                if k == 3:
                    sa = ap(t, 26.3 + r * 0.2, 0.4)
                    if sa > 0:
                        act = (r == 1 and 31.4 < t < 32.3)
                        pu = clamp(1 - abs(t - pulse[r] - 0.3) / 0.45) if t > 48.9 else 0
                        if r == 0 and 26.6 < t < 28.4:
                            pu = max(pu, vis(t, 26.6, 28.4, 0.3, 0.3))
                        pw = pill_w(val + '  ↗', 22)
                        if pu > 0:
                            d.rounded_rectangle((ox + colx[k] - 6, y + 4, ox + colx[k] + pw + 6, y + 60), 26, outline=mix(WHITE, BLUE, pu), width=3)
                        pill(d, ox + colx[k], y + 10, val + '  ↗', 22, 's', WHITE if act else BLUE, BLUE if act else mix(WHITE, BLUE_L, sa))
                    continue
                cell_style(d, r, k, val, ox + colx[k], y + 33, 28)
            if r < 2:
                d.line((ox + 30, y + 86, ox + 1370, y + 86), fill=(240, 243, 246), width=2)
    fr.card(260, TY, 1400, 420, vis(ts, 25.1, o2) * (1 - dm), content=table)

    # email preview as the table builds: each row has a real source behind it
    def mail_peek(d, ox, oy, L):
        ic_mail(d, ox + 40, oy + 40, 28, BLUE)
        d.text((ox + 74, oy + 22), 'Email  ·  from Practice educator  ·  28 Nov', font=F(20, 's'), fill=MUTED)
        d.text((ox + 74, oy + 52), '"I\'ll have the refreshed handbook ready by 14 Jan."', font=F(24, 'm'), fill=INK)
    fr.card(260 + colx[3] - 420, TY + 440, 700, 96, vis(t, 26.7, 28.6, 0.35, 0.35) * (1 - dm), r=16, content=mail_peek)

    # compact table on the right while a source document is open
    ccx = [28, 345, 545]
    CX0, CY0, CW = 1120, 280, 740

    def ctable(d, ox, oy, L):
        d.text((ox + 28, oy + 30), 'Actions table', font=F(24, 's'), fill=INK)
        paste_icon(L, 'copilot', ox + CW - 44, oy + 40, 34)
        for k, h in enumerate(['Action', 'Owner', 'Due']):
            d.text((ox + ccx[k], oy + 84), h, font=F(20, 's'), fill=MUTED)
        d.line((ox + 20, oy + 118, ox + CW - 20, oy + 118), fill=(230, 235, 240), width=2)
        for r, row in enumerate(rows):
            y = oy + 130 + r * 86
            short = ['Refresh induction handbook', 'Book supervision slots', 'Draft new-starter checklist'][r]
            d.text((ox + ccx[0], y + 30), short, font=F(22, 'm'), fill=INK, anchor='lm')
            for k in (1, 2):
                cell_style(d, r, k, row[k], ox + ccx[k], y + 30, 22)
            if r < 2:
                d.line((ox + 20, y + 72, ox + CW - 20, y + 72), fill=(240, 243, 246), width=2)
    fr.card(CX0, CY0, CW, 400, dm, content=ctable)

    def cell_xy(r, k, key):
        return CX0 + ccx[k] + tw(key, F(22, 's')) / 2, CY0 + 130 + r * 86 + 30

    # the source documents themselves
    DX, DY, DW, DH = 70, 150, 1010, 620
    for D in (D_A, D_B):
        pa = vis(t, D['open'], D['close'], 0.5, 0.5)
        if pa <= 0:
            continue
        lines = D['lines']; kl = D['keyline']
        scan = ap(t, D['scan'], D['scan_d'])           # Copilot reading down the page
        hl = ap(t, D['hl'], 0.4)                        # the line it settles on
        spot = ap(t, D['spot'], 0.4)                    # the value it picks out
        fB = F(27, 'm'); fBs = F(27, 's'); LY0 = 236; LH = 62
        kinfo = {}

        def doc(L, d, ox, oy, D=D, lines=lines, kl=kl, scan=scan, hl=hl, spot=spot):
            s_, m_ = shadow(DW, DH, 22)
            L.alpha_composite(s_, (ox - m_, oy - m_ + 8))
            d.rounded_rectangle((ox, oy, ox + DW, oy + DH), 22, fill=WHITE, outline=(214, 224, 234), width=2)
            pill(d, ox + 28, oy + 22, D['tag'], 20, 's', WHITE, BLUE)
            ic_doc(d, ox + 46, oy + 104, 32, BLUE)
            d.text((ox + 84, oy + 90), D['title'], font=F(30, 's'), fill=INK)
            d.text((ox + 84, oy + 132), D['meta'], font=F(21, 'm'), fill=MUTED)
            d.line((ox + 28, oy + 186, ox + DW - 28, oy + 186), fill=LINE, width=2)
            # reading bar
            if 0 < scan < 1 or (scan >= 1 and hl < 1):
                j = min(kl, scan * kl) if scan < 1 else kl
                yb = oy + LY0 + j * LH
                d.rounded_rectangle((ox + 20, yb - 8, ox + DW - 20, yb + 44), 10, fill=(232, 242, 252))
                d.rectangle((ox + 20, yb - 8, ox + 26, yb + 44), fill=BLUE)
            for j, ln in enumerate(lines):
                y = oy + LY0 + j * LH; x = ox + 48
                if j == kl and hl > 0:
                    d.rounded_rectangle((ox + 20, y - 8, ox + 20 + (DW - 40) * hl, y + 44), 10, fill=(255, 241, 196))
                if isinstance(ln, tuple):
                    pre, key, post = ln
                    d.text((x, y), pre, font=fB, fill=INK)
                    kx = x + tw(pre, fB)
                    d.text((kx, y), key, font=fBs, fill=INK)
                    if D.get('strike'):
                        sx0, sw = D['strike']
                        sxa = x + tw(sw[0], fB); sxb = sxa + tw(sw[1], fB)
                        if spot > 0:
                            d.line((sxa, y + 17, sxa + (sxb - sxa) * spot, y + 17), fill=RED, width=3)
                    if spot > 0:
                        d.rounded_rectangle((kx - 6, y - 5, kx + tw(key, fBs) + 6, y + 38), 8, outline=mix(WHITE, GREEN, spot), width=3)
                    d.text((kx + tw(key, fBs), y), post, font=fB, fill=INK)
                    kinfo['k'] = (kx - ox + tw(key, fBs) / 2, y - oy + 17, key)
                else:
                    d.text((x, y), ln, font=fB, fill=INK if j else MUTED)
            # Copilot tag on the reading bar
            if 0 < scan:
                j = min(kl, scan * kl)
                yb = oy + LY0 + j * LH
                paste_icon(L, 'copilot', ox + DW - 38, int(yb + 18), 26)
        fr.layer(DX, DY, DW, DH, pa, doc)
        # the value travels from the document into the table
        cn = ap(t, D['fly'], 0.9)
        if 'k' in kinfo and cn > 0 and t < D['land'] + 0.35:
            kx, ky, key = kinfo['k']
            sx, sy = DX + kx, DY + ky
            ex, ey = cell_xy(D['row'], D['col'], key)
            e_ = ease_io(cn)
            x_ = lerp(sx, ex, e_); y_ = lerp(sy, ey, e_) - 80 * math.sin(math.pi * e_)
            cw = tw(key, F(26, 's')) + 36

            def chip(L, d, ox, oy, key=key, cw=cw):
                d.rounded_rectangle((ox, oy, ox + cw, oy + 50), 14, fill=WHITE, outline=GREEN, width=3)
                d.text((ox + cw / 2, oy + 25), key, font=F(26, 's'), fill=GREEN, anchor='mm')
            fr.layer(x_ - cw / 2, y_ - 25, cw, 50, fo(t, D['land'], 0.3), chip, pad=30)

    # what's happening, in words, under the document
    cap = [(35.4, 40.5, 'Copilot reads the notes and finds the line about supervision slots'),
           (40.6, 42.8, 'The date it found goes straight into the table'),
           (44.5, 48.6, 'The shared document names the owner, so that goes in too')]
    for c0, c1, txt in cap:
        fr.text(DX + DW / 2, DY + DH + 34, txt, 26, 's', BLUE, vis(t, c0, c1, 0.35, 0.3), anchor='mt')

    # cursor clicks the meeting-notes link
    if 30.8 < t < 32.3:
        p = ap(t, 30.8, 0.65)
        tx_ = 260 + colx[3] + pill_w('Meeting notes  ↗', 22) / 2; ty_ = TY + 96 + 100 + 32
        x0, y0 = lerp(1560, tx_, p), lerp(1000, ty_, p)

        def cur(L, d, ox, oy):
            if t > 31.5:
                rr = 10 + 40 * ap(t, 31.5, 0.5)
                d.ellipse((ox + 20 - rr, oy + 20 - rr, ox + 20 + rr, oy + 20 + rr), outline=mix(WHITE, BLUE, 1 - ap(t, 31.5, 0.5)), width=4)
            d.polygon([(ox + 20, oy + 20), (ox + 20, oy + 58), (ox + 30, oy + 48), (ox + 38, oy + 64), (ox + 44, oy + 61), (ox + 37, oy + 46), (ox + 50, oy + 46)], fill=INK, outline=WHITE)
        fr.layer(x0 - 20, y0 - 20, 80, 80, min(ap(t, 30.8, 0.25), fo(t, 32.0, 0.3)), cur)

    def ready(L, d, ox, oy):
        d.rounded_rectangle((ox, oy, ox + 420, oy + 72), 36, fill=GREEN)
        ic_check(d, ox + 46, oy + 36, 34, WHITE, 5)
        d.text((ox + 80, oy + 36), 'Ready for Thursday', font=F(28, 's'), fill=WHITE, anchor='lm')
    fr.layer(750, 960, 420, 72, vis(ts, 33.24, o2), ready)

    # request form
    fA = F(28, 'r')
    w1 = "Every week I pull actions from emails, chats and documents before our service-improvement meetings."
    w2 = 'Less time hunting, fewer missed actions, better-prepared meetings.'
    l1 = wrap(w1, fA, 1000); l2 = wrap(w2, fA, 1000)

    def typed(lines, p):
        total = sum(len(x) for x in lines); n = int(total * clamp(p)); out = []
        for x in lines:
            out.append(x[:max(0, n)]); n -= len(x)
        return out

    def form(d, ox, oy, L):
        paste_icon(L, 'copilot_m365', ox + 90, oy + 76, 80)
        d.text((ox + 150, oy + 44), 'Request: Microsoft 365 Copilot (Premium licence)', font=F(32, 's'), fill=INK)
        d.text((ox + 150, oy + 94), 'Through the CUH ServiceNow request desk', font=F(22, 'm'), fill=MUTED)
        for k, (lab, lines, t0, t1) in enumerate([("What's the work?", l1, 38.6, 41.9), ('Why would it help?', l2, 42.16, 44.2)]):
            y = oy + 170 + k * 230
            d.text((ox + 50, y), lab, font=F(24, 's'), fill=INK)
            act = t0 - 0.3 < ts < t1 + 0.3
            d.rounded_rectangle((ox + 50, y + 44, ox + 1150, y + 184), 16, outline=TEAL if act else LINE, width=3 if act else 2)
            for j, ln in enumerate(typed(lines, (ts - t0) / (t1 - t0))):
                d.text((ox + 74, y + 66 + j * 42), ln, font=fA, fill=INK)
    fr.card(360, 200, 1200, 680, ap(ts, 35.5), content=form)
    fr.layer(800, 912, 320, 50, ap(ts, 36.0), lambda L, d, ox, oy: pill(d, ox + 160, oy, 'Describe the work need', 24, 's', AMBER, AMBER_L, anchor='c'), pad=60)


# ----------------------------------------------------------------- scene 5
def s5(fr, t):
    header(fr, t, 'Question 3  ·  agents', 3, 1.0)

    def agent(d, ox, oy, L):
        badge(d, ox + 90, oy + 100, 54, PURPLE, 'spark', isz=56)
        d.text((ox + 170, oy + 70), 'Agent', font=F(40, 'ds'), fill=INK)
        d.text((ox + 170, oy + 124), 'A reusable assistant with one job', font=F(26, 'm'), fill=MUTED)
    fr.card(640, 210, 640, 200, vis(t, 1.7, 15.0), content=agent)

    secs = [('1', 'Welcome', None), ('2', 'Your first week', None), ('3', 'Training', None), ('3.2', 'Who runs induction training', 's32'),
            ('4', 'Supervision', None), ('4.1', 'Supervision template', 's41')]
    hlt = {'s41': 23.6, 's32': 24.5}

    def hb(d, ox, oy, L):
        ic_doc(d, ox + 50, oy + 52, 38, BLUE)
        d.text((ox + 86, oy + 52), 'Induction handbook', font=F(28, 's'), fill=INK, anchor='lm')
        pill(d, ox + 36, oy + 100, 'Approved', 20, 's', GREEN, GREEN_L)
        for k, (n, lab, tag) in enumerate(secs):
            y = oy + 170 + k * 70
            sub = '.' in n
            if tag and ap(t, hlt[tag], 0.4) > 0:
                d.rounded_rectangle((ox + 24, y - 10, ox + 456, y + 50), 12, fill=mix(WHITE, PURPLE_L, ap(t, hlt[tag], 0.4)))
            d.text((ox + (70 if sub else 40), y + 20), n, font=F(22, 's'), fill=MUTED, anchor='lm')
            d.text((ox + (130 if sub else 90), y + 20), lab, font=F(22 if sub else 26, 'm' if sub else 's'), fill=INK, anchor='lm')
    fr.card(100, 200, 480, 640, ap(t, 5.9), content=hb)

    # builder
    fj = F(24, 'r')
    job = wrap("Answer new starters' induction questions, using our handbook only.", fj, 480)

    def builder(d, ox, oy, L):
        d.text((ox + 40, oy + 40), 'Agent Builder', font=F(32, 's'), fill=INK)
        pill(d, ox + 40, oy + 92, 'At CUH: needs Premium to build', 20, 's', AMBER, AMBER_L)
        y = oy + 170
        d.text((ox + 40, y), 'Job', font=F(22, 's'), fill=MUTED)
        d.rounded_rectangle((ox + 40, y + 36, ox + 560, y + 146), 14, outline=LINE, width=2)
        p = clamp((t - 17.9) / 1.8)
        n = int(sum(len(x) for x in job) * p)
        for j, ln in enumerate(job):
            d.text((ox + 60, y + 54 + j * 36), ln[:max(0, n)], font=fj, fill=INK); n -= len(ln)
        y = oy + 350
        d.text((ox + 40, y), 'Knowledge', font=F(22, 's'), fill=MUTED)
        d.rounded_rectangle((ox + 40, y + 36, ox + 560, y + 110), 14, outline=LINE, width=2)
        ka = ap(t, 20.6, 0.4)
        if ka > 0:
            pill(d, ox + 58, y + 52, 'Induction handbook (approved)', 20, 's', BLUE, mix(WHITE, BLUE_L, ka))
        y = oy + 500
        tp = ap(t, 22.0, 0.3)
        d.rounded_rectangle((ox + 40, y, ox + 240, y + 64), 32, fill=mix(LINE, GREEN, tp))
        d.text((ox + 140, y + 32), 'Test it', font=F(24, 's'), fill=WHITE, anchor='mm')
    fr.card(640, 170, 600, 620, ap(t, 15.3), content=builder)

    la = ap(t, 20.1, 0.6)
    if la > 0:
        def link(L, d, ox, oy):
            e = line_prog(d, [(ox, oy), (ox + 40, oy), (ox + 40, oy + 50), (ox + 90, oy + 50)], la, BLUE, 4)
            if la > 0.95:
                arrowhead(d, (ox + 40, oy + 50), (ox + 90, oy + 50), BLUE, 14)
        fr.layer(582, 545, 100, 60, 1, link)

    # chat
    def chat(d, ox, oy, L):
        d.text((ox + 30, oy + 36), 'New starters ask', font=F(26, 's'), fill=INK)
        items = [(11.15, 'q', "Where's the supervision template?"), (22.1, 'a', 'Section 4.1 of the handbook.', 'Source: 4.1'),
                 (13.0, 'q', 'Who organises induction training?'), (22.8, 'a', 'The practice education team.', 'Source: 3.2')]
        y = oy + 96
        for it in items:
            a_ = ap(t, it[0], 0.4)
            if a_ <= 0:
                y += 112 if it[1] == 'q' else 150
                continue
            if it[1] == 'q':
                lines = wrap(it[2], F(22, 'm'), 340)
                hh = 26 + 32 * len(lines)
                d.rounded_rectangle((ox + 20, y, ox + 380, y + hh), 16, fill=mix(WHITE, (236, 240, 243), a_))
                for j, ln in enumerate(lines):
                    d.text((ox + 38, y + 14 + j * 32), ln, font=F(22, 'm'), fill=mix(WHITE, INK, a_))
                y += 112
            else:
                d.rounded_rectangle((ox + 60, y, ox + 440, y + 110), 16, fill=mix(WHITE, PURPLE_L, a_))
                d.text((ox + 80, y + 16), it[2], font=F(22, 'm'), fill=mix(WHITE, INK, a_))
                sa = ap(t, 23.5 if '4.1' in it[3] else 24.4, 0.4)
                if sa > 0:
                    pill(d, ox + 80, y + 56, it[3] + '  ↗', 18, 's', PURPLE, mix(PURPLE_L, WHITE, sa))
                y += 150
    fr.card(1300, 200, 470, 640, ap(t, 11.0), content=chat)

    def chk(L, d, ox, oy):
        d.rounded_rectangle((ox, oy, ox + 520, oy + 72), 36, fill=INK)
        ic_check(d, ox + 46, oy + 36, 34, WHITE, 5)
        d.text((ox + 80, oy + 36), 'People can check for themselves', font=F(26, 's'), fill=WHITE, anchor='lm')
    fr.layer(700, 900, 520, 72, ap(t, 26.6), chk)


# ----------------------------------------------------------------- scene 6
def node(fr, x, y, a, icon, title, sub=None, col=TEAL, colL=TEAL_L, w=320, h=180):
    def c(d, ox, oy, L):
        badge(d, ox + w / 2, oy + 56, 36, colL, icon, col, 34)
        d.text((ox + w / 2, oy + 112), title, font=F(26, 's'), fill=INK, anchor='mt')
        if sub:
            d.text((ox + w / 2, oy + 146), sub, font=F(20, 'm'), fill=MUTED, anchor='mt')
    fr.card(x, y, w, h, a, content=c)


def s6(fr, t):
    lab = 'Question 3  ·  when your team needs more'
    header(fr, t, lab, 3, 1.0)
    # staircase
    o0 = 6.8
    steps = [('Copilot Chat', 'Basic', TEAL, TEAL_L), ('Copilot', 'Premium', TEAL, TEAL_L), ('Agent Builder', 'Simple agents', PURPLE, PURPLE_L),
             ('Power Automate', 'Set steps', BLUE, BLUE_L), ('Copilot Studio', 'Agents that act', AMBER, AMBER_L)]
    for i, (n, s, col, colL) in enumerate(steps):
        h = 150 + i * 80
        hi = (i == 3 and ap(t, 3.7, 0.4) > 0)

        def st(d, ox, oy, L, n=n, s=s, col=col, colL=colL, h=h, hi=hi):
            d.rectangle((ox, oy, ox + 320, oy + 12), fill=col)
            ico = STEP_ICONS.get(n + s)
            if ico:
                paste_icon(L, ico, ox + 270, oy + h - 46, 56 if ico != 'copilot_m365' else 62)
            d.text((ox + 24, oy + 40), n, font=F(28, 's'), fill=INK)
            d.text((ox + 24, oy + 82), s, font=F(22, 'm'), fill=col)
        a_ = vis(t, 0.1 + 0.35 * i, o0)
        fr.card(150 + i * 335, 860 - h, 320, h, a_, r=14, border=(col if hi else None), bw=5, content=st)
    fr.text(150, 200, 'Bigger needs, bigger tools', 48, 'ds', INK, vis(t, 0.0, o0))

    # power automate flow
    o1 = 13.75
    xs = [150, 590, 1030, 1470]
    nodes = [(7.04, 'doc', 'Draft briefing', 'from Copilot Chat', TEAL, TEAL_L), (9.04, 'list', 'SharePoint list', 'item added', BLUE, BLUE_L),
             (11.5, 'person', 'Reviewer', 'asked to approve', BLUE, BLUE_L), (12.56, 'check', 'Approved', 'or sent back', GREEN, GREEN_L)]
    fr.layer(150, 180, 120, 120, vis(t, 7.0, o1), lambda L, d, ox, oy: paste_icon(L, 'PowerAutomate', ox + 50, oy + 55, 96))
    fr.text(280, 200, 'Power Automate', 48, 'ds', BLUE, vis(t, 7.0, o1))
    fr.text(280, 270, 'A set sequence of steps', 30, 'm', MUTED, vis(t, 7.2, o1))
    fa = vis(t, 7.0, o1)
    if fa > 0:
        def links(L, d, ox, oy):
            for i in range(3):
                p = ap(t, nodes[i + 1][0] - 0.5, 0.5)
                a_, b_ = (ox + xs[i] + 330 - 150, oy), (ox + xs[i + 1] - 10 - 150, oy)
                e = line_prog(d, [a_, b_], p, (180, 196, 214), 5)
                if p > 0.9:
                    arrowhead(d, a_, b_, (180, 196, 214), 18)
            # token
            if t > 9.0:
                q = clamp((t - 8.6) / 4.2)
                X = lerp(ox + xs[0] + 160 - 150, ox + xs[3] + 160 - 150, q)
                d.ellipse((X - 12, oy - 12, X + 12, oy + 12), fill=TEAL)
        fr.layer(150, 590, 1660, 1, fa, links, pad=40)
    for i, (t0, icon, tt, sub, col, colL) in enumerate(nodes):
        node(fr, xs[i], 500, vis(t, t0, o1, 0.4), icon, tt, sub, col, colL)
    fr.text(W / 2, 790, 'If the steps are always the same, a flow can do it on its own.', 32, 'm', INK, vis(t, 12.9, o1), anchor='mt')

    # studio
    o2 = 22.75
    fr.layer(150, 180, 120, 120, vis(t, 14.0, o2), lambda L, d, ox, oy: paste_icon(L, 'CopilotStudio', ox + 50, oy + 55, 96))
    fr.text(280, 200, 'Copilot Studio', 48, 'ds', AMBER, vis(t, 14.0, o2))
    fr.text(280, 270, 'An agent that actually does things', 30, 'm', MUTED, vis(t, 14.2, o2))
    nodes2 = [(15.2, 'chat', 'A colleague asks', 'in plain language', AMBER, AMBER_L), (18.6, 'list', 'Collects details', 'the request', AMBER, AMBER_L),
              (20.28, 'doc', 'Creates a record', 'in the right place', AMBER, AMBER_L), (21.36, 'person', 'Passes it on', 'a person decides', BLUE, BLUE_L)]
    sa = vis(t, 15.0, o2)
    if sa > 0:
        def links2(L, d, ox, oy):
            for i in range(3):
                p = ap(t, nodes2[i + 1][0] - 0.4, 0.4)
                a_, b_ = (ox + xs[i] + 330 - 150, oy), (ox + xs[i + 1] - 10 - 150, oy)
                line_prog(d, [a_, b_], p, (226, 200, 160), 5)
                if p > 0.9:
                    arrowhead(d, a_, b_, (226, 200, 160), 18)
        fr.layer(150, 590, 1660, 1, sa, links2, pad=40)
    for i, (t0, icon, tt, sub, col, colL) in enumerate(nodes2):
        node(fr, xs[i], 500, vis(t, t0, o2, 0.4), icon, tt, sub, col, colL)
    fr.text(W / 2, 790, 'Useful when people need to describe a request or ask questions along the way.', 32, 'm', INK, vis(t, 16.5, o2), anchor='mt')

    # route
    o3 = 32.1
    fr.text(W / 2, 220, 'A route still taking shape at CUH', 48, 'ds', INK, vis(t, 22.96, o3), anchor='mt')
    fr.layer(W / 2 - 120, 300, 240, 50, vis(t, 24.4, o3), lambda L, d, ox, oy: pill(d, ox + 120, oy, 'In development', 22, 's', AMBER, AMBER_L, anchor='c'), pad=40)
    route = [(27.12, 'Your department', 'support', TEAL, TEAL_L, 'person'), (28.72, 'Innovation team', 'review', PURPLE, PURPLE_L, 'spark'),
             (30.44, 'AI Steering Group', 'consideration', BLUE, BLUE_L, 'shield')]
    ra = vis(t, 23.0, o3)
    if ra > 0:
        def rl(L, d, ox, oy):
            for i in range(2):
                p = ap(t, route[i + 1][0] - 0.5, 0.6)
                dashed(d, (ox + 520 * i + 110, oy), (ox + 520 * (i + 1) - 110, oy), (190, 184, 174), 4, 14, 10, p)
        fr.layer(440, 560, 1040, 1, ra, rl, pad=40)
    for i, (t0, tt, sub, col, colL, icon) in enumerate(route):
        def rc(L, d, ox, oy, tt=tt, sub=sub, col=col, colL=colL, icon=icon):
            badge(d, ox + 200, oy + 90, 86, colL, icon, col, 70)
            d.text((ox + 200, oy + 205), tt, font=F(32, 's'), fill=INK, anchor='mt')
            d.text((ox + 200, oy + 250), sub, font=F(24, 'm'), fill=MUTED, anchor='mt')
        fr.layer(240 + i * 520, 470, 400, 300, vis(t, t0, o3, 0.45), rc)

    # idea card
    rows = [(33.68, 'The task as it is today'), (35.92, "What you'd want the agent to do"), (37.64, 'Where a person still makes the decision')]

    def idea(d, ox, oy, L):
        d.text((ox + 50, oy + 44), 'The best way to start: describe your idea', font=F(34, 's'), fill=INK)
        for i, (t0, lab) in enumerate(rows):
            a_ = ap(t, t0, 0.4)
            if a_ <= 0:
                continue
            y = oy + 140 + i * 140
            hi = i == 2
            d.rounded_rectangle((ox + 40, y, ox + 1160, y + 110), 18, fill=mix(WHITE, BLUE_L if hi else (242, 245, 247), a_))
            badge(d, ox + 100, y + 55, 30, mix(WHITE, BLUE if hi else TEAL, a_))
            if hi:
                ic_person(d, ox + 100, y + 57, 30, WHITE)
            else:
                d.text((ox + 100, y + 55), str(i + 1), font=F(28, 'b'), fill=WHITE, anchor='mm')
            d.text((ox + 160, y + 55), lab, font=F(32, 's'), fill=mix(WHITE, INK, a_), anchor='lm')
    fr.card(360, 220, 1200, 600, ap(t, 32.3), content=idea)


# ----------------------------------------------------------------- scene 7
def s7(fr, t):
    header(fr, t, 'Ground rules', 0, 1.0)
    o1 = 16.75
    fr.text(150, 170, 'Whichever tool you use', 48, 'ds', INK, vis(t, 0.0, o1))
    rules = [(3.36, 'shield', TEAL, TEAL_L, 'Work account, approved material', ['Sign in with your NHS account', 'Use approved, non-patient content']),
             (6.64, 'lock', AMBER, AMBER_L, 'Admin work only', ['No patient information', 'No clinical decisions']),
             (12.88, 'check', GREEN, GREEN_L, 'Check before you use it', ['Dates, names, sources', "You're responsible for what goes out"])]
    sub_t = {('Admin work only', 0): 8.44, ('Admin work only', 1): 10.28}
    for i, (t0, icon, col, colL, ttl, subs) in enumerate(rules):
        def rc(d, ox, oy, L, icon=icon, col=col, colL=colL, ttl=ttl, subs=subs):
            badge(d, ox + 80, oy + 90, 50, colL, icon, col, 46)
            for j, ln in enumerate(wrap(ttl, F(36, 'ds'), 440)):
                d.text((ox + 40, oy + 170 + j * 46), ln, font=F(36, 'ds'), fill=INK)
            for j, s in enumerate(subs):
                y = oy + 290 + j * 56
                tt = sub_t.get((ttl, j))
                if tt is not None and ap(t, tt, 0.4) > 0:
                    d.rounded_rectangle((ox + 28, y - 8, ox + 472, y + 42), 12, fill=mix(WHITE, colL, ap(t, tt, 0.4)))
                d.text((ox + 40, y + 17), s, font=F(24, 'm'), fill=INK if tt else MUTED, anchor='lm')
        fr.card(150 + i * 560, 290, 500, 440, vis(t, t0, o1), content=rc)

    fr.text(150, 170, 'So, those three questions', 48, 'ds', INK, ap(t, 17.04))
    qa = [(19.12, 20.72, TEAL, 'What can I open today?', 'Copilot, with your NHS account'),
          (23.28, 24.72, BLUE, 'What could I use it for?', 'Briefings, meeting prep, the repetitive bits of admin'),
          (28.32, 30.88, AMBER, 'Where do I go when my team needs more?', 'Premium through ServiceNow. Bigger ideas: your department and the Innovation team')]
    for i, (tq, ta_, col, q, a) in enumerate(qa):
        y = 290 + i * 210

        def qc(d, ox, oy, L, i=i, col=col, q=q):
            badge(d, ox + 60, oy + 85, 34, col)
            d.text((ox + 60, oy + 85), str(i + 1), font=F(34, 'b'), fill=WHITE, anchor='mm')
            for j, ln in enumerate(wrap(q, F(30, 's'), 480)):
                d.text((ox + 116, oy + 85 - (len(wrap(q, F(30, 's'), 480)) - 1) * 20 + j * 40), ln, font=F(30, 's'), fill=INK, anchor='lm')
        fr.card(150, y, 640, 170, ap(t, tq), content=qc)

        def ac(d, ox, oy, L, col=col, a=a):
            lines = wrap(a, F(30, 'm'), 860)
            for j, ln in enumerate(lines):
                d.text((ox + 40, oy + 85 - (len(lines) - 1) * 21 + j * 42), ln, font=F(30, 'm'), fill=INK, anchor='lm')
            d.rectangle((ox, oy + 20, ox + 8, oy + 150), fill=col)
        fr.card(830, y, 940, 170, ap(t, ta_), fill=PAPER, content=ac)


# ----------------------------------------------------------------- outro
def s8(fr, t):
    brand_frame(fr, ap(t, 0.0, 0.6))
    fr.text(150, 150, 'Three things to try this week', 64, 'db', INK, ap(t, 0.2, 0.7))
    items = [(TEAL, TEAL_L, 'person', 'Check the label under your name on the Copilot home page'),
             (BLUE, BLUE_L, 'doc', 'Turn one approved, non-patient update into a briefing, then check it'),
             (AMBER, AMBER_L, 'list', 'If your work needs more, request Premium through ServiceNow')]
    for i, (col, colL, icon, txt) in enumerate(items):
        def c(d, ox, oy, L, col=col, colL=colL, icon=icon, txt=txt):
            badge(d, ox + 70, oy + 65, 40, colL, icon, col, 38)
            d.text((ox + 140, oy + 65), txt, font=F(30, 's'), fill=INK, anchor='lm')
        fr.card(150, 290 + i * 160, 1200, 130, ap(t, 0.7 + 0.45 * i), content=c)
    fr.text(150, 900, 'Copilot, explained  ·  Video 1', 26, 's', INK, ap(t, 2.0, 0.7))


SCENES = {0: s0, 1: s1, 2: s2, 3: s3, 4: s4, 5: s5, 6: s6, 7: s7, 8: s8}
