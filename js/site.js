// Abdallah Abbas portfolio: shared behavior
(function () {
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Mobile menu
  var header = document.querySelector('.site-header');
  var menuBtn = document.querySelector('.menu-btn');
  if (menuBtn) {
    menuBtn.addEventListener('click', function () {
      var open = document.body.classList.toggle('menu-open');
      menuBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    document.querySelectorAll('.nav a').forEach(function (a) {
      a.addEventListener('click', function () { document.body.classList.remove('menu-open'); });
    });
  }

  // Logo intro: once per visit, skipped for reduced motion
  (function intro() {
    var slot = document.querySelector('.site-header .logo');
    if (!slot) return;
    var seen = false;
    try { seen = sessionStorage.getItem('introSeen') === '1'; } catch (e) {}
    if (seen || reduce) return;
    try { sessionStorage.setItem('introSeen', '1'); } catch (e) {}
    var cover = document.createElement('div'); cover.className = 'intro-cover';
    var logo = document.createElement('div'); logo.className = 'intro-logo';
    logo.innerHTML = slot.innerHTML;
    document.body.appendChild(cover); document.body.appendChild(logo);
    slot.style.visibility = 'hidden';
    var r = slot.getBoundingClientRect();
    var sw = r.width / 56;
    var big = 2.6, cx = innerWidth / 2 - 28 * big, cy = innerHeight / 2 - 27.5 * big;
    var anim = logo.animate([
      { transform: 'translate(' + (cx + 28 * big * .7) + 'px,' + (cy + 27.5 * big * .7) + 'px) scale(' + big * .3 + ')', opacity: 0, offset: 0 },
      { transform: 'translate(' + (cx - 28 * big * .12) + 'px,' + (cy - 27.5 * big * .12) + 'px) scale(' + big * 1.12 + ')', opacity: 1, offset: .22 },
      { transform: 'translate(' + (cx + 28 * big * .05) + 'px,' + (cy + 27.5 * big * .05) + 'px) scale(' + big * .95 + ')', offset: .36 },
      { transform: 'translate(' + cx + 'px,' + cy + 'px) scale(' + big + ')', offset: .48 },
      { transform: 'translate(' + cx + 'px,' + cy + 'px) scale(' + big + ')', offset: .54, easing: 'cubic-bezier(.65,0,.25,1)' },
      { transform: 'translate(' + r.left + 'px,' + r.top + 'px) scale(' + sw + ')', offset: 1 }
    ], { duration: 1150, easing: 'ease-out', fill: 'forwards' });
    setTimeout(function () { document.documentElement.classList.add('intro-done'); }, 620);
    anim.onfinish = function () { slot.style.visibility = ''; logo.remove(); setTimeout(function () { cover.remove(); }, 500); };
  })();

  // Abzu
  var abzu = document.querySelector('.abzu');
  if (abzu) {
    var face = abzu.querySelector('.face');
    var bubble = abzu.querySelector('.bubble');
    var hair = abzu.querySelector('.hair');
    var base = abzu.getAttribute('data-src') || '/assets/img/';
    var lines = [
      ['03', 'Hi, I’m Abzu. Abdallah drew me.'],
      ['02', 'I’m hungry. Koshary, anyone?'],
      ['04', 'I need my coffee first.'],
      ['04', 'Did you know I have a pet bird?'],
      ['03', 'Wanna check my case studies?', '/case-studies'],
      ['08f', 'Psst. Never invest more than you can afford to lose.'],
      ['05', 'Reminder: go easy on the planet. We only have one.'],
      ['07', 'Wanna work on a project together?', '/contact'],
      ['04', 'Still here? Say hi.', '/contact']
    ];
    var idx = -1, talking = false, timer = null, look = 'mid';
    ['01','02','03','04','05','06','07','08'].forEach(function (n) { var i = new Image(); i.src = base + 'abzu-' + n + '.webp'; });
    function setFace(code) {
      var flip = /f$/.test(code), n = code.replace('f', '');
      face.src = base + 'abzu-' + n + '.webp';
      face.classList.toggle('flip', flip);
    }
    function say(code, text, ms, href) {
      talking = true; setFace(code); bubble.classList.add('show');
      bubble.textContent = '';
      if (href) { var a = document.createElement('a'); a.href = href; a.textContent = text + ' →'; bubble.appendChild(a); ms = ms || 6500; }
      else bubble.textContent = text.replace(/ (\S+)$/, '\u00a0$1');
      bubble.classList.toggle('has-link', !!href);
      // Shrink the bubble to its text (balanced lines leave empty space otherwise)
      bubble.style.width = '';
      var rg = document.createRange(); rg.selectNodeContents(bubble);
      var rs = rg.getClientRects(), w = 0;
      for (var i = 0; i < rs.length; i++) w = Math.max(w, rs[i].width);
      if (rs.length > 1 && w) {
        var cs = getComputedStyle(bubble);
        bubble.style.width = Math.ceil(w + parseFloat(cs.paddingLeft) + parseFloat(cs.paddingRight) + parseFloat(cs.borderLeftWidth) * 2 + 1) + 'px';
      }
      clearTimeout(timer);
      timer = setTimeout(function () { talking = false; bubble.classList.remove('show'); setLook(look, true); }, ms || 4200);
    }
    function setLook(dir, force) {
      if (talking || (!force && dir === look)) { look = dir; return; }
      look = dir;
      setFace(dir === 'right' ? '06' : dir === 'left' ? '06f' : '05');
    }
    // Only reacts while the pointer (or finger) is on Abzu himself
    function track(x) {
      var r = abzu.getBoundingClientRect(), c = r.left + r.width / 2, zone = r.width * 0.15;
      setLook(x > c + zone ? 'right' : x < c - zone ? 'left' : 'mid');
    }
    abzu.addEventListener('mousemove', function (e) { track(e.clientX); }, { passive: true });
    abzu.addEventListener('mouseleave', function () { setLook('mid'); });
    abzu.addEventListener('touchmove', function (e) { if (e.touches[0]) track(e.touches[0].clientX); }, { passive: true });
    abzu.addEventListener('touchend', function () { setTimeout(function () { setLook('mid'); }, 600); }, { passive: true });
    hair.addEventListener('click', function (e) { e.stopPropagation(); say('01', 'Hey! I just did my hair.', 2400); });
    bubble.addEventListener('click', function (e) { e.stopPropagation(); });
    abzu.addEventListener('click', function () { idx = (idx + 1) % lines.length; say(lines[idx][0], lines[idx][1], 0, lines[idx][2]); });
    // One gentle hint per visit so people know Abzu can be pressed
    var hintKey = 'abzuHint', pressed = false;
    abzu.addEventListener('click', function () { pressed = true; }, true);
    var seen = false; try { seen = sessionStorage.getItem(hintKey) === '1'; } catch (e) {}
    if (!seen) {
      setTimeout(function () {
        if (pressed || talking) return;
        var touch = window.matchMedia && window.matchMedia('(hover: none)').matches;
        say('03', touch ? 'Psst, tap me.' : 'Psst, click me.', 3600);
        try { sessionStorage.setItem(hintKey, '1'); } catch (e) {}
      }, 3200);
    }
    abzu.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); abzu.click(); } });
  }

  // Project list: only one open at a time
  var projects = document.querySelectorAll('.project');
  projects.forEach(function (d) {
    d.addEventListener('toggle', function () {
      if (d.open) projects.forEach(function (o) { if (o !== d) o.open = false; });
    });
  });

  // Demos
  document.querySelectorAll('.demo').forEach(function (d) {
    var states = JSON.parse(d.getAttribute('data-demo'));
    var tabs = d.querySelectorAll('[role=tab]'), sw = d.querySelector('.switch');
    var img = d.querySelector('.demo-img'), exp = d.querySelector('.explain'), chips = d.querySelector('.chips'), count = d.querySelector('.demo-count');
    var tab = 0, on = +d.getAttribute('data-on');
    Object.keys(states).forEach(function (k) { var i = new Image(); i.src = '/assets/img/demo/' + states[k].img; });
    function render() {
      var s = states[sw ? tab + '|' + on : String(tab)];
      img.src = '/assets/img/demo/' + s.img; img.alt = 'Screen: ' + s.explain; exp.textContent = s.explain.replace(/ (\S+)$/, '\u00a0$1');
      if (count) count.textContent = s.count || '';
      chips.innerHTML = '';
      (s.chips || []).forEach(function (c, i) {
        if (i && !s.plain) { var a = document.createElement('span'); a.className = 'arr'; a.textContent = '→'; chips.appendChild(a); }
        var e = document.createElement('span'); e.className = 'chip' + (c[0] === '*' ? ' added' : ''); e.textContent = c.replace('*', ''); chips.appendChild(e);
      });
      tabs.forEach(function (t, i) { t.setAttribute('aria-selected', i === tab ? 'true' : 'false'); });
      if (sw) sw.setAttribute('aria-checked', on ? 'true' : 'false');
    }
    tabs.forEach(function (t, i) { t.addEventListener('click', function () { tab = i; render(); }); });
    if (sw) sw.addEventListener('click', function () { on = on ? 0 : 1; render(); });
    render();
  });

  // "Project details" / "Read more" toggles (phone only)
  document.querySelectorAll('.collapsible .more-btn').forEach(function (b) {
    var box = b.closest('.collapsible'), label = b.firstChild.textContent;
    b.addEventListener('click', function () {
      var open = box.classList.toggle('open');
      b.setAttribute('aria-expanded', open ? 'true' : 'false');
      if (label === 'Read more') b.firstChild.textContent = open ? 'Read less' : 'Read more';
    });
  });

  // Logo rock on tap (phones)
  document.querySelectorAll('.logo').forEach(function (l) {
    l.addEventListener('touchstart', function () { l.classList.remove('rock'); void l.offsetWidth; l.classList.add('rock'); }, { passive: true });
    l.addEventListener('animationend', function () { l.classList.remove('rock'); });
  });

  // Contact form (Formspree id set in data-endpoint once connected)
  document.querySelectorAll('form.form').forEach(function (f) {
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var status = f.querySelector('.form-status');
      if (!f.checkValidity()) { f.reportValidity(); return; }
      var url = f.getAttribute('data-endpoint');
      if (!url) { status.textContent = 'The form is not connected yet. Please email abdallahabbas02@gmail.com for now.'; return; }
      status.textContent = 'Sending…';
      fetch(url, { method: 'POST', body: new FormData(f), headers: { Accept: 'application/json' } })
        .then(function (r) { if (!r.ok) throw 0; f.reset(); status.textContent = 'Thanks, your message was sent. I’ll reply within 2 working days.'; })
        .catch(function () { status.textContent = 'Something went wrong. Please email abdallahabbas02@gmail.com instead.'; });
    });
  });
})();
