/* Intrafarma 0.7.0 · listeler: ekle, sil, sırala, göster/gizle, görsel/PDF seç, kaydederken tek JSON alanına topla */
(function () {
  'use strict';
  document.querySelectorAll('form.l77-form').forEach(function (form) {
    var list = form.querySelector('.l77-list'), tpl = form.querySelector('template.l77-tpl');
    function count() { var n = form.querySelector('.l77-n'); if (n) { n.textContent = list.querySelectorAll(':scope>.l77-it').length; } }
    form.addEventListener('click', function (e) {
      var b = e.target.closest('button'); if (!b || !form.contains(b)) { return; }
      var it = b.closest('.l77-it');
      if (b.classList.contains('l77-add') && tpl) {
        var el = tpl.content.firstElementChild.cloneNode(true); list.appendChild(el); el.open = true; count();
        el.scrollIntoView({ behavior: 'smooth', block: 'center' }); var f = el.querySelector('input[type=text]'); if (f) { f.focus(); }
      } else if (b.classList.contains('l77-del') && it) {
        e.preventDefault();
        if (window.confirm('Bu kayıt listeden silinsin mi? Kaydet\'e basana kadar kalıcı olmaz. (Yalnız gizlemek için "Sitede göster" işaretini kaldırın.)')) { it.remove(); count(); }
      } else if ((b.classList.contains('l77-up') || b.classList.contains('l77-down')) && it) {
        e.preventDefault();
        if (b.classList.contains('l77-up')) { var p = it.previousElementSibling; if (p) { list.insertBefore(it, p); } }
        else { var n = it.nextElementSibling; if (n) { list.insertBefore(n, it); } }
      } else if (b.classList.contains('l77-pick') && window.wp && wp.media) {
        e.preventDefault();
        var box = b.closest('.l77-md'), inp = box.querySelector('input'), pv = box.querySelector('.l77-pv');
        var fr = wp.media({ title: b.textContent, multiple: false, library: { type: b.dataset.type || 'image' } });
        fr.on('select', function () { var a = fr.state().get('selection').first().toJSON(); inp.value = a.url; if (pv) { pv.innerHTML = '<img src="' + a.url + '" alt="">'; } });
        fr.open();
      }
    });
    form.addEventListener('change', function (e) {
      if (e.target.matches('[data-k=goster]')) { var it = e.target.closest('.l77-it'); if (it) { it.classList.toggle('l77-gz', !e.target.checked); } }
    });
    form.addEventListener('submit', function () {
      var rows = [];
      list.querySelectorAll(':scope>.l77-it').forEach(function (it) {
        var o = {};
        it.querySelectorAll('[data-k]').forEach(function (f) {
          var k = f.dataset.k, v = f.type === 'checkbox' ? f.checked : f.value;
          if (f.dataset.l) { o[k] = o[k] || {}; o[k][f.dataset.l] = v; } else { o[k] = v; }
        });
        it.querySelectorAll('[data-tx]').forEach(function (f) { o._tx = o._tx || {}; var k = f.dataset.tx; o._tx[k] = o._tx[k] || {}; o._tx[k][f.dataset.l] = f.value; });
        rows.push(o);
      });
      form.querySelector('input[name=json]').value = JSON.stringify(rows);
    });
  });
})();
