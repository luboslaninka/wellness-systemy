// Realizácie: rozbalenie galérií a prehliadač fotiek cez celú obrazovku.
(function () {
  document.querySelectorAll('.rz-toggle').forEach(function (btn) {
    var list = btn.closest('section').querySelector('.rz-grid');
    var extra = Array.prototype.slice.call(list.querySelectorAll('li')).slice(4);
    btn.addEventListener('click', function () {
      var open = btn.getAttribute('aria-expanded') === 'true';
      extra.forEach(function (li) { li.hidden = open; });
      btn.setAttribute('aria-expanded', String(!open));
      btn.textContent = open ? btn.dataset.more : btn.dataset.less;
      if (open) list.closest('section').scrollIntoView({ behavior: 'smooth', block: 'start' });
    });
  });

  var icon = function (d) { return '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="' + d + '"/></svg>'; };
  var box = document.createElement('dialog');
  box.className = 'rz-lightbox';
  box.setAttribute('aria-label', 'Prehliadač fotiek');
  box.innerHTML =
    '<div class="rz-lb-top"><p><span class="rz-lb-title"></span><span class="rz-lb-count"></span></p>' +
    '<button class="rz-lb-btn rz-lb-close" type="button" aria-label="Zavrieť">' + icon('M6 6l12 12M18 6 6 18') + '</button></div>' +
    '<div class="rz-lb-stage"><img alt="">' +
    '<button class="rz-lb-btn rz-lb-prev" type="button" aria-label="Predchádzajúca fotka">' + icon('M15 5l-7 7 7 7') + '</button>' +
    '<button class="rz-lb-btn rz-lb-next" type="button" aria-label="Ďalšia fotka">' + icon('M9 5l7 7-7 7') + '</button></div>' +
    '<div class="rz-lb-bottom"></div>';
  document.body.appendChild(box);
  var img = box.querySelector('.rz-lb-stage img');
  var title = box.querySelector('.rz-lb-title');
  var count = box.querySelector('.rz-lb-count');
  var items = [], index = 0, opener = null;

  function show(i) {
    index = (i + items.length) % items.length;
    var a = items[index];
    img.src = a.href;
    img.alt = a.querySelector('img').alt;
    count.textContent = (index + 1) + ' / ' + items.length;
    [index + 1, index - 1].forEach(function (n) { var p = items[(n + items.length) % items.length]; if (p) new Image().src = p.href; });
  }

  document.querySelectorAll('.rz-grid').forEach(function (list) {
    var links = Array.prototype.slice.call(list.querySelectorAll('a'));
    links.forEach(function (a, i) {
      a.addEventListener('click', function (e) {
        e.preventDefault();
        items = links; opener = a;
        title.textContent = list.dataset.gallery;
        show(i);
        if (typeof box.showModal === 'function') box.showModal(); else box.setAttribute('open', '');
        document.documentElement.style.overflow = 'hidden';
      });
    });
  });

  function close() { if (box.open) box.close(); }
  box.addEventListener('close', function () {
    document.documentElement.style.overflow = '';
    img.removeAttribute('src');
    if (opener) opener.focus();
  });
  box.querySelector('.rz-lb-close').addEventListener('click', close);
  box.querySelector('.rz-lb-prev').addEventListener('click', function () { show(index - 1); });
  box.querySelector('.rz-lb-next').addEventListener('click', function () { show(index + 1); });
  box.querySelector('.rz-lb-stage').addEventListener('click', function (e) { if (e.target === e.currentTarget) close(); });
  box.addEventListener('keydown', function (e) {
    if (e.key === 'ArrowLeft') { e.preventDefault(); show(index - 1); }
    if (e.key === 'ArrowRight') { e.preventDefault(); show(index + 1); }
  });

  var x0 = null;
  box.addEventListener('touchstart', function (e) { x0 = e.touches[0].clientX; }, { passive: true });
  box.addEventListener('touchend', function (e) {
    if (x0 === null) return;
    var dx = e.changedTouches[0].clientX - x0; x0 = null;
    if (Math.abs(dx) > 50) show(index + (dx < 0 ? 1 : -1));
  });
})();
