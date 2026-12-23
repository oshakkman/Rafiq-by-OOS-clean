"""Builds the RAFIQ tour PDFs (English and Arabic) from 17 tour screenshots.

Usage: python3 guide/tourpdf.py /path/to/captures [en|ar]   (01.png ... 17.png, taken in that language;
       Arabic captures: open next/?demo=1&lang=ar and run the tour)
Writes guide/pdf/rafiq-tour-en.pdf and guide/pdf/rafiq-tour-ar.pdf.
Pages are 1920x1080 (16:9): a cover, then three steps per page.
"""
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import qrcode

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.expanduser('~/.fonts')
W, H = 1920, 1080
INK, GOLD, CREAM, MUTE, LINE = (17, 18, 20), (226, 168, 17), (244, 242, 237), (150, 150, 152), (44, 45, 48)
APP = 'oshakkman.github.io/Rafiq/next/'

EN = [
 ('Meet RAFIQ', 'Your money coach. Tell it your cash, salary, bills and debts once.'),
 ('Your number', 'What you can safely spend today, with every bill until payday covered.'),
 ('Your status', 'On track, Tight or Short, so you know at a glance how you are doing.'),
 ('Three numbers', 'Money free until payday, what you spent in 7 days, and days left.'),
 ('Your streak', 'A gold dot for every day you log. Spent nothing? Log “Nothing”.'),
 ('Your next 45 days', 'Your cash day by day. Switch to “My real pace” to see where it leads.'),
 ('Next steps', 'Your best next move, one at a time. Tick it and the next appears.'),
 ('Why this number', 'The exact sum behind today’s number, opened for you.'),
 ('Log a payment', 'Tap + whenever you pay. Ten seconds, or let Apple Pay log it.'),
 ('Your salary split', 'Your salary, split into debts, bills, big-bill jars and daily life.'),
 ('Coming up', 'Every bill, debt payment and payday in the next 45 days.'),
 ('Big-bill jars', 'Yearly bills split into small amounts from each salary.'),
 ('Bills and regular costs', 'Everything that leaves each month. Tap one to change it.'),
 ('Debts', 'What you owe, your debt-free date, and what paying extra saves.'),
 ('Coach', 'Your money health score, tips, and “can I afford it?”.'),
 ('My data', 'Your details, reminders, Apple Pay logging and backups.'),
 ('Private by design', 'Saved only on your phone. No account, nothing sent anywhere.'),
]
AR = [
 ('تعرّفوا على RAFIQ', 'مدرّب فلوسكم. احكوله مرة وحدة عن الكاش والراتب والفواتير والديون.'),
 ('رقمكم', 'قديش بتقدروا تصرفوا اليوم بأمان، وكل فواتيركم لحد الراتب مغطّاة.'),
 ('وضعكم', 'ماشي تمام، أو ضيّق، أو ناقص. بتعرفوا وضعكم من أول نظرة.'),
 ('ثلاث أرقام', 'الفلوس الحرّة لحد الراتب، وصرفكم بآخر ٧ أيام، والأيام الباقية.'),
 ('سلسلة أيامكم', 'نقطة ذهبية لكل يوم بتسجّلوا فيه. ما صرفتوا اشي؟ سجّلوا «ولا اشي».'),
 ('الـ ٤٥ يوم الجاية', 'كاشكم يوم بيوم. جرّبوا «صرفي الحقيقي» وشوفوا وين بيوصّلكم.'),
 ('الخطوة الجاية', 'أحسن خطوة إلكم، وحدة وحدة. خلّصوها وبتطلع اللي بعدها.'),
 ('ليش هالرقم', 'الحسبة الكاملة ورا رقم اليوم، مفتوحة قدّامكم.'),
 ('سجّلوا دفعة', 'اضغطوا + كل ما تدفعوا. عشر ثواني، أو خلّوا Apple Pay يسجّلها.'),
 ('تقسيم الراتب', 'راتبكم مقسوم: ديون، فواتير، حصّالات الفواتير الكبيرة، ومصروف يومي.'),
 ('اللي جاي', 'كل فاتورة وقسط وراتب بالـ ٤٥ يوم الجاية.'),
 ('حصّالات الفواتير الكبيرة', 'الفواتير السنوية مقسومة مبالغ صغيرة من كل راتب.'),
 ('الفواتير والمصاريف الثابتة', 'كل اشي بيطلع كل شهر. اضغطوا على أي وحدة لتعدّلوها.'),
 ('الديون', 'قديش عليكم، وإمتى بتخلصوا، وقديش بتوفّروا إذا دفعتوا زيادة.'),
 ('المدرّب', 'علامة صحة فلوسكم، ونصايح، و«بقدر أشتريه؟».'),
 ('بياناتي', 'معلوماتكم، والتذكيرات، وتسجيل Apple Pay، والنسخ الاحتياطي.'),
 ('خصوصية من الأساس', 'كل اشي محفوظ على تلفونكم بس. لا حساب، ولا اشي بيطلع لبرّا.'),
]
TXT = {
 'en': dict(title='The guided tour', sub='17 steps through RAFIQ, your money coach.', kick='One number a day.',
            page='Page', end='Get my own RAFIQ', endS='Open it on your phone. Free, no sign-up.', rtl=False),
 'ar': dict(title='الجولة كاملة', sub='١٧ خطوة جوّا RAFIQ، مدرّب فلوسكم.', kick='رقم واحد كل يوم.',
            page='صفحة', end='بدّي RAFIQ تبعي', endS='افتحوه على تلفونكم. مجاني، وبدون تسجيل.', rtl=True),
}


