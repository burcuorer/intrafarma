# -*- coding: utf-8 -*-
"""Revize 86 (27.12.2026): kutu içeriği görselleri/modelleri ve kalite düzeltmeleri (KOMUT-revize-86.md).
  1  "Kutu içeriği" görseli (media/urun/3d/icerik/<slug>.webp) galeride küçük görsel; 3B modellerde kutu + ürün; Exonish Nazal'a 3B model
  2  ürün sayfası: görseli olmayan üründe "Görsel yakında"; Benzer Ürünler yalnız gerçekten benzer, görseli olan önce
  3  ürün kartları: grup başlığı altında tekrar eden kategori satırı yok, etiketler hizalı, "Klinik alan" yazısı okunur
  4  iş ortağı adları karta sığar (iki satır); ana sayfa sayacı ürün sayısından
  5  İletişim / Markanıza Özel Üretim koyu panelinde yazı okunur
  6  Medya Merkezi: içerik gelene kadar kısa kart, "Devamını Oku" yok
  7  Arapça, İtalyanca ve Rusçada İngilizce kalan 21 metin çevrildi; ürün başlığı ve bilgi kutusunda "milyar" dile göre
R86 ortam değişkeni derlenecek maddeleri seçer (madde bazlı commit)."""
import json as _json86, os as _os86

R86 = _os86.environ.get('R86', '1234567')
I86 = ["arthrys-2-mg", "arthrys-5-mg", "arthrys-regain", "atrofit", "intra-type-ii", "regenflex-starter", "regenflex-t-m"]
G86 = I86 + ["exonish-nazal-5-milyar-5-ml"]


