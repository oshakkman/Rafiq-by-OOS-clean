"""The RAFIQ guide: one landing page, guide/index.html (EN) and guide/ar.html (AR).
Header: English, العربية, Privacy policy, Get RAFIQ. Nothing else.
Three full-screen sections that snap into place:
 1 What it is (OOS black): one short headline, three traits, three phones.
 2 What you get (RAFIQ cream): phone screens play by themselves with a tapping-finger hint; a tap opens the
   real app over the whole screen and its tour starts by itself; the tour as a PDF (pdf/), offered after you close it.
 3 How to start (deep blue): the setup video pops up and plays once (muted, tap for sound), then a big play button,
   Get my own RAFIQ, and the six steps as plain lists.
Looks: home.css. Motion: home.js. Run:  python3 guide/build.py"""
import hashlib, pathlib, re
HERE = pathlib.Path(__file__).parent
V = lambda f: hashlib.md5((HERE / f).read_bytes()).hexdigest()[:8]
APP = '../next/'
SITE = 'https://oshakkman.github.io/rafiq/'
FONTS = ('https://fonts.googleapis.com/css2?family=Unbounded:wght@500;600;700&family=Readex+Pro:wght@300;400;500;600'
         '&family=Alexandria:wght@600;700;800&display=swap')

ICON = {
 'safari': '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9.5"/><path d="M15.5 8.5l-2.2 4.8-4.8 2.2 2.2-4.8z"/></svg>',
 'share': '<svg viewBox="0 0 24 24"><path d="M8.5 9.5H6.5v11h11v-11h-2"/><path d="M12 3v11M8.5 6.5L12 3l3.5 3.5"/></svg>',
 'spark': '<svg viewBox="0 0 24 24"><path d="M12 3v4M12 17v4M3 12h4M17 12h4M5.6 5.6l2.8 2.8M15.6 15.6l2.8 2.8M18.4 5.6l-2.8 2.8M8.4 15.6l-2.8 2.8"/></svg>',
 'arrow': '<svg viewBox="0 0 24 24"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
 'down': '<svg viewBox="0 0 24 24"><path d="M12 5v14M6 13l6 6 6-6"/></svg>',
 'free': '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9.5"/><path d="M8 12.5l2.7 2.7L16 9.8"/></svg>',
 'smart': '<svg viewBox="0 0 24 24"><path d="M9 18h6M10 21h4M12 3a6 6 0 00-3.5 10.9c.6.5 1 1.2 1 2V16h5v-.1c0-.8.4-1.5 1-2A6 6 0 0012 3z"/></svg>',
 'lock': '<svg viewBox="0 0 24 24"><rect x="5" y="10.5" width="14" height="10" rx="2.5"/><path d="M8.5 10.5V7.5a3.5 3.5 0 017 0v3"/></svg>',
 'note': '<svg viewBox="0 0 24 24"><rect x="5" y="3.5" width="14" height="17" rx="2.5"/><path d="M8.5 8.5h7M8.5 12h7M8.5 15.5h4"/></svg>',
 'bolt': '<svg viewBox="0 0 24 24"><path d="M13 3L5 13.5h6L10 21l8-10.5h-6z"/></svg>',
 'paste': '<svg viewBox="0 0 24 24"><rect x="6" y="4.5" width="12" height="16" rx="2.5"/><path d="M9.5 4.5V3.5h5v1M9 11h6M12 8v6"/></svg>',
 'pdf': '<svg viewBox="0 0 24 24"><path d="M13.5 3.5H7A2.5 2.5 0 004.5 6v12A2.5 2.5 0 007 20.5h10a2.5 2.5 0 002.5-2.5V9.5z"/><path d="M13.5 3.5v6h6M12 12.5v5M9.5 15l2.5 2.5 2.5-2.5"/></svg>',
 'play': '<svg viewBox="0 0 24 24"><path d="M8 5.5v13l11-6.5z"/></svg>',
 'hand': '<svg viewBox="0 0 24 24"><path d="M9 11V5.5a1.5 1.5 0 013 0V10m0-1a1.5 1.5 0 013 0v2m0-1a1.5 1.5 0 013 0v4.5c0 3.6-2.4 6.5-6 6.5-2.4 0-3.8-1-5-2.8L5 15.5a1.4 1.4 0 012.2-1.7L9 15.5"/></svg>',
}

FINGER = ('<svg class="fg" viewBox="0 0 48 56" aria-hidden="true"><path d="M17 27V9.5a3.5 3.5 0 017 0V23v-3.2a3.5 3.5 0 017 0V24v-2.2a3.5 3.5 0 017 0V25.5v-.8a3.3 3.3 0 016.6 0V36c0 9-6 16-14.6 16-6 0-9.7-2.6-12.8-7L9 36.2a3.6 3.6 0 015.6-4.5z"/></svg>')

