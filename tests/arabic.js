/* Opens every screen in Arabic and fails on any English left, on sideways scrolling, or on translated user words.
   Run: node tests/arabic.js   (needs Playwright and Chromium; made-up figures) */
const http=require('http'),fs=require('fs'),path=require('path'),assert=require('assert');
const {chromium,devices}=require('playwright');
const ROOT=path.join(__dirname,'..'),SHOTS=process.env.SHOTS;
const TYPES={'.html':'text/html','.js':'text/javascript','.png':'image/png','.woff2':'font/woff2','.webmanifest':'application/manifest+json'};
const server=http.createServer((q,r)=>{let f=path.join(ROOT,decodeURIComponent(q.url.split('?')[0]));if(f.endsWith('/'))f+='index.html';
  fs.readFile(f,(e,d)=>{r.writeHead(e?404:200,{'Content-Type':TYPES[path.extname(f)]||'text/plain'});r.end(d)})});
const at=(d,t='10:00')=>new Date(`2026-${d}T${t}:00+03:00`);
const ALLOW=/RAFIQ by OOS|RAFIQ|OOS|rafiq|English|Apple Pay|iPhone|iOS|iCloud Drive|GitHub|Wallet|Shortcuts|Automation|Transaction|Run Immediately|Next|Append to Note|inbox|Merchant|Current Date|Done|Debt 1|Bill 1|engineering change|Android|\d+\/\d+\/\d+, [\d:]+ [AP]M|https?:\S+/g;
let browser,base;
async function page(when){const c=await browser.newContext({...devices['iPhone 14'],timezoneId:'Asia/Amman'}),p=await c.newPage();p.setDefaultTimeout(8000);
  p.errors=[];p.left=new Set();p.on('pageerror',e=>p.errors.push(e.message));await p.clock.install({time:when});
  p.look=async n=>{await p.clock.runFor(1500);const r=await p.evaluate(()=>{const out=[],bare=x=>x.replace(/[\u2066\u2068][^\u2069]*\u2069/g,'');
      const w=document.createTreeWalker(document.body,5);for(let e=w.currentNode;e;e=w.nextNode()){if(e.nodeType===3){if(!e.parentElement.closest('pre,script,style,textarea'))out.push(bare(e.nodeValue))}else for(const a of ['placeholder','aria-label','title'])if(e.hasAttribute(a))out.push(bare(e.getAttribute(a)))}
      return {out,wide:document.documentElement.scrollWidth-innerWidth,miss:[...TR_MISS]}});
    r.out.map(x=>x.replace(ALLOW,'').trim()).filter(x=>/[A-Za-z]/.test(x)).concat(r.miss.map(x=>'MISS '+x)).forEach(x=>p.left.add(x));
    assert(r.wide<=0,n+' scrolls sideways');if(SHOTS)await p.screenshot({path:`${SHOTS}/ar-${n}.png`,fullPage:!/sheet|tour|setup/.test(n)})};
  p.act=async(a,n,extra)=>{await p.evaluate(([a,x])=>ACTS[a]({dataset:x||{}}),[a,extra]);await p.clock.runFor(900);if(n)await p.look(n)};
  p.shut=async()=>{await p.evaluate(()=>closeSheet());await p.clock.runFor(600)};
  return p}
