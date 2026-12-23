"""RAFIQ setup reel: 1080x1920, 30 fps, beat-matched to music.py (120 BPM).
usage: python3 video.py en|ar [frames-only t1,t2,...]"""
import sys, json, math, subprocess, os
from multiprocessing import Pool
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import mock as M

LANG = sys.argv[1] if len(sys.argv) > 1 else 'en'
FPS = 30
T = 33.0
END = 29.0
CW, CH = 1080, 1920
SW = 560                       # phone screen width
S = SW / M.W                   # capture -> screen scale
SH = round((M.H + M.SB) * S)   # 1266
BZ = 16                        # bezel
PW, PH = SW + 2 * BZ, SH + 2 * BZ
PX, PY = (CW - PW) // 2, 548   # phone top-left at rest
INK = (11, 11, 12)
GOLD = (226, 168, 17)

# ---------------- screens ----------------
def build_screens():
    raw = {}
    for n in ['01_welcome', '02_cash', '03_salary', '04_debts', '05_ready', '07_today',
              '08_paste', '10_found', '12_logged', '13_payments']:
        raw[n] = M.cap(n)
    raw.update(safari=M.safari(), share=M.share_sheet(), share_hl=M.share_sheet(True), add_home=M.add_home(),
               home0=M.home(False), automation=M.automation(), new_auto=M.new_auto(),
               new_auto_hl=M.new_auto(True), tr0=M.transaction(False), tr1=M.transaction(True),
               action=M.action(), pay0=M.pay(False), pay1=M.pay(True),
               notes1=M.notes(1), notes2=M.notes(2), notes3=M.notes(3))
    out = {}
    for k, im in raw.items():
        out[k] = M.with_status(im).resize((SW, SH), Image.LANCZOS)
    return out


SCR = build_screens()
ICON = M.mark(round(128 * S))
SHEET_TOP = {'share': 470, 'add_home': 80, 'new_auto': 80}

TL = [(0.0, '07_today', 'cut'), (2.0, 'safari', 'cut'), (3.0, 'share', 'sheet'), (4.0, 'share_hl', 'cut'),
      (4.25, 'add_home', 'sheet'), (5.0, 'home0', 'fade'), (6.5, '01_welcome', 'zoom'),
      (7.5, '02_cash', 'push'), (8.5, '03_salary', 'push'), (9.5, '04_debts', 'push'),
      (10.5, '05_ready', 'push'), (11.5, '07_today', 'fade'),
      (14.0, 'automation', 'cut'), (15.0, 'new_auto', 'sheet'), (16.0, 'new_auto_hl', 'cut'),
      (16.25, 'tr0', 'push'), (17.0, 'tr1', 'cut'), (18.0, 'action', 'push'),
      (19.5, 'pay0', 'cut'), (20.5, 'pay1', 'fade'), (21.5, 'notes1', 'cut'), (22.0, 'notes2', 'fade'),
      (22.5, 'notes3', 'fade'), (24.0, '08_paste', 'cut'), (25.0, '10_found', 'fade'),
      (26.0, '12_logged', 'fade'), (27.0, '13_payments', 'scroll')]
BIG = {2.0, 6.5, 14.0, 24.0}
TAPS = [(3.0, M.SAFARI_SHARE), (4.0, M.SHARE_ADD), (5.0, M.ADD_BTN), (6.5, M.RAFIQ_SLOT),
        (7.5, (369, 735)), (8.5, (369, 561)), (9.5, (369, 687)), (10.5, (369, 921)), (11.5, (369, 564)),
        (15.0, M.AUTO_PLUS), (16.0, M.TR_TAP), (17.0, M.RUN_NOW), (18.0, M.NEXT_BTN), (19.5, M.DONE_BTN),
        (25.0, (483, 1494)), (26.0, (369, 1494))]
POP_T = 5.5
# Arabic screens put buttons in other places: taps.json (from the capture script) holds their centres, keyed by time.
_tj = os.path.join(M.CAP, 'taps.json')
if os.path.exists(_tj):
    _tp = {float(k): tuple(v) for k, v in json.load(open(_tj)).items()}
    TAPS = [(t, _tp.get(t, xy)) for t, xy in TAPS]

