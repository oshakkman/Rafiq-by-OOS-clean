/* RAFIQ guide: reveals, header colour per section, progress line, the 3D phone (swipe to change screens, tap to open the real app, tilt)
   and the real app with sample numbers in a full-screen phone. The phone screens play once by
   themselves the first time they come into view. Sections snap into place with CSS alone. */
(function () {
  var d = document, root = d.documentElement, body = d.body, rtl = root.dir === 'rtl';
  var RM = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  var IO = 'IntersectionObserver' in window;
  var each = function (l, f) { Array.prototype.forEach.call(l, f); };
  function once(el, th, f) {
    if (!el) return;
    if (!IO) return f();
    var o = new IntersectionObserver(function (es) { if (es[0].isIntersecting) { o.disconnect(); f(); } }, { threshold: th });
    o.observe(el);
  }

  /* reveal */
  var rvs = d.querySelectorAll('.rv, .fan');
  if (IO) {
    var ro = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); ro.unobserve(e.target); } });
    }, { threshold: 0.12 });
    each(rvs, function (x) { ro.observe(x); });
  } else each(rvs, function (x) { x.classList.add('in'); });

  /* header: light over the cream section, dark elsewhere; gold line shows which of the three you are on */
  var top = d.querySelector('.top'), pg = d.querySelector('.pg'), secs = [].slice.call(d.querySelectorAll('.sec'));
  function mark(i) {
    top.classList.toggle('light', secs[i].dataset.hd === 'light');
    pg.style.transform = 'scaleX(' + ((i + 1) / secs.length).toFixed(3) + ')';
  }
  if (IO) {
    var so = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) mark(secs.indexOf(e.target)); });
    }, { rootMargin: '-45% 0px -50% 0px' });
    secs.forEach(function (s) { so.observe(s); });
  }
  mark(0);

  /* ---------- the 3D phone ---------- */
  var tabs = [].slice.call(d.querySelectorAll('.tab')), scrs = d.querySelectorAll('.scr'), descs = d.querySelectorAll('.desc');
  var stage = d.querySelector('.stage'), ph = d.querySelector('.ph3'), fx = d.querySelector('.tapfx');
  var cur = 0, timer = null, opened = false;

  function show(i) {
    cur = (i + tabs.length) % tabs.length;
    tabs.forEach(function (t, k) { t.setAttribute('aria-selected', k === cur ? 'true' : 'false'); });
    each(scrs, function (s, k) { s.classList.toggle('on', k === cur); });
    each(descs, function (s, k) { s.classList.toggle('on', k === cur); });
  }
  /* the finger taps the phone three times, then fades: "tap me" without words */
  function tapHint() {
    if (RM || opened) return;
    fx.classList.remove('go'); void fx.offsetWidth; fx.classList.add('go');
  }
  function clearRun() { tabs.forEach(function (t) { t.classList.remove('run'); }); }
  function stopAuto() { if (timer) { clearTimeout(timer); timer = null; } clearRun(); stage.classList.remove('sway'); }
  function runAuto() {
    var k = 0, T = 1900;
    stage.classList.add('sway');
    (function step() {
      clearRun(); show(k); void tabs[k].offsetWidth; tabs[k].classList.add('run'); k++;
      timer = setTimeout(k < tabs.length ? step : function () { timer = null; clearRun(); stage.classList.remove('sway'); show(0); tapHint(); }, T);
    })();
  }
  function setTilt(rx, ry) { ph.style.setProperty('--rx', rx + 'deg'); ph.style.setProperty('--ry', ry + 'deg'); }
  function rest() { ph.style.removeProperty('--rx'); ph.style.removeProperty('--ry'); }

  tabs.forEach(function (t) {
    t.addEventListener('click', function () { stopAuto(); show(+t.dataset.i); });
  });

  /* tilt with the mouse */
  var tr = 0;
  if (false) stage.addEventListener('pointermove', function (e) { /* tilt turned off: calmer page */
    if (e.pointerType !== 'mouse' || timer) return;
    var r = stage.getBoundingClientRect(), x = (e.clientX - r.left) / r.width - 0.5, y = (e.clientY - r.top) / r.height - 0.5;
    cancelAnimationFrame(tr);
    tr = requestAnimationFrame(function () { setTilt((-y * 16).toFixed(2), (x * 28).toFixed(2)); });
  });
  stage.addEventListener('pointerleave', rest);

  /* swipe to change screens; a tap on the phone opens the real app */
  var sx = null, sy = 0;
  stage.addEventListener('pointerdown', function (e) { sx = e.clientX; sy = e.clientY; stopAuto(); });
  stage.addEventListener('pointercancel', function () { sx = null; });
  stage.addEventListener('pointerup', function (e) {
    if (sx === null) return;
    var dx = e.clientX - sx, dy = e.clientY - sy; sx = null;
    if (Math.abs(dx) > 40 && Math.abs(dx) > Math.abs(dy)) show(cur + ((dx < 0) !== rtl ? 1 : -1));
    else if (Math.abs(dx) < 8 && Math.abs(dy) < 8 && e.target.closest('.ph3')) open();
  });
  ph.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); open(); } });

  /* on arrival: the screens play by themselves and the finger shows the phone can be tapped */
  /* calmer page: screens change only when the visitor picks a tab or swipes */

  /* ---------- the real app with sample numbers, over the whole screen, tour starting by itself ---------- */
  var sheet = d.querySelector('.sheet'), closeBtn = sheet.querySelector('.lx'), lvbox = sheet.querySelector('.lvbox');
  var APP = window.RAFIQ_APP || '../next/', fr = null, wantTour = false;
  sheet.hidden = false;

  /* keep the tour's scrolling inside the app, so the page behind never moves */
  function tame(w) {
    try {
      var EP = w.Element.prototype, HP = w.HTMLElement.prototype, focus = HP.focus;
      EP.scrollIntoView = function (o) {
        var r = this.getBoundingClientRect(), vh = w.innerHeight, b = o && typeof o === 'object' ? o.block : (o === false ? 'end' : 'start');
        var y = r.top + w.pageYOffset - (b === 'center' ? (vh - r.height) / 2 : b === 'end' ? vh - r.height : 0);
        w.scrollTo({ top: Math.max(0, y), behavior: (o && o.behavior) || 'auto' });
      };
      HP.focus = function (o) { return focus.call(this, Object.assign({}, o, { preventScroll: true })); };
    } catch (e) {}
  }
  function startTour() { try { fr.contentWindow.RAFIQ.tour(); } catch (e) {} }
  function load() {
    fr = d.createElement('iframe');
    fr.title = 'RAFIQ';
    fr.addEventListener('load', function () {
      tame(fr.contentWindow);
      setTimeout(function () {
        sheet.classList.add('ready');
        if (wantTour) { wantTour = false; setTimeout(startTour, 450); }
      }, 500);
    });
    fr.src = APP + '?demo=1';
    lvbox.appendChild(fr);
  }
  function isFull() { return d.fullscreenElement || d.webkitFullscreenElement; }
  function goFull(el) {
    /* phones and tablets that allow it also hide the browser bars */
    var fs = el.requestFullscreen || el.webkitRequestFullscreen;
    if (fs && window.matchMedia && matchMedia('(pointer: coarse)').matches) {
      try { var r = fs.call(el); if (r && r.catch) r.catch(function () {}); } catch (e) {}
    }
  }
  function leaveFull() {
    var ex = d.exitFullscreen || d.webkitExitFullscreen;
    if (isFull() && ex) { try { var r = ex.call(d); if (r && r.catch) r.catch(function () {}); } catch (e) {} }
  }
  var lastFocus = null;
  function open() {
    stopAuto(); opened = true; fx.classList.remove('go');
    lastFocus = d.activeElement;
    if (!fr) { wantTour = true; load(); }
    else if (sheet.classList.contains('ready')) setTimeout(startTour, 450);
    root.classList.add('lock');
    sheet.classList.add('open');
    goFull(sheet);
    setTimeout(function () { closeBtn.focus({ preventScroll: true }); }, 50);
  }
  function close() {
    if (!sheet.classList.contains('open')) return;
    sheet.classList.remove('open');
    root.classList.remove('lock');
    leaveFull();
    if (lastFocus) try { lastFocus.focus({ preventScroll: true }); } catch (e) {}
    setTimeout(offerPdf, 500);
  }
  closeBtn.addEventListener('click', close);
  addEventListener('keydown', function (e) { if (e.key === 'Escape' && sheet.classList.contains('open')) close(); });
  ['fullscreenchange', 'webkitfullscreenchange'].forEach(function (n) {
    d.addEventListener(n, function () { if (!isFull() && sheet.classList.contains('open')) close(); });
  });

  /* after the live app closes: a small "Want the tour as a PDF?" with a finger on the button, once */
  var pdfw = d.querySelector('.pdfw'), asked = false;
  function offerPdf() {
    if (asked || !pdfw) return; asked = true;
    pdfw.classList.add('nudge');
    setTimeout(function () { pdfw.classList.remove('nudge'); }, 5200);
  }
  if (pdfw) pdfw.querySelector('.pdf').addEventListener('click', function () { pdfw.classList.remove('nudge'); asked = true; });
})();

