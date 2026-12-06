# -*- coding: utf-8 -*-
"""Revize 24 (06.12.2026): İletişim sayfasına Medya Merkezi bloğu — docs/revize-24-iletisim-medya.md
#vIletisim sonunda (#yan-etki'den sonra) 3 kart: Basında Biz, Haberler, Videolar. Her kart Güncel sayfasındaki
ilgili listenin en son öğesini (ilk <article>: img, h3, time, a) gösterir; liste boşsa yer tutucu.
Menü, Güncel sayfası ve formlar değişmez. Birebir eşleşme; eşleşmezse durur."""


def _r24(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('REVİZE 24: eşleşme %d (beklenen %d): %s' % (c, n, a[:90]))
    return h.replace(a, b)


_IC = {
    'bs': '<path d="M5 7h26v26H9a4 4 0 0 1-4-4z"/><path d="M31 15h4v14a4 4 0 0 1-4 4"/><path d="M10 13h16M10 19h7M10 25h7M21 19h5v6h-5z"/>',
    'hb': '<path d="M8 16v8h5l12 7V9L13 16z"/><path d="M13 24l2 8h4l-2-8"/><path d="M30 15a6 6 0 0 1 0 10"/>',
    'vd': '<circle cx="20" cy="20" r="14"/><path d="M17 14v12l10-6z"/>',
}
_CARDS = [('bs', 'basinda-biz', 'nv_bas', 'k24_more'), ('hb', 'haberler', 'nv_hab', 'k24_more'), ('vd', 'videolar', 'nv_vid', 'k24_watch')]


def _card(k, sec, lab, more):
    return ('<a class="k24-c" href="guncel.html#%s" data-k24="%s">'
            '<span class="k24-im"><svg class="k24-ic" viewBox="0 0 40 40" aria-hidden="true">%s</svg></span>'
            '<span class="k24-b"><small class="k24-lab" data-t="%s"></small><b class="k24-t" data-t="%s"></b>'
            '<time class="k24-d"></time><span class="k24-p" data-t="k24_%s_p"></span>'
            '<span class="k24-m"><span data-t="%s"></span> →</span></span></a>') % (sec, sec, _IC[k], lab, lab, k, more)


_BLOCK = ('<section class="k24-mm" id="medya-merkezi" aria-labelledby="k24H"><div class="k24-in">'
          '<div class="k24-h" data-rv="rise"><div><p class="eyebrow" data-t="k24_ey"></p><h2 id="k24H" data-t="k24_h"></h2></div>'
          '<a class="k24-all" href="guncel.html"><span data-t="k24_all"></span> →</a></div>'
          '<div class="k24-g">' + ''.join(_card(*c) for c in _CARDS) + '</div></div></section>')

_JS = r"""
/* ===== Revize 24 · Medya Merkezi: Güncel listelerinin en son öğesi (ilk article) ya da yer tutucu ===== */
window.k24Fill=function(){document.querySelectorAll('#medya-merkezi .k24-c').forEach(c=>{
 const s=document.getElementById(c.dataset.k24),a=s&&s.querySelector('article');
 const t=c.querySelector('.k24-t'),d=c.querySelector('.k24-d'),p=c.querySelector('.k24-p'),im=c.querySelector('.k24-im');
 if(!c.dataset.h0)c.dataset.h0=c.getAttribute('href');
 const old=im.querySelector('img');if(old)old.remove();
 if(!a){c.href=c.dataset.h0;c.classList.remove('k24-on');d.textContent='';d.removeAttribute('datetime');return;}
 const h=a.querySelector('h3,h2'),tm=a.querySelector('time'),g=a.querySelector('img'),l=a.querySelector('a[href]');
 c.classList.add('k24-on');if(h)t.textContent=h.textContent.trim();
 d.textContent=tm?tm.textContent.trim():'';if(tm&&tm.getAttribute('datetime'))d.setAttribute('datetime',tm.getAttribute('datetime'));
 if(g){const i=document.createElement('img');i.src=g.currentSrc||g.src;i.alt='';i.loading='lazy';im.appendChild(i);}
 if(l)c.href=l.getAttribute('href');
});};
document.addEventListener('DOMContentLoaded',()=>{k24Fill();setTimeout(k24Fill,600);});
"""

_CSS = r"""
/* ===== Revize 24 · İletişim · Medya Merkezi ===== */
#vIletisim .k24-mm{background:var(--k-z);border-top:1px solid rgba(16,22,46,.06);padding:clamp(96px,8vw,112px) 0;margin-top:clamp(56px,6vw,96px)}
.k24-in{max-width:var(--cw);margin:0 auto;padding:0 clamp(16px,3vw,24px);box-sizing:border-box}
.k24-h{display:flex;align-items:flex-end;justify-content:space-between;gap:24px;margin-bottom:clamp(28px,3vw,44px);text-align:left}
.k24-h .eyebrow{margin:0 0 10px}
.k24-h h2{margin:0;font-size:clamp(28px,3.2vw,42px);line-height:1.12;color:var(--k-tx);letter-spacing:-.01em}
.k24-h h2 em{font-style:normal;color:var(--k-a)}
.k24-all{flex:none;font-weight:600;color:var(--k-a);text-decoration:none;white-space:nowrap}
.k24-all:hover{color:var(--k-ah);text-decoration:underline}
.k24-g{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(16px,2vw,28px)}
.k24-c{display:flex;flex-direction:column;background:#fff;border-radius:24px;overflow:hidden;text-decoration:none;color:var(--k-tx);border:1px solid rgba(16,22,46,.06);box-shadow:0 10px 30px -18px rgba(14,42,74,.28);transition:transform .25s ease,box-shadow .25s ease}
.k24-c:hover,.k24-c:focus-visible{transform:translateY(-4px);box-shadow:0 18px 40px -20px rgba(14,42,74,.38)}
.k24-im{position:relative;display:grid;place-items:center;aspect-ratio:16/10;background:var(--k-ice);overflow:hidden;pointer-events:none}
.k24-im img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.k24-ic{width:64px;height:64px;fill:none;stroke:var(--k-a);stroke-width:1.2;stroke-linecap:round;stroke-linejoin:round;opacity:.7}
.k24-c.k24-on .k24-ic{display:none}
.k24-b{display:flex;flex-direction:column;gap:8px;padding:22px 24px 24px;flex:1}
.k24-lab{font-size:12px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--k-t2)}
.k24-t{font-size:20px;line-height:1.3;font-weight:700}
.k24-d{font-size:14px;color:var(--k-tx2)}
.k24-d:empty{display:none}
.k24-p{font-size:15px;line-height:1.55;color:var(--k-tx2)}
.k24-c.k24-on .k24-p{display:none}
.k24-m{margin-top:auto;padding-top:8px;font-weight:600;color:var(--k-a)}
@media (max-width:1023px){.k24-g{grid-template-columns:repeat(2,minmax(0,1fr))}.k24-g .k24-c:last-child{grid-column:1/-1}.k24-g .k24-c:last-child .k24-im{aspect-ratio:16/7}}
@media (max-width:640px){.k24-h{flex-direction:column;align-items:flex-start;gap:14px}.k24-g{grid-template-columns:1fr}.k24-g .k24-c:last-child .k24-im{aspect-ratio:16/10}}
@media (prefers-reduced-motion:reduce){.k24-c{transition:none}.k24-c:hover{transform:none}}
"""


def revize24(h):
    i = h.index('id="yan-etki"')
    end = '</section></section>\n    </div>'
    j = h.index(end, i)
    if j - i > 3000 or h.rindex('id="vIletisim"', 0, i) < 0:
        raise SystemExit('REVİZE 24: #yan-etki sonu bulunamadı')
    j += len('</section></section>')
    h = h[:j] + '\n    ' + _BLOCK + h[j:]
    h = _r24('/* Revize 3 · görsel odak noktası:', _JS + '/* Revize 3 · görsel odak noktası:', h)
    k = h.rindex('</style>')
    h = h[:k] + _CSS + h[k:]
    return h
