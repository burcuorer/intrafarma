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
    h = _m1(h)
    return h


# ---------------------------------------------------------------------------
# Madde 1 — ana sayfa hücre animasyonu (storyboard: 5 kare)
# ---------------------------------------------------------------------------
_T42_1_TR = {
    'k42_play': 'Keşif oynuyor', 'k42_again': 'Baştan izle',
    'k42_e1': 'Salgılanma', 'k42_h1': 'Her mesaj bir hücrede başlar.',
    'k42_e2': 'Eksozom', 'k42_h2': 'Bir kesecikten çok daha fazlası.',
    'k42_e3': 'Transfer', 'k42_h3': 'Mesaj iletilir. İletişim başlar.',
    'k42_rna': 'mRNA / RNA', 'k42_exm': 'Eksozom (zarda)',
    'k42_src': 'Kaynak hücre', 'k42_rcv': 'Alıcı hücre',
    'k42_nuc': 'Çekirdek', 'k42_mito': 'Mitokondri', 'k42_er': 'Endoplazmik Retikulum', 'k42_golgi': 'Golgi',
}
# metinler: yeni anahtarlar 7 dilde TR (çeviri en son). Organel adlarının mevcut çevirileri varsa onlar kullanılır.
# paragraf (c_lede, telefonda c_lede_t): yalnız ilk iki cümle kalır, "Hücreye tıklayın…" cümlesi kalkar (her dilde).
_JS42_1T = ('for(const [l,o] of Object.entries({' + ','.join('"%s":%s' % (l, _json42.dumps(_T42_1_TR, ensure_ascii=False)) for l in L42) + '}))Object.assign(T[l]=T[l]||{},o);\n'
            "for(const l in T){const o=T[l];if(!o||typeof o!=='object')continue;"
            "if(l!=='tr'){[['k42_nuc','o_nuc'],['k42_mito','o_mito'],['k42_er','o_er'],['k42_golgi','o_golgi']].forEach(([a,b])=>{if(o[b])o[a]=o[b];});}"
            "if(typeof o.c_lede==='string'){const s=o.c_lede.match(/[^.!?。]+[.!?。]+/g);if(s&&s.length>2)o.c_lede=s.slice(0,2).join('').trim();o.c_lede_t=o.c_lede;}}\n")