def font(name, size, var='Regular'):
    f = ImageFont.truetype(os.path.join(FONTS, name), size, layout_engine=ImageFont.Layout.RAQM)
    try:
        f.set_variation_by_name(var)
    except Exception:
        pass
    return f


def tw(d, s, f, rtl):
    return d.textlength(s, font=f, direction='rtl' if rtl else 'ltr')


def put(d, xy, s, f, fill, rtl=False, anchor='l'):
    """Draw one line. anchor l/r/c is the horizontal anchor; y is the top."""
    x, y = xy
    w = tw(d, s, f, rtl)
    if anchor == 'r':
        x -= w
    elif anchor == 'c':
        x -= w / 2
    d.text((x, y), s, font=f, fill=fill, direction='rtl' if rtl else 'ltr')
    return w


def wrap(d, s, f, width, rtl):
    out, cur = [], ''
    for w in s.split(' '):
        t = (cur + ' ' + w).strip()
        if tw(d, t, f, rtl) <= width or not cur:
            cur = t
        else:
            out.append(cur)
            cur = w
    if cur:
        out.append(cur)
    return out


def rounded(im, r):
    m = Image.new('L', im.size, 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, im.size[0] - 1, im.size[1] - 1), r, fill=255)
    out = Image.new('RGBA', im.size)
    out.paste(im, (0, 0), m)
    return out


