# -*- coding: utf-8 -*-
"""Revize 42 (18.12.2026) — KOMUT-revize-42.md.
2) Taşınabilir Ultrason Cihazı (ürün + ürün grubu, son grup) sitenin her yerinden kalkar; grup sayısı metinleri 9 → 8.
   Biyo-dekontaminasyon grubu şimdilik kalır (Burcu kararı).
3) "Numune talebi" → "Bilgi talebi" (tüm site, 7 dil).
4) Website Çalışması 2–3 maddelerinin eksikleri.
1) Ana sayfa hücre animasyonu (storyboard).
"""
import json as _json42
import re as _re42


def _r42(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('REVİZE 42: eşleşme %d (beklenen %d): %s' % (c, n, a[:90]))
    return h.replace(a, b)


def _css42(h, css):
    k = h.rindex('</style>')
    return h[:k] + css + h[k:]


L42 = ('tr', 'en', 'ar', 'it', 'ru', 'es', 'fr')


def _m2(h):
    # ürün grubu listesi: son grup (Taşınabilir Ultrason Cihazı) her dilden çıkar
    m = _re42.search(r'const AX=(\{.*?\});\n', h)
    ax = _json42.loads(m.group(1))
    if ax['tr'][-1] != 'Taşınabilir Ultrason Cihazı':
        raise SystemExit('REVİZE 42: AX son grup beklenmedik')
    for k in ax:
        if len(ax[k]) == 9:
            ax[k].pop()
    h = h[:m.start(1)] + _json42.dumps(ax, ensure_ascii=False) + h[m.end(1):]
    h = _r42(", 'hipsafe', 'tasinabilir-ultrason'];", ", 'hipsafe'];", h)
    h = _r42(', {"n": "Taşınabilir Ultrason Cihazı", "a": 8}]', ']', h)
    # kalan grup açıklaması (ax_p8) metin listelerinden çıkar
    h, n = _re42.subn(r', "ax_p8": "(?:[^"\\]|\\.)*"', '', h)
    if n < 1:
        raise SystemExit('REVİZE 42: ax_p8 yok')
    # grup sayısı metinleri: 9 → 8
    for a, b in [('"hp_h": "A Portfolio in Nine Product Groups"', '"hp_h": "A Portfolio in Eight Product Groups"'),
                 ('"hp_h": "Un portafoglio in nove gruppi"', '"hp_h": "Un portafoglio in otto gruppi"'),
                 ('"hp_h": "Un portefeuille en neuf groupes de produits"', '"hp_h": "Un portefeuille en huit groupes de produits"'),
                 ('"hp_h": "Una cartera en nueve grupos de productos"', '"hp_h": "Una cartera en ocho grupos de productos"'),
                 ('"hp_h": "Портфель из девяти групп"', '"hp_h": "Портфель из восьми групп"'),
                 ('"hp_h": "محفظة من تسع مجموعات"', '"hp_h": "محفظة من ثماني مجموعات"'),
                 ('"k1m": "9 groupes de produits"', '"k1m": "8 groupes de produits"'),
                 ('"k1m": "9 grupos de productos"', '"k1m": "8 grupos de productos"'),
                 ('"k1m": "9 gruppi di prodotti"', '"k1m": "8 gruppi di prodotti"'),
                 ('"k1m": "9 product groups"', '"k1m": "8 product groups"'),
                 ('"k1m": "9 ürün grubu"', '"k1m": "8 ürün grubu"'),
                 ('"k1m": "9 групп продуктов"', '"k1m": "8 групп продуктов"'),
                 ('"k1m": "9 مجموعات منتجات"', '"k1m": "8 مجموعات منتجات"'),
                 ('"k15_n2": "ürün, 9 grupta"', '"k15_n2": "ürün, 8 grupta"'),
                 ('dokuz grupta düzenlenmiş', 'sekiz grupta düzenlenmiş'),
                 ('"uc_p": "A portfolio organised in nine groups', '"uc_p": "A portfolio organised in eight groups'),
                 ('"uc_p": "Un portafoglio organizzato in nove gruppi', '"uc_p": "Un portafoglio organizzato in otto gruppi'),
                 ('"uc_p": "Un portefeuille organisé en neuf groupes', '"uc_p": "Un portefeuille organisé en huit groupes'),
                 ('"uc_p": "Una cartera organizada en nueve grupos', '"uc_p": "Una cartera organizada en ocho grupos'),
                 ('"uc_p": "Портфель из девяти групп', '"uc_p": "Портфель из восьми групп'),
                 ('"uc_p": "محفظة منظّمة في تسع مجموعات', '"uc_p": "محفظة منظّمة في ثماني مجموعات')]:
        h = h.replace(a, b) if h.count(a) else _r42(a, b, h)
    return h


_T42_3 = {
    'tr': {'k36_num': 'Bilgi talebi', 'k36_num_pre': 'Bilgi talebi: {n}', 'k3t': 'Bilgi talebi', 'k3m': 'Bilgi · teklif', 'tab4': 'Bilgi talebi', 'rq_t1': 'Bilgi talebi',
           's_ok': 'Bilgi talebiniz alındı ({r}). En kısa sürede e-postayla dönüş yapacağız.', 'fq3': 'Bilgi ve eğitim talebi nasıl yapılır?',
           'fq_a3': 'Sağlık profesyonelleri alanına girip “Bilgi talebi” formunu doldurmanız yeterlidir. Talebiniz bölge sorumlusuna iletilir ve en geç iki iş günü içinde sizinle iletişime geçilir. Klinik eğitimler ve atölye çalışmaları için aynı formu kullanabilirsiniz.'},
    'en': {'k36_num': 'Information request', 'k36_num_pre': 'Information request: {n}', 'k3t': 'Information request', 'k3m': 'Information · quote', 'tab4': 'Request information', 'rq_t1': 'Information request',
           's_ok': 'Your information request has been received ({r}). We will reply by email shortly.', 'fq3': 'How do I request information or training?'},
    'es': {'k36_num': 'Solicitud de información', 'k36_num_pre': 'Solicitud de información: {n}', 'k3t': 'Solicitud de información', 'k3m': 'Información · presupuesto', 'tab4': 'Solicitar información', 'rq_t1': 'Solicitud de información',
           's_ok': 'Hemos recibido su solicitud de información ({r}). Le responderemos por correo en breve.', 'fq3': '¿Cómo solicito información o formación?'},
    'fr': {'k36_num': "Demande d'information", 'k36_num_pre': "Demande d'information : {n}", 'k3t': "Demande d'information", 'k3m': 'Information · devis', 'tab4': 'Demander des informations', 'rq_t1': "Demande d'information",
           's_ok': "Votre demande d'information a bien été reçue ({r}). Nous vous répondrons rapidement par e-mail.", 'fq3': 'Comment demander des informations ou une formation ?'},
    'it': {'k36_num': 'Richiesta di informazioni', 'k36_num_pre': 'Richiesta di informazioni: {n}', 'k3t': 'Richiesta di informazioni', 'k3m': 'Informazioni · preventivo', 'tab4': 'Richiedi informazioni', 'rq_t1': 'Richiesta di informazioni',
           's_ok': 'Richiesta di informazioni ricevuta ({r}). Ti risponderemo via email a breve.', 'fq3': 'Come si richiedono informazioni o formazione?'},
    'ru': {'k36_num': 'Запрос информации', 'k36_num_pre': 'Запрос информации: {n}', 'k3t': 'Запрос информации', 'k3m': 'Информация · предложение', 'tab4': 'Запросить информацию', 'rq_t1': 'Запрос информации',
           's_ok': 'Запрос информации получен ({r}). Мы скоро ответим по электронной почте.', 'fq3': 'Как запросить информацию или обучение?'},
    'ar': {'k36_num': 'طلب معلومات', 'k36_num_pre': 'طلب معلومات: {n}', 'k3t': 'طلب معلومات', 'k3m': 'معلومات · عرض سعر', 'tab4': 'طلب معلومات', 'rq_t1': 'طلب معلومات',
           's_ok': 'تم استلام طلب المعلومات ({r}). سنرد عبر البريد الإلكتروني قريبًا.', 'fq3': 'كيف أطلب معلومات أو تدريبًا؟'},
}
# SSS yanıtında form adı (diğer dillerde yalnız form adı değişir)
_FQA3 = {'en': ['“Sample request”', '“Information request”'], 'es': ['«Solicitud de muestra»', '«Solicitud de información»'],
         'fr': ["« Demande d'échantillon »", "« Demande d'information »"], 'it': ['“Richiesta campioni”', '“Richiesta di informazioni”'],
         'ru': ['«Запрос образца»', '«Запрос информации»'], 'ar': ['«طلب عينة»', '«طلب معلومات»']}
_JS42_3 = ('/* Revize 42 madde 3: talep adı "Bilgi talebi" (7 dil) */\n'
           'for(const [l,o] of Object.entries(' + _json42.dumps(_T42_3, ensure_ascii=False) + '))Object.assign(T[l]=T[l]||{},o);\n'
           'for(const [l,r] of Object.entries(' + _json42.dumps(_FQA3, ensure_ascii=False) + '))if(T[l]&&typeof T[l].fq_a3==="string")T[l].fq_a3=T[l].fq_a3.split(r[0]).join(r[1]);\n')


def _m3(h):
    h = _r42('const IF=window.IF=', _JS42_3 + 'const IF=window.IF=', h)
    h = _r42("IF_SEND({tur:'numune',", "IF_SEND({tur:'bilgi',", h)
    h = _r42("(T0.k36_num_pre||'Numune / bilgi talebi: {n}')", "(T0.k36_num_pre||'Bilgi talebi: {n}')", h)
    # KVKK metni
    h = _r42('<b>Talep formları</b> (numune, belge, fiyat teklifi, bilgi)', '<b>Talep formları</b> (bilgi, belge, fiyat teklifi)', h)
    h = _r42('<td>Numune, belge, teklif ve bilgi taleplerinizi yanıtlamak', '<td>Bilgi, belge ve teklif taleplerinizi yanıtlamak', h)
    # kaynakta kalan eski (ezilen) metinler ve açıklama satırları: kelime sitenin hiçbir dosyasında kalmasın
    for a, b in [('Numune / bilgi talebi', 'Bilgi talebi'), ('numune / bilgi talebi', 'bilgi talebi'), ('Numune ve teklif talebi', 'Bilgi ve teklif talebi'),
                 ('Numune · teklif', 'Bilgi · teklif'), ("rq_t1:'Numune'", "rq_t1:'Bilgi talebi'"), ('Numune ve eğitim', 'Bilgi ve eğitim'),
                 ('Numune talebiniz', 'Bilgi talebiniz'), ('Numune talebi', 'Bilgi talebi'), ('numune talebi', 'bilgi talebi'),
                 ('numune talepleri', 'bilgi talepleri'), ('numune formu', 'bilgi talebi formu'), ('Numune formu', 'Bilgi talebi formu')]:
        h = h.replace(a, b)
    k = _re42.search(r'(?i)numune', h)
    if k:
        raise SystemExit('REVİZE 42 madde 3: "numune" kaldı: ' + h[max(0, k.start() - 60):k.end() + 60])
    return h


def _m4(h):
    # 4.1 eksozom paragrafı: lipit zar → lipit membran
    h = _r42('çift katmanlı lipit zarla', 'çift katmanlı lipit membranla', h)
    h = _r42('lipit zarlı bir kesecik', 'lipit membranlı bir kesecik', h)
    # 4.5 "Sağlık çalışanı/çalışanları" → "Sağlık profesyoneli/profesyonelleri" (TR, tüm site)
    ek = {'ı': 'i', 'ları': 'leri', 'larına': 'lerine', 'larının': 'lerinin', 'larını': 'lerini', 'lar': 'ler'}
    h, n = _re42.subn(r'([Ss])ağlık ([Çç])alışan(larına|larının|larını|ları|lar|ı)\b',
                      lambda m: m.group(1) + 'ağlık ' + ('P' if m.group(2) == 'Ç' else 'p') + 'rofesyonel' + ek[m.group(3)], h)
    if n < 10:
        raise SystemExit('REVİZE 42 madde 4.5: %d' % n)
    h = _r42("'SAĞLIK ÇALIŞANLARI İÇİN'", "'SAĞLIK PROFESYONELLERİ İÇİN'", h)
    if _re42.search(r'(?i)sağlık çalışan', h):
        _k=_re42.search(r'(?i)sağlık çalışan', h); raise SystemExit('REVİZE 42 madde 4.5: kaldı: '+repr(h[_k.start()-30:_k.end()+30]))
    # grup sayısı (eski metin)
    h = _r42('"hc2b": "On ürün grubunda', '"hc2b": "Sekiz ürün grubunda', h)
    # 4.9 sayaçlar: 35+ iş ortağı, 200+ kongre ve etkinlik, ürün sayısı ürün listesinden (otomatik)
    h = _r42("{yil:'15',alan:'20+',urun:'38',ortak:'34+',kongre:'196+'},(window.IF_CMS&&IF_CMS.rakam)||{})",
             "{yil:'15',alan:'20+',ortak:'35+',kongre:'200+'},(window.IF_CMS&&IF_CMS.rakam)||{},{urun:String(((window.IFD||{}).PRODS||[]).length||38)})", h, 2)
    h = _r42('<b data-n="34" data-suf="+" data-rk="ortak">34+</b>', '<b data-n="35" data-suf="+" data-rk="ortak">35+</b>', h)
    h = _r42('<b data-n="196" data-suf="+" data-rk="kongre">196+</b>', '<b data-n="200" data-suf="+" data-rk="kongre">200+</b>', h)
    h = _r42('data-rk=\\"ortak\\">34+', 'data-rk=\\"ortak\\">35+', h, 2)
    # 4.12 İletişim sayfası başlık görseli: Regenyal fotoğrafı yerine temsili laboratuvar görseli
    h = _r42("iletisim:['genis/regenyal-laboratuvar.webp',", "iletisim:['genis/lab-eldiven.webp',", h)
    # 4.10 premium kitlerin rozeti: ★ Premium
    h = _css42(h, '\n/* Revize 42 madde 4.10: premium rozeti yıldızlı */\nhtml body .uc-bd.pr::before{content:"★";margin-inline-end:.35em;font-style:normal}\n')
    return h


def revize42(h):
    h = _m2(h)
    h = _m3(h)
    h = _m4(h)
    return h