# hücre modülü: hikâye denetçisi (IF.c3 satırından hemen sonra)
_MOD42 = r'''
/* ===== Revize 42 · madde 1: hücre hikâyesi (≈15 sn) — salgılanma → eksozom (büyütme paneli) → transfer → son.
   Düğmeyle başlar; hücreye dokunmak akışı durdurmaz. Ekran dışında kare çizilmez (frame), akış da bekler. ===== */
const K42=(()=>{const D=document.documentElement,sec=document.getElementById('hucre'),cw=stage.parentElement,UI=()=>IF.k42,BASE=window.IF_BASE||'';
 const ok=!!(sec&&cw&&cw.classList.contains('cw')&&sec.contains(stage));
 const ov=document.createElement('div');ov.className='k42-ov';ov.setAttribute('aria-hidden','true');
 ov.innerHTML='<svg class="k42-svg"><g class="k42-ll"><line/><line/><line/><line/><line/></g><rect class="k42-fr" rx="2"/><line class="k42-zl"/><line class="k42-zl"/><path class="k42-tr"/></svg>'
  +'<div class="k42-lbs">'+['k42_nuc','k42_golgi','k42_exm','k42_mito','k42_er'].map(k=>'<span class="k42-lb" data-k="'+k+'"><i></i><b></b></span>').join('')+'</div>'
  +'<div class="k42-zm"><img alt="" decoding="async"><span>× 1000</span></div><ul class="k42-chips">'+['x_l1','x_l3','k42_rna','x_l4','x_l5'].map(k=>'<li data-k="'+k+'"></li>').join('')+'</ul>'
  +'<i class="k42-ring"></i><span class="k42-lb k42-cl" data-k="k42_src"><i></i><b></b></span><span class="k42-lb k42-cl" data-k="k42_rcv"><i></i><b></b></span>';
 const rx=document.createElement('img');rx.className='k42-rx';rx.alt='';rx.decoding='async';
 if(ok){cw.appendChild(ov);stage.insertBefore(rx,stage.firstChild);}
 const q1=s=>ov.querySelector(s),qa=s=>[...ov.querySelectorAll(s)];
 const LB=qa('.k42-lbs .k42-lb'),LL=qa('.k42-ll line'),FR=q1('.k42-fr'),ZL=qa('.k42-zl'),TRP=q1('.k42-tr'),ZM=q1('.k42-zm'),CH=qa('.k42-chips li'),CHU=q1('.k42-chips'),RG=q1('.k42-ring'),CL=qa('.k42-cl'),LBS=q1('.k42-lbs'),SVG=q1('.k42-svg');
 const txt=()=>{[...LB,...CL].forEach(e=>{e.lastChild.textContent=IF.tr(e.dataset.k);});CH.forEach(e=>{e.textContent=IF.tr(e.dataset.k);});};txt();
 new MutationObserver(txt).observe(D,{attributes:true,attributeFilter:['lang']});
 const S={on:false,t:0,mode:0,sel:null,zs:0,pb:0,rv:0,step:-1,emit:0,rip:0,fx:false,first:false,idleT:0,nx:6,mi:0,miT:9,p0:null,glow:false,rc:{x:0,y:0,r:0},zl:null};
 const LD=new THREE.Vector3(-.62,.5,.6).normalize(),V1=new THREE.Vector3(),V2=new THREE.Vector3(),V3=new THREE.Vector3(),PP=new THREE.Vector3();
 const ez=x=>x<.5?2*x*x:1-Math.pow(-2*x+2,2)/2,desk=()=>innerWidth>=1024&&W>=480,sgn=()=>isRTL()?-1:1;
 const w2p=v=>{pv.copy(v).project(cam);return[(pv.x+1)/2*W,(1-pv.y)/2*H];};
 const p2w=(x,y,o)=>o.set((x/W-.5)*vw,(.5-y/H)*vh,0);
 const pub=()=>IF.mode==='public'&&!IF.overlay&&!D.classList.contains('stage-full');
 const exR=e=>e.g.scale.x*H/vh*(cam.position.z/(cam.position.z-e.g.position.z));
 /* hücre konumu: 2. adımda sola kayar ve biraz küçülür; 3. adımda geri çekilir (kaynak solda, alıcı sağda) */
 function lay(ax,ay,aR,dt){if(!ok)return[ax,ay,aR];const sg=sgn();
  S.zs+=((S.on&&S.t>=3&&S.t<8.2&&desk()?1:0)-S.zs)*Math.min(1,dt*2.6);
  S.pb+=(((S.on&&S.t>=8.2)||(!S.on&&S.mode===2)?1:0)-S.pb)*Math.min(1,dt*1.8);
  const zs=ez(clamp(S.zs)),pb=ez(clamp(S.pb)),k=desk()?.62:.52;
  const x1=ax-sg*vw*.2*zs,r1=aR*(1-.12*zs),x2=((sg>0?.25:.75)-.5)*vw;
  const R2=aR*k;S.rc.wx=((sg>0?.75:.25)-.5)*vw;S.rc.wy=ay;S.rc.wr=R2;
  return[lerp(x1,x2,pb),ay,lerp(r1,R2,pb)];}
 const glow=()=>S.on&&S.t<3?(.22+.2*Math.sin(S.t*7))*Math.min(1,S.t*4)*Math.min(1,(3-S.t)*2.5):0;
 function pick(){const sg=sgn();let best=null,bs=-1e9;for(const e of EXS){if(e.dying||e.sel)continue;const s=sg*e.o.x+.4*e.o.y+.2*e.o.z;if(s>bs){bs=s;best=e;}}
  if(!best&&S.t>4.4){A.g.updateMatrixWorld(true);release(new THREE.Vector3(sg*.75,.45,.5).normalize());return pick();}
  if(best){best.sel=true;best.v.set(0,0,0);best.tgt=desk()?new THREE.Vector3(sg*1.3,.42,.32):new THREE.Vector3(sg*.62,-1.2,.32);S.sel=best;}return best;}
 function fuse(){const e=S.sel;if(!e)return;const p=e.g.position;e.o.set((p.x-SC.ax)/SC.aR,(p.y-SC.ay)/SC.aR,0);e.wt=null;e.tgt=null;e.sel=false;e.dying=1e-4;S.sel=null;
  RG.classList.remove('go');void RG.offsetWidth;RG.classList.add('go');}
 function clr(){if(S.sel){S.sel.sel=false;S.sel.tgt=null;S.sel.wt=null;S.sel=null;}}
 function play(){if(!ok||IF.mode!=='public')return false;userActed=true;idleT=0;closeX();clr();
  Object.assign(S,{on:true,t:0,mode:1,step:-1,emit:0,rip:0,fx:false,p0:null,glow:false});rx.classList.remove('glow');
  const zi=ZM.querySelector('img');if(!zi.getAttribute('src'))zi.src=BASE+'media/hucre/eksozom-dilim.webp';if(!rx.getAttribute('src'))rx.src=BASE+'media/hucre/alici-hucre.webp';
  if(UI())UI().btn('play');sec.classList.add('k42-run');return true;}
 function stop(){clr();Object.assign(S,{on:false,mode:0,step:-1,zs:0,pb:0,rv:0});rx.classList.remove('glow');sec.classList.remove('k42-run');
  if(UI()){UI().card(-1);UI().btn('idle');}}
 function story(dt){const t=S.t,ui=UI(),sg=sgn();
  if(S.step<0){S.step=0;if(ui)ui.card(0);}
  const em=[.15,.55,1.0,1.45,2.0];while(S.emit<em.length&&t>=em[S.emit]){S.emit++;emitFront();}
  const rp=[.05,.95,1.9];while(S.rip<rp.length&&t>=rp[S.rip]){S.rip++;const d=randDir();d.z=Math.abs(d.z)+.3;d.normalize();U.uRip.value[ripIdx].set(d.x,d.y,d.z,T);ripIdx=(ripIdx+1)%4;}
  if(t>=3&&t<7&&!S.sel)pick();
  if(t>=3.2&&S.step<1){S.step=1;if(ui)ui.card(1);}
  if(t>=8.4&&S.step<2){S.step=2;if(ui)ui.card(2);}
  if(t>=9.6&&S.sel&&!S.sel.wt){S.sel.tgt=null;S.sel.wt=S.sel.g.position.clone();S.p0=S.sel.g.position.clone();}
  if(S.sel&&S.sel.wt&&S.p0){const u=ez(clamp((t-9.6)/2.4));PP.set(S.rc.cx,S.rc.cy,0);
   const a=sg>0?Math.PI*.86:Math.PI*.14,cx=S.rc.cx+Math.cos(a)*S.rc.r*.92,cy=S.rc.cy-Math.sin(a)*S.rc.r*.92;p2w(cx,cy,V2);V2.z=.1;
   V1.copy(S.p0).lerp(V2,.5);V1.y+=vh*.2;const m=1-u;S.sel.wt.set(m*m*S.p0.x+2*m*u*V1.x+u*u*V2.x,m*m*S.p0.y+2*m*u*V1.y+u*u*V2.y,m*m*S.p0.z+2*m*u*V1.z+u*u*V2.z);
   S.path=[w2p(S.p0),w2p(V1),w2p(V2)];S.cp=[cx,cy];}
  if(t>=12&&!S.fx){S.fx=true;fuse();}
  if(t>=12.3&&!S.glow){S.glow=true;rx.classList.add('glow');}
  if(t>=14.2&&S.step<3){S.step=3;if(ui)ui.card(-1);}
  if(t>=14.8){S.on=false;S.mode=2;S.idleT=0;S.nx=4;rx.classList.remove('glow');sec.classList.remove('k42-run');if(ui)ui.btn('again');}}
 /* kendiliğinden: akıştan önce zardaki işaretli noktada arada bir tomurcuk; akıştan sonra 6–8 sn'de bir eksozom */
 function auto(dt,t){if(!ok)return;
  if(!S.first&&t>1.6){S.first=budAt(LD);return;}
  if(S.on)return;S.idleT+=dt;
  if(S.mode===2){if(S.idleT>S.nx&&liveN()<12){S.idleT=0;S.nx=6+Math.random()*2;emitFront();}}
  else if(S.idleT>S.nx){S.idleT=0;S.nx=8+Math.random()*2;budAt(LD);}}
 const so={x:0,y:0};
 function offs(){const a=stage.getBoundingClientRect(),b=cw.getBoundingClientRect();so.x=a.left-b.left;so.y=a.top-b.top;return b;}
 const setL=(l,x1,y1,x2,y2,o)=>{if(![x1,y1,x2,y2].every(Number.isFinite)){l.style.opacity=0;return;}l.setAttribute('x1',x1);l.setAttribute('y1',y1);l.setAttribute('x2',x2);l.setAttribute('y2',y2);l.style.opacity=o;};
 const LOFF=[[.28,-1.3,'s'],[1.3,-.92,'s'],[-1.28,-.64,'e'],[-1.34,.46,'e'],[1.15,1.08,'s']];
 function upd(dt){if(!ok)return;
  if(IF.mode!=='public'){if(S.on||S.mode||S.pb>.001){stop();S.pb=0;S.zs=0;}ov.style.display='none';rx.style.opacity=0;return;}
  ov.style.display='';
  if(S.on&&!pub())stop();
  {const now=performance.now(),rd=Math.min(.25,Math.max(0,(now-(S.last||now))/1000));S.last=now;if(S.on){S.t+=rd;story(rd);}}
  const cwR=offs(),sg=sgn(),dk=desk();
  /* alıcı hücre (görsel, tuvalin altında: eksozom üstünde görünür) */
  S.rv+=(((S.on&&S.t>=8.6)||(!S.on&&S.mode===2)?1:0)-S.rv)*Math.min(1,dt*2);
  {const rv=ez(clamp(S.rv)),R=S.rc.wr/vh*H,cx0=(S.rc.wx/vw+.5)*W,cy=(.5-S.rc.wy/vh)*H,cx=cx0+sg*(1-rv)*(W*.5+R*1.3);
   S.rc.cx=cx;S.rc.cy=cy;S.rc.r=R;const sz=R*2*1.07;
   rx.style.opacity=rv>.002?Math.min(1,rv*2.5):0;rx.style.width=rx.style.height=sz.toFixed(1)+'px';
   rx.style.transform='translate('+(cx-sz/2).toFixed(1)+'px,'+(cy-sz/2).toFixed(1)+'px)';}
  stage.classList.toggle('k42-wide',S.on||S.mode===2);
  /* boşta organel etiketleri (yalnız ilk açılışta, masaüstü/tablet) */
  const showL=S.mode===0&&!S.on&&dk&&pub();LBS.classList.toggle('on',showL);
  if(showL||LBS.style.opacity!=='0'){A.g.updateMatrixWorld(true);const r=SC.r,cx=SC.x,cy=SC.y;
   if((S.miT+=dt)>1.5){S.miT=0;let bs=-1e9;A.mpos.forEach((m,i)=>{V1.copy(m);A.org.localToWorld(V1);const s=V1.z*2-sg*V1.x;if(s>bs){bs=s;S.mi=i;}});}
   const an=[A.nuc.getWorldPosition(V1).clone().add(V2.set(0,NR*SC.aR*.55,0)),
    A.org.localToWorld(V1.copy(A.anch.golgi)).clone(),
    (()=>{A.mem.getWorldQuaternion(qTmp);return V1.copy(LD).applyQuaternion(qTmp).multiplyScalar(SC.aR*1.0).add(A.g.position).clone();})(),
    A.org.localToWorld(V1.copy(A.mpos[S.mi]||A.anch.er)).clone(),
    A.org.localToWorld(V1.copy(A.anch.er)).clone()];
   LB.forEach((el,i)=>{const[ox,oy,al0]=LOFF[i],al=sg>0?al0:(al0==='s'?'e':'s');const x=cx+sg*ox*r,y=clamp(cy+oy*r,10,H-10);
    el.style.transform='translate('+(so.x+x).toFixed(1)+'px,'+(so.y+y).toFixed(1)+'px) translate('+(al==='e'?'-100%':'0')+',-50%)';
    const[px,py]=w2p(an[i]),back=an[i].z<A.g.position.z-SC.aR*.25;const bx=al==='e'?x+6:x+3.5;
    setL(LL[i],so.x+bx,so.y+y+(al==='e'?0:5),so.x+px,so.y+py,showL?(back?.35:.75):0);});}
  /* büyütme paneli, çerçeve ve iki çizgi */
  const zOn=S.on&&S.t>=3.7&&S.t<8.2&&!!S.sel;ZM.classList.toggle('on',zOn);CHU.classList.toggle('on',zOn);
  cw.classList.toggle('k42-mz',!dk&&S.on&&S.t>=3.4&&S.t<8.6);
  const nc=zOn?Math.min(5,Math.max(0,Math.floor((S.t-4.3)/.55)+1)):0;CH.forEach((c,i)=>c.classList.toggle('on',i<nc));
  if(S.sel&&S.on&&S.t<8.4){const[ex,ey]=w2p(S.sel.g.position),hs=Math.max(11,exR(S.sel)*1.55),fx=so.x+ex,fy=so.y+ey;
   FR.setAttribute('x',fx-hs);FR.setAttribute('y',fy-hs);FR.setAttribute('width',hs*2);FR.setAttribute('height',hs*2);FR.style.opacity=S.t>=3.4?1:0;
   let zx,zy,zs;
   if(dk){const vwp=D.clientWidth;if(sg>0){zx=fx+hs+34;zs=Math.min(360,vwp-16-cwR.left-zx,H*.74);}else{const re=fx-hs-34;zs=Math.min(360,re-(16-cwR.left),H*.74);zx=re-zs;}
    zs=Math.max(160,zs);zy=so.y+clamp(ey-zs*.62,6,Math.max(6,H-zs-64));}
   else{zs=Math.round(Math.min(cwR.width*.7,320));zx=(cwR.width-zs)/2;zy=so.y+H+12;CHU.style.width=zs+'px';cw.style.setProperty('--k42pb',(zs+28+Math.max(84,CHU.offsetHeight))+'px');}
   if(S.zl&&Math.abs(S.zl[2]-zs)<2){zx=S.zl[0]+(zx-S.zl[0])*.25;zy=S.zl[1]+(zy-S.zl[1])*.25;zs=S.zl[2];}S.zl=[zx,zy,zs];
   ZM.style.cssText='width:'+zs+'px;height:'+zs+'px;transform:translate('+zx.toFixed(1)+'px,'+zy.toFixed(1)+'px)';
   CHU.style.cssText='width:'+zs+'px;transform:translate('+zx.toFixed(1)+'px,'+(zy+zs+12).toFixed(1)+'px)';
   const lo=zOn?.85:0;
   if(dk){const px=sg>0?zx:zx+zs,fe=fx+sg*hs;setL(ZL[0],fe,fy-hs,px,zy,lo);setL(ZL[1],fe,fy+hs,px,zy+zs,lo);}
   else{setL(ZL[0],fx-hs,fy+hs,zx,zy,lo);setL(ZL[1],fx+hs,fy+hs,zx+zs,zy,lo);}}
  else{FR.style.opacity=0;ZL.forEach(l=>l.style.opacity=0);S.zl=null;}
  /* transfer yolu, temas halkası, hücre adları */
  const pOn=S.on&&S.path&&S.t>=9.4&&S.t<13;if(S.path){const[a,b,c]=S.path;TRP.setAttribute('d','M'+(so.x+a[0])+' '+(so.y+a[1])+'Q'+(so.x+b[0])+' '+(so.y+b[1])+' '+(so.x+c[0])+' '+(so.y+c[1]));}
  TRP.style.opacity=pOn?.9:0;if(S.cp){RG.style.left=(so.x+S.cp[0])+'px';RG.style.top=(so.y+S.cp[1])+'px';}
  const cOn=S.on&&S.t>=9.4&&S.t<14.2;
  [[SC.x,SC.y,SC.r],[S.rc.cx,S.rc.cy,S.rc.r]].forEach(([x,y,r],i)=>{const el=CL[i];el.style.opacity=cOn?1:0;
   el.style.transform='translate('+(so.x+x).toFixed(1)+'px,'+(so.y+Math.min(H-12,y+r*1.12)).toFixed(1)+'px) translate(-50%,0)';});
  const ui=UI();if(ui&&ui.cB&&dk&&ui.cB.classList.contains('on')){const cb=ui.cB,w=cb.offsetWidth,h=cb.offsetHeight,midx=(SC.x+S.rc.cx)/2;
   cb.style.transform='translate('+(so.x+midx-w/2).toFixed(1)+'px,'+(so.y+Math.min(H-h-6,Math.max(SC.y,S.rc.cy)+S.rc.r+40)).toFixed(1)+'px)';}
 }
 return{lay,upd,auto,play,stop,glow,S,ok};})();
IF.c3.play=()=>K42.play();IF.c3.story=()=>({on:K42.S.on,t:K42.S.t,mode:K42.S.mode});
'''

