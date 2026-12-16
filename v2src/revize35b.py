# -*- coding: utf-8 -*-
"""Revize 35b (16.12.2026): tanıtım filmi tek yerde.
Kurumsal sayfada bina videosu yalnız hero'da; Intrafarma tanıtım filmi (acilis.mp4, ≤600 px acilis-dikey.mp4) yalnız
"Tanıtım Filmi — Intrafarma'yı Yakından Tanıyın" bölümünde. Biz Kimiz Revize 35 öncesi yerleşimine döndü (revize35.py'den
o kısım çıkarıldı). Bölümün mevcut düzeni korunur: ekrana girince yüklenen sessiz önizleme (artık bir kez oynar, döngü yok;
hareket azaltmada oynamaz), görseldeki ▶ ya da "Filmi İzleyin" ile aynı kartta sesli ve kontrollü baştan oynar.
Hücre animasyonuna dokunulmaz. Birebir eşleşme; eşleşmezse durur."""


def _r35b(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('REVİZE 35b: eşleşme %d (beklenen %d): %s' % (c, n, a[:90]))
    return h.replace(a, b)


def _css35b(h, css):
    k = h.rindex('</style>')
    return h[:k] + css + h[k:]


_K35B = {'k35_film': ('Intrafarma tanıtım filmi', 'Intrafarma introductory film', 'فيلم تعريفي عن Intrafarma', 'Film di presentazione Intrafarma',
                      'Презентационный фильм Intrafarma', 'Película de presentación de Intrafarma', 'Film de présentation Intrafarma')}


def revize35b(h):
    import json as _j
    # 1 · Tanıtım Filmi kartı: bina videosu yerine tanıtım filmi (yatay + dikey kaynak ve poster)
    h = _r35b('<div class="k19-fc" data-src="{{BASE}}media/video/intrafarma-bina.mp4" data-po="{{BASE}}media/video/intrafarma-bina-poster.webp">'
              '<img src="{{BASE}}media/video/intrafarma-bina-poster.webp" alt="" loading="lazy" decoding="async">',
              '<div class="k19-fc" data-src="{{BASE}}media/video/acilis.mp4" data-po="{{BASE}}media/video/acilis-poster.webp"'
              ' data-src-m="{{BASE}}media/video/acilis-dikey.mp4" data-po-m="{{BASE}}media/video/acilis-dikey-poster.webp">'
              '<img src="{{BASE}}media/video/acilis-poster.webp" alt="" loading="lazy" decoding="async">', h)
    # ≤600 px: dikey dosya ve poster (önizleme ve düğme aynı veriyi okur)
    a = "/* 2a · Tanıtım filmi: sessiz döngü önizleme; ▶ ya da \"Filmi İzleyin\" ile sesli ve kontrollü baştan */\n{const fc=$('#vHakkimizda .k19-fc');if(fc){"
    h = _r35b(a, a + "if(fc.dataset.srcM&&matchMedia('(max-width:600px)').matches){fc.dataset.src=fc.dataset.srcM;fc.dataset.po=fc.dataset.poM;"
                     "const im=fc.querySelector(':scope>img');if(im)im.src=fc.dataset.po;}", h)
    # 5 · sessiz önizleme bir kez oynar (Revize 35 kuralı: döngü yok)
    h = _r35b("pv=document.createElement('video');pv.className='k22-pv';pv.muted=true;pv.loop=true;",
              "pv=document.createElement('video');pv.className='k22-pv';pv.muted=true;pv.loop=false;pv.dataset.k19once=1;pv.setAttribute('aria-label',tr('k35_film'));", h)
    # sesli oynatıcıya erişilebilir ad
    h = _r35b("const v=document.createElement('video');v.controls=true;v.playsInline=true;v.setAttribute('playsinline','');v.muted=false;v.po",
              "const v=document.createElement('video');v.setAttribute('aria-label',tr('k35_film'));v.controls=true;v.playsInline=true;v.setAttribute('playsinline','');v.muted=false;v.po", h)
    h = _css35b(h, '''
/* Revize 35b: telefonda tanıtım filmi dikey dosyayla — kart 9:16, en fazla ekranın %78'i */
@media (max-width:600px){html body #vHakkimizda .k22-film .k19-fc{aspect-ratio:9/16!important;max-height:78svh!important;margin-inline:auto!important}}
''')
    L = ('tr', 'en', 'ar', 'it', 'ru', 'es', 'fr')
    by = {l: {k: v[n] for k, v in _K35B.items()} for n, l in enumerate(L)}
    h = _r35b('const IF=window.IF=', 'for(const [l,o] of Object.entries(%s))Object.assign(T[l]=T[l]||{},o);\nconst IF=window.IF=' % _j.dumps(by, ensure_ascii=False), h)
    return h
