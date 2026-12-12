(function () {
  var WA = '919999575042';
  function track(name, params) {
    try { if (typeof window.gtag === 'function') window.gtag('event', name, params || {}); } catch (e) {}
  }

  // mobile menu
  var mb = document.querySelector('.menu-btn'), nav = document.getElementById('nav');
  if (mb && nav) {
    mb.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      mb.setAttribute('aria-expanded', open);
    });
    nav.addEventListener('click', function (e) { if (e.target.tagName === 'A') { nav.classList.remove('open'); mb.setAttribute('aria-expanded', 'false'); } });
  }

  // booking sheet
  var dlg = document.getElementById('book'), form = document.getElementById('bookForm');
  document.addEventListener('click', function (e) {
    var b = e.target.closest('[data-book]');
    if (b && dlg && dlg.showModal) {
      e.preventDefault();
      var s = b.getAttribute('data-book');
      if (s) form.sport.value = s;
      dlg.showModal();
      track('open_booking', { sport: s || 'any', page: location.pathname });
    }
    var a = e.target.closest('a');
    if (!a) return;
    var h = a.getAttribute('href') || '';
    if (h.indexOf('tel:') === 0) track('click_call', { page: location.pathname });
    else if (h.indexOf('wa.me') > -1) { track('click_whatsapp', { page: location.pathname }); track('generate_lead', { method: 'whatsapp', page: location.pathname }); }
    else if (h.indexOf('maps.google') > -1 || h.indexOf('google.com/maps') > -1) track('click_directions', { page: location.pathname });
    else if (h.indexOf('instagram.com') > -1) track('click_instagram', {});
  });
  if (dlg) {
    dlg.querySelector('.x').addEventListener('click', function () { dlg.close(); });
    dlg.addEventListener('click', function (e) { if (e.target === dlg) dlg.close(); });
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var f = form, lines = ['Hi Urban Sports Adda! I want to book ' + f.sport.value + '.', 'Name: ' + f.name.value];
      if (f.date.value) lines.push('Date: ' + f.date.value);
      if (f.time.value) lines.push('Time: ' + f.time.value);
      if (f.players.value) lines.push('Players: ' + f.players.value);
      track('generate_lead', { method: 'whatsapp_booking', sport: f.sport.value });
      window.open('https://wa.me/' + WA + '?text=' + encodeURIComponent(lines.join('\n')), '_blank', 'noopener');
      dlg.close();
    });
  }

  // hero video: only on wider screens with a decent connection
  var v = document.querySelector('.hero-media video');
  if (v) {
    var c = navigator.connection || {};
    var slow = c.saveData || /2g|3g/.test(c.effectiveType || '');
    var still = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    if (!slow && !still) {
      var go = function () {
        v.src = v.getAttribute(window.innerWidth >= 900 ? 'data-src' : 'data-src-sm');
        v.addEventListener('playing', function () { v.classList.add('on'); }, { once: true });
        var p = v.play(); if (p && p.catch) p.catch(function () {});
      };
      if (document.readyState === 'complete') setTimeout(go, 300); else window.addEventListener('load', function () { setTimeout(go, 300); });
    }
  }

  // star visit video on demand
  var pb = document.querySelector('.play[data-video]');
  if (pb) pb.addEventListener('click', function () {
    var box = pb.parentNode, vid = document.createElement('video');
    vid.src = pb.getAttribute('data-video'); vid.controls = true; vid.playsInline = true; vid.autoplay = true;
    vid.poster = box.querySelector('img').currentSrc;
    box.innerHTML = ''; box.appendChild(vid);
    track('play_video', { video: 'irfan_pathan' });
  });

  // map on demand
  var mp = document.querySelector('.map button');
  if (mp) mp.addEventListener('click', function () {
    var f = document.createElement('iframe');
    f.src = mp.getAttribute('data-src'); f.title = 'Urban Sports Adda on Google Maps'; f.loading = 'lazy'; f.referrerPolicy = 'no-referrer-when-downgrade';
    mp.parentNode.appendChild(f); mp.remove();
    track('open_map', {});
  });
})();
