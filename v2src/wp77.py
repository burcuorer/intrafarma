# -*- coding: utf-8 -*-
"""WordPress teması 0.7.0 (KOMUT-77) — ön yüz kancaları.
Panelden gelen listeler (window.IF_CMS) varsa siteyi onlarla kurar; yoksa (GitHub Pages) hiçbir şey değişmez.
- IF_CMS.lists.etkinlik / duyuru / video → Medya Merkezi kartları ("yakında" kartının yerine)
- IF_CMS.lists.sss_bilim / sss_kurumsal → soru-cevap listeleri (boşsa bölüm gizlenir)
- IF_CMS.slayt → açılış slaytlarının sırası ve görünürlüğü (videolar ve metin blokları birlikte)
- IF_CMS.alanGizli → gizli klinik alanların bağlantıları hiçbir yerde görünmez
- IF_CMS.blk / IF_CMS.pd → ürün metin bloklarında "gizle / yalnız Pro" ve Pro açıklaması
- window.IF_HEKIM_ANA → ana sayfada gösterilecek hekimler (en fazla 4, sırayla)
- iş ortağının logosu yoksa adı yazı olarak görünür
0.7.1: panelde yüklenen ürün görseli, karşıdan / kutu içi görseli ve 3D model (ürün.on3d, ic3d, model3d, gz3); hekim web sitesi;
  tek kayıtlı Medya Merkezi kartı geniş; İletişim sayfasındaki Medya Merkezi kartı son kayıttan dolar; panel videolarının başlığı 7 dilde.
Metinler data-t anahtarlarıyla basılır; dil değişince sitenin kendi çeviri döngüsü günceller."""
import re as _re77