T86 = _json86.loads(r"""{"ar": {"lede": "علاجات خلوية وأحماض هيالورونية وحلول تجديدية للأطباء في جراحة العظام والأمراض الجلدية وطب الأعصاب وصحة المرأة.", "hc2b": "علاجات خلوية وأحماض هيالورونية وأطقم PRP ومنتجات كولاجين ومكملات غذائية ضمن ثماني مجموعات منتجات.", "al_p1": "حلول تجديدية لطب الأعصاب وجراحة الدماغ والأعصاب.", "al_p2": "منتجات تجديدية لممارسة طب المسالك البولية وأمراض الذكورة.", "ax_p0": "منتجات الخلايا الجذعية الوسيطة والإكسوسومات من مصدر متبرّع.", "ax_p1": "أطقم للحصول على الخلايا الجذعية والإكسوسومات من النسيج الدهني ونقي العظم للمريض نفسه.", "fq_a1": "تُستخدم منتجاتنا في جراحة العظام والطب الطبيعي، والمسالك البولية وأمراض الذكورة، وأمراض النساء والتوليد، وطب الأعصاب، والأمراض الجلدية والتجميل الطبي، وفي مجالات أخرى مثل أمراض الصدر وأمراض القلب والعناية بالجروح والطب البيطري.", "kb_p": "ArthroPlus Kit وRegenflex Kit وPlusFlex Kit: كل ما يلزم للتطبيق في علبة واحدة.", "kr_p": "أطباء يستخدمون منتجاتنا في ممارستهم ويحاضرون في دوراتنا التدريبية.", "kat_p": "جميع منتجاتنا في ملف واحد. مخصّص لأخصائيي الرعاية الصحية فقط.", "kat_soon": "ستتوفر ملفات الكتالوج هنا قريباً.", "hk_kalp": "سيُضاف نص سياسة الجودة بعد موافقة Intrafarma. العناوين أدناه أمثلة.", "hk_k1": "العمل مع منتجات ومصنّعين معتمدين", "hk_k2": "تتبّع المنتج وسلسلة التبريد", "hk_k4": "الامتثال للوائح والقواعد الأخلاقية", "hb_soon": "ستُنشر الأخبار هنا مع صور ووصف موجز.", "dy_soon": "ستُنشر الإعلانات هنا.", "ilf_p": "اكتب سؤالك وسيردّ عليك فريقنا عبر البريد الإلكتروني.", "isb_p": "صِف بإيجاز فكرتك عن مكمّل غذائي فموي بعلامتك الخاصة.", "ax_p5": "مكملات غذائية تدعم صحة المفاصل والأنسجة من خلال التغذية.", "ax_p6": "أنظمة إزالة التلوث البيولوجي من الهواء والأسطح للبيئات السريرية."}, "it": {"lede": "Terapie cellulari, acidi ialuronici e soluzioni rigenerative per medici, dall’ortopedia alla dermatologia, dalla neurologia alla salute della donna.", "hc2b": "Terapie cellulari, acidi ialuronici, kit PRP, prodotti a base di collagene e integratori alimentari in otto gruppi di prodotti.", "al_p1": "Soluzioni rigenerative per neurologia e neurochirurgia.", "al_p2": "Prodotti rigenerativi per la pratica urologica e andrologica.", "ax_p0": "Prodotti a base di cellule staminali mesenchimali ed esosomi da donatore.", "ax_p1": "Kit per ottenere cellule staminali ed esosomi dal tessuto adiposo e dal midollo osseo del paziente stesso.", "fq_a1": "Il nostro portafoglio è utilizzato in ortopedia e medicina fisica, urologia e andrologia, ginecologia e ostetricia, neurologia, dermatologia e medicina estetica, oltre che in altri ambiti come pneumologia, cardiologia, cura delle ferite e medicina veterinaria.", "kb_p": "ArthroPlus Kit, Regenflex Kit e PlusFlex Kit: tutto il necessario per l’applicazione in un’unica confezione.", "kr_p": "Medici che utilizzano i nostri prodotti nella pratica e intervengono come relatori ai nostri corsi.", "kat_p": "Tutti i nostri prodotti in un unico file. Riservato ai professionisti sanitari.", "kat_soon": "I file del catalogo saranno presto disponibili qui.", "hk_kalp": "Il testo della politica della qualità sarà aggiunto dopo l’approvazione di Intrafarma. I titoli seguenti sono esempi.", "hk_k1": "Lavorare con prodotti e produttori certificati", "hk_k2": "Tracciabilità del prodotto e catena del freddo", "hk_k4": "Conformità alle normative e ai principi etici", "hb_soon": "Le notizie saranno pubblicate qui con foto e una breve descrizione.", "dy_soon": "Gli annunci saranno pubblicati qui.", "ilf_p": "Scriva la Sua domanda: il nostro team risponderà via e-mail.", "isb_p": "Descriva brevemente la Sua idea di integratore orale a marchio proprio.", "ax_p5": "Integratori alimentari che sostengono la salute di articolazioni e tessuti attraverso la nutrizione.", "ax_p6": "Sistemi di biodecontaminazione dell’aria e delle superfici per ambienti clinici."}, "ru": {"lede": "Клеточная терапия, гиалуроновые кислоты и регенеративные решения для врачей — от ортопедии и дерматологии до неврологии и женского здоровья.", "hc2b": "Клеточная терапия, гиалуроновые кислоты, наборы PRP, коллагеновые продукты и пищевые добавки в восьми группах продукции.", "al_p1": "Регенеративные решения для неврологии и нейрохирургии.", "al_p2": "Регенеративные продукты для урологической и андрологической практики.", "ax_p0": "Продукты на основе донорских мезенхимальных стволовых клеток и экзосом.", "ax_p1": "Наборы для получения стволовых клеток и экзосом из собственной жировой ткани и костного мозга пациента.", "fq_a1": "Наша продукция применяется в ортопедии и физической медицине, урологии и андрологии, акушерстве и гинекологии, неврологии, дерматологии и эстетической медицине, а также в пульмонологии, кардиологии, лечении ран и ветеринарии.", "kb_p": "ArthroPlus Kit, Regenflex Kit и PlusFlex Kit: всё необходимое для процедуры в одной упаковке.", "kr_p": "Врачи, которые применяют нашу продукцию на практике и выступают на наших обучающих мероприятиях.", "kat_p": "Вся наша продукция в одном файле. Только для медицинских специалистов.", "kat_soon": "Файлы каталога скоро появятся здесь.", "hk_kalp": "Текст политики качества будет добавлен после утверждения Intrafarma. Заголовки ниже приведены для примера.", "hk_k1": "Работа с сертифицированной продукцией и производителями", "hk_k2": "Прослеживаемость продукции и холодовая цепь", "hk_k4": "Соответствие нормативным и этическим требованиям", "hb_soon": "Новости будут публиковаться здесь с фотографиями и кратким описанием.", "dy_soon": "Объявления будут публиковаться здесь.", "ilf_p": "Напишите свой вопрос, и наша команда ответит вам по электронной почте.", "isb_p": "Кратко опишите вашу идею пищевой добавки под собственной маркой.", "ax_p5": "Пищевые добавки, поддерживающие здоровье суставов и тканей через питание.", "ax_p6": "Системы биодеконтаминации воздуха и поверхностей для клинических помещений."}}""")