async function seeded(when,change){const p=await page(when);await p.goto(base+'/next/?lang=ar');
  await p.evaluate(()=>{const T=today(),n=Date.now();META.toured=1;META.a2hsSeen=Date.now()+864e5;gbClear();META.setupDay=addDays(T,-40);S.setupDone=true;Object.assign(S.profile,{salary:700,payday:25,minDaily:5,cap:15});S.cash={amount:420,ts:n-864e5};
    S.salaryGot[ym(addDays(T,-31))]=n;S.salaryGot[ym(T)]=n;
    S.debts=[{id:'d1',name:'Debts',balance:4200,asOf:n,payment:180,rate:7,end:'2029-02',day:25,since:T,u:n},{id:'d2',name:'Visa',balance:300,asOf:n,payment:0,rate:20,end:'',day:5,since:T,u:n}];
    S.bills=[{id:'b1',name:'Phone. Work',amount:15,date:addDays(T,2),repeat:'monthly',u:n},{id:'b2',name:'Insurance',amount:480,date:addDays(T,150),repeat:'yearly',u:n},{id:'b3',name:'Net',amount:20,date:addDays(T,-3),repeat:'monthly',u:n}];
    S.regular=[{id:'r1',name:'Fuel',amount:60,per:'month',u:n},{id:'r2',name:'Tax',amount:60,per:'year',u:n}];
    for(let i=0;i<12;i++)if(i%4)S.txns.push({id:'t'+i,type:'spend',amount:6+i,cat:CATS[i%7],date:addDays(T,-i),ts:n-i*864e5-1,note:i%2?'Food':'',u:n});
    S.txns.push({id:'i',type:'income',amount:5,cat:'Money in',date:T,ts:n,note:'',u:n},{id:'x',type:'spend',amount:3,cat:'Food',date:T,ts:n,note:'',noCash:true,u:n},{id:'y',type:'spend',amount:3,cat:'Fun',date:T,ts:n,note:'',inCash:true,u:n});
    S.commitments=[{id:'c1',text:'Save today',due:addDays(T,-1),done:false,u:n},{id:'c2',text:'Walk',due:'',done:true,u:n}]});
  if(change)await p.evaluate(change);await p.evaluate(()=>{save();render()});return p}