def _r77(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('WP77: eşleşme %d (beklenen %d): %s' % (c, n, a[:100]))
    return h.replace(a, b)


CSS77 = r"""
/* WP 0.7.0: panel listelerinden gelen kartlar (Medya Merkezi) */
.l77-g{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:18px;margin-top:8px}
.l77-c{display:flex;flex-direction:column;background:#fff;border:1px solid rgba(18,54,95,.1);border-radius:20px;overflow:hidden;color:var(--k-tx,#12365f);text-decoration:none}
.l77-c img{display:block;width:100%;aspect-ratio:16/9;object-fit:cover;background:#eef3f8}
.l77-b{display:flex;flex-direction:column;gap:6px;padding:16px 18px 18px}
.l77-m{font:600 12px/1.3 var(--f-m,monospace);letter-spacing:.04em;text-transform:uppercase;color:var(--k-t2,#217380)}
.l77-c h3{margin:0;font:700 17px/1.3 var(--f-b);color:var(--deep,#12365f)}
.l77-c p{margin:0;font:400 14px/1.5 var(--f-b);color:var(--k-tx2,#5b6b7a)}
.l77-go{margin-top:auto;padding-top:6px;font:600 14px/1.2 var(--f-b);color:var(--k-d,#1c4f8a)}
.l77-v{position:relative;display:grid;place-items:center;aspect-ratio:16/9;background:linear-gradient(145deg,var(--k-tx,#12365f),var(--k-d,#1c4f8a))}
.l77-v i{width:56px;height:56px;border-radius:50%;background:rgba(255,255,255,.92);display:grid;place-items:center}
/* ürün sayfası "Bilgi talebi": ok dairesi gizli olduğu için iç boşluk iki yanda eşit */
html body .k36-cta .k36-num{padding-inline:20px}
.l77-a{display:contents}
.l77-g>.l77-a:only-child{display:block;grid-column:1/-1;max-width:860px}
@media (min-width:761px){.l77-g>.l77-a:only-child>.l77-c:has(img,.l77-v){display:grid;grid-template-columns:minmax(0,46%) 1fr;align-items:stretch}.l77-g>.l77-a:only-child>.l77-c>img{height:100%;min-height:220px}.l77-g>.l77-a:only-child .l77-b{padding:26px 28px;justify-content:center}.l77-g>.l77-a:only-child .l77-go{margin-top:0}}
.l77-v i::after{content:"";border-style:solid;border-width:9px 0 9px 15px;border-color:transparent transparent transparent var(--k-d,#1c4f8a);margin-left:4px}
html[dir=rtl] .l77-go{direction:rtl}
/* logosu olmayan iş ortağı: adı yazı olarak */
.pt-l.pt-tx{display:inline-flex;align-items:center;justify-content:center;padding:0 18px;font:700 16px/1.2 var(--f-b);color:var(--k-tx2,#5b6b7a);white-space:nowrap}
"""

JS77 = r"""
/* ===== WP 0.7.0: panel listeleri (window.IF_CMS yoksa hiçbir şey yapmaz) ===== */
/* Revize 91: panel yokken Medya Merkezi › Kongre ve Etkinlikler window.IF_ETKINLIK'ten çizilir */
(function(){const C=window.IF_CMS||(window.IF_ETKINLIK?{lists:{etkinlik:IF_ETKINLIK}}:null);if(!C)return;const L=C.lists||{},B=window.IF_BASE||'';
 const E=s=>String(s==null?'':s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
 const U=u=>{u=String(u||'');return /^(https?:)?\/\//.test(u)||u.charAt(0)==='/'?u:(u?B+u:'');};
 const T=k=>k?'<span data-t="'+E(k)+'"></span>':'';
 /* Medya Merkezi: etkinlik, duyuru, video */
 const card=(x,kind)=>{const href=kind==='video'&&x.yt?'https://www.youtube.com/watch?v='+encodeURIComponent(x.yt):U(x.link);
  const top=kind==='video'?'<div class="l77-v"><i aria-hidden="true"></i></div>':(x.img?'<img src="'+E(U(x.img))+'" alt="" loading="lazy" decoding="async">':'');
  const meta=[x.tarih?'<time>'+E(x.tarih)+'</time>':'',x.yer?T(x.yer):''].filter(Boolean).join(' · ');
  return '<article class="l77-a"><'+(href?'a href="'+E(href)+'"'+(/^https?:/.test(href)?' target="_blank" rel="noopener"':''):'div')+' class="l77-c">'+top+'<div class="l77-b">'+(meta?'<span class="l77-m">'+meta+'</span>':'')
   +(x.baslik?'<h3>'+T(x.baslik)+'</h3>':'')+(x.metin?'<p>'+T(x.metin)+'</p>':'')+(href?'<span class="l77-go">→</span>':'')+'</div></'+(href?'a':'div')+'></article>';};
 [['etkinlik','etkinlikler'],['duyuru','duyurular'],['video','videolar']].forEach(([k,id])=>{const A=L[k];if(!Array.isArray(A)||!A.length)return;
  const s=document.getElementById(id);if(!s)return;const pc=s.querySelector('.pend-card');const g=document.createElement('div');g.className='l77-g';g.innerHTML=A.map(x=>card(x,k)).join('');
  if(pc)pc.replaceWith(g);else s.appendChild(g);});
 /* soru-cevap */
 const fq=(A,sel,item)=>{if(!Array.isArray(A))return;const box=document.querySelector(sel);if(!box)return;
  if(!A.length){const sec=box.closest('section');if(sec)sec.hidden=true;return;}box.innerHTML=A.map(item).join('');};
 fq(L.sss_bilim,'#sss .fq-l',x=>'<details><summary data-t="'+E(x.soru)+'"></summary><p data-t="'+E(x.cevap)+'"></p></details>');
 fq(L.sss_kurumsal,'#sss-kurumsal .k12-sss-l',(x,i)=>'<details class="k12-q" name="k12sss"'+(i?'':' open')+'><summary><b data-t="'+E(x.soru)+'"></b><span class="k12-qi" aria-hidden="true"></span></summary><p data-t="'+E(x.cevap)+'"></p></details>');
 /* açılış slaytları: sıra ve görünürlük (videolar ve metinler birlikte taşınır) */
 const vh=document.getElementById('vh');
 if(vh&&Array.isArray(C.slayt)&&C.slayt.length){const M=vh.querySelector('.vh-media'),V=[...vh.querySelectorAll('.vh-media>.vh-v')],K=[...vh.querySelectorAll('.vh-copy[data-s]')],ord=C.slayt.map(Number).filter(i=>V[i]&&K[i]);
  if(ord.length){const cap=vh.querySelector('.vh-cap');V.forEach(v=>v.remove());K.forEach(c=>c.remove());
   ord.forEach((o,n)=>{const v=V[o],c=K[o];v.classList.toggle('on',n===0);M.appendChild(v);c.dataset.s=n;if(n===0){c.removeAttribute('aria-hidden');c.querySelectorAll('[tabindex="-1"]').forEach(a=>a.removeAttribute('tabindex'));}else{c.setAttribute('aria-hidden','true');c.querySelectorAll('a,button').forEach(a=>a.tabIndex=-1);}
    vh.insertBefore(c,cap);});vh.dataset.s=0;const nm=document.getElementById('vhNum');if(nm)nm.textContent='01 / '+String(ord.length).padStart(2,'0');}}
 /* gizli klinik alanlar: bağlantıları hiçbir yerde görünmez */
 if(Array.isArray(C.alanGizli)&&C.alanGizli.length){const st=document.createElement('style');
  st.textContent=C.alanGizli.map(s=>String(s).replace(/[^a-z0-9-]/g,'')).filter(Boolean).map(s=>'html body a[href*="alan='+s+'"]:not(#l77a):not(#l77b),html body [data-alan="'+s+'"]:not(#l77a):not(#l77b)').join(',')+'{display:none!important}';document.head.appendChild(st);}
 /* ürün metin blokları: gizle / yalnız Pro; Pro açıklaması */
 const BL=C.blk||{},PD=C.pd||{},KEYS={slg:['slg'],d:['d'],rows:['rows','tags'],ca:['ca','cal'],rz:['rz'],ek:['par','svf','sys','not','box']};
 const cut=(x,b,pro)=>{if(!x||!b)return x;const y=Object.assign({},x);Object.keys(b).forEach(k=>{const v=b[k];if(v==='gizli'||(v==='pro'&&!pro))(KEYS[k]||[k]).forEach(f=>delete y[f]);});return y;};
 const wrap=(fn,pro)=>{const o=window[fn];if(typeof o!=='function')return;window[fn]=function(p){const U5=window.UD51||{},n=p&&p.n,x=n&&U5[n],b=n&&BL[n];
  if(x&&b)U5[n]=cut(x,b,pro);try{o.apply(this,arguments);}finally{if(x&&b)U5[n]=x;}
  if(pro&&n&&PD[n]){const z=document.getElementById('zoom');if(z){z.querySelectorAll('.l77-pd').forEach(e=>e.remove());const at=z.querySelector('.k51-pro')||z.querySelector('.z-lede');
   if(at){const d=document.createElement('p');d.className='k51-pd l77-pd';d.dataset.t=PD[n];d.textContent=window.IF&&IF.tr?IF.tr(PD[n]):'';at.after(d);}}}};};
 wrap('k51Det',false);wrap('k51Pro',true);
})();
"""


def wp77(h):
    # ana sayfa hekimleri: panelde "ana sayfada göster" işaretlenenler (window.IF_HEKIM_ANA, sıra korunur)
    h = _r77("const K49=IF_HEKIM.length?Math.max(1,Math.min(N,IF_HEKIM.length)):Math.max(N,1);",
             "const HA=Array.isArray(window.IF_HEKIM_ANA)?IF_HEKIM_ANA.filter(i=>IF_HEKIM[i]):null,HL=HA?HA.length:IF_HEKIM.length;const K49=HL?Math.max(1,Math.min(N,HL)):Math.max(N,1);", h)
    h = _r77("return j<IF_HEKIM.length?k36Dr(j,'ana',tr,esc2):", "return j<HL?k36Dr(HA?HA[j]:j,'ana',tr,esc2):", h)
    # iş ortağı logosu yoksa adı yazı olarak
    h = _r77("if(copy){a.setAttribute('aria-hidden','true');if(u)a.tabIndex=-1;}\n const im=new Image();",
             "if(copy){a.setAttribute('aria-hidden','true');if(u)a.tabIndex=-1;}\n if(!f){a.classList.add('pt-tx');a.textContent=n;track.appendChild(a);return;}\n const im=new Image();", h)
    # hekim fotoğrafı: panelden gelen tam adres de olabilir; fotoğrafı olmayan hekimde boş görsel çizilmez
    h = _r77("im='<img src=\"'+esc(B+H.img)+'\"", "im=!H.img?'':'<img src=\"'+esc(/^(https?:)?\\/\\/|^\\//.test(H.img)?H.img:B+H.img)+'\"", h)
    # ürün görselleri: panelde görsel seçilmemiş üründe paketteki görsel (window.IF_IMG); GitHub'da davranış aynı
    h = _r77("if(!window.IF_CMS&&window.IF_IMG&&window.IFU)PRODS.forEach(", "if(window.IF_IMG&&window.IFU)PRODS.forEach(", h)
    # belgeler: panel listesi (window.IF_DOCS = [ad, tür, dosya, başlık anahtarı]) + ürünlere eklenen belgeler
    h = _r77("function docTitle(d){if(d.length>2)return d[0];", "function docTitle(d){if(d[3])return IF.tr(d[3]);if(d.length>2&&d[3]===undefined)return d[0];", h)
    h = _r77("function renderDocs(){if(window.IF_DOCS&&IF_DOCS.length)DOCS=IF_DOCS;", "function renderDocs(){if(window.IF_DOCS&&(IF_DOCS.length||window.IF_CMS))DOCS=IF_DOCS;", h)
    h = _r77("d.url||'']);}));window.IF_DOCS=D;}", "d.url||'']);}));window.IF_DOCS=(window.IF_DOCS||[]).concat(D);}", h)
    # 0.7.1 · ürün: panelde yüklenen görsel paketteki görselin önüne geçer; karşıdan, kutu içi ve 3D model panelden
    h = _r77("model3d:p.model3d||'',videolar:", "model3d:p.model3d||'',own:!!(p.img&&!p.kutu3d),on3d:p.on3d||'',ic3d:p.ic3d||'',gz3:Array.isArray(p.gz3)?p.gz3:[],videolar:", h)
    h = _r77("sl=window.IFU&&IFU.slug?IFU.slug(p.n):'',k3=p.kutu3d||", "sl=window.IFU&&IFU.slug?IFU.slug(p.n):'';if(p.own){window.IF29&&IF29.mark(img,p,sl);return;}const k3=p.kutu3d||", h)
    h = _r77("const on=ON.includes(sl)?", "const G3=(p&&p.gz3)||[],on=G3.includes('on')?'':p&&p.on3d?p.on3d:ON.includes(sl)?", h)
    h = _r77("glb=(p&&p.model3d)||(GLB.includes(sl)?", "glb=G3.includes('glb')?'':(p&&p.model3d)||(GLB.includes(sl)?", h)
    h = _r77("  if(!on&&!glb)return;\n", "", h)
    m = _re77.search(r"  const ic=\[[^\]]*\]\.includes\(sl\)\?", h)
    if not m:
        raise SystemExit('WP77: kutu içeriği')
    h = h[:m.start()] + m.group(0).replace("const ic=", "const ic=G3.includes('ic')?'':p&&p.ic3d?p.ic3d:") + h[m.end():]
    h = _r77("  let cur=0;const show=k=>{cur=k;fr.forEach((f,j)=>f.hidden=j!==k);", "  if(fr.length<2&&!glb)return;\n  let cur=0;const show=k=>{cur=k;fr.forEach((f,j)=>f.hidden=j!==k);", h)
    h = _r77("i3.src=ic;", "i3.src=ic;i3.dataset.ic='1';", h)
    h = _r77("f.src.includes('/icerik/')?t.ic:t.on", "f.dataset.ic?t.ic:t.on", h)
    # panelde kayıtlı uygulama videosu: başlık değiştirilmemişse sitenin 7 dilli başlığı; panelde silinen video geri gelmez
    h = _r77("  if(L.some(o=>o&&o.youtube===id))return;", "  const Q=L.find(o=>o&&o.youtube===id);if(Q){if(window.IF_CMS&&window.IF&&(!Q.baslik||(IF.T&&IF.T.tr&&Q.baslik===IF.T.tr[k])))Object.defineProperty(Q,'baslik',{configurable:true,get(){const t=IF.tr(k);return t&&t!==k?t:'';}});return;}if(window.IF_CMS)return;", h)
    # sayfa bağlantıları: WordPress'te sayfa adresi (IF_BASE medya paketini gösterir)
    h = _r77("location.replace((window.IF_BASE||'')+'guncel.html');", "location.replace((window.IF_URLS&&IF_URLS.guncel)||'guncel.html');", h)
    h = _r77("esc2((window.IF_BASE||'')+'iletisim.html?urun='+encodeURIComponent(p.n)+'#form')", "esc2((U=>U+(U.includes('?')?'&':'?'))((window.IF_URLS&&IF_URLS.iletisim)||'iletisim.html')+'urun='+encodeURIComponent(p.n)+'#form')", h)
    # WordPress'te IF_BASE medya paketini, IF_TEMA tema klasörünü gösterir; assets/ temadadır
    h = _r77("(MG_IMG[k]?B()+(/^assets\\//.test(MG_IMG[k])?'':'media/')+MG_IMG[k]:'')", "(MG_IMG[k]?(/^assets\\//.test(MG_IMG[k])?(window.IF_TEMA||B()):B()+'media/')+MG_IMG[k]:'')", h, 2)
    h = _r77("s.src=B()+'assets/vendor/model-viewer/", "s.src=(window.IF_TEMA||B())+'assets/vendor/model-viewer/", h)
    # panelde ürünün adı değişirse (n0 = ilk adı) hazır metinleri, görselleri ve adresi yerinde kalır; adres eşlemesi IF_SLA ile PHP'den gelir
    h = _r77("C.prods.forEach(p=>{if(p&&p.n)PRODS.push({n:String(p.n),", "Object.assign(window.SLA51=window.SLA51||{},window.IF_SLA||{});C.prods.forEach(p=>{if(p&&p.n&&p.n0&&p.n0!==p.n&&window.UD51&&UD51[p.n0]&&!UD51[p.n])UD51[p.n]=UD51[p.n0];if(p&&p.n)PRODS.push({n:String(p.n),n0:p.n0||'',", h)
    h = _r77("Object.assign({},UD36[p.n]||{},", "Object.assign({},UD36[p.n]||UD36[p.n0]||{},", h)
    k = h.index('const IF=window.IF=')
    h = h[:k] + JS77 + h[k:]
    i = h.rindex('</style>')
    return h[:i] + CSS77 + h[i:]