def shot(page, im, x, y, h):
    w = round(im.size[0] * h / im.size[1])
    im = im.convert('RGB').resize((w, h), Image.LANCZOS)
    # soft shadow, then a thin bezel
    sh = Image.new('RGBA', (w + 80, h + 80), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((40, 50, w + 40, h + 50), 34, fill=(0, 0, 0, 170))
    sh = sh.filter(ImageFilter.GaussianBlur(18))
    page.alpha_composite(sh, (x - 40, y - 40))
    bez = Image.new('RGBA', (w + 16, h + 16), (0, 0, 0, 0))
    ImageDraw.Draw(bez).rounded_rectangle((0, 0, w + 15, h + 15), 38, fill=(38, 39, 42), outline=(70, 71, 74), width=2)
    page.alpha_composite(bez, (x - 8, y - 8))
    page.alpha_composite(rounded(im, 30), (x, y))
    return w


def base(lang, n, total, rtl):
    page = Image.new('RGBA', (W, H), INK + (255,))
    d = ImageDraw.Draw(page)
    # faint gold glow
    g = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(g).ellipse((W * .55, -500, W * 1.35, 520), fill=GOLD + (34,))
    page.alpha_composite(g.filter(ImageFilter.GaussianBlur(160)))
    d = ImageDraw.Draw(page)
    mark = Image.open(os.path.join(HERE, 'img/mark.png')).convert('RGB').resize((52, 52), Image.LANCZOS)
    logo = Image.open(os.path.join(HERE, 'img/logo-white.png')).convert('RGBA')
    logo = logo.resize((round(logo.size[0] * 34 / logo.size[1]), 34), Image.LANCZOS)
    hf, sf = font('Unbounded.ttf', 26, 'Bold'), font('ReadexPro.ttf', 22)
    t = TXT[lang]
    if rtl:
        page.alpha_composite(rounded(mark, 14), (W - 80 - 52, 56))
        put(d, (W - 80 - 52 - 20, 64), 'RAFIQ', hf, CREAM, False, 'r')
        put(d, (80, 66), f'{n} / {total}', sf, MUTE, False, 'l')
        page.alpha_composite(logo, (W - 80 - logo.size[0], H - 74))
        put(d, (80, H - 70), APP, sf, MUTE, False, 'l')
    else:
        page.alpha_composite(rounded(mark, 14), (80, 56))
        put(d, (80 + 52 + 20, 64), 'RAFIQ', hf, CREAM)
        put(d, (W - 80, 66), f'{n} / {total}', sf, MUTE, False, 'r')
        page.alpha_composite(logo, (80, H - 74))
        put(d, (W - 80, H - 70), APP, sf, MUTE, False, 'r')
    d.line((80, H - 100, W - 80, H - 100), fill=LINE, width=1)
    return page


def cover(lang, caps, total):
    t, rtl = TXT[lang], TXT[lang]['rtl']
    page = base(lang, 1, total, rtl)
    d = ImageDraw.Draw(page)
    big = font('Alexandria.ttf' if rtl else 'Unbounded.ttf', 104, 'Bold')
    kick = font('Alexandria.ttf' if rtl else 'Unbounded.ttf', 38, 'Medium')
    body = font('ReadexPro.ttf', 34)
    # three fanned phones on one side, words on the other
    ims = [Image.open(caps[i]) for i in (1, 9, 14)]
    ph = 700
    xs = [1150, 1340, 1530] if not rtl else [90, 280, 470]
    for k in (0, 2, 1):  # middle phone on top, raised
        shot(page, ims[k], xs[k], 230 + (0, -60, 0)[k], ph - (40 if k != 1 else 0))
    d = ImageDraw.Draw(page)
    X = 120 if not rtl else W - 120
    a = 'l' if not rtl else 'r'
    put(d, (X, 330), t['kick'], kick, GOLD, rtl, a)
    y = 400
    for line in wrap(d, t['title'], big, 900, rtl):
        put(d, (X, y), line, big, CREAM, rtl, a)
        y += 130
    put(d, (X, y + 20), t['sub'], body, MUTE, rtl, a)
    return page


def grid(lang, caps, idx, n, total, rows):
    t, rtl = TXT[lang], TXT[lang]['rtl']
    page = base(lang, n, total, rtl)
    d = ImageDraw.Draw(page)
    numf = font('Unbounded.ttf', 30, 'Bold')
    hf = font('Alexandria.ttf' if rtl else 'Unbounded.ttf', 30 if rtl else 27, 'SemiBold')
    bf = font('ReadexPro.ttf', 24)
    colw, gap = 520, 60
    x0 = (W - (3 * colw + 2 * gap)) / 2
    ph = 640
    slots = list(idx) + [None] * (3 - len(idx))
    order = slots[::-1] if rtl else slots
    for c, i in enumerate(order):
        cx = x0 + c * (colw + gap)
        if i is None:
            # closing slot: QR to the app
            qr = qrcode.QRCode(border=2, box_size=10)
            qr.add_data('https://' + APP)
            qr.make(fit=True)
            q = qr.make_image(fill_color=INK, back_color=CREAM).convert('RGB').resize((300, 300), Image.NEAREST)
            qy = 150 + (ph - 300) // 2 - 40
            page.alpha_composite(rounded(q, 24).convert('RGBA'), (int(cx + (colw - 300) / 2), qy))
            d = ImageDraw.Draw(page)
            ef = font('Alexandria.ttf' if rtl else 'Unbounded.ttf', 34, 'Bold')
            put(d, (cx + colw / 2, qy + 340), t['end'], ef, GOLD, rtl, 'c')
            yy = qy + 400
            for line in wrap(d, t['endS'], bf, colw - 40, rtl):
                put(d, (cx + colw / 2, yy), line, bf, MUTE, rtl, 'c')
                yy += 36
            continue
        im = Image.open(caps[i])
        w = round(im.size[0] * ph / im.size[1])
        shot(page, im, int(cx + (colw - w) / 2), 150, ph)
        d = ImageDraw.Draw(page)
        h, b = rows[i]
        y = 150 + ph + 40
        num = f'{i + 1:02d}'
        if rtl:
            R = cx + colw - 20
            nw = put(d, (R, y + 2), num, numf, GOLD, False, 'r')
            put(d, (R - nw - 18, y - 4 if rtl else y), h, hf, CREAM, True, 'r')
            yy = y + 54
            for line in wrap(d, b, bf, colw - 40, True)[:2]:
                put(d, (R, yy), line, bf, MUTE, True, 'r')
                yy += 36
        else:
            L = cx + 20
            nw = put(d, (L, y), num, numf, GOLD)
            put(d, (L + nw + 18, y + 2), h, hf, CREAM)
            yy = y + 54
            for line in wrap(d, b, bf, colw - 40, False)[:2]:
                put(d, (L, yy), line, bf, MUTE)
                yy += 36
    return page


def build(capdir, only=None):
    caps = [os.path.join(capdir, f'{i:02d}.png') for i in range(1, 18)]
    groups = [range(k, min(k + 3, 17)) for k in range(0, 17, 3)]
    total = 1 + len(groups)
    os.makedirs(os.path.join(HERE, 'pdf'), exist_ok=True); os.makedirs('/tmp/pdf', exist_ok=True)
    for lang, rows in (('en', EN), ('ar', AR)):
        if only and lang != only:
            continue
        pages = [cover(lang, caps, total)]
        for n, g in enumerate(groups, start=2):
            pages.append(grid(lang, caps, g, n, total, rows))
        pages = [p.convert('RGB') for p in pages]
        out = os.path.join(HERE, 'pdf', f'rafiq-tour-{lang}.pdf')
        pages[0].save(out, save_all=True, append_images=pages[1:], resolution=144, quality=88,
                      title='RAFIQ · ' + TXT[lang]['title'], author='OOS — Order of Systems')
        for k, p in enumerate(pages):
            p.save(f'/tmp/pdf/prev-{lang}-{k + 1}.jpg', quality=80)
        print(out, os.path.getsize(out) // 1024, 'KB')


if __name__ == '__main__':
    build(sys.argv[1] if len(sys.argv) > 1 else '/tmp/pdf/cap', sys.argv[2] if len(sys.argv) > 2 else None)