CAPS = {
 'en': [(0.0, '', 'Set up RAFIQ.', '3 steps. Under a minute.'),
        (2.0, '1/3', 'Add it to your Home Screen.', 'Open it in Safari. Tap Share.'),
        (4.0, None, None, 'Tap Add to Home Screen.'),
        (5.0, None, None, 'RAFIQ is on your phone.'),
        (6.5, '2/3', 'Set it up.', 'Open RAFIQ.'),
        (7.5, None, None, 'Cash now. Salary. Debts.'),
        (11.5, None, None, 'Your safe number for today.'),
        (14.0, '3/3', 'Log Apple Pay automatically.', 'Shortcuts app: Automation, +.'),
        (16.0, None, None, 'Pick Transaction.'),
        (16.25, None, None, 'Your cards. Run Immediately.'),
        (18.0, None, None, 'Append to Note: RAFIQ inbox.'),
        (19.5, None, None, 'Now pay as usual.'),
        (21.5, None, None, 'Each payment lands in the note.'),
        (24.0, '3/3', 'Paste it once a day.', '+, Apple Pay import, Paste.'),
        (25.0, None, None, 'RAFIQ reads the shop and amount.'),
        (26.0, None, None, 'Logged. No typing.')],
 'ar': [(0.0, '', 'جهّزوا RAFIQ.', '3 خطوات. أقل من دقيقة.'),
        (2.0, '1/3', 'حطّوه على الشاشة الرئيسية.', 'افتحوه على Safari، واضغطوا مشاركة.'),
        (4.0, None, None, 'اضغطوا Add to Home Screen.'),
        (5.0, None, None, 'صار RAFIQ على تلفونكم.'),
        (6.5, '2/3', 'جهّزوه.', 'افتحوا RAFIQ.'),
        (7.5, None, None, 'المصاري اللي معكم، الراتب، الديون.'),
        (11.5, None, None, 'هاد المبلغ الآمن تصرفوه اليوم.'),
        (14.0, '3/3', 'Apple Pay بيتسجّل لحاله.', 'افتحوا Shortcuts، وبعدين Automation و +.'),
        (16.0, None, None, 'اختاروا Transaction.'),
        (16.25, None, None, 'بطاقاتكم، و Run Immediately.'),
        (18.0, None, None, 'أضيفوا Append to Note على RAFIQ inbox.'),
        (19.5, None, None, 'ادفعوا عادي.'),
        (21.5, None, None, 'كل دفعة بتنكتب بالملاحظة.'),
        (24.0, '3/3', 'الصقوها مرة باليوم.', 'اضغطوا +، وبعدين Apple Pay import و Paste.'),
        (25.0, None, None, 'RAFIQ بيقرا المحل والمبلغ.'),
        (26.0, None, None, 'انسجّلت. بدون كتابة.')]}
ENDTXT = {'en': ('Free. Smart. Private.', 'No sign-up. Stays on your phone.'),
          'ar': ('مجاني. ذكي. خاص.', 'بدون تسجيل. بيضل على تلفونكم.')}
AR = LANG == 'ar'


def ease(x):
    x = min(1, max(0, x))
    return 1 - (1 - x) ** 3


def ease_back(x):
    x = min(1, max(0, x))
    c = 1.4
    return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2


# ---------------- type ----------------
def tfont(size):
    return M.F(size, 800, 'Alexandria') if AR else M.F(size, 600, 'Unbounded')


def sfont(size):
    return M.F(size, 400, 'ReadexPro')


def dtext(d, xy, s, f, fill, anchor):
    if AR:
        d.text(xy, s, font=f, fill=fill, anchor=anchor, direction='rtl', language='ar')
    else:
        d.text(xy, s, font=f, fill=fill, anchor=anchor)


def tlen(d, s, f):
    return d.textlength(s, font=f, direction='rtl', language='ar') if AR else d.textlength(s, font=f)


def wrap(d, s, f, maxw):
    words, lines, cur = s.split(' '), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if tlen(d, t, f) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    lines.append(cur)
    return lines