const TABS=['today','ahead','debts','coach'];
const tabs=async(p,k)=>{for(const t of TABS){await p.evaluate(t=>{UI.tab=t;render();document.querySelectorAll('details').forEach(d=>d.open=true)},t);await p.look(k+'-'+t)}};
const T={
 'setup':async()=>{const p=await page(at('12-10'));await p.goto(base+'/next/');assert.equal(await p.evaluate(()=>document.documentElement.lang),'en');
   await p.click('#gbLater').catch(()=>{});await p.clock.runFor(1000);if(await p.locator('#gbLater').count())await p.click('#gbLater');
   await Promise.all([p.waitForNavigation(),p.click('text=العربية')]);await p.look('setup-0');assert.equal(await p.evaluate(()=>document.documentElement.dir),'rtl');
   await p.evaluate(()=>installCoach(true));await p.look('setup-install');await p.evaluate(()=>gbClear());
   await p.click('[data-act=wnext]');await p.click('[data-act=wnext]');await p.look('setup-1');await p.fill('#wcash','٦٠٠');await p.click('[data-act=wnext]');await p.click('[data-act=wnext]');await p.look('setup-2');await p.fill('#wsal','700');await p.fill('#wpay','25');await p.click('[data-act=wnext]');
   await p.fill('#wdn','Loan');await p.fill('#wdb','100');await p.fill('#wdp','10');await p.click('[data-act=wadd]');await p.look('setup-3');await p.click('[data-act=wnext]');await p.fill('#wmin','9');await p.fill('#wcap','2');await p.click('[data-act=wnext]');await p.look('setup-4');await p.fill('#wcap','20');await p.click('[data-act=wnext]');await p.look('setup-5');
   await p.click('[data-act=wfinish]');await p.look('setup-6');await p.clock.runFor(2000);await p.look('sheet-asktour');assert.equal(await p.evaluate(()=>S.cash.amount),600);await p.reload();assert.equal(await p.evaluate(()=>document.documentElement.lang),'ar');return p},
 'tabs, on track':async()=>{const p=await seeded(at('12-10'));await tabs(p,'a');await p.evaluate(()=>{UI.mode='pace';UI.tab='today';render()});await p.look('a-pace');
   const x=await p.evaluate(()=>{UI.tab='debts';render();return document.querySelector('#app').innerText});assert(x.includes('Debts'),'a debt named Debts was translated');
   await p.evaluate(()=>{HIDE=true;UI.tab='today';render()});await p.look('a-hidden');return p},
 'tabs, short':async()=>{const p=await seeded(at('12-10'),()=>{S.cash.amount=20});await tabs(p,'b');await p.evaluate(()=>{S.cash.amount=-900;save();render()});await tabs(p,'b0');return p},
 'tabs, late pay':async()=>{const p=await seeded(at('12-27'),()=>{S.salaryGot={}});await tabs(p,'c');await p.evaluate(()=>{UI.mode='pace';UI.tab='today';render()});await p.look('c-pace');return p},
 'tabs, payday and no fixed day':async()=>{const p=await seeded(at('12-25'),()=>{delete S.salaryGot['2026-12']});await tabs(p,'d');await p.evaluate(()=>{S.profile.payday=0;S.profile.lastPayDate=today();save();render()});await tabs(p,'e');
   await p.evaluate(()=>{S.profile.lastPayDate=addDays(today(),-40);META.setupDay=addDays(today(),-40);save();render()});await tabs(p,'e2');return p},
 'tabs, empty':async()=>{const p=await seeded(at('12-24'),()=>{S.debts=[];S.bills=[];S.regular=[];S.txns=[];S.commitments=[];META.setupDay=today()});await tabs(p,'f');await p.act('nothing','f-nothing');return p},
 'tour':async()=>{const p=await seeded(at('12-10'));await p.evaluate(()=>startTour());const n=await p.evaluate(()=>TOUR.length);let seen=0;for(let i=0;i<n;i++){await p.look('tour-'+i);seen++;await p.click('#tGo')}assert.equal(seen,n);await p.look('tour-end');return p},
 'add sheets':async()=>{const p=await seeded(at('12-10'));for(const t of ['spend','income','salary','debt','cash','bill','regular','import']){await p.evaluate(t=>openAdd(t),t);await p.look('sheet-'+t);if(t!=='import'){await p.click('#aSave');await p.clock.runFor(300);await p.look('sheet-saved-'+t)}await p.shut()}
   await p.evaluate(()=>openAdd('import'));await p.click('#apGo');await p.look('sheet-import0');await p.fill('#apText','Cozmo JOD 4.00 9 Dec 2026\nCareem JOD 3.00 1 Dec 2026');await p.click('#apGo');await p.look('sheet-import1');await p.click('#apSave');await p.look('import-done');return p},
 'edit sheets':async()=>{const p=await seeded(at('12-10'));for(const [a,id] of [['editDebt','d1'],['editDebt'],['editBill','b1'],['editBill'],['editReg','r1'],['editReg'],['editTx','t1'],['addPromise'],['shortcut'],['payPart'],['prompt'],['reminders'],['startOver'],['lock'],['backup'],['openData']]){await p.act(a,'sheet-'+a+(id?'':'-new'),{id});await p.clock.runFor(500);await p.look('sheet-'+a+(id?'':'-new'));
     if(await p.locator('#sheet #eS').count()&&!id){await p.click('#eS');await p.look('sheet-bad-'+a)}await p.shut()}
   for(const k of ['cash','salary','debt:d1','bill:b1','reg:r1']){await p.evaluate(k=>freshSheet(k),k);await p.look('sheet-fresh-'+k.replace(':','-'));await p.shut()}
   await p.act('step','sheet-overdue',{id:'overdue'});await p.shut();await p.evaluate(()=>editSalary());await p.look('sheet-salary-edit');return p},
 'actions and coach answers':async()=>{const p=await seeded(at('12-10'));for(const [a,x] of [['cashOk'],['payBill',{id:'b1',d:'2026-12-12'}],['payDebt',{id:'d1',d:'2026-12-25'}],['jar',{id:'b2'}],['payFull'],['payIn'],['payNot'],['promise',{id:'c1'}],['delPromise',{id:'c1'}],['hide'],['hide']]){await p.act(a,'action-'+a,x)}
   await p.evaluate(()=>{UI.tab='coach';render()});for(const v of ['','10','390','90000']){await p.fill('#aff',v);await p.act('afford','afford-'+(v||'none'))}return p},
 'backup, restore, lock':async()=>{const p=await seeded(at('12-10'));await p.act('backup');await p.click('#bGo');await p.look('sheet-b1');await p.fill('#bP','made up pass');await p.click('#bGo');await p.look('sheet-b2');await p.fill('#bP2','made up pass');await p.click('#bGo');await p.waitForSelector('#bSave');await p.look('sheet-b3');await p.shut();
   await p.act('backup');await p.click('#bOpen');await p.look('sheet-b4');await p.shut();await p.evaluate(()=>previewImport('x'));await p.look('toast1');await p.evaluate(()=>previewImport('{}'));await p.look('toast2');await p.evaluate(()=>previewImport(JSON.stringify(S)));await p.look('sheet-restore');await p.shut();
   await p.evaluate(async()=>unlockBackup(JSON.parse(await sealBackup('{}','abcdefgh'))));await p.fill('#uP','no');await p.click('#uGo');await p.waitForFunction(()=>!document.querySelector('#uGo').disabled);await p.look('sheet-locked');await p.shut();
   await p.act('lock');await p.fill('#l1','1');await p.click('#lOn');await p.look('sheet-l1');await p.fill('#l1','123456');await p.fill('#l2','123456');await p.click('#lOn');await p.waitForFunction(()=>localStorage.getItem('rafiq.lock'));await p.look('lock-on');await p.act('lock','sheet-l2');await p.shut();
   await p.evaluate(()=>lockNow());await p.fill('#lc','000000');await p.waitForFunction(()=>JSON.parse(localStorage.getItem('rafiq.lock')).bad===1);await p.look('lock-bad');await p.click('#lf');await p.look('lock-forgot');return p},
 'calendar file and AI prompt':async()=>{const p=await seeded(at('12-10'));const r=await p.evaluate(()=>({ics:buildIcs().text,ai:buildPrompt(),miss:[...TR_MISS]}));const ics=r.ics.replace(/\r\n /g,'');
   assert(/SUMMARY:ادفعوا Phone\. Work/.test(ics));for(const l of ics.split('\r\n').filter(l=>/^(SUMMARY|DESCRIPTION)/.test(l)))assert(/[\u0600-\u06FF]/.test(l),l);assert(!/[\u2066-\u2069]/.test(ics+r.ai));assert(r.ics.split('\r\n').every(l=>Buffer.byteLength(l)<=75));assert(/Jordanian Arabic/.test(r.ai)&&/Cash now: 4\d\d/.test(r.ai));r.miss.forEach(x=>p.left.add(x));return p},
 'works offline':async()=>{const p=await seeded(at('12-10'));await p.waitForFunction(()=>navigator.serviceWorker.controller);await p.waitForFunction(async()=>{const k=await caches.keys();if(!k.length)return false;const c=await caches.open(k[0]);return (await c.keys()).length>=8});await p.context().setOffline(true);await p.reload();assert.equal(await p.evaluate(()=>document.documentElement.dir),'rtl');return p}
};
(async()=>{await new Promise(r=>server.listen(0,r));base='http://localhost:'+server.address().port;browser=await chromium.launch();
  const names=Object.keys(T).filter(n=>!process.argv[2]||new RegExp(process.argv[2]).test(n));let bad=0;
  const run=async n=>{try{const p=await T[n]();assert.deepEqual(p.errors,[]);assert.deepEqual([...p.left],[]);console.log('ok   '+n)}catch(e){bad++;console.log('FAIL '+n+'\n     '+String(e.message).slice(0,1500)+'\n     '+(e.stack.match(/arabic\.js:\d+:\d+/g)||[]).slice(0,3))}};
  const q=names.slice();await Promise.all([1,2,3,4].map(async()=>{while(q.length)await run(q.shift())}));
  await browser.close();server.close();console.log(`${names.length-bad} of ${names.length} passed`);process.exit(bad?1:0)})();