/* ---------- the setup video ----------
   The first time the last section comes into view it pops up and plays by itself (muted, as phones require;
   one tap turns the sound on). When it ends, or is closed, the big play button plays it again with sound. */
(function () {
  var d = document, btn = d.querySelector('.vbig'), vs = d.querySelector('.vs');
  if (!btn || !vs) return;
  var v = vs.querySelector('video'), x = vs.querySelector('.vx'), snd = vs.querySelector('.snd'), last = null;
  var RM = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  vs.hidden = false;
  function isFull() { return d.fullscreenElement || d.webkitFullscreenElement; }
  function setMuted(m) { v.muted = m; vs.classList.toggle('muted', m); }
  function open(auto) {
    if (vs.classList.contains('open')) return;
    last = d.activeElement;
    if (!v.getAttribute('src')) v.src = v.getAttribute('data-src');
    setMuted(!!auto);
    vs.classList.add('open');
    d.documentElement.classList.add('vlock');
    try { v.currentTime = 0; } catch (e) {}
    var p = v.play();
    if (p && p.catch) p.catch(function () { if (!v.muted) { setMuted(true); v.play().catch(function () { close(); }); } else close(); });
    if (!auto) {
      var fs = vs.requestFullscreen || vs.webkitRequestFullscreen;
      if (fs && window.matchMedia && matchMedia('(pointer: coarse)').matches) {
        try { var r = fs.call(vs); if (r && r.catch) r.catch(function () {}); } catch (e) {}
      }
    }
    try { x.focus({ preventScroll: true }); } catch (e) {}
  }
  function close() {
    if (!vs.classList.contains('open')) return;
    v.pause();
    vs.classList.remove('open');
    d.documentElement.classList.remove('vlock');
    var ex = d.exitFullscreen || d.webkitExitFullscreen;
    if (isFull() && ex) { try { var r = ex.call(d); if (r && r.catch) r.catch(function () {}); } catch (e) {} }
    try { (last && last !== d.body ? last : btn).focus({ preventScroll: true }); } catch (e) {}
  }
  btn.addEventListener('click', function () { open(false); });
  x.addEventListener('click', close);
  snd.addEventListener('click', function () { setMuted(false); try { if (v.currentTime > 3) v.currentTime = 0; } catch (e) {} v.play(); });
  v.addEventListener('click', function () { if (v.muted) { setMuted(false); try { v.currentTime = 0; } catch (e) {} } else if (v.paused) v.play(); else v.pause(); });
  v.addEventListener('ended', function () { setTimeout(close, 700); });
  d.addEventListener('keydown', function (e) { if (e.key === 'Escape' && vs.classList.contains('open')) close(); });
  ['fullscreenchange', 'webkitfullscreenchange'].forEach(function (n) {
    d.addEventListener(n, function () { if (!isFull() && vs.classList.contains('open')) close(); });
  });
  v.addEventListener('webkitendfullscreen', close);

  /* pop up once per visit when the last section settles into view */
  var sec = d.getElementById('start'), seen = false;
  try { seen = sessionStorage.getItem('rafiq.vid') === '1'; } catch (e) {}
  if (false && !seen && !RM && sec && 'IntersectionObserver' in window) { /* no pop-up: the video plays only when asked */
    var t = null, o = new IntersectionObserver(function (es) {
      var e = es[0];
      if (e.intersectionRatio > 0.75) {
        t = t || setTimeout(function () {
          o.disconnect();
          try { sessionStorage.setItem('rafiq.vid', '1'); } catch (er) {}
          if (!d.querySelector('.sheet.open')) open(true);
        }, 700);
      } else if (t) { clearTimeout(t); t = null; }
    }, { threshold: [0, 0.75, 0.9, 1] });
    o.observe(sec);
  }
})();
