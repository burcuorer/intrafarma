/* Intrafarma içerik paneli: liste düzenleme (ekle, sil, sırala), görsel seçici, metinlerde ilk hale dönme */
(function ($) {
  'use strict';
  // metinler: ilk haline dön
  $(document).on('click', '.if-reset', function () {
    var t = $(this).closest('td').find('textarea'); t.val(t.data('def')).trigger('focus');
  });

  // listeler (ürünler, iş ortakları)
  $('.if-list-form').each(function () {
    var form = $(this), list = form.find('.if-list'), tpl = form.find('template.if-tpl').get(0);
    function count() { form.find('.if-total').text(list.children('.if-item').not('.if-cop').length); }
    // ürünler: arama, grup süzgeci, çöp kutusu
    function filt() {
      var q = (form.find('.if-q').val() || '').toLocaleLowerCase('tr'), a = form.find('.if-qa').val(), c = form.find('.if-qc').prop('checked');
      list.children('.if-item').each(function () {
        var it = $(this), n = (it.find('.if-name').val() || '').toLocaleLowerCase('tr'), aa = it.find('select[data-f="a"]').val();
        this.hidden = (q && n.indexOf(q) < 0) || (a !== undefined && a !== '' && aa !== a) || (it.hasClass('if-cop') && !c);
      });
      count();
    }
    form.on('input change', '.if-q,.if-qa,.if-qc', filt); filt();
    form.on('click', '.if-undel', function (e) { e.preventDefault(); e.stopPropagation(); var it = $(this).closest('.if-item'); it.removeClass('if-cop').find('[data-f=cop]').val(''); filt(); });
    if ($.fn.sortable) { list.filter('.if-sortable').sortable({ items: '> .if-item', handle: '> summary', axis: 'y', cancel: 'button,input,select', placeholder: 'if-sort-ph', forcePlaceholderSize: true }); }
    form.on('click', '.if-add', function () {
      var el = $(tpl.content ? tpl.content.firstElementChild.cloneNode(true) : $(tpl).html());
      list.append(el); el.attr('open', 'open'); el.find('.if-name').trigger('focus'); count();
      el.get(0).scrollIntoView({ behavior: 'smooth', block: 'center' });
    });
    form.on('click', '.if-del', function (e) {
      e.preventDefault(); var it = $(this).closest('.if-item');
      var name = it.find('.if-name').val() || 'Bu satır';
      if (it.hasClass('if-prod') && it.find('.if-name').val()) {   // ürün: çöp kutusuna (geri alınabilir)
        it.addClass('if-cop').removeAttr('open').find('[data-f=cop]').val('1'); filt(); return;
      }
      if (window.confirm('"' + name + '" listeden silinsin mi? Kaydet\'e basana kadar kalıcı olmaz.')) { it.remove(); count(); }
    });
    form.on('click', '.if-up,.if-down', function (e) {
      e.preventDefault(); var it = $(this).closest('.if-item');
      if ($(this).hasClass('if-up')) { it.prev('.if-item').before(it); } else { it.next('.if-item').after(it); }
    });
    form.on('change', 'select[data-f="a"]', function () { $(this).closest('.if-item').find('> summary .if-sub').text($(this).find('option:selected').text().replace(/^\d+\s·\s/, '')); });
    form.on('input', '.if-name', function () { $(this).closest('.if-item').find('> summary .if-title').text(this.value || '—'); });
    // gönderirken tüm satırları tek bir JSON alanına topla (satır sayısı sınırına takılmasın)
    form.on('submit', function () {
      var rows = [];
      list.children('.if-item').each(function () {
        var o = {};
        $(this).find('[data-f]').each(function () {
          var k = String($(this).data('f')), v = this.type === 'checkbox' ? this.checked : $(this).val();
          if (k.indexOf('.') > 0) { var p = k.split('.'); o[p[0]] = o[p[0]] || {}; o[p[0]][p[1]] = v; } else { o[k] = v; }
        });
        var ca = []; $(this).find('[data-ca]').each(function () { if (this.checked) { ca.push(+$(this).data('ca')); } }); if ($(this).find('[data-ca]').length) { o.ca = ca; }
        var docs = []; $(this).find('.if-doc').each(function () { var d = {}; $(this).find('[data-df]').each(function () { d[$(this).data('df')] = $(this).val(); }); docs.push(d); });
        if ($(this).find('.if-docs').length) { o.docs = docs; }
        if ($(this).find('.if-vids').length) { o.videolar = []; $(this).find('.if-vrow').each(function () { var v = {}; $(this).find('[data-vf]').each(function () { v[$(this).data('vf')] = $(this).val(); }); if (v.youtube) { o.videolar.push(v); } }); }
        rows.push(o);
      });
      form.find('input[name=json]').val(JSON.stringify(rows));
    });
  });

  // ürün: dil sekmeleri
  $(document).on('click', '.if-tabs button', function (e) {
    e.preventDefault(); var b = $(this), body = b.closest('.if-body'), l = b.data('lang');
    b.addClass('on').siblings().removeClass('on');
    body.find('.if-lang').each(function () { this.hidden = $(this).data('lang') !== l; });
  });
  // ürün: belgeler
  $(document).on('click', '.if-dadd', function (e) {
    e.preventDefault(); var tpl = document.querySelector('template.if-dtpl'); if (!tpl) { return; }
    var el = tpl.content.firstElementChild.cloneNode(true); $(this).closest('.if-body').find('.if-docs').append(el); $(el).find('input').first().trigger('focus');
  });
  $(document).on('click', '.if-ddel', function (e) {
    e.preventDefault(); var r = $(this).closest('.if-doc'); var n = r.find('[data-df=n]').val() || 'Bu belge';
    if (window.confirm('"' + n + '" kaldırılsın mı? Kaydet\'e basana kadar kalıcı olmaz.')) { r.remove(); }
  });
  // dosya seçici: PDF ya da video
  $(document).on('click', '.if-pickf', function (e) {
    e.preventDefault(); var box = $(this).closest('.if-file'), type = $(this).data('type');
    var frame = wp.media({ title: type === 'video' ? 'Video seç ya da yükle' : type === 'model' ? '3D model (GLB) seç ya da yükle' : 'PDF seç ya da yükle', button: { text: 'Bunu kullan' }, library: { type: type }, multiple: false });
    frame.on('select', function () { var a = frame.state().get('selection').first().toJSON(); box.find('.if-url').val(a.url).trigger('change'); });
    frame.open();
  });

  // görsel seçici (WordPress ortam kütüphanesi)
  $(document).on('click', '.if-pick', function (e) {
    e.preventDefault(); var box = $(this).closest('.if-media'), item = $(this).closest('.if-item');
    var frame = wp.media({ title: 'Görsel seç', button: { text: 'Bu görseli kullan' }, library: { type: 'image' }, multiple: false });
    frame.on('select', function () {
      var a = frame.state().get('selection').first().toJSON();
      var url = (a.sizes && a.sizes.large ? a.sizes.large.url : a.url);
      box.find('input[type=hidden]').val(url);
      box.find('.if-prev').html($('<img alt="">').attr('src', url));
      if (box.find('input[data-f="img"]').length) { item.find('> summary .if-thumb').html($('<img alt="">').attr('src', url)); }
    });
    frame.open();
  });
  $(document).on('click', '.if-clear', function (e) {
    e.preventDefault(); var box = $(this).closest('.if-media');
    box.find('input[type=hidden]').val(''); var d = box.data('def');
    box.find('.if-prev').html(d ? $('<img alt="">').attr('src', d) : '<span>Görsel yok</span>');
    if (box.find('input[data-f="img"]').length) { $(this).closest('.if-item').find('> summary .if-thumb').html(d ? $('<img alt="">').attr('src', d) : ''); }
  });

  // ürün: uygulama videoları (en fazla 6)
  $(document).on('click', '.if-vadd', function (e) {
    e.preventDefault(); var box = $(this).closest('.if-body').find('.if-vids'), tpl = document.querySelector('template.if-vtpl');
    if (!tpl) { return; } if (box.children('.if-vrow').length >= 6) { window.alert('Bir üründe en fazla 6 video olabilir.'); return; }
    box.append(tpl.content.firstElementChild.cloneNode(true));
  });
  $(document).on('click', '.if-vdel', function (e) { e.preventDefault(); $(this).closest('.if-vrow').remove(); });
  $(document).on('change', '.if-yt', function () {
    var v = this.value.trim(), ok = !v || /^[\w-]{11}$/.test(v) || /(youtu\.be\/|youtube(-nocookie)?\.com\/(watch\?(.*&)?v=|embed\/|shorts\/|live\/))[\w-]{11}/i.test(v);
    this.setCustomValidity(ok ? '' : 'Geçerli bir YouTube bağlantısı değil'); if (!ok) { this.reportValidity(); }
  });

  // Bölüm medyası: dosya seç, doğrula, odak noktası, varsayılana dön
  function mwarn(row, t) { var w = row.find('.if-warn'); w.text(t || ''); w.prop('hidden', !t); }
  $(document).on('click', '.if-mpick', function (e) {
    e.preventDefault(); var row = $(this).closest('.if-mr'), vid = row.data('t') === 'video';
    var frame = wp.media({ title: vid ? 'Video seç ya da yükle (MP4, en fazla 25 MB)' : 'Görsel seç ya da yükle', button: { text: 'Bunu kullan' }, library: { type: vid ? 'video' : 'image' }, multiple: false });
    frame.on('select', function () {
      var a = frame.state().get('selection').first().toJSON(), size = a.filesizeInBytes || 0, w = '';
      if (vid) {
        if (a.mime && a.mime !== 'video/mp4') { window.alert('Yalnız MP4 videolar kullanılabilir.'); return; }
        if (size > 25 * 1048576) { window.alert('Video 25 MB\'tan büyük. Sıkıştırın (H.264, 720p, sessiz) ya da YouTube\'a yükleyin.'); return; }
        if (size > 4 * 1048576) { w = 'Video ' + (size / 1048576).toFixed(1) + ' MB: sayfa yavaş açılabilir. Önerilen: H.264, 720p, sessiz, en fazla 2 MB.'; }
      } else {
        if (row.data('big') == 1 && a.width && a.width < 2400) { w = 'Görsel ' + a.width + ' px genişlikte; bu alan için en az 2400 px önerilir (büyük ekranda bulanık görünebilir).'; }
        else if (a.width && a.width < 1200) { w = 'Görsel ' + a.width + ' px genişlikte; en az 1200 px önerilir.'; }
        if (/poster/.test(row.data('p')) && size > 120 * 1024) { w += (w ? ' ' : '') + 'Poster ' + Math.round(size / 1024) + ' KB; WebP, en fazla 120 KB önerilir.'; }
        var dw = row.find('.if-mprev img').get(0); if (dw && dw.naturalWidth && a.width && a.height) { var r0 = dw.naturalWidth / dw.naturalHeight, r1 = a.width / a.height; if (Math.abs(r0 - r1) / r0 > 0.25) { w += (w ? ' ' : '') + 'Oranı ilk görselden farklı; kenarlardan kırpılacak, odak noktasını kontrol edin.'; } }
      }
      row.find('input[name$="[u]"]').val(a.url); row.addClass('if-changed'); row.find('.if-mdef').prop('hidden', false);
      row.find('.if-mprev').html(vid ? $('<video muted preload="metadata" playsinline></video>').attr('src', a.url) : $('<img alt="">').attr('src', a.url));
      mwarn(row, w);
    });
    frame.open();
  });
  $(document).on('click', '.if-mdef', function (e) {
    e.preventDefault(); var row = $(this).closest('.if-mr'), d = row.data('def'), vid = row.data('t') === 'video';
    row.find('input[name$="[u]"]').val(''); row.removeClass('if-changed'); $(this).prop('hidden', true); mwarn(row, '');
    row.find('.if-mprev').html(vid ? $('<video muted preload="metadata" playsinline></video>').attr('src', d) : $('<img alt="">').attr('src', d));
  });
  function fpset(row, x, y) {
    x = Math.max(0, Math.min(100, Math.round(x))); y = Math.max(0, Math.min(100, Math.round(y)));
    row.find('[data-ax=x]').val(x); row.find('[data-ax=y]').val(y);
    row.find('input[name$="[fp]"]').val(x === 50 && y === 50 ? '' : x + '% ' + y + '%');
    row.find('.if-mprev img').css('object-position', x + '% ' + y + '%');
    row.find('.if-mprev').css({ '--fx': x + '%', '--fy': y + '%' });
  }
  $(document).on('input', '.if-fp input[data-ax]', function () { var row = $(this).closest('.if-mr'); fpset(row, +row.find('[data-ax=x]').val(), +row.find('[data-ax=y]').val()); });
  $(document).on('click', '.if-fpdef', function (e) { e.preventDefault(); fpset($(this).closest('.if-mr'), 50, 50); });
  $(document).on('click', '.if-mr[data-t=image] .if-mprev', function (e) { var r = this.getBoundingClientRect(); fpset($(this).closest('.if-mr'), (e.clientX - r.left) / r.width * 100, (e.clientY - r.top) / r.height * 100); });
  $('.if-mr[data-t=image]').each(function () { var row = $(this), x = +row.find('[data-ax=x]').val(), y = +row.find('[data-ax=y]').val(); if (x !== 50 || y !== 50) { fpset(row, x, y); } });
})(jQuery);