T = {
'en': dict(
  lang='en', dir='ltr', priv='../privacy/',
  title='RAFIQ · One number a day, and a coach for the rest',
  desc='RAFIQ is a free money coach on your phone. One safe number to spend each day, smart next steps, and a ready prompt for any AI.',
  langs=('English', 'العربية'), privacy='Privacy policy', privS='Privacy', open='Get RAFIQ', openS='Get it', by='by OOS',
  l1='What it is', h1='One number a day.', kick='Smart next steps. A ready prompt for any AI.',
  feats=[('free', 'Free', 'No sign-up'), ('smart', 'Smart', 'Tips and AI prompts'), ('lock', 'Private', 'Stays on your phone')],
  more='See what you get',
  l2='What you get', h2='Your money, clear at a glance.',
  tabs=[('today', 'Today', 'What you can spend today.'), ('plan', 'Plan', 'Where your salary goes.'),
        ('debts', 'Debts', 'Your debt-free date.'), ('coach', 'Coach', 'Your money score and tips.')],
  badge='Tap to try it live', live='Try the real app, with a guided tour', close='Close',
  pdf='The tour as a PDF', pdfS='17 steps, 7 pages', pdfAsk='Want the tour as a PDF?',
  l3='How to start', h3='Set it up once.',
  startT='Start in 2 minutes',
  steps=['Open the link in Safari', 'Share, then Add to Home Screen', 'Open RAFIQ and answer 3 questions'],
  payT='Apple Pay, logged for you',
  pay=['Shortcuts: Automation, Transaction', 'Add Append to Note: RAFIQ inbox', 'Paste it in RAFIQ once a day'],
  scNote='Apple Pay logging needs iOS 17 or later. Android: Chrome menu ⋮, Add to Home screen.',
  get='Get my own RAFIQ', sound='Tap for sound',
  vidT='Watch how to set it up', vidA='Play the setup video', legal='RAFIQ helps you plan. It is not financial advice.'),

'ar': dict(
  lang='ar', dir='rtl', priv='../privacy/ar.html',
  title='RAFIQ · رقم واحد كل يوم، ومدرّب للباقي',
  desc='RAFIQ مدرّب مصاري مجاني على تلفونكم. رقم واحد آمن تصرفوه كل يوم، خطوات ذكية، وبرومبت جاهز لأي ذكاء اصطناعي.',
  langs=('English', 'العربية'), privacy='سياسة الخصوصية', privS='الخصوصية', open='خدوا RAFIQ', openS='خدوه', by='من OOS',
  l1='شو هو', h1='رقم واحد كل يوم.', kick='خطوات ذكية، وبرومبت جاهز لأي ذكاء اصطناعي.',
  feats=[('free', 'مجاني', 'بدون تسجيل'), ('smart', 'ذكي', 'نصايح وبرومبت للـ AI'), ('lock', 'خاص', 'بيضل على تلفونكم')],
  more='شوفوا شو بتاخدوا',
  l2='شو بتاخدوا', h2='مصاريكم واضحة من أول نظرة.',
  tabs=[('today', 'Today', 'قديش بتقدروا تصرفوا اليوم.'), ('plan', 'Plan', 'وين بيروح راتبكم.'),
        ('debts', 'Debts', 'إمتى بتخلصوا ديونكم.'), ('coach', 'Coach', 'علامة مصاريكم ونصايح.')],
  badge='اضغطوا وجرّبوه مباشر', live='جرّبوا التطبيق الحقيقي مع جولة', close='سكّروا',
  pdf='الجولة كملف PDF', pdfS='17 خطوة، 7 صفحات', pdfAsk='بدكم الجولة كملف PDF؟',
  l3='كيف تبلّشوا', h3='جهّزوه مرة وحدة.',
  startT='جاهز بدقيقتين',
  steps=['افتحوا الرابط على Safari', 'مشاركة، وبعدين Add to Home Screen', 'افتحوا RAFIQ وجاوبوا 3 أسئلة'],
  payT='Apple Pay بيتسجّل لحاله',
  pay=['افتحوا Shortcuts، وبعدين Automation و Transaction', 'أضيفوا Append to Note على RAFIQ inbox', 'الصقوها بـ RAFIQ مرة باليوم'],
  scNote='تسجيل Apple Pay بدّه iOS 17 أو أحدث. أندرويد: قائمة Chrome ⋮، و Add to Home screen.',
  get='بدّي RAFIQ تبعي', sound='اضغطوا للصوت',
  vidT='شوفوا كيف تجهّزوه', vidA='شغّلوا فيديو التجهيز', legal='RAFIQ بيساعدكم تخطّطوا. مش نصيحة مالية.'),
}


