/* Yazılar: kategorideki son yazılar ilgili bölümün "yakında" kartının yerine; ardından Medya Merkezi kartları (k24Fill) */
(function () {
  'use strict';
  var Y = window.IF_YAZI || {};
  var esc = function (v) { return String(v == null ? '' : v).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); };
  Object.keys(Y).forEach(function (id) {
    var s = document.getElementById(id), L = Y[id]; if (!s || !L || !L.length) { return; }
    var g = document.createElement('div'); g.className = 'k28-g';
    g.innerHTML = L.map(function (x) {
      return '<article class="k28-a"><a href="' + esc(x.u) + '"><div class="k28-im">' + (x.img ? '<img src="' + esc(x.img) + '" alt="" loading="lazy" decoding="async">' : '') + '</div>'
        + '<small>' + esc(x.c) + '</small><h3>' + esc(x.t) + '</h3><time datetime="' + esc(x.d) + '">' + esc(x.dt) + '</time>' + (x.x ? '<p>' + esc(x.x) + '</p>' : '') + '</a></article>';
    }).join('');
    var pc = s.querySelector('.pend-card'); if (pc) { pc.replaceWith(g); } else { s.appendChild(g); }
  });
  if (typeof window.k24Fill === 'function') { window.k24Fill(); }
})();
