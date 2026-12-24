"""Builds privacy/index.html and privacy/ar.html (one compact page each)."""
import os
HERE=os.path.dirname(os.path.abspath(__file__))
CSS="""*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:#F4F2ED;color:#1B1C1F;font:400 15px/1.65 'Readex Pro',-apple-system,system-ui,sans-serif;-webkit-font-smoothing:antialiased}
a{color:inherit}
.top{position:sticky;top:0;z-index:5;background:rgba(17,18,20,.94);-webkit-backdrop-filter:blur(14px);backdrop-filter:blur(14px);color:#fff}
.top div{max-width:760px;margin:0 auto;padding:0 20px;height:58px;display:flex;align-items:center;justify-content:space-between;gap:10px}
.brand{display:flex;align-items:center;gap:9px;text-decoration:none;font:700 18px 'Unbounded',sans-serif}
.brand img{width:28px;height:28px;border-radius:8px}.brand span{direction:ltr;unicode-bidi:isolate}
i{font-style:normal;color:#E2A811}
nav{display:flex;gap:8px;align-items:center}
.lang{padding:7px 13px;border-radius:999px;border:1px solid rgba(255,255,255,.22);text-decoration:none;font-weight:500;font-size:13px}
.btn{padding:8px 14px;border-radius:999px;background:#E2A811;color:#111214;text-decoration:none;font-weight:600;font-size:13px;white-space:nowrap}
main{max-width:760px;margin:0 auto;padding:30px 20px 48px}
.doc{background:#fff;border:1px solid #E4E0D7;border-radius:18px;padding:28px 28px 10px}
h1{font:700 26px/1.2 'Unbounded',sans-serif;letter-spacing:-.02em;margin:0 0 6px}
.meta{color:#6B6B70;font-size:13px;margin:0 0 20px}
.sum{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin:0 0 22px}
.sum div{background:#111214;color:#fff;border-radius:12px;padding:12px 14px;font-size:13px;line-height:1.45}
.sum b{display:block;font-size:14px;margin-bottom:2px;color:#E2A811}
section{display:grid;grid-template-columns:170px 1fr;gap:4px 24px;padding:16px 0;border-top:1px solid #EEEAE2}
h2{font:600 14px/1.4 'Readex Pro',sans-serif;margin:0;color:#111214}
section p,section li{margin:0 0 6px;color:#3A3B40}
section ul{margin:0;padding-inline-start:18px}
[dir=rtl] h1{font-family:'Alexandria',sans-serif;font-weight:800;letter-spacing:0;line-height:1.4}
@media (max-width:620px){.doc{padding:22px 18px 6px;border-radius:16px}.sum{grid-template-columns:1fr}section{grid-template-columns:1fr}h1{font-size:23px}main{padding:20px 14px 36px}}
"""
T={
'en':dict(dir='ltr',lang='en',title='RAFIQ by OOS — Privacy policy',home='../guide/',other='ar.html',olang='ar',oname='العربية',open='Open the app',
 h1='Privacy policy',meta='RAFIQ by OOS · Last updated 23 December 2026',
 sum=[('Stays on your phone','Your numbers are saved only in this app on your phone.'),('Nothing is sent','No account, no server, no tracking, no ads.'),('You are in control','Back up, export or delete everything yourself.')],
 secs=[('What RAFIQ stores','<p>Cash, salary, payday (if you give one), bills, debts, regular costs and the payments you log. It is kept in your phone’s browser storage for this app only.</p>'),
  ('What RAFIQ sends','<p>Nothing. RAFIQ has no account, no server, no analytics and no ads. A lock inside the app blocks it from contacting any other server.</p>'),
  ('What we can see','<p>None of your numbers. The website host (GitHub) keeps standard technical logs when the app files are downloaded, such as an IP address. It never sees what you type.</p>'),
  ('Apple Pay and Shortcuts','<p>If you set up the iPhone Shortcut, your iPhone writes each Apple Pay payment into a note on your phone. RAFIQ only reads that text when you paste it in yourself.</p>'),
  ('Things you control','<ul><li><b>Backups:</b> a backup file is made on your phone. You choose where to keep it. With a password, nobody can read the file without it, and nobody can recover a lost password.</li><li><b>App lock and hidden amounts:</b> a code keeps out someone holding your open phone. It does not encrypt the numbers; your phone’s own passcode protects them.</li><li><b>AI prompt:</b> RAFIQ can write a question for an AI tool. Nothing leaves your phone unless you copy and paste it.</li><li><b>Deleting:</b> My data → Start over, or remove the app and clear Safari data for this site.</li></ul>'),
  ('Children','<p>RAFIQ is made for adults managing their own money.</p>'),
  ('Not financial advice','<p>RAFIQ helps you plan. It does not give financial, legal or tax advice.</p>'),
  ('Contact','<p>RAFIQ by OOS. Write to us with the <a href="https://oshakkman.github.io/#start">contact form</a> on the OOS website. Please do not send your money figures. What you write in that form is sent to OOS; it is separate from the app.</p>')]),
'ar':dict(dir='rtl',lang='ar',title='RAFIQ by OOS — سياسة الخصوصية',home='../guide/ar.html',other='./',olang='en',oname='English',open='افتحوا التطبيق',
 h1='سياسة الخصوصية',meta='RAFIQ by OOS · آخر تحديث 23 كانون الأول 2026',
 sum=[('على تلفونكم','أرقامكم محفوظة بس جوّا التطبيق على تلفونكم.'),('ما بينبعث شي','لا حساب، لا سيرفر، لا تتبّع، لا إعلانات.'),('القرار إلكم','بتحفظوا نسخة، أو بتمسحوا كل شي بإيدكم.')],
 secs=[('شو بيحفظ RAFIQ','<p>المصاري اللي معكم، الراتب ويوم نزوله (إذا حطيتوه)، الفواتير، الديون، المصاريف الثابتة والدفعات اللي بتسجّلوها. كلها بذاكرة المتصفح على تلفونكم، لهالتطبيق بس.</p>'),
  ('شو بيبعث RAFIQ','<p>ولا شي. ما في حساب، ولا سيرفر، ولا إحصائيات، ولا إعلانات. وفي قفل جوّا التطبيق بيمنعه يتواصل مع أي سيرفر ثاني.</p>'),
  ('شو منقدر نشوف إحنا','<p>ولا رقم من أرقامكم. الموقع المستضيف (GitHub) بيحتفظ بسجلات تقنية عادية لما تنزل ملفات التطبيق، زي عنوان IP. وما بيشوف أي شي بتكتبوه.</p>'),
  ('Apple Pay والاختصارات','<p>إذا جهّزتوا اختصار الآيفون، تلفونكم بيكتب كل دفعة Apple Pay بملاحظة على تلفونكم. RAFIQ بيقرأ هالنص بس لما تلصقوه بإيدكم.</p>'),
  ('أشياء بإيدكم','<ul><li><b>النسخة الاحتياطية:</b> بتنعمل على تلفونكم، وإنتو بتقرروا وين تحفظوها. مع كلمة سر، ما حدا بيقدر يقرأ الملف بدونها، وإذا ضاعت ما حدا بيقدر يرجّعها.</li><li><b>قفل التطبيق وإخفاء المبالغ:</b> الرمز بيمنع أي حدا ماسك تلفونكم وهو مفتوح. بس ما بيشفّر الأرقام، اللي بيحميها رمز التلفون نفسه.</li><li><b>سؤال الذكاء الاصطناعي:</b> RAFIQ بيجهّز سؤال، وما بيطلع من تلفونكم إلا إذا نسختوه ولصقتوه بإيدكم.</li><li><b>المسح:</b> My data ← Start over، أو احذفوا التطبيق وامسحوا بيانات Safari لهالموقع.</li></ul>'),
  ('الأطفال','<p>RAFIQ معمول للكبار اللي بديروا مصاريهم.</p>'),
  ('مش نصيحة مالية','<p>RAFIQ بيساعدكم تخططوا، وما بيعطي نصيحة مالية أو قانونية أو ضريبية.</p>'),
  ('تواصل','<p>RAFIQ by OOS. احكوا معنا من <a href="https://oshakkman.github.io/ar/#start">نموذج التواصل</a> على موقع OOS. لو سمحتوا ما تبعثوا أرقام مصاريكم. اللي بتكتبوه بالنموذج بيوصل لـ OOS، وهو منفصل عن التطبيق.</p>')])}
