/* Sidai Embroidery · site behaviour (no libraries) */
(function () {
  var cfg = window.SIDAI || {};
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var saveData = navigator.connection && navigator.connection.saveData;

  // WhatsApp link builder: one place for the number
  function wa(text) {
    var n = (cfg.whatsapp || '').replace(/\D/g, '');
    return 'https://wa.me/' + n + '?text=' + encodeURIComponent(text || cfg.hello || '');
  }
  window.sidaiWa = wa;
  document.querySelectorAll('[data-wa]').forEach(function (a) {
    a.href = wa(a.getAttribute('data-wa') || cfg.hello);
    a.target = '_blank'; a.rel = 'noopener';
  });

  // mobile menu
  var btn = document.querySelector('.menu-btn'), nav = document.getElementById('mnav');
  if (btn && nav) {
    var close = nav.querySelector('.mnav-close');
    var set = function (o) { nav.classList.toggle('open', o); btn.setAttribute('aria-expanded', o); nav.setAttribute('aria-hidden', !o); document.body.style.overflow = o ? 'hidden' : ''; };
    btn.addEventListener('click', function () { set(true); });
    close.addEventListener('click', function () { set(false); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') set(false); });
  }

  // hero video: wide clip on landscape screens, tall clip on phones
  var hero = document.querySelector('video[data-wide]');
  if (hero && !reduce && !saveData) {
    var tall = window.matchMedia('(max-aspect-ratio: 4/5)').matches;
    hero.poster = hero.getAttribute(tall ? 'data-tall-poster' : 'data-wide-poster');
    hero.src = hero.getAttribute(tall ? 'data-tall' : 'data-wide');
    hero.play && hero.play().catch(function () {});
  } else if (hero) {
    var t = window.matchMedia('(max-aspect-ratio: 4/5)').matches;
    hero.poster = hero.getAttribute(t ? 'data-tall-poster' : 'data-wide-poster');
  }

  // looping muted clips: load and play only while on screen
  var loops = document.querySelectorAll('video.loop');
  if ('IntersectionObserver' in window && !reduce && !saveData) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        var v = e.target;
        if (e.isIntersecting) { if (!v.src) v.src = v.getAttribute('data-src'); v.play().catch(function () {}); }
        else if (!v.paused) v.pause();
      });
    }, { rootMargin: '120px' });
    loops.forEach(function (v) { io.observe(v); });
  }

  // reveal on scroll
  var rv = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window && !reduce) {
    var ro = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); ro.unobserve(e.target); } }); }, { threshold: .12 });
    rv.forEach(function (el) { ro.observe(el); });
  } else rv.forEach(function (el) { el.classList.add('in'); });

  // gallery filters + photo lightbox
  var chips = document.querySelectorAll('.chip');
  chips.forEach(function (c) {
    c.addEventListener('click', function () {
      var f = c.getAttribute('data-f');
      chips.forEach(function (x) { x.setAttribute('aria-pressed', x === c); });
      document.querySelectorAll('.grid .item').forEach(function (it) {
        it.hidden = !(f === 'all' || (' ' + it.getAttribute('data-tags') + ' ').indexOf(' ' + f + ' ') > -1);
      });
    });
  });
  var lb = document.querySelector('dialog.lb');
  if (lb && lb.showModal) {
    var lbImg = lb.querySelector('img');
    document.querySelectorAll('.grid img').forEach(function (img) {
      img.addEventListener('click', function () { lbImg.src = img.currentSrc || img.src; lbImg.alt = img.alt; lb.showModal(); });
    });
    lb.addEventListener('click', function () { lb.close(); });
  }

  // order form -> WhatsApp message
  var form = document.getElementById('order');
  if (form) {
    var q = new URLSearchParams(location.search).get('item');
    if (q && form.item) { Array.prototype.forEach.call(form.item.options, function (o) { if (o.value === q) o.selected = true; }); }
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var d = new FormData(form), lines = ['Hello Sidai Embroidery, I would like to order:'];
      var add = function (label, key) { var v = (d.get(key) || '').toString().trim(); if (v) lines.push(label + ': ' + v); };
      add('Item', 'item'); add('Quantity', 'qty'); add('Text / name to stitch', 'text'); add('Colours', 'colours');
      add('Needed by', 'date'); add('Collection or delivery', 'delivery'); add('Notes', 'notes'); add('My name', 'name');
      if (form.logo && form.logo.checked) lines.push('I have a logo or design and will send it in this chat.');
      window.open(wa(lines.join('\n')), '_blank', 'noopener');
    });
  }

  var y = document.getElementById('yr'); if (y) y.textContent = new Date().getFullYear();
})();
