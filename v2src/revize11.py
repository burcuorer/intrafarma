# Revize 11 (03.12.2026): Klinik Alanlar kart ızgarası daha küçük, kart hareketleri daha hızlı;
# ana sayfada Global İş Birliklerimiz şeridi rakamların altından Danışma Kurulu bölümünün altına taşındı.
# transform.py'nin sonunda revize10'dan sonra uygulanır.

_R11_CSS = r'''
/* ===================== Revize 11: daha küçük branş kartları, daha hızlı hareket ===================== */
@media (min-width:901px){
 html body .ua .ua-g,html body .uz-g{gap:14px!important}
 html body .ua .ua-c,html body .uz-g .ua-c{aspect-ratio:1/.96!important}
 html body .ua-c>img{object-position:var(--fp,50% 32%)!important}
}
html body .ua-c,html body .ua-c[data-rv],html body .ua-c[data-rv].in{transition:transform .45s cubic-bezier(.2,.7,.2,1),box-shadow .35s ease,opacity .45s ease,filter .45s ease!important;transition-delay:calc(var(--i,0)*45ms)!important}
html body .ua-c:hover{transition-delay:0s!important}
html body .ua-c>img{transition:transform .6s cubic-bezier(.2,.7,.2,1)!important}
html body .ua-c i,html body .ua-c .ua-i{transition:background .25s,color .25s!important}
@media (prefers-reduced-motion:reduce){html body .ua-c,html body .ua-c>img{transition:none!important}}
/* iş birlikleri şeridi artık kurul bölümünün sonunda */
/* kurul bölümü masaüstünde iki sütunlu ızgara: kayan logo şeridi tam genişlikte, sütunu genişletmesin */
html body #kurul-ozet{grid-template-columns:minmax(0,1fr) auto}
html body #kurul-ozet>.st-pt{grid-column:1/-1;min-width:0;overflow:hidden}
html body #kurul-ozet>.st-pt{margin-top:clamp(40px,5vw,64px)!important;padding-top:clamp(28px,3vw,40px)!important;border-top:1px solid rgba(16,22,46,.08)}
'''


_PT = """      <div class="pt st-pt"><div class="pt-head"><p class="eyebrow" data-t="pt_ey"></p><h2 id="ptH" data-t="pt_h"></h2></div>
      <div class="pt-row" id="ptRow"><div class="pt-track" id="ptTrack"></div></div>
    </div>
"""
_KR_END = """<a class="hc-m kr-cta" href="bilim.html#kurul"><span data-t="kr_cta"></span><svg viewBox="0 0 16 16" aria-hidden="true"><path d="m6 3 5 5-5 5"/></svg></a></section>"""


def revize11(h):
    # Global İş Birliklerimiz: rakamlar bölümünden çıkar, Danışma Kurulu bölümünün sonuna koy (id'ler ve JS aynı kalır)
    for x in (_PT, _KR_END):
        if h.count(x) != 1:
            raise SystemExit('REVİZE 11 EŞLEŞMEDİ: ' + x[:80])
    h = h.replace(_PT, '')
    h = h.replace(_KR_END, _KR_END[:-len('</section>')] + '\n' + _PT + '    </section>')
    if h.count('</style>') != 1:
        raise SystemExit('REVİZE 11: stil bloğu sayısı')
    return h.replace('</style>', _R11_CSS + '</style>')