def title_layer(chip, title):
    im = Image.new('RGBA', (CW, 400), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    y = 40
    if chip:
        f = M.F(26, 600, 'Unbounded')
        w = d.textlength(chip, font=f) + 44
        d.rounded_rectangle((CW / 2 - w / 2, y, CW / 2 + w / 2, y + 52), 26, outline=GOLD + (255,), width=3)
        d.text((CW / 2, y + 27), chip, font=f, fill=GOLD + (255,), anchor='mm')
    y += 92
    f = tfont(64 if AR else 58)
    body = title[:-1] if title.endswith('.') else title
    lines = wrap(d, body, f, 940)
    if len(lines) == 2:
        ws = body.split(' ')
        best = min(range(1, len(ws)), key=lambda k: max(tlen(d, ' '.join(ws[:k]), f), tlen(d, ' '.join(ws[k:]), f)))
        lines = [' '.join(ws[:best]), ' '.join(ws[best:])]
    asc = f.getmetrics()[0]
    lh = 92 if AR else 76
    for i, ln in enumerate(lines):
        yy = y + i * lh
        dtext(d, (CW / 2, yy + asc), ln, f, (255, 255, 255, 255), 'ms')
        if i == len(lines) - 1 and title.endswith('.'):
            w = tlen(d, ln, f)
            dx = CW / 2 - w / 2 - 4 if AR else CW / 2 + w / 2 + 2
            dtext(d, (dx, yy + asc), '.', f, GOLD + (255,), 'rs' if AR else 'ls')
    bottom = y + len(lines) * lh
    return im, bottom


def sub_layer(sub):
    im = Image.new('RGBA', (CW, 70), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    dtext(d, (CW / 2, 35), sub, sfont(38 if AR else 36), (196, 196, 200, 255), 'mm')
    return im


# resolve caption states
CAPSTATE = []
cur = [None, None]
for (t, chip, title, sub) in CAPS[LANG]:
    if title is not None:
        cur[0] = (t, chip, title)
    cur[1] = (t, sub)
    CAPSTATE.append((t, cur[0], cur[1]))

_tl_cache, _sub_cache = {}, {}


def get_title(c):
    k = c[0]
    if k not in _tl_cache:
        _tl_cache[k] = title_layer(c[1], c[2])
    return _tl_cache[k]


def get_sub(c):
    k = c[0]
    if k not in _sub_cache:
        _sub_cache[k] = sub_layer(c[1])
    return _sub_cache[k]


def fade_layer(im, a):
    if a >= 1:
        return im
    r, g, b, al = im.split()
    al = al.point(lambda v: int(v * a))
    return Image.merge('RGBA', (r, g, b, al))


# ---------------- background + phone ----------------
def make_bg(glow):
    im = Image.new('RGB', (CW, CH), INK)
    g = Image.new('RGB', (CW, CH), (0, 0, 0))
    gd = ImageDraw.Draw(g)
    gd.ellipse((140, 760, 940, 1700), fill=(int(120 * glow), int(86 * glow), int(8 * glow)))
    gd.ellipse((-200, -300, 500, 400), fill=(int(30 * glow), int(26 * glow), int(18 * glow)))
    g = g.filter(ImageFilter.GaussianBlur(170))
    return Image.blend(im, g, .9)


BG_LO, BG_HI = make_bg(.45), make_bg(1.0)

SCR_MASK = Image.new('L', (SW, SH), 0)
ImageDraw.Draw(SCR_MASK).rounded_rectangle((0, 0, SW - 1, SH - 1), 74, fill=255)


def make_body():
    im = Image.new('RGBA', (PW + 12, PH), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for (x0, y0, x1, y1) in [(0, 300, 8, 360), (0, 410, 8, 520), (0, 540, 8, 650), (PW + 4, 440, PW + 12, 600)]:
        d.rounded_rectangle((x0, y0, x1, y1), 3, fill=(70, 70, 76, 255))
    d.rounded_rectangle((6, 0, PW + 5, PH - 1), 90, fill=(58, 58, 64, 255))
    d.rounded_rectangle((8, 2, PW + 3, PH - 3), 88, fill=(30, 30, 34, 255))
    d.rounded_rectangle((12, 6, PW - 1, PH - 7), 84, fill=(6, 6, 7, 255))
    return im


BODY = make_body()
ISL = (6 + BZ + SW // 2 - 66, BZ + 16, 6 + BZ + SW // 2 + 66, BZ + 54)


def screen_at(t):
    idx = max(i for i, e in enumerate(TL) if e[0] <= t)
    te, key, tr = TL[idx]
    new = SCR[key]
    if key == 'home0':
        new = new.copy()
        if t >= POP_T:
            x = (t - POP_T) / .35
            sc = ease_back(x) if x < 1 else 1
            if sc > .02:
                ic = ICON.resize((max(1, round(ICON.width * sc)),) * 2, Image.LANCZOS)
                cx, cy = M.RAFIQ_SLOT[0] * S, (M.RAFIQ_SLOT[1] + M.SB) * S
                new.paste(ic, (round(cx - ic.width / 2), round(cy - ic.height / 2)), ic)
            if x > .3:
                d = ImageDraw.Draw(new)
                d.text((cx, cy + 92 * S), 'RAFIQ', font=M.F(round(22 * S), 500), fill=(255, 255, 255), anchor='mm')
    dur = {'sheet': .32, 'push': .3, 'fade': .2, 'zoom': .35, 'scroll': .4}.get(tr, 0)
    if idx == 0 or t - te >= dur or tr == 'cut':
        return new
    old = screen_at(te - 1e-4)
    e = ease((t - te) / dur)
    if tr == 'fade':
        return Image.blend(old, new, e)
    if tr == 'sheet':
        top = round((SHEET_TOP[key] + M.SB) * S)
        base = Image.blend(old, M.dim(old), e) if key != 'add_home' else old.copy()
        part = new.crop((0, top, SW, SH))
        base.paste(part, (0, round(top + (1 - e) * (SH - top))))
        return base
    if tr == 'push':
        im = old.copy()
        im.paste(M.dim(old, .35 * e), (0, 0))
        im2 = Image.new('RGB', (SW, SH))
        im2.paste(im.crop((round(SW * .3 * e), 0, SW, SH)), (0, 0))
        im2.paste(new, (round(SW * (1 - e)), 0))
        return im2
    if tr == 'scroll':
        im = Image.new('RGB', (SW, SH))
        im.paste(old, (0, -round(SH * e)))
        im.paste(new, (0, round(SH * (1 - e))))
        return im
    if tr == 'zoom':
        cx, cy = M.RAFIQ_SLOT[0] * S, (M.RAFIQ_SLOT[1] + M.SB) * S
        w0 = 128 * S
        w = w0 + (SW - w0) * e
        h = w0 + (SH - w0) * e
        x = cx + (SW / 2 - cx) * e - w / 2
        y = cy + (SH / 2 - cy) * e - h / 2
        im = old.copy()
        z = new.resize((max(1, round(w)), max(1, round(h))), Image.BILINEAR)
        m = Image.new('L', z.size, 0)
        ImageDraw.Draw(m).rounded_rectangle((0, 0, z.width - 1, z.height - 1), round(30 + 44 * e), fill=255)
        im.paste(z, (round(x), round(y)), m)
        return im
    return new


def draw_taps(scr, t):
    lay = None
    for (tt, (x, y)) in TAPS:
        dt = t - tt
        if -0.15 <= dt <= 0.45:
            if lay is None:
                lay = Image.new('RGBA', scr.size, (0, 0, 0, 0))
                d = ImageDraw.Draw(lay)
            cx, cy = x * S, (y + M.SB) * S
            if dt < 0:
                a = int(150 * (1 + dt / .15))
                r = 30
                d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(255, 255, 255, a // 2), outline=(255, 255, 255, a), width=3)
            else:
                k = dt / .45
                r = 30 + 50 * ease(k)
                a = int(230 * (1 - k))
                d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=GOLD + (a,), width=5)
                if dt < .15:
                    r2 = 30 * (1 - dt / .15 * .3)
                    d.ellipse((cx - r2, cy - r2, cx + r2, cy + r2), fill=(255, 255, 255, int(110 * (1 - dt / .15))))
    if lay is None:
        return scr
    out = scr.convert('RGBA')
    out.alpha_composite(lay)
    return out.convert('RGB')


def phone_img(t):
    scr = draw_taps(screen_at(t), t)
    body = BODY.copy()
    body.paste(scr, (6 + BZ, BZ), SCR_MASK)
    d = ImageDraw.Draw(body)
    d.rounded_rectangle(ISL, 19, fill=(0, 0, 0, 255))
    return body


# ---------------- end card ----------------
def end_layer(t):
    im = Image.new('RGBA', (CW, CH), (0, 0, 0, 0))
    k = t - END
    if k < 0:
        return None
    d = ImageDraw.Draw(im)
    sc = ease_back(k / .45)
    if sc > .02:
        s = round(220 * sc)
        ic = M.mark(s)
        im.paste(ic, (CW // 2 - s // 2, 700 - s // 2), ic)
    a = lambda dl: int(255 * ease((k - dl) / .35))
    f = M.F(132, 700, 'Unbounded')
    w = d.textlength('rafiq', font=f)
    oy = 20 * (1 - ease((k - .15) / .35))
    d.text((CW / 2 - 20, 960 + oy), 'rafiq', font=f, fill=(255, 255, 255, a(.15)), anchor='mm')
    d.text((CW / 2 - 20 + w / 2 + 4, 960 + oy), '.', font=f, fill=GOLD + (a(.15),), anchor='lm')
    t1, t2 = ENDTXT[LANG]
    f2 = tfont(56 if AR else 46)
    oy = 20 * (1 - ease((k - .35) / .35))
    dtext(d, (CW / 2, 1125 + oy), t1, f2, (255, 255, 255, a(.35)), 'mm')
    dtext(d, (CW / 2, 1212 + oy), t2, sfont(38 if AR else 36), (170, 170, 176, a(.5)), 'mm')
    logo = Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'img', 'logo-white.png')).convert('RGBA')
    logo = logo.resize((150, round(150 * logo.height / logo.width)), Image.LANCZOS)
    logo = fade_layer(logo, a(.7) / 255)
    im.alpha_composite(logo, (CW // 2 - 75, 1680))
    return im


# ---------------- frame ----------------
BEATS_FROM = 2.0


def frame(i):
    t = i / FPS
    if BEATS_FROM <= t < END + 0.5:
        ph = (t - BEATS_FROM) % .5
        g = .35 + .65 * math.exp(-ph / .16)
    else:
        g = .35
    bg = Image.blend(BG_LO, BG_HI, g).convert('RGBA')

    # phone
    if t < END + .6:
        ph = phone_img(t)
        sc = 1.0
        for (te, _, _) in TL:
            if te <= t and te >= 1.9:
                sc = 1 + (.045 if te in BIG else .016) * math.exp(-(t - te) / .11)
        if 11.5 <= t < 14.0:
            sc *= 1 + .035 * ease((t - 11.5) / 2.4)
        y = PY
        if t < .7:
            y += 900 * (1 - ease_back(t / .7))
        alpha = 1.0
        if t >= END:
            k = ease((t - END) / .45)
            y += 700 * k
            sc *= 1 - .1 * k
            alpha = 1 - k
        if abs(sc - 1) > .002:
            ph = ph.resize((round(ph.width * sc), round(ph.height * sc)), Image.BILINEAR)
        if alpha < 1:
            ph = fade_layer(ph, alpha)
        x = CW // 2 - ph.width // 2 - 3
        yy = round(y + PH / 2 - ph.height / 2)
        if yy < CH:
            bg.alpha_composite(ph, (x, max(0, yy)))

    # captions
    if t < END:
        st = [s for s in CAPSTATE if s[0] <= t][-1]
        tc, sc_ = st[1], st[2]
        lay, bottom = get_title(tc)
        k = (t - tc[0]) / .3
        oy = round(26 * (1 - ease(k)))
        a = ease(k) if tc[0] > 0 or t > .05 else 0
        if tc[0] == 0:
            a = ease((t - .15) / .4)
            oy = round(26 * (1 - a))
        top = 96
        bg.alpha_composite(fade_layer(lay, a), (0, top + oy))
        sl = get_sub(sc_)
        k2 = (t - sc_[0]) / .25
        a2 = ease(k2) if sc_[0] > 0 else ease((t - .4) / .4)
        bg.alpha_composite(fade_layer(sl, a2), (0, top + bottom + 22 + round(16 * (1 - a2))))
    e = end_layer(t)
    if e is not None:
        bg.alpha_composite(e)
    return bg.convert('RGB').tobytes()


def main():
    out = sys.argv[2] if len(sys.argv) > 2 else f'/tmp/vid/setup-{LANG}.mp4'
    if out == 'frames':
        for ts in sys.argv[3].split(','):
            t = float(ts)
            Image.frombytes('RGB', (CW, CH), frame(round(t * FPS))).save(f'/tmp/vid/f_{LANG}_{ts}.jpg', quality=88)
        return
    n = round(T * FPS)
    json.dump([t for t, _ in TAPS], open('/tmp/vid/taps.json', 'w'))
    json.dump([{'t': t, 'big': t in BIG} for t, _, tr in TL], open('/tmp/vid/cuts.json', 'w'))
    subprocess.run(['python3', '/tmp/vid/music.py', str(T), 'sfx'], check=True)
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{CW}x{CH}',
           '-r', str(FPS), '-i', '-', '-i', '/tmp/vid/music.wav', '-c:v', 'libx264', '-preset', 'slow',
           '-crf', os.environ.get('CRF', '25'), '-tune', 'animation', '-pix_fmt', 'yuv420p', '-profile:v', 'high',
           '-g', '60', '-c:a', 'aac', '-b:a', '128k', '-ar', '44100',
           '-af', 'loudnorm=I=-15:TP=-1.5:LRA=11', '-movflags', '+faststart', '-t', str(T), out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    with Pool(4) as pool:
        for b in pool.imap(frame, range(n), chunksize=6):
            p.stdin.write(b)
    p.stdin.close()
    p.wait()
    print('wrote', out, os.path.getsize(out))


if __name__ == '__main__':
    main()