def dot(s):
    """Headlines end in a gold full stop."""
    return s[:-1] + '<i>.</i>' if s.endswith('.') else s


def page(t):
    ar = t['lang'] == 'ar'
    me = t['lang']
    redirect = ("" if ar
                else "if(!/index(\\.html)?$/.test(location.pathname)&&(s==='ar'||(!s&&/^ar/i.test(navigator.language||''))))location.replace('ar.html');")
    arw = f'<span class="arw" aria-hidden="true">{ICON["arrow"]}</span>'
    cur = ' aria-current="page"'
    en_cur, ar_cur = ('', cur) if ar else (cur, '')
    lang_sw = (f'<a href="index.html" data-lang="en" hreflang="en" lang="en"{en_cur}>{t["langs"][0]}</a>'
               f'<a href="ar.html" data-lang="ar" hreflang="ar" lang="ar"{ar_cur}>{t["langs"][1]}</a>')
    ph = lambda img, cls: f'<figure class="ph {cls}"><img src="img/{img}.jpg?v={V('img/'+img+'.jpg')}" alt="" width="780" height="1688" decoding="async"></figure>'
    lab = lambda n, s: f'<p class="lab rv"><span class="n" dir="ltr">0{n}</span>{s}</p>'

    feats = ''.join(f'<li class="rv" style="--d:{k+3}"><span class="ic">{ICON[i]}</span><b>{h}</b><span>{x}</span></li>'
                    for k, (i, h, x) in enumerate(t['feats']))
    tabs = ''.join(f'<button class="tab" type="button" role="tab" data-i="{k}" aria-selected="{str(k == 0).lower()}">'
                   f'<b dir="ltr">{n}</b><i class="fill"></i></button>' for k, (_, n, _d) in enumerate(t['tabs']))
    descs = ''.join(f'<p class="desc{" on" if k == 0 else ""}" data-i="{k}">{d}</p>' for k, (_, _n, d) in enumerate(t['tabs']))
    screens = ''.join(f'<img class="scr{" on" if k == 0 else ""}" data-i="{k}" src="img/{img}.jpg?v={V('img/'+img+'.jpg')}" alt="RAFIQ {n}" width="780" height="1688" loading="lazy" decoding="async">'
                      for k, (img, n, _d) in enumerate(t['tabs']))
    ol = lambda xs: ''.join(f'<li><span class="sn" dir="ltr">{k+1}</span><span>{x}</span></li>' for k, x in enumerate(xs))
    pdf = f'pdf/rafiq-tour-{me}.pdf'
    pdfv = V(pdf) if (HERE / pdf).exists() else '0'
    vid = f'video/setup-{me}'

    head = f'''<!DOCTYPE html>
<html lang="{t['lang']}" dir="{t['dir']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{t['title']}</title>
<meta name="description" content="{t['desc']}">
<meta property="og:title" content="{t['title']}">
<meta property="og:description" content="{t['desc']}">
<meta property="og:image" content="{SITE}guide/img/today.jpg">
<meta name="theme-color" content="#111214">
<link rel="icon" type="image/png" href="img/mark.png">
<link rel="alternate" hreflang="en" href="{SITE}guide/"><link rel="alternate" hreflang="ar" href="{SITE}guide/ar.html">
<script>try{{var s=localStorage.getItem('rafiq.lang');{redirect}}}catch(e){{}}document.documentElement.classList.add('js')</script>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="{FONTS}" rel="stylesheet">
<link rel="stylesheet" href="home.css?{V('home.css')}">
</head>
'''
    body = f'''<body class="{me}">

<header class="top">
  <div class="wrap top-in">
    <a class="brand" href="#what" aria-label="RAFIQ"><img src="img/mark.png" alt="" width="30" height="30"><span class="nm" dir="ltr">RAFIQ</span><span class="byo">{t['by']}</span></a>
    <span class="lang">{lang_sw}</span>
    <a class="priv" href="{t['priv']}"><span class="lg">{t['privacy']}</span><span class="sh">{t['privS']}</span></a>
    <a class="btn sm" href="{APP}"><span class="lg">{t['open']}</span><span class="sh">{t['openS']}</span></a>
  </div>
  <i class="pg" aria-hidden="true"></i>
</header>

<main>
<section id="what" class="sec s1" data-hd="dark">
  <div class="wrap sin s1-in">
    <div class="tx">
      {lab(1, t['l1'])}
      <h1 class="rv" style="--d:1">{dot(t['h1'])}</h1>
      <p class="kick rv" style="--d:2">{t['kick']}</p>
      <ul class="feats">{feats}</ul>
    </div>
    <div class="fan" aria-hidden="true"><i class="glow"></i>{ph('plan', 'f1')}{ph('today', 'f2')}{ph('coach', 'f3')}</div>
    <a class="cue" href="#get" aria-label="{t['more']}"><span>{ICON['down']}</span></a>
  </div>
</section>

<section id="get" class="sec s2" data-hd="light">
  <div class="wrap sin s2-in">
    <div class="tx">
      {lab(2, t['l2'])}
      <h2 class="rv" style="--d:1">{dot(t['h2'])}</h2>
      <div class="tabs rv" style="--d:2" role="tablist">{tabs}</div>
      <div class="descs rv" style="--d:3">{descs}</div>
      <p class="pdfw rv" style="--d:4"><a class="pdf" href="{pdf}?v={pdfv}" download><span class="ic">{ICON['pdf']}</span><span class="pt"><b>{t['pdf']}</b><small>{t['pdfS']}</small></span></a><span class="ask" aria-hidden="true">{t['pdfAsk']}</span>{FINGER}</p>
    </div>
    <div class="stage rv" style="--d:1">
      <div class="ph3" role="button" tabindex="0" aria-label="{t['live']}"><div class="scrn">{screens}</div><span class="tryb" aria-hidden="true"><span class="dotl"></span>{t['badge']}</span></div>
      <span class="tapfx" aria-hidden="true"><i class="rp"></i>{FINGER}</span>
      <div class="shadow" aria-hidden="true"></div>
    </div>
  </div>
</section>

<section id="start" class="sec s3" data-hd="dark">
  <div class="wrap sin s3-in">
    <div class="tx">
      {lab(3, t['l3'])}
      <h2 class="rv" style="--d:1">{dot(t['h3'])}</h2>
      <div class="how">
        <div class="hw rv" style="--d:3"><p class="ht">{t['startT']}</p><ol>{ol(t['steps'])}</ol></div>
        <div class="hw rv" style="--d:4"><p class="ht">{t['payT']}</p><ol>{ol(t['pay'])}</ol></div>
      </div>
      <p class="andr rv" style="--d:5">{t['scNote']}</p>
    </div>
    <div class="flow rv" style="--d:2">
      <button class="vbig" type="button" aria-label="{t['vidA']}"><span class="vp">{ICON['play']}</span></button>
      <p class="vt">{t['vidT']} <span dir="ltr">0:33</span></p>
      <a class="btn get" href="{APP}">{t['get']}{arw}</a>
    </div>
    <footer class="foot"><img src="img/logo-white.png" alt="OOS" width="74" height="20"><p>{t['legal']}</p></footer>
  </div>
</section>
</main>

<div class="sheet" role="dialog" aria-modal="true" aria-label="RAFIQ" hidden>
  <div class="lvbox"></div><i class="spin" aria-hidden="true"></i>
  <button class="x lx" type="button" aria-label="{t['close']}"><svg viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18"/></svg></button>
</div>

<div class="vs" role="dialog" aria-modal="true" aria-label="{t['vidT']}" hidden>
  <video playsinline preload="none" data-src="{vid}.mp4?v={V(vid+'.mp4')}" poster="{vid}.jpg?v={V(vid+'.jpg')}"></video>
  <button class="snd" type="button"><svg viewBox="0 0 24 24"><path d="M4 9.5h3.5L12 5.5v13l-4.5-4H4z"/><path d="M15.5 9a4 4 0 010 6M18 6.5a7.5 7.5 0 010 11"/></svg>{t['sound']}</button>
  <button class="x vx" type="button" aria-label="{t['close']}"><svg viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18"/></svg></button>
</div>

<script>try{{localStorage.setItem('rafiq.lang','{me}');document.querySelectorAll('[data-lang]').forEach(function(a){{a.addEventListener('click',function(){{localStorage.setItem('rafiq.lang',a.dataset.lang)}})}})}}catch(e){{}}</script>
<script>window.RAFIQ_APP='{APP}'</script>
<script src="home.js?{V('home.js')}" defer></script>
</body>
</html>
'''
    if ar:  # English app words inside Arabic text: keep them whole and in the right order
        for w in ['AI', 'PDF', 'Add to Home Screen', 'Add to Home screen', 'Set up in 2 minutes', 'Log Apple Pay automatically', 'Apple Pay import', 'Append to Note', 'RAFIQ inbox', 'Run Immediately', 'Transaction', 'Automation', 'Shortcuts', 'My data', 'Apple Pay', 'iOS 17', 'Paste', 'Safari', 'Chrome', 'RAFIQ']:
            body = re.sub(rf'(?<!"ltr">)(?<=[\s،(>])({re.escape(w)})(?=[\s.،<)])', r'<span class="lat" dir="ltr">\1</span>', body)
    return head + body


def build():
    for t in T.values():
        name = 'index.html' if t['lang'] == 'en' else 'ar.html'
        (HERE / name).write_text(page(t), encoding='utf-8')
    print('built index.html, ar.html')