def page(k):
    t=T[k]
    redirect="if(!/index(\\.html)?$/.test(location.pathname)&&(s==='ar'||(!s&&/^ar/i.test(navigator.language||''))))location.replace('ar.html');" if k=='en' else ""
    head=f"""<!DOCTYPE html>
<html lang="{t['lang']}" dir="{t['dir']}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{t['title']}</title><meta name="theme-color" content="#111214">
<link rel="icon" type="image/png" href="../guide/img/mark.png">
{'<script>try{var s=localStorage.getItem(\'rafiq.lang\');'+redirect+'}catch(e){}</script>' if redirect else ''}
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Unbounded:wght@700&family=Readex+Pro:wght@400;500;600&family=Alexandria:wght@800&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>
<header class="top"><div><a class="brand" href="{t['home']}"><img src="../guide/img/mark.png" alt=""><span>rafiq<i>.</i></span></a>
<nav><a class="lang" href="{t['other']}" data-lang="{t['olang']}">{t['oname']}</a><a class="btn" href="../next/">{t['open']}</a></nav></div></header>
<main><article class="doc">
<h1>{t['h1']}<i>.</i></h1><p class="meta">{t['meta']}</p>
<div class="sum">{''.join(f'<div><b>{a}</b>{b}</div>' for a,b in t['sum'])}</div>
{''.join(f'<section><h2>{a}</h2><div>{b}</div></section>' for a,b in t['secs'])}
</article></main>
<script>try{{localStorage.setItem('rafiq.lang','{k}')}}catch(e){{}}
document.querySelectorAll('[data-lang]').forEach(function(a){{a.addEventListener('click',function(){{try{{localStorage.setItem('rafiq.lang',a.dataset.lang)}}catch(e){{}}}})}});</script>
</body></html>
"""
    return head
open(os.path.join(HERE,'index.html'),'w').write(page('en'))
open(os.path.join(HERE,'ar.html'),'w').write(page('ar'))
print('built')