# arayüz (uygulama betiğinin sonunda): keşif düğmesi, başlık pencereleri, azaltılmış hareket için 3 sabit kare
_UI42 = r'''
/* ===== Revize 42 · madde 1: hücre bölümü — "keşfedin" düğmesi akışı başlatır; başlık pencereleri; azaltılmış hareket ===== */
{const sec=document.getElementById('hucre'),cw=sec&&sec.querySelector('.cw'),st=document.getElementById('stage'),bx=sec&&sec.querySelector('.k25-btns');
 if(sec&&cw&&st&&bx){const tr=k=>IF.tr(k),B=window.IF_BASE||'',D=document.documentElement,RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
  D.classList.remove('tip-on');sec.querySelectorAll('.cell-tip,.k18-steps').forEach(e=>e.remove());bx.querySelectorAll('.k25-em').forEach(e=>e.remove());
  sec.classList.add('k42');
  const go=document.createElement('button');go.type='button';go.className='k42-go';go.innerHTML='<svg viewBox="0 0 24 24" aria-hidden="true"></svg><span></span>';
  const ICO={idle:'<path d="m6 4 13 5.2-5.6 1.9 4.4 4.4-2.2 2.2-4.4-4.4L9.3 19z"/>',play:'<path d="M8 5.5v13l10-6.5z" class="f"/>',again:'<path d="M5 12a7 7 0 1 0 2.2-5.1"/><path d="M4.6 4.2v4h4"/>'};
  let gs='idle',cs=-1;
  const lab=()=>{go.querySelector('svg').innerHTML=ICO[gs];go.lastChild.textContent=gs==='idle'?String(tr('k18_tip')||'').replace(/[.。]\s*$/,''):tr(gs==='play'?'k42_play':'k42_again');
   go.classList.toggle('play',gs==='play');go.classList.toggle('again',gs==='again');go.setAttribute('aria-pressed',String(gs==='play'));};
  lab();bx.prepend(go);
  const mk=()=>{const c=document.createElement('div');c.className='k42-card';c.setAttribute('role','status');
   c.innerHTML='<small></small><b></b><span class="k42-pg" aria-hidden="true"><i></i><i></i><i></i></span><button type="button" class="k42-x"><span aria-hidden="true">×</span></button>';
   c.querySelector('.k42-x').addEventListener('click',e=>{e.stopPropagation();c.classList.remove('on');c.dataset.x='1';});return c;};
  const slot=document.createElement('div');slot.className='k42-slot';const cA=mk(),cB=mk();cB.classList.add('k42-cb');slot.appendChild(cA);cw.appendChild(cB);
  const mq=matchMedia('(max-width:1023px)');const put=()=>{if(mq.matches)cw.before(slot);else bx.after(slot);};put();mq.addEventListener('change',put);
  const fill=c=>{if(cs<0)return;c.querySelector('small').textContent=tr('k42_e'+(cs+1));c.querySelector('b').textContent=tr('k42_h'+(cs+1));
   c.querySelectorAll('.k42-pg i').forEach((x,k)=>x.classList.toggle('on',k<=cs));c.querySelector('.k42-x').setAttribute('aria-label',tr('x_close'));};
  const card=s=>{cs=s;slot.dataset.s=s;sec.classList.toggle('k42-on',s>=0);[cA,cB].forEach(c=>{c.classList.remove('on');c.dataset.x='';});
   if(s<0)return;const c=(s===2&&!mq.matches)?cB:cA;fill(c);requestAnimationFrame(()=>c.classList.add('on'));};
  IF.k42={go,slot,cA,cB,card,btn:s=>{gs=s;lab();}};
  /* azaltılmış hareket / 3B yok: 3 sabit kare + başlıklar */
  const rm=document.createElement('div');rm.className='k42-rm';rm.hidden=true;
  const im=(f,c)=>'<img src="'+B+'media/'+f+'" alt="" loading="lazy" decoding="async"'+(c?' class="'+c+'"':'')+'>';
  const FG=[im('cell-poster-seffaf.webp','c')+im('hucre/eksozom-tam.webp','e e1')+im('hucre/eksozom-tam.webp','e e2')+im('hucre/eksozom-tam.webp','e e3'),
   im('hucre/eksozom-dilim.webp','z'),
   im('cell-poster-seffaf.webp','c s')+'<svg viewBox="0 0 100 40" preserveAspectRatio="none" aria-hidden="true"><path d="M8 30Q50 -6 92 26"/></svg>'+im('hucre/alici-hucre.webp','c r')];
  rm.innerHTML='<button type="button" class="k42-rmx"><span aria-hidden="true">×</span></button>'+FG.map((g,i)=>'<figure><div class="k42-rf k42-rf'+(i+1)+'">'+g+'</div><figcaption><small data-k="k42_e'+(i+1)+'"></small><b data-k="k42_h'+(i+1)+'"></b>'+(i===1?'<ul>'+['x_l1','x_l3','k42_rna','x_l4','x_l5'].map(k=>'<li data-k="'+k+'"></li>').join('')+'</ul>':'')+'</figcaption></figure>').join('');
  cw.appendChild(rm);
  const rmT=()=>{rm.querySelectorAll('[data-k]').forEach(e=>{e.textContent=tr(e.dataset.k);});rm.querySelector('.k42-rmx').setAttribute('aria-label',tr('x_close'));};
  const rmShow=v=>{rm.hidden=!v;sec.classList.toggle('k42-rmo',v);if(v){rmT();gs='again';}else gs='idle';lab();};
  rm.querySelector('.k42-rmx').addEventListener('click',()=>rmShow(false));
  IF.onLang.push(()=>{lab();if(cs>=0)[cA,cB].forEach(fill);if(!rm.hidden)rmT();});
  const off=()=>st.classList.contains('gl-off')||D.classList.contains('cell-off');
  let wt=0;
  const start=()=>{if(IF.mode!=='public')return;if(RM||off()){rmShow(true);return;}
   const c=IF.c3;if(c&&c.play){c.play();return;}
   const po=sec.querySelector('.cell-poster');if(po)po.classList.add('busy');if(IF.loadCell)IF.loadCell();
   gs='play';lab();clearInterval(wt);let k=0;wt=setInterval(()=>{const c=IF.c3;if(c&&c.play){clearInterval(wt);c.play();}else if(++k>60||off()){clearInterval(wt);gs='idle';lab();if(off())rmShow(true);}},200);};
  go.addEventListener('click',e=>{e.preventDefault();if(gs==='play'&&!(RM||off()))return;start();});
  addEventListener('k18-hucre',()=>setTimeout(start,250));
  {const po=sec.querySelector('.cell-poster');if(po)po.addEventListener('click',e=>{if(e.target.closest('button'))return;po.classList.add('busy');if(IF.loadCell)IF.loadCell();});}
 }}
'''

