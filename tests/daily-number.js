/* Checks the daily number, backups and privacy features in a phone-sized browser, with made-up figures.
   Run: node tests/daily-number.js   (needs Playwright and Chromium) */
const http=require('http'),fs=require('fs'),path=require('path'),assert=require('assert');
const {chromium,devices}=require('playwright');
const ROOT=path.join(__dirname,'..'),SHOTS=process.env.SHOTS;
const TYPES={'.html':'text/html','.js':'text/javascript','.png':'image/png','.webmanifest':'application/manifest+json'};
const server=http.createServer((q,r)=>{let f=path.join(ROOT,decodeURIComponent(q.url.split('?')[0]));if(f.endsWith('/'))f+='index.html';
  fs.readFile(f,(e,d)=>{r.writeHead(e?404:200,{'Content-Type':TYPES[path.extname(f)]||'text/plain'});r.end(d)})});
const at=(d,t='10:00')=>new Date(`2026-${d}T${t}:00+03:00`);
let browser,base;
async function app(when,{cash='600',salary='700',day='25',min='',cap=''}={}){
  const c=await browser.newContext({...devices['iPhone 14'],timezoneId:'Asia/Amman'}),p=await c.newPage();
  p.setDefaultTimeout(8000);p.errors=[];p.on('pageerror',e=>p.errors.push(e.message));
  await p.clock.install({time:when});await p.goto(base+'/next/');await p.clock.runFor(1500);await p.click('#gbLater');
  await p.click('text=Set up in 2 minutes');await p.fill('#wcash',cash);await p.click('text=Next');
  await p.fill('#wsal',salary);await p.fill('#wpay',day);await p.click('text=Next');await p.click('text=No debts, next');
  await p.fill('#wmin',min);await p.fill('#wcap',cap);if(SHOTS)await p.screenshot({path:SHOTS+'/limits.png'});
  await p.click('text=Next');await p.click('text=Show my number');await p.clock.runFor(3000);await p.click('text=Later');await p.clock.runFor(1000);
  p.go=async w=>{await p.clock.setSystemTime(w);await p.reload();await p.clock.runFor(2500)};
  p.m=()=>p.evaluate(()=>{const M=compute();return {...M,hero:document.querySelector('.big').innerText,sentence:document.querySelector('.hero .sentence').innerText,asks:document.querySelectorAll('.payask').length,salary:S.profile.salary,got:Object.keys(S.salaryGot)}});
  p.tap=async s=>{await p.click(s);await p.clock.runFor(2500)};
  p.shot=async n=>{if(SHOTS)await p.screenshot({path:`${SHOTS}/${n}.png`,fullPage:true})};
  p.add=async(n,sel)=>{await p.tap('#plus');for(const k of String(n))await p.click(`[data-k="${k}"]`);if(sel)await p.click(sel);await p.tap('#aSave')};
  p.paste=async(t,same)=>{await p.tap('#plus');await p.click('[data-type=import]');await p.fill('#apText',t);await p.click('#apGo');
    if(same)await p.check('#apIn',{force:true});if(SHOTS)await p.locator('#sheet').screenshot({path:SHOTS+'/import.png'});await p.tap('#apSave')};
  return p}