def _r86(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('REVİZE 86: eşleşme %d (beklenen %d): %s' % (c, n, a[:90]))
    return h.replace(a, b)


def _l86(L):
    return _json86.dumps(L).replace('"', "'")


CSS86 = {
2: """
/* Revize 86 madde 2: ürün sayfasında görseli olmayan ürün */
html body #ucD .uc-vis>.uc-soon{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px}
html body #ucD .uc-vis>.uc-soon i{width:56px;height:56px}
@media (max-width:640px){html body #ucD .uc-vis:not(.has-img){display:block;min-height:0;aspect-ratio:16/9}}
""",
3: """
/* Revize 86 madde 3: ürün kartları */
html body #vUrunler#vUrunler .uc-gg .uc-c .uc-t{display:none!important}
html body #vUrunler#vUrunler .uc-more .uc-c .uc-t{white-space:normal!important;overflow:visible;text-overflow:clip}
html body .uc-c b>.k71-etk{display:block;width:max-content;max-width:100%;margin:6px 0 0;margin-inline-start:0}
html body #vUrunler#vUrunler .uc-ca .lab,html body #vUrunler#vUrunler .uc-ax .lab{color:var(--k-tx2)!important}
html body #vUrunler#vUrunler #ucN{margin-bottom:14px}
html body :is(h1.k36-h,#zTitle) .k37-dz{display:block;margin-top:8px;font-size:.5em;line-height:1.3;font-weight:600;letter-spacing:0;color:var(--k-tx2)}
html body :is(h1.k36-h,#zTitle) .k37-sep{display:none}
html[dir=rtl] body :is(h1.k36-h,#zTitle) .k37-dz{text-align:right;unicode-bidi:plaintext}
""",
4: """
/* Revize 86 madde 4: logosu olmayan iş ortağının adı karta sığar */
html body .pt-l.pt-tx{white-space:normal;text-align:center;padding:8px 12px;font-size:14px;line-height:1.3;text-wrap:balance;overflow-wrap:anywhere}
""",
5: """
/* Revize 86 madde 5: koyu panelde yazı okunur */
html body .k17-fl>.k17-im{opacity:.5}
html body .k17-fl>.k17-veil{background:linear-gradient(180deg,var(--k-d) 0%,rgba(18,54,95,.86) 40%,rgba(18,54,95,.62) 100%)}
html body .k17-fl .k17-ls{padding-bottom:4px!important}
""",
6: """
/* Revize 86 madde 6: içerik gelene kadar kısa kart */
html body .k24-g:not(:has(.k24-on)){grid-template-columns:repeat(2,minmax(0,1fr))}
html body .k24-c:not(.k24-on){flex-direction:row;align-items:center}
html body .k24-c:not(.k24-on) .k24-im{flex:none;width:112px;aspect-ratio:1;margin:16px 0;margin-inline-start:16px;border-radius:16px}
html body .k24-c:not(.k24-on) .k24-ic{width:40px;height:40px}
html body .k24-c:not(.k24-on) .k24-lab,html body .k24-c:not(.k24-on) .k24-m{display:none}
@media (max-width:760px){html body .k24-g:not(:has(.k24-on)){grid-template-columns:1fr}html body .k24-c:not(.k24-on) .k24-im{width:84px}}
""",
}


def revize86(h):
    act = {int(c) for c in R86 if c in '1234567'}
    if 1 in act:
        h = _r86("'media/urun/3d/glb/'+sl+'.glb'+(", "'media/urun/3d/glb/'+sl+'.glb'+(" + _l86(G86) + ".includes(sl)?'?v=86':", h)
        h = _r86("'media/urun/3d/'+sl+'.webp'+(", "'media/urun/3d/'+sl+'.webp'+(['intra-type-ii'].includes(sl)?'?v=86':", h)
        h = _r86("'media/urun/3d/on/'+sl+'.webp'+(", "'media/urun/3d/on/'+sl+'.webp'+(['intra-type-ii'].includes(sl)?'?v=86':", h)
        # galeri: ana görsel, karşıdan, kutu içeriği
        h = _r86("on:{tr:'Karşıdan',en:'Front'}[l]||'Karşıdan',",
                 "on:{tr:'Karşıdan',en:'Front'}[l]||'Karşıdan',ic:{tr:'Kutu içeriği',en:'Box contents',ar:'محتويات العلبة',it:'Contenuto della confezione',ru:'Содержимое упаковки',es:'Contenido de la caja',fr:'Contenu de la boîte'}[l]||'Kutu içeriği',", h)
        h = _r86("img.after(i2);fr.push(i2);}",
                 "img.after(i2);fr.push(i2);}\n"
                 "  const ic=" + _l86(I86) + ".includes(sl)?B()+'media/urun/3d/icerik/'+sl+'.webp?v=86':'';/* Revize 86 madde 1 */\n"
                 "  if(ic){const i3=document.createElement('img');i3.className='u29-x u3d';i3.src=ic;i3.alt=(img.alt||'')+' · '+t.ic;i3.loading='lazy';i3.decoding='async';i3.hidden=true;fr[fr.length-1].after(i3);fr.push(i3);}", h)
        h = _r86("b.setAttribute('aria-label',k?t.on:t.tq);", "b.setAttribute('aria-label',!k?t.tq:f.src.includes('/icerik/')?t.ic:t.on);", h)
        h = _r86("b.innerHTML='<img alt=\"\" src=\"'+(k?on:img.getAttribute('src'))+'\">';", "b.innerHTML='<img alt=\"\" src=\"'+(k?f.src:img.getAttribute('src'))+'\">';", h)
    if 2 in act:
        h = _r86("'\" loading=\"lazy\">':'')+'<small>'+esc2(axn)+'</small>", "'\" loading=\"lazy\">':'<div class=\"uc-soon\" aria-hidden=\"true\"><i></i><em>'+esc2(tr('img_soon'))+'</em></div>')+'<small>'+esc2(axn)+'</small>", h)
        # cihazlar (Hipsafe, Wellisair, Nuvohla) enjeksiyon/eksozom ürünleriyle eşleşmez; görseli olan önce
        h = _r86("same=all.filter(o=>o.x.a===p.a),near=all.filter(o=>o.x.a!==p.a&&pCA(o.x).some(c=>pc.includes(c)));const more=same.concat(near).slice(0,4);",
                 "dv=x=>/^(hipsafe|wellisair|nuvohla)/i.test(x.n),gs=(a,b)=>(b.x.img?1:0)-(a.x.img?1:0),same=all.filter(o=>o.x.a===p.a).sort(gs),near=dv(p)?[]:all.filter(o=>o.x.a!==p.a&&!dv(o.x)&&pCA(o.x).some(c=>pc.includes(c))).sort(gs);const more=same.concat(near).slice(0,4);", h)
    if 3 in act:
        # ürün başlığında doz ayrı ve küçük satırda ("Exonish Nazal" / "5 milyar / 5 ml"); satır başında nokta kalmaz
        h = _r86("<h1 class=\"k36-h\">'+esc2(p.n)+k71E(p.n)", "<h1 class=\"k36-h\">'+k37Nm(p.n)+k71E(p.n)", h)
        h = _r86("$('#zTitle').textContent=n;if(window.k71E", "if(window.k37Nm)$('#zTitle').innerHTML=k37Nm(n);else $('#zTitle').textContent=n;if(window.k71E", h)
    if 4 in act:
        h = _r86("((window.IFD||{}).PRODS||[]).length||38)", "((window.IFD||{}).PRODS||[]).length||39)", h, 2)
        h = _r86('data-rk="urun">38</b>', 'data-rk="urun">39</b>', h, 2)
    if 7 in act:
        a = '/* Mobil 1 madde 3: telefonda liste içeriği'
        h = _r86(a, '/* Revize 86 madde 7: Arapça, İtalyanca, Rusça eksik çeviriler */\nfor(const [l,o] of Object.entries(' + _json86.dumps(T86, ensure_ascii=False) + '))Object.assign(T[l]=T[l]||{},o);\n' + a, h)
        h = _r86("<dd dir=\"ltr\">'+val(r[1])+'</dd>", "<dd dir=\"ltr\">'+val(window.k44N?k44N(r[1]):r[1])+'</dd>", h)
        if 3 in act:
            h = _r86("k37Nm(p.n)+k71E(p.n)+'</h1>'", "k37Nm(k44N(p.n))+k71E(p.n)+'</h1>'", h)
            h = _r86("$('#zTitle').innerHTML=k37Nm(n)", "$('#zTitle').innerHTML=k37Nm(window.k44N?k44N(n):n)", h)
    for k in sorted(act):
        if k in CSS86:
            i = h.rindex('</style>')
            h = h[:i] + CSS86[k] + h[i:]
    # SON (yeni maddeler bu satırın üstüne)
    return h