_CSS42_1 = r'''
/* ===== Revize 42 madde 1: hücre hikâyesi ===== */
html body #hucre .cell-tip,html body #hucre ol.k18-steps,html body #hucre .k25-em,html body #hucre .k15-pn,html body #hucre .k15-dokun,html body #hucre .k18-rx,
html body #hucre #ocTabs,html body #hucre #ocs,html body #hucre .tour-bar,html body #hucre .cell-go,html body #hucre #stage .x-info,html body #hucre #stage .x-ring,html body #hucre #stage .x-lines,html body #hucre #stage .x-lbl{display:none!important}
html body #hucre .cell-poster{cursor:pointer}
html body #hucre .k25-btns{display:flex;flex-wrap:wrap;align-items:center;gap:12px}
html body #hucre .k42-go{display:inline-flex;align-items:center;gap:10px;min-height:50px;max-width:100%;box-sizing:border-box;padding:10px 24px 10px 20px;border-radius:999px;border:1.5px solid var(--k-aq,#4CBDB4);background:rgba(76,189,180,.08);color:#fff;font:600 15px/1.3 var(--f-b);text-align:start;cursor:pointer;transition:background .25s,border-color .25s}
html body #hucre .k42-go:hover,html body #hucre .k42-go:focus-visible{background:rgba(76,189,180,.2)}
html body #hucre .k42-go svg{flex:none;width:18px;height:18px;fill:none;stroke:var(--k-aq,#4CBDB4);stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
html body #hucre .k42-go svg .f{fill:currentColor;stroke:none}
html body #hucre .k42-go.play{background:rgba(76,189,180,.24);border-color:transparent;cursor:default;color:rgba(255,255,255,.92)}
html body #hucre .k42-go.play svg{color:#fff}
html[dir=rtl] body #hucre .k42-go{padding:10px 20px 10px 24px}
/* başlık penceresi */
.k42-slot{position:relative;z-index:3}
.k42-card{position:relative;box-sizing:border-box;width:min(100%,380px);padding:16px 46px 16px 20px;padding-inline:20px 46px;border-radius:16px;background:#EEF3F8;color:#12305A;box-shadow:0 18px 44px rgba(5,20,45,.3);opacity:0;transform:translateY(10px);transition:opacity .45s,transform .45s;pointer-events:none}
.k42-card.on{opacity:1;transform:none;pointer-events:auto}
.k42-card small{display:block;margin:0 0 6px;font:600 11px/1.2 var(--f-m);letter-spacing:.16em;text-transform:uppercase;color:#2E9A8E}
.k42-card b{display:block;font:700 21px/1.22 var(--f-d);color:#12305A}
.k42-pg{display:flex;gap:6px;margin-top:14px}.k42-pg i{width:24px;height:3px;border-radius:2px;background:#D3DDE8;transition:background .4s}.k42-pg i.on{background:#2E9A8E}
.k42-x{position:absolute;top:10px;inset-inline-end:10px;width:28px;height:28px;display:grid;place-items:center;border:0;border-radius:50%;background:none;color:#5B6F86;font-size:18px;line-height:1;cursor:pointer}
.k42-x:hover{background:#DDE6EF}
.k42-card.k42-cb{position:absolute;left:0;top:0;z-index:6;width:300px}
@media (min-width:1024px){
 html[data-page=home] body #hucre.cell-sec.k25>.k42-slot{grid-area:p;margin-top:26px;min-height:150px}
 html[data-page=home] body #hucre.cell-sec.k25>.k42-slot[data-s="0"] .k42-card{margin-inline-start:32px}
 html[data-page=home] body #hucre.cell-sec.k25>.k42-slot[data-s="1"] .k42-card{margin-top:30px}
}
@media (max-width:1023px){
 html body #hucre .k42-slot{max-width:420px;margin:0 auto;padding-inline:16px;height:0;transition:height .45s,margin .45s}
 html body #hucre.k42-on .k42-slot{height:112px;margin-top:10px}
 html body #hucre .k42-card{width:100%}
 html body #hucre .k42-card b{font-size:18px}
 html body #hucre .k25-btns{justify-content:center}
}
/* sahne katmanı: etiketler, çerçeve, panel, çipler, yol */
.k42-ov{position:absolute;inset:0;z-index:5;pointer-events:none}
.k42-svg{position:absolute;left:0;top:0;width:100%;height:100%;overflow:visible}
.k42-svg line,.k42-svg rect,.k42-svg path{transition:opacity .4s}
.k42-ll line{stroke:#fff;stroke-width:1}
.k42-fr{fill:none;stroke:#fff;stroke-width:1.6;opacity:0}
.k42-zl{stroke:rgba(255,255,255,.85);stroke-width:1.1;opacity:0}
.k42-tr{fill:none;stroke:#8EEADF;stroke-width:2.2;stroke-dasharray:1 8;stroke-linecap:round;opacity:0}
.k42-lb{position:absolute;left:0;top:0;display:inline-flex;align-items:center;gap:8px;white-space:nowrap;font:600 14px/1.2 var(--f-b);color:#fff;text-shadow:0 1px 10px rgba(5,20,45,.55);opacity:0;transition:opacity .5s}
.k42-lb i{flex:none;width:7px;height:7px;border-radius:50%;background:var(--k-aq,#4CBDB4)}
.k42-lbs .k42-lb{opacity:0}.k42-lbs.on .k42-lb{opacity:1}
.k42-zm{position:absolute;left:0;top:0;box-sizing:border-box;border:2px solid rgba(255,255,255,.92);border-radius:14px;overflow:hidden;background:radial-gradient(circle at 50% 42%,#2D6290,#163A66 75%);box-shadow:0 24px 50px rgba(5,20,45,.38);opacity:0;scale:.9;transition:opacity .45s,scale .45s}
.k42-zm.on{opacity:1;scale:1}
.k42-zm img{position:absolute;left:7%;top:5%;width:86%;height:86%;object-fit:contain}
.k42-zm span{position:absolute;right:12px;bottom:9px;font:500 11px/1 var(--f-m);letter-spacing:.06em;color:rgba(255,255,255,.85)}
.k42-chips{position:absolute;left:0;top:0;display:flex;flex-wrap:wrap;gap:8px;margin:0;padding:0;list-style:none}
.k42-chips li{padding:7px 12px;border-radius:999px;background:#EEF3F8;color:#12305A;font:600 13px/1.2 var(--f-b);opacity:0;transform:translateY(6px);transition:opacity .35s,transform .35s}
.k42-chips li.on{opacity:1;transform:none}
.k42-ring{position:absolute;left:0;top:0;width:58px;height:58px;margin:-29px 0 0 -29px;box-sizing:border-box;border-radius:50%;border:3px solid #F2C84B;box-shadow:0 0 0 11px rgba(242,200,75,.16),0 0 24px rgba(242,200,75,.5);opacity:0}
.k42-ring.go{animation:k42ring 1.5s ease-out forwards}
@keyframes k42ring{0%{opacity:0;transform:scale(.35)}18%{opacity:1}100%{opacity:0;transform:scale(1.35)}}
/* alıcı hücre (tuvalin altında) */
#stage .k42-rx{position:absolute;left:0;top:0;z-index:1;width:10px;height:10px;opacity:0;pointer-events:none;transition:filter 1s}
#stage .k42-rx.glow{filter:drop-shadow(0 0 26px rgba(255,170,225,.8)) brightness(1.12)}
html[data-page=home]:not(.stage-full) body #hucre .cw .stage.stage.k42-wide>canvas#gl{-webkit-mask-image:radial-gradient(ellipse at 50% 50%,#000 70%,transparent 99%);mask-image:radial-gradient(ellipse at 50% 50%,#000 70%,transparent 99%)}
/* telefonda büyütme paneli hücrenin altında: sahne alanı aşağı açılır */
html body #hucre .cw{transition:padding-bottom .45s}
html body #hucre .cw.k42-mz{padding-bottom:var(--k42pb,360px)!important}
/* azaltılmış hareket / 3B yok: 3 sabit kare */
.k42-rm{position:absolute;inset:0;z-index:7;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px;align-content:center;padding:44px 16px 16px;box-sizing:border-box;border-radius:22px;background:rgba(14,42,74,.94)}
.k42-rm[hidden]{display:none}
.k42-rmx{position:absolute;top:10px;inset-inline-end:10px;width:32px;height:32px;border:0;border-radius:50%;background:rgba(255,255,255,.12);color:#fff;font-size:20px;line-height:1;cursor:pointer}
.k42-rm figure{margin:0;display:flex;flex-direction:column;gap:10px}
.k42-rf{position:relative;aspect-ratio:1;border-radius:14px;background:radial-gradient(circle at 50% 45%,#2B5A86,#17365E);overflow:hidden}
.k42-rf img{position:absolute}
.k42-rf1 .c{left:14%;top:14%;width:72%}.k42-rf1 .e{width:11%}.k42-rf1 .e1{left:84%;top:18%}.k42-rf1 .e2{left:88%;top:48%}.k42-rf1 .e3{left:80%;top:76%}
.k42-rf2 .z{left:10%;top:8%;width:80%}.k42-rm figcaption ul{display:flex;flex-wrap:wrap;gap:4px;margin:8px 0 0;padding:0;list-style:none}
.k42-rm figcaption li{padding:3px 8px;border-radius:99px;background:#EEF3F8;color:#12305A;font:600 10.5px/1.25 var(--f-b)}
html body #hucre.k42-rmo .k42-lbs{display:none}
.k42-rf3 .c{top:36%;width:38%}.k42-rf3 .s{left:4%}.k42-rf3 .r{right:4%}
.k42-rf3 svg{position:absolute;left:18%;top:22%;width:64%;height:24%;overflow:visible}.k42-rf3 path{fill:none;stroke:#8EEADF;stroke-width:1.6;stroke-dasharray:1 5;stroke-linecap:round;vector-effect:non-scaling-stroke}
.k42-rm figcaption small{display:block;font:600 10.5px/1.2 var(--f-m);letter-spacing:.14em;text-transform:uppercase;color:#8EEADF}
.k42-rm figcaption b{display:block;margin-top:4px;font:700 15px/1.25 var(--f-d);color:#fff}
@media (max-width:759px){
 .k42-rm{position:relative;inset:auto;grid-template-columns:1fr;margin-top:12px;padding:44px 14px 14px}
 .k42-rm figure{flex-direction:row;align-items:center;gap:12px}.k42-rf{flex:none;width:112px}
}
@media (prefers-reduced-motion:reduce){.k42-card,.k42-lb,.k42-zm,.k42-chips li{transition:none}}
'''