const T={
 'late pay keeps asking and plans a week':async()=>{const p=await app(at('12-20'),{cash:'60'});await p.go(at('12-25'));let m=await p.m();assert(m.payToday&&m.asks===1);
   await p.tap('text=Not yet');assert.equal((await p.m()).asks,0);
   await p.go(at('12-26'));m=await p.m();assert(m.payLate&&m.asks===1);assert.equal(m.days,7);assert.equal(m.hero,'8.5');assert.equal(m.nextPay,'2027-01-02');await p.shot('late');
   await p.tap('text=Yes, in full');m=await p.m();assert.equal(m.cash,760);assert.equal(m.nextPay,'2027-01-25');assert.deepEqual(m.got,['2026-12']);assert.equal(m.asks,0);return p},
 'late pay already in cash is not added twice':async()=>{const p=await app(at('12-20'),{cash:'60'});await p.go(at('12-27'));await p.evaluate(()=>{S.cash={amount:760,ts:Date.now()};save();render()});
   await p.tap('text=Already in my cash');const m=await p.m();assert.equal(m.cash,760);assert.equal(m.asks,0);assert.equal(m.nextPay,'2027-01-25');return p},
 'part, then the rest, keeps the usual salary':async()=>{const p=await app(at('12-20'),{cash:'60'});await p.go(at('12-26'));await p.tap('text=Part of it');await p.fill('#pP','300');await p.tap('#pPs');
   await p.go(at('12-30'));await p.evaluate(()=>recordSalary(400));const m=await p.m();assert.equal(m.salary,700);assert.equal(m.cash,760);assert.deepEqual(m.got,['2026-12']);return p},
 'early pay counts for the coming payday':async()=>{const p=await app(at('12-10'));await p.go(at('12-23'));await p.evaluate(()=>{recordSalary(700);save();render()});const m=await p.m();assert.deepEqual(m.got,['2026-12']);assert.equal(m.nextPay,'2027-01-25');assert(!m.payLate);return p},
 'pay on the day, and no question before the first payday':async()=>{const p=await app(at('12-28'));let m=await p.m();assert(!m.payLate&&m.asks===0);const q=await app(at('12-20'));await q.go(at('12-25'));await q.tap('text=Yes, in full');await q.go(at('12-26'));m=await q.m();assert(!m.payLate);assert.equal(m.nextPay,'2027-01-25');return p},
 'no fixed payday still works':async()=>{const p=await app(at('12-01'),{day:''});await p.go(at('12-31'));let m=await p.m();assert(m.payLate&&m.asks===1);await p.tap('text=Yes, in full');m=await p.m();assert.equal(m.cash,1300);assert(!m.payLate);return p},
 'no cash shows zero':async()=>{const p=await app(at('12-10'),{cash:'0',min:'5'});let m=await p.m();assert.equal(m.hero,'0.0');assert.equal(m.standing,'short');assert.equal(m.shortfall,75);await p.shot('zero');
   const q=await app(at('12-10'),{cash:'0'});m=await q.m();assert.equal(m.hero,'0.0');assert.equal(m.standing,'short');return p},
 'below the minimum shows the real amount':async()=>{const p=await app(at('12-10'),{cash:'30',min:'5'});const m=await p.m();assert.equal(m.hero,'2.0');assert.equal(m.shortfall,45);return p},
 'limits are asked, never assumed':async()=>{const p=await app(at('12-10'));assert.equal((await p.m()).hero,'40.0');const q=await app(at('12-10'),{cap:'15'});assert.equal((await q.m()).hero,'15.0');await q.tap('text=your limit 15/day');assert(await q.locator('#dCap').isVisible());return q},
 'imports after the cash check lower cash':async()=>{const p=await app(at('12-10'),{cash:'300'});await p.go(at('12-11'));const b=await p.m();await p.paste('Cozmo JOD 40.00 11 Dec 2026\nCareem 3.50 JOD 11 Dec 2026');const m=await p.m();
   assert.equal(m.cash,256.5);assert.equal(m.pocketToday,43.5);assert.equal(m.free,b.free);assert.equal(m.leftToday,0);await p.go(at('12-12'));const n=await p.m();assert.equal(n.free,256.5);return p},
 'imports before the cash check do not':async()=>{const p=await app(at('12-10'),{cash:'300'});await p.paste('Cozmo JOD 40.00 9 Dec 2026');const m=await p.m();assert.equal(m.cash,300);assert.equal(m.spent7,40);return p},
 'same-day imports use the time, or ask':async()=>{let p=await app(at('12-10'),{cash:'300'});await p.go(at('12-10','20:00'));await p.paste('Cozmo · JOD 10.00 · 10 Dec 2026 at 8:15 AM\nCareem · JOD 3.00 · 10 Dec 2026 at 6:30 PM');assert.equal((await p.m()).cash,297);
   p=await app(at('12-10'),{cash:'300'});await p.paste('Cozmo JOD 10.00 10 Dec 2026',true);assert.equal((await p.m()).cash,300);p=await app(at('12-10'),{cash:'300'});await p.paste('Cozmo JOD 10.00 10 Dec 2026');assert.equal((await p.m()).cash,290);return p},
 'regular costs are counted once':async()=>{const p=await app(at('12-10'),{cash:'300'});await p.evaluate(()=>{S.regular.push({id:'f',name:'Fuel',amount:60,per:'month',u:1});save();render()});const b=await p.m();assert.equal(b.free,270.41);
   await p.add(20,'[data-reg=f]');let m=await p.m();assert.equal(m.free,270.41);assert.equal(m.regUntil,9.59);await p.add(40,'[data-reg=f]');m=await p.m();assert.equal(m.regUntil,0);assert.equal(m.free,240);await p.go(at('12-11'));m=await p.m();assert.equal(m.free,240);assert.equal(m.regUntil,0);
   await p.go(at('12-25'));await p.tap('text=Yes, in full');m=await p.m();assert(m.regUntil>55);return p},
 'numbers with commas':async()=>{const p=await app(at('12-10'),{cash:'1,200'});assert.equal((await p.m()).cash,1200);assert.deepEqual(await p.evaluate(()=>['12,5','1,250.75','0,500','1,200,000','١٢٫٥'].map(num)),[12.5,1250.75,0.5,1200000,12.5]);return p},
 'locked backup: unreadable, wrong password refused, restores fully':async()=>{const p=await app(at('12-10'),{cash:'432'});await p.add(12);const before=await p.evaluate(()=>JSON.stringify({c:S.cash,t:S.txns,p:S.profile}));
   await p.evaluate(()=>{navigator.canShare=undefined;doBackup()});await p.clock.runFor(500);await p.fill('#bP','short');await p.click('#bGo');assert(await p.locator('#bP').isVisible());
   await p.fill('#bP','made up pass');await p.fill('#bP2','made up pass');if(SHOTS)await p.screenshot({path:SHOTS+'/backup.png'});await p.click('#bGo');await p.waitForSelector('#bSave');
   const [d]=await Promise.all([p.waitForEvent('download'),p.click('#bSave')]);const file=fs.readFileSync(await d.path(),'utf8');assert(!/432|cash|salary|txns/.test(file));
   const q=await app(at('12-11'),{cash:'1'});const load=async()=>{await q.evaluate(t=>previewImport(t),file);await q.clock.runFor(500)};await load();
   await q.fill('#uP','wrong pass');await q.click('#uGo');await q.waitForFunction(()=>document.querySelector('#uGo').textContent==='Open'&&!document.querySelector('#uGo').disabled);assert.equal((await q.m()).cash,1);
   await q.fill('#uP','made up pass');await q.click('#uGo');await q.waitForSelector('#iR');await q.tap('#iR');assert.equal(await q.evaluate(()=>JSON.stringify({c:S.cash,t:S.txns,p:S.profile})),before);assert.deepEqual(q.errors,[]);return p},
 'older open backup still restores':async()=>{const p=await app(at('12-10'),{cash:'50'});await p.evaluate(()=>{const o=JSON.parse(JSON.stringify(S));o.cash.amount=77;previewImport(JSON.stringify(o))});await p.clock.runFor(500);await p.tap('#iR');assert.equal((await p.m()).cash,77);return p},
 'app lock':async()=>{const p=await app(at('12-10'),{cash:'432'});await p.evaluate(()=>openLock());await p.clock.runFor(500);await p.fill('#l1','135790');await p.fill('#l2','135790');await p.click('#lOn');await p.waitForFunction(()=>localStorage.getItem('rafiq.lock'));assert(!(await p.evaluate(()=>localStorage.getItem('rafiq.lock'))).includes('135790'));
   await p.go(at('12-10','11:00'));assert.equal(await p.innerText('#app'),'');await p.shot('lock');
   for(let i=0;i<5;i++){await p.fill('#lc','000000');await p.waitForFunction(n=>JSON.parse(localStorage.getItem('rafiq.lock')).bad===n,i+1)}
   await p.fill('#lc','135790');await p.waitForFunction(()=>/Wait/.test(document.querySelector('#lm').textContent));assert(await p.locator('#lock').isVisible());
   await p.clock.setSystemTime(at('12-10','11:05'));await p.fill('#lc','');await p.fill('#lc','135790');await p.waitForSelector('#lock',{state:'detached'});assert.equal((await p.m()).cash,432);
   const away=async ms=>p.evaluate(ms=>{Object.defineProperty(document,'hidden',{value:true,configurable:true});document.dispatchEvent(new Event('visibilitychange'));const veil=getComputedStyle(document.body).visibility;awayAt-=ms;Object.defineProperty(document,'hidden',{value:false,configurable:true});document.dispatchEvent(new Event('visibilitychange'));return veil},ms);
   assert.equal(await away(5000),'hidden');assert.equal(await p.locator('#lock').count(),0);await away(61000);assert.equal(await p.locator('#lock').count(),1);
   await p.click('#lf');await p.click('#lf');await p.clock.runFor(1500);assert.equal(await p.evaluate(()=>localStorage.getItem('rafiq.lock')),null);assert(await p.locator('text=Set up in 2 minutes').isVisible());return p},
 'hidden amounts show nowhere, prompt stays real':async()=>{const p=await app(at('12-10'),{cash:'4321',salary:'8765'});await p.evaluate(()=>{S.debts.push({id:'d',name:'Loan',balance:6543,asOf:Date.now(),payment:210,rate:5,day:25,since:today(),u:1});S.bills.push({id:'b',name:'Net',amount:234,date:addDays(today(),2),repeat:'monthly',u:1});save();render()});await p.tap('[data-act=hide]');await p.shot('hidden');
   for(const t of ['today','ahead','debts','coach']){await p.tap(`[data-tab=${t}]`);await p.evaluate(()=>document.querySelectorAll('details').forEach(d=>d.open=true));const x=(await p.innerText('#app')).replace('Rounded down to 0.1.','');assert(!/\d[\d,]*\.\d|4,?321|8,?765|6,?543|\b210\b|\b234\b/.test(x),t+': '+x.match(/.{0,30}(\d[\d,]*\.\d|4,?321|8,?765|6,?543|\b210\b|\b234\b).{0,20}/))}
   assert((await p.evaluate(()=>buildPrompt())).includes('4,321'));await p.go(at('12-10'));assert((await p.innerText('.big')).includes('•••'));return p},
 'every tab opens':async()=>{const p=await app(at('12-10'));for(const t of ['ahead','debts','coach','today']){await p.tap(`[data-tab=${t}]`);assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth))}await p.tap('[data-act=openData]');return p}
};
(async()=>{await new Promise(r=>server.listen(0,r));base='http://localhost:'+server.address().port;browser=await chromium.launch();
  const names=Object.keys(T).filter(n=>!process.argv[2]||n.includes(process.argv[2]));let bad=0;
  const run=async n=>{try{const p=await T[n]();assert.deepEqual(p.errors,[]);console.log('ok   '+n)}catch(e){bad++;console.log('FAIL '+n+'\n     '+String(e.message).slice(0,400)+'\n     '+(e.stack.match(/daily-number\.js:\d+:\d+/g)||[]).slice(-2))}};
  const queue=names.slice();await Promise.all([1,2,3].map(async()=>{while(queue.length)await run(queue.shift())}));
  await browser.close();server.close();console.log(`${names.length-bad} of ${names.length} passed`);process.exit(bad?1:0)})();
