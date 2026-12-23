"""iOS-style screens for the RAFIQ setup video, drawn at 738x1565 (same as the app captures)."""
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 738, 1565
CAP = os.environ.get('RAFIQ_CAP', '/tmp/vid/cap')
MARK = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'img', 'mark.png')
FD = os.path.expanduser('~/.fonts/')

BG = (0, 0, 0)
SHEET = (28, 28, 30)
CELL = (44, 44, 46)
SEP = (58, 58, 60)
BLUE = (10, 132, 255)
GREY = (142, 142, 147)
WHITE = (255, 255, 255)
YEL = (255, 214, 10)
GREEN = (48, 209, 88)
GOLD = (226, 168, 17)

_fc = {}


def F(size, w=400, fam='ReadexPro'):
    k = (size, w, fam)
    if k not in _fc:
        f = ImageFont.truetype(FD + fam + '.ttf', size)
        try:
            f.set_variation_by_axes([w] if fam != 'ReadexPro' else [w, 0])
        except Exception:
            pass
        _fc[k] = f
    return _fc[k]


def cap(name):
    return Image.open(f'{CAP}/{name}.png').convert('RGB')


def mark(size, radius=None):
    m = Image.open(MARK).convert('RGB').resize((size, size), Image.LANCZOS)
    mask = Image.new('L', (size, size), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, size - 1, size - 1), radius or int(size * .23), fill=255)
    out = Image.new('RGBA', (size, size))
    out.paste(m, (0, 0), mask)
    return out


def ctext(d, x, y, s, f, fill=WHITE, anchor='mm'):
    d.text((x, y), s, font=f, fill=fill, anchor=anchor)


def dim(im, a=.55):
    return Image.blend(im, Image.new('RGB', im.size, (0, 0, 0)), a)


def chevron(d, x, y, s=14, fill=GREY, w=4, left=False):
    if left:
        d.line([(x + s * .6, y - s), (x, y), (x + s * .6, y + s)], fill=fill, width=w, joint='curve')
    else:
        d.line([(x, y - s), (x + s * .6, y), (x, y + s)], fill=fill, width=w, joint='curve')


def check(d, x, y, s=16, fill=BLUE, w=5):
    d.line([(x - s, y), (x - s * .3, y + s * .7), (x + s, y - s * .8)], fill=fill, width=w, joint='curve')


def share_icon(d, x, y, fill=BLUE, s=22, w=4):
    d.line([(x - s * .45, y - s * .2), (x - s * .8, y - s * .2), (x - s * .8, y + s), (x + s * .8, y + s),
            (x + s * .8, y - s * .2), (x + s * .45, y - s * .2)], fill=fill, width=w, joint='curve')
    d.line([(x, y - s * 1.05), (x, y + s * .45)], fill=fill, width=w)
    d.line([(x - s * .4, y - s * .65), (x, y - s * 1.05), (x + s * .4, y - s * .65)], fill=fill, width=w, joint='curve')


def plus_sq(d, x, y, s=20, fill=WHITE, w=4):
    d.rounded_rectangle((x - s, y - s, x + s, y + s), 8, outline=fill, width=w)
    d.line([(x, y - s * .5), (x, y + s * .5)], fill=fill, width=w)
    d.line([(x - s * .5, y), (x + s * .5, y)], fill=fill, width=w)