def _m1(h):
    # 1a/1e · hücreye dokununca 2–3 eksozom; eksozoma tıklamak eski büyüteci/uzun pencereyi açmaz
    h = _r42("function tap(x,y){userActed=true;idleT=0;if(focusT&&Math.hypot(x-XLY.cx,y-XLY.cy)<XLY.d/2)return;const e=pickExo(x,y);if(e){openX(e);return;}if(focusT){closeX();return;}\n if(cellHit(x,y)){dirFor(x,y,SC.ax,SC.ay,SC.aR,A.mem);budAt(tmpV.clone().normalize());}}",
             "function tap(x,y){userActed=true;idleT=0;if(focusT){closeX();return;}if(!cellHit(x,y))return;dirFor(x,y,SC.ax,SC.ay,SC.aR,A.mem);const d0=tmpV.clone().normalize(),want=2+(Math.random()<.5?1:0);let n=budAt(d0)?1:0;\n for(let k=0;k<40&&n<want;k++){const d=d0.clone().addScaledVector(randDir(),.7).normalize();if(budAt(d))n++;}}", h)
    # en fazla 12 eksozom (seçili olan dahil)
    h = _r42("const lv=EXS.filter(e=>!e.dying&&!e.sel),max=IF.mode==='pro'?3:7;", "const lv=EXS.filter(e=>!e.dying&&!e.sel),max=IF.mode==='pro'?3:11;", h)
    # seçili eksozom hedefe (panel yanına) gider; transferde dünya koordinatındaki yolu izler
    h = _r42("  if(e.sel&&XLY.desk){tmpV.set(rtl?-1.22:1.22,.5,.3);o.lerp(tmpV,1-Math.exp(-dt*3));}",
             "  if(e.wt){e.g.position.copy(e.wt);e.g.scale.setScalar(EXR*aR*1.12);e.g.rotation.y+=dt*.35;e.g.rotation.x+=dt*.12;continue;}\n"
             "  if(e.tgt){o.lerp(e.tgt,1-Math.exp(-dt*2.6));}else if(e.sel&&XLY.desk){tmpV.set(rtl?-1.22:1.22,.5,.3);o.lerp(tmpV,1-Math.exp(-dt*3));}", h)
    # hikâye denetçisi
    h = _r42("IF.c3={emit:()=>emitFront(),open:()=>{const e=EXS.find(x=>!x.dying);if(e)openX(e);return !!e;},close:()=>closeX(),act:()=>{userActed=true;idleT=0;},info:()=>({n:EXS.length,acted:userActed,focus:focusT})};",
             "IF.c3={emit:()=>emitFront(),open:()=>{const e=EXS.find(x=>!x.dying);if(e)openX(e);return !!e;},close:()=>closeX(),act:()=>{userActed=true;idleT=0;},info:()=>({n:EXS.length,acted:userActed,focus:focusT})};" + _MOD42, h)
    # hücre yerleşimi (kayma / geri çekilme), zar nabzı, kendiliğinden salınım, katman güncellemesi
    h = _r42(" if(IF.mode==='public'&&!cmp&&XLY.desk)ax+=(isRTL()?1:-1)*vw*.22*fe;",
             " if(IF.mode==='public'&&!cmp&&XLY.desk)ax+=(isRTL()?1:-1)*vw*.22*fe;\n if(IF.mode==='public'&&!cmp&&ph===0){const k42=K42.lay(ax,ay,aR,dt);ax=k42[0];ay=k42[1];aR=k42[2];}", h)
    h = _r42("const fl=Math.max(glow,flashT>-50?", "const fl=Math.max(glow,K42.glow(),flashT>-50?", h)
    h = _r42(" if(IF.mode==='public'&&!cmp&&!IF.overlay){if(!firstAuto&&t>1.6){firstAuto=emitFront();}if(!focusT&&idleT>5&&liveN()<5){autoT+=dt;if(autoT>5.5){autoT=0;emitFront();}}}",
             " if(IF.mode==='public'&&!cmp&&!IF.overlay){K42.auto(dt,t);}", h)
    h = _r42(" updExos(dt,ax,ay,aR*breath,cmp);\n", " updExos(dt,ax,ay,aR*breath,cmp);\n K42.upd(dt);\n", h)
    # eski otomatik anlatım (Revize 18: 3 adım + alıcı hücre) devre dışı; yerini yeni akış alır
    h = _r42(" if(sec&&st&&cw){const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;\n  const IC=[",
             " if(false&&sec&&st&&cw){const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;\n  const IC=[", h)
    # metinler ve arayüz
    h = _r42('const IF=window.IF=', _JS42_1T + 'const IF=window.IF=', h)
    h = _r42('</script>\n\n<script type="importmap">', _UI42 + '</script>\n\n<script type="importmap">', h)
    # 1f · eksozom hücreyle aynı dilde: camsı turkuaz zar
    h = _r42("uXT:{value:new THREE.Color('#E8FFF6')},uXR:{value:new THREE.Color('#BDE99A')}", "uXT:{value:new THREE.Color('#CFF5EF')},uXR:{value:new THREE.Color('#7FDCCF')}", h)
    h = _css42(h, _CSS42_1)
    return h