def sheet(base, top, color=SHEET):
    im = dim(base)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, top, W, H + 60), 38, fill=color)
    d.rounded_rectangle((W // 2 - 36, top + 12, W // 2 + 36, top + 20), 4, fill=(90, 90, 94))
    return im, d


def group(d, x0, y0, rows, rh=86, x1=None):
    x1 = x1 or W - x0
    d.rounded_rectangle((x0, y0, x1, y0 + rh * rows), 22, fill=CELL)
    for i in range(1, rows):
        d.line([(x0 + 30, y0 + rh * i), (x1, y0 + rh * i)], fill=SEP, width=1)


# ---------- Safari ----------
def safari():
    im = Image.new('RGB', (W, H), BG)
    im.paste(cap('01_welcome').crop((0, 0, W, 1330)), (0, 0))
    d = ImageDraw.Draw(im)
    d.rectangle((0, 1330, W, H), fill=(22, 22, 24))
    d.line([(0, 1330), (W, 1330)], fill=SEP, width=1)
    d.rounded_rectangle((24, 1350, W - 24, 1438), 26, fill=CELL)
    ctext(d, 64, 1394, 'AA', F(26, 600), WHITE)
    tw = d.textlength('oshakkman.github.io', font=F(30))
    lx = 384 - tw / 2 - 30
    d.rounded_rectangle((lx - 8, 1388, lx + 8, 1404), 3, fill=GREY)
    d.arc((lx - 6, 1376, lx + 6, 1394), 180, 360, fill=GREY, width=3)
    ctext(d, 384, 1394, 'oshakkman.github.io', F(30, 400))
    d.arc((660, 1378, 692, 1410), 30, 330, fill=WHITE, width=3)
    y = 1500
    xs = [74, 222, 369, 516, 664]
    chevron(d, xs[0] - 6, y, 15, BLUE, 4, left=True)
    chevron(d, xs[1] - 4, y, 15, (70, 70, 74), 4)
    share_icon(d, xs[2], y, BLUE)
    d.line([(xs[3] - 22, y - 16), (xs[3], y - 10), (xs[3] + 22, y - 16), (xs[3] + 22, y + 18), (xs[3], y + 24),
            (xs[3] - 22, y + 18), (xs[3] - 22, y - 16)], fill=BLUE, width=4, joint='curve')
    d.line([(xs[3], y - 10), (xs[3], y + 24)], fill=BLUE, width=3)
    d.rounded_rectangle((xs[4] - 18, y - 12, xs[4] + 14, y + 20), 6, outline=BLUE, width=4)
    d.rounded_rectangle((xs[4] - 10, y - 20, xs[4] + 22, y + 12), 6, outline=BLUE, width=4)
    return im


SAFARI_SHARE = (369, 1500)


def share_sheet(hl=False):
    im, d = sheet(safari(), 470)
    im.paste(mark(86), (34, 512), mark(86))
    d.text((140, 520), 'RAFIQ by OOS', font=F(32, 600), fill=WHITE)
    d.text((140, 562), 'oshakkman.github.io', font=F(26), fill=GREY)
    d.ellipse((650, 528, 704, 582), fill=CELL)
    d.line([(667, 545), (687, 565)], fill=GREY, width=4)
    d.line([(687, 545), (667, 565)], fill=GREY, width=4)
    cols = [(10, 132, 255), (48, 209, 88), (60, 140, 255), (255, 204, 0), (99, 99, 102)]
    labs = ['AirDrop', 'Messages', 'Mail', 'Notes', 'More']
    for i, (c, l) in enumerate(zip(cols, labs)):
        cx = 82 + i * 143
        d.ellipse((cx - 50, 650, cx + 50, 750), fill=c)
        if l == 'More':
            for k in (-22, 0, 22):
                d.ellipse((cx + k - 6, 694, cx + k + 6, 706), fill=WHITE)
        else:
            d.ellipse((cx - 18, 682, cx + 18, 718), outline=WHITE, width=5)
        ctext(d, cx, 784, l, F(22), (200, 200, 205))
    rows = ['Copy', 'Add to Reading List', 'Add Bookmark', 'Add to Favourites', 'Add to Home Screen']
    y0, rh = 846, 90
    group(d, 24, y0, len(rows), rh)
    for i, r in enumerate(rows):
        yc = y0 + rh * i + rh // 2
        if hl and r == 'Add to Home Screen':
            d.rectangle((24, y0 + rh * i + 1, W - 24, y0 + rh * (i + 1)), fill=(72, 72, 76))
            d.rounded_rectangle((24, y0 + rh * i, W - 24, y0 + rh * (i + 1)), 22, outline=None)
        d.text((56, yc), r, font=F(31), fill=WHITE, anchor='lm')
        ix = W - 70
        if r == 'Add to Home Screen':
            plus_sq(d, ix, yc, 19)
        elif r == 'Copy':
            d.rounded_rectangle((ix - 16, yc - 10, ix + 12, yc + 20), 5, outline=WHITE, width=3)
            d.rounded_rectangle((ix - 10, yc - 20, ix + 18, yc + 10), 5, outline=WHITE, width=3)
        else:
            d.ellipse((ix - 17, yc - 17, ix + 17, yc + 17), outline=WHITE, width=3)
    y1 = y0 + rh * len(rows) + 30
    group(d, 24, y1, 2, rh)
    d.text((56, y1 + rh // 2), 'Find on Page', font=F(31), fill=WHITE, anchor='lm')
    d.text((56, y1 + rh * 1.5), 'Edit Actions…', font=F(31), fill=BLUE, anchor='lm')
    return im


SHARE_ADD = (369, 846 + 90 * 4 + 45)


def add_home():
    im, d = sheet(safari(), 80)
    d.text((40, 150), 'Cancel', font=F(32), fill=BLUE, anchor='lm')
    ctext(d, W // 2, 150, 'Add to Home Screen', F(32, 600))
    d.text((W - 40, 150), 'Add', font=F(32, 600), fill=BLUE, anchor='rm')
    group(d, 24, 230, 1, 190)
    im.paste(mark(132), (50, 259), mark(132))
    d.text((210, 285), 'RAFIQ', font=F(34), fill=WHITE, anchor='lm')
    d.line([(210, 320), (W - 50, 320)], fill=SEP, width=1)
    d.text((210, 360), 'oshakkman.github.io', font=F(26), fill=GREY, anchor='lm')
    group(d, 24, 452, 1, 90)
    d.text((56, 497), 'Open as Web App', font=F(31), fill=WHITE, anchor='lm')
    d.rounded_rectangle((W - 140, 476, W - 52, 518), 21, fill=GREEN)
    d.ellipse((W - 96, 479, W - 56, 515), fill=WHITE)
    for k, ln in enumerate(['An icon will be added to your Home Screen', 'so you can quickly open this website.']):
        d.text((56, 580 + k * 36), ln, font=F(24), fill=GREY)
    return im


ADD_BTN = (W - 70, 150)


def wallpaper():
    im = Image.new('RGB', (W, H), (8, 9, 12))
    g = Image.new('RGB', (W, H), (0, 0, 0))
    gd = ImageDraw.Draw(g)
    gd.ellipse((-200, 700, 700, 1600), fill=(120, 86, 10))
    gd.ellipse((380, -200, 1100, 600), fill=(20, 60, 90))
    g = g.filter(ImageFilter.GaussianBlur(160))
    return Image.blend(im, g, .7)


HOME_COLS = [118, 285, 452, 620]
HOME_ROWS = [190, 400, 610, 820]
RAFIQ_SLOT = (285, 610)


def home(with_rafiq=True):
    im = wallpaper()
    d = ImageDraw.Draw(im)
    pal = [(70, 74, 82), (54, 60, 70), (88, 80, 70), (60, 70, 66), (74, 66, 84), (66, 72, 84)]
    labels = ['Clock', 'Camera', 'Photos', 'Weather', 'Calendar', 'Files', 'Maps', 'Notes',
              'Wallet', '', 'Health', 'Settings', 'Books', 'Fitness', 'Music', 'Podcasts']
    k = 0
    for r, cy in enumerate(HOME_ROWS):
        for c, cx in enumerate(HOME_COLS):
            lab = labels[k]
            if (cx, cy) == RAFIQ_SLOT:
                if with_rafiq:
                    im.paste(mark(128), (cx - 64, cy - 64), mark(128))
                    ctext(d, cx, cy + 92, 'RAFIQ', F(22, 500))
            else:
                col = pal[k % len(pal)]
                d.rounded_rectangle((cx - 64, cy - 64, cx + 64, cy + 64), 30, fill=col)
                s = k % 3
                if s == 0:
                    d.ellipse((cx - 24, cy - 24, cx + 24, cy + 24), outline=(210, 210, 215), width=5)
                elif s == 1:
                    d.rounded_rectangle((cx - 26, cy - 20, cx + 26, cy + 22), 8, outline=(210, 210, 215), width=5)
                else:
                    d.line([(cx - 26, cy + 10), (cx - 6, cy - 12), (cx + 8, cy + 4), (cx + 26, cy - 18)],
                           fill=(210, 210, 215), width=5, joint='curve')
                ctext(d, cx, cy + 92, lab, F(22), (225, 225, 230))
            k += 1
    d.rounded_rectangle((W // 2 - 74, 1300, W // 2 + 74, 1346), 23, fill=(60, 60, 64))
    ctext(d, W // 2, 1323, 'Search', F(22), (215, 215, 220))
    d.rounded_rectangle((24, 1380, W - 24, 1540), 54, fill=(52, 52, 56))
    for i, cx in enumerate(HOME_COLS):
        d.rounded_rectangle((cx - 60, 1400, cx + 60, 1520), 28, fill=pal[(i + 2) % len(pal)])
        d.ellipse((cx - 20, 1440, cx + 20, 1480), outline=(210, 210, 215), width=5)
    return im


# ---------- Shortcuts ----------
def tabbar(d, sel=1):
    d.rectangle((0, 1440, W, H), fill=(18, 18, 20))
    d.line([(0, 1440), (W, 1440)], fill=SEP, width=1)
    for i, (x, l) in enumerate([(140, 'Shortcuts'), (369, 'Automation'), (598, 'Gallery')]):
        c = BLUE if i == sel else GREY
        if i == 0:
            d.rounded_rectangle((x - 20, 1470, x + 20, 1510), 8, outline=c, width=4)
            d.rounded_rectangle((x - 10, 1460, x + 30, 1500), 8, outline=c, width=4)
        elif i == 1:
            d.ellipse((x - 22, 1462, x + 22, 1506), outline=c, width=4)
            d.line([(x, 1472), (x, 1486), (x + 10, 1494)], fill=c, width=4)
        else:
            for a in (0, 1):
                for b in (0, 1):
                    d.rounded_rectangle((x - 22 + a * 24, 1462 + b * 24, x - 2 + a * 24, 1482 + b * 24), 5, outline=c, width=3)
        ctext(d, x, 1528, l, F(20, 500), c)


def automation():
    im = Image.new('RGB', (W, H), BG)
    d = ImageDraw.Draw(im)
    d.line([(668, 120), (668, 160)], fill=BLUE, width=5)
    d.line([(648, 140), (688, 140)], fill=BLUE, width=5)
    d.text((36, 200), 'Automation', font=F(62, 700), fill=WHITE)
    cx, cy = W // 2, 640
    d.ellipse((cx - 70, cy - 70, cx + 70, cy + 70), fill=(36, 36, 40))
    d.ellipse((cx - 36, cy - 36, cx + 36, cy + 36), outline=GREY, width=5)
    d.line([(cx, cy - 20), (cx, cy), (cx + 16, cy + 12)], fill=GREY, width=5)
    for k, ln in enumerate(['Have your devices react to', 'changes in conditions.']):
        ctext(d, cx, 770 + k * 42, ln, F(30), GREY)
    d.rounded_rectangle((cx - 150, 880, cx + 150, 950), 35, fill=BLUE)
    ctext(d, cx, 915, 'New Automation', F(28, 600))
    tabbar(d)
    return im


AUTO_PLUS = (668, 140)
TRIGGERS = [('Time of Day', (255, 149, 0)), ('Alarm', (255, 149, 0)), ('Sleep', (94, 92, 230)),
            ('Arrive', (10, 132, 255)), ('Leave', (10, 132, 255)), ('Email', (10, 132, 255)),
            ('Message', (48, 209, 88)), ('Transaction', (255, 255, 255)), ('Wi-Fi', (10, 132, 255)),
            ('Bluetooth', (10, 132, 255)), ('NFC', (99, 99, 102))]
TR_Y0, TR_RH = 300, 96


def new_auto(hl=False):
    im, d = sheet(automation(), 80)
    d.text((40, 150), 'Cancel', font=F(32), fill=BLUE, anchor='lm')
    ctext(d, W // 2, 150, 'New Automation', F(32, 600))
    d.rounded_rectangle((24, 205, W - 24, 265), 16, fill=CELL)
    d.ellipse((48, 222, 72, 246), outline=GREY, width=3)
    d.line([(68, 242), (78, 252)], fill=GREY, width=3)
    d.text((92, 235), 'Search', font=F(28), fill=GREY, anchor='lm')
    group(d, 24, TR_Y0, len(TRIGGERS), TR_RH)
    for i, (name, col) in enumerate(TRIGGERS):
        yc = TR_Y0 + TR_RH * i + TR_RH // 2
        if hl and name == 'Transaction':
            d.rectangle((24, yc - TR_RH // 2 + 1, W - 24, yc + TR_RH // 2), fill=(72, 72, 76))
        if name == 'Transaction':
            d.rounded_rectangle((52, yc - 28, 108, yc + 28), 13, fill=WHITE)
            d.rounded_rectangle((60, yc - 15, 100, yc + 15), 5, fill=(40, 40, 44))
            d.rectangle((60, yc - 7, 100, yc - 1), fill=(200, 200, 200))
        else:
            d.rounded_rectangle((52, yc - 28, 108, yc + 28), 13, fill=col)
            d.ellipse((68, yc - 12, 92, yc + 12), outline=WHITE, width=4)
        d.text((130, yc), name, font=F(31), fill=WHITE, anchor='lm')
        chevron(d, W - 60, yc, 11, GREY, 4)
    return im


TR_TAP = (369, TR_Y0 + TR_RH * 7 + TR_RH // 2)


def transaction(run_now=False):
    im, d = sheet(automation(), 80)
    chevron(d, 34, 150, 14, BLUE, 5, left=True)
    d.text((56, 150), 'Back', font=F(32), fill=BLUE, anchor='lm')
    ctext(d, W // 2, 150, 'Transaction', F(32, 600))
    d.text((W - 40, 150), 'Next', font=F(32, 600), fill=BLUE, anchor='rm')
    d.text((56, 236), 'WHEN I TAP', font=F(24, 500), fill=GREY)
    y = 280
    group(d, 24, y, 2, 92)
    for i, (n, last) in enumerate([('Apple Card', ''), ('Visa', '•••• 4821')]):
        yc = y + 92 * i + 46
        d.rounded_rectangle((52, yc - 20, 112, yc + 20), 6, fill=[(220, 220, 225), (40, 70, 140)][i])
        d.text((134, yc), n, font=F(31), fill=WHITE, anchor='lm')
        if last:
            d.text((134 + d.textlength(n, font=F(31)) + 14, yc), last, font=F(28), fill=GREY, anchor='lm')
        check(d, W - 70, yc, 14)
    y = 520
    group(d, 24, y, 2, 92)
    d.text((56, y + 46), 'Category', font=F(31), fill=WHITE, anchor='lm')
    d.text((W - 86, y + 46), 'Any', font=F(30), fill=GREY, anchor='rm')
    chevron(d, W - 60, y + 46, 11, GREY, 4)
    d.text((56, y + 138), 'Merchant', font=F(31), fill=WHITE, anchor='lm')
    d.text((W - 86, y + 138), 'Any', font=F(30), fill=GREY, anchor='rm')
    chevron(d, W - 60, y + 138, 11, GREY, 4)
    y = 760
    group(d, 24, y, 2, 92)
    for i, n in enumerate(['Run After Confirmation', 'Run Immediately']):
        yc = y + 92 * i + 46
        d.text((56, yc), n, font=F(31), fill=WHITE, anchor='lm')
        if (i == 1) == run_now:
            check(d, W - 70, yc, 14)
    group(d, 24, 970, 1, 92)
    d.text((56, 1016), 'Notify When Run', font=F(31), fill=WHITE, anchor='lm')
    d.rounded_rectangle((W - 140, 995, W - 52, 1037), 21, fill=(70, 70, 74))
    d.ellipse((W - 136, 998, W - 96, 1034), fill=WHITE)
    return im


RUN_NOW = (369, 760 + 92 + 46)
NEXT_BTN = (W - 76, 150)


def pill(d, x, y, s, f, col=BLUE):
    w = d.textlength(s, font=f) + 32
    d.rounded_rectangle((x, y - 26, x + w, y + 26), 14, fill=col)
    d.text((x + 16, y), s, font=f, fill=WHITE, anchor='lm')
    return x + w


def action():
    im, d = sheet(automation(), 80)
    chevron(d, 34, 150, 14, BLUE, 5, left=True)
    d.text((56, 150), 'Back', font=F(32), fill=BLUE, anchor='lm')
    d.text((W - 40, 150), 'Done', font=F(32, 600), fill=BLUE, anchor='rm')
    d.rounded_rectangle((24, 220, W - 24, 330), 24, fill=CELL)
    d.rounded_rectangle((48, 247, 104, 303), 13, fill=WHITE)
    d.rounded_rectangle((56, 260, 96, 290), 5, fill=(40, 40, 44))
    d.text((124, 260), 'When I tap Apple Card or Visa', font=F(28, 500), fill=WHITE, anchor='lm')
    d.text((124, 298), 'Run Immediately', font=F(24), fill=GREY, anchor='lm')
    d.line([(W // 2, 330), (W // 2, 380)], fill=SEP, width=4)
    d.rounded_rectangle((24, 380, W - 24, 640), 24, fill=CELL)
    d.rounded_rectangle((48, 408, 104, 464), 13, fill=(255, 204, 0))
    for k in range(3):
        d.line([(60, 424 + k * 12), (92, 424 + k * 12)], fill=WHITE, width=4)
    f = F(27, 500)
    d.text((124, 436), 'Append', font=F(30, 600), fill=WHITE, anchor='lm')
    x = pill(d, 124, 506, 'Merchant', f)
    d.text((x + 8, 506), '·', font=f, fill=WHITE, anchor='lm')
    x = pill(d, x + 30, 506, 'Amount', f)
    d.text((x + 8, 506), '·', font=f, fill=WHITE, anchor='lm')
    pill(d, 124, 576, 'Current Date', f)
    d.text((124 + d.textlength('Current Date', font=f) + 50, 576), 'to', font=F(30), fill=WHITE, anchor='lm')
    pill(d, 124 + d.textlength('Current Date', font=f) + 92, 576, 'RAFIQ inbox', f, (255, 159, 10))
    d.rounded_rectangle((24, 1420, W - 24, 1490), 20, fill=CELL)
    d.ellipse((52, 1440, 80, 1468), outline=GREY, width=3)
    d.text((100, 1455), 'Search for Actions', font=F(28), fill=GREY, anchor='lm')
    return im


DONE_BTN = (W - 76, 150)


# ---------- Apple Pay + Notes ----------
def pay(done=False):
    im = Image.new('RGB', (W, H), BG)
    d = ImageDraw.Draw(im)
    card = Image.new('RGB', (560, 352))
    cd = ImageDraw.Draw(card)
    for yy in range(352):
        t = yy / 352
        cd.line([(0, yy), (560, yy)], fill=(int(40 + 30 * t), int(70 + 20 * t), int(140 - 30 * t)))
    cd.rounded_rectangle((40, 120, 112, 172), 10, fill=(214, 186, 120))
    cd.text((40, 290), 'Visa  ••••  4821', font=F(30, 500), fill=WHITE, anchor='lm')
    m = Image.new('L', card.size, 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, 559, 351), 30, fill=255)
    im.paste(card, (89, 200), m)
    ctext(d, W // 2, 700, 'Carrefour', F(36, 500), GREY)
    ctext(d, W // 2, 776, 'JOD 12.50', F(64, 700))
    cy = 1060
    if done:
        d.ellipse((W // 2 - 90, cy - 90, W // 2 + 90, cy + 90), fill=BLUE)
        check(d, W // 2, cy + 6, 42, WHITE, 12)
        ctext(d, W // 2, cy + 150, 'Done', F(38, 600))
    else:
        for r in (40, 70, 100):
            d.arc((W // 2 - r, cy - r, W // 2 + r, cy + r), -45, 45, fill=WHITE, width=8)
        ctext(d, W // 2, cy + 150, 'Hold Near Reader', F(38, 600))
    return im


NOTE_LINES = ['Carrefour · JOD 12.50 · 18 Dec 2026', 'Zain · JOD 5.00 · 18 Dec 2026', 'Costa · JOD 3.25 · 18 Dec 2026']


def notes(n=3):
    im = Image.new('RGB', (W, H), BG)
    d = ImageDraw.Draw(im)
    chevron(d, 30, 140, 14, YEL, 5, left=True)
    d.text((52, 140), 'Notes', font=F(32), fill=YEL, anchor='lm')
    share_icon(d, 600, 140, YEL, 18)
    d.ellipse((650, 118, 694, 162), outline=YEL, width=4)
    for k in (-10, 0, 10):
        d.ellipse((672 + k - 3, 137, 672 + k + 3, 143), fill=YEL)
    ctext(d, W // 2, 220, '18 December 2026 at 13:20', F(22), GREY)
    d.text((36, 280), 'RAFIQ inbox', font=F(50, 700), fill=WHITE)
    for i in range(n):
        d.text((36, 390 + i * 58), NOTE_LINES[i], font=F(31), fill=WHITE)
    d.rectangle((0, 1460, W, H), fill=BG)
    for x in (80, 230, 369, 508, 658):
        d.ellipse((x - 18, 1490, x + 18, 1526), outline=YEL, width=4)
    return im


# ---------- status bar ----------
SB = 104


def with_status(im):
    out = Image.new('RGB', (W, H + SB), BG)
    out.paste(im, (0, SB))
    d = ImageDraw.Draw(out)
    d.text((70, 58), '9:41', font=F(32, 600), fill=WHITE, anchor='lm')
    for k in range(4):
        h = 8 + k * 5
        d.rounded_rectangle((548 + k * 11, 70 - h, 555 + k * 11, 70), 2, fill=WHITE)
    d.arc((600, 40, 632, 72), 225, 315, fill=WHITE, width=4)
    d.arc((608, 50, 624, 66), 225, 315, fill=WHITE, width=4)
    d.rounded_rectangle((646, 46, 690, 70), 7, outline=(160, 160, 165), width=2)
    d.rounded_rectangle((650, 50, 680, 66), 4, fill=WHITE)
    d.rectangle((692, 53, 695, 63), fill=(160, 160, 165))
    return out


if __name__ == '__main__':
    shots = [safari(), share_sheet(True), add_home(), home(), automation(), new_auto(True),
             transaction(True), action(), pay(), pay(True), notes(2)]
    s = 246
    sheetim = Image.new('RGB', (s * 6, int(s * (H + SB) / W) * 2), 'white')
    for i, im in enumerate(shots):
        im = with_status(im)
        sheetim.paste(im.resize((s, int(s * im.height / im.width))), ((i % 6) * s, (i // 6) * int(s * (H + SB) / W)))
    sheetim.save('/tmp/vid/mock_sheet.jpg', quality=85)
