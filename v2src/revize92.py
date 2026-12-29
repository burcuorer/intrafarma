# -*- coding: utf-8 -*-
"""Revize 92 (29.12.2026): WhatsApp taraması ve KVKK karşılaştırması (KOMUT-revize-92.md).
Yalnız Türkçe metinler değişir; yeni metinlerin çevirisi yoksa diğer dillerde Türkçesi görünür (CEVIRI-BEKLEYENLER.md).
 1 Markanıza Özel Üretim: enjeksiyon grubu (hyaluronik asit, kolajen) · 2 Bilim sayfası düğmelerine Bilimsel Kütüphane
 3 "Eksozom salgılat" → "Keşfe Başla" · 4 video kapağı oynatmadan YouTube'dan yüklenmez; yerine ürün görseli
 5 Pro formlarında bülten kutusu yok · 6 Belge merkezi: dosyası olmayan örnek belgeler yok"""
import json as _json92, re as _re92


def _r92(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('REVİZE 92: eşleşme %d (beklenen %d): %s' % (c, n, a[:90]))
    return h.replace(a, b)


def revize92(h):
    tr = {
        'lb_p': 'Gıda takviyelerinde, hyaluronik asit ve kolajen enjeksiyonlarında formül geliştirmeden ambalaj tasarımına kadar tüm süreci üstleniyor, markanıza özel ürünler üretiyoruz. Ruhsat dosyası, etiket ve tedarik planlaması tek ekipte.',  # 1
        'isb_p': 'Gıda takviyesi ya da enjeksiyon grubunda markanıza özel ürün fikrinizi kısaca anlatın.',  # 1
        'x_emit': 'Keşfe Başla',                                                                            # 3
    }
    yeni = {'k92_bos': 'Bu bölümün belgeleri hazırlanıyor. İhtiyacınız olan belgeyi Talepler bölümünden isteyebilirsiniz.',
            'k92_not': 'Aradığınız belge listede yoksa Talepler bölümünden isteyebilirsiniz.'}              # 6

    # 2 · Bilim sayfası üst düğmeleri (menüdeki sırayla)
    h = _r92('<a href="#kurul" data-t="nav_kurul"></a><a href="#sss" data-t="ft_sss"></a></nav>',
             '<a href="#kurul" data-t="nav_kurul"></a><a href="#yayinlar" data-t="nv_yay"></a><a href="#sss" data-t="ft_sss"></a></nav>', h)
    # 4 · kapak görseli: YouTube'a yalnız oynat düğmesiyle bağlanılır
    h = _r92(" const cov=id=>'https://i.ytimg.com/vi/'+id+'/hqdefault.jpg';\n", "", h)
    h = _r92("const card=v=>v.id?", "const card=(v,im)=>v.id?", h)
    h = _r92("""+(md()?' data-poster="'+cov(v.id)+'"':'')+""", """+(im?' data-poster="'+esc2(im)+'"':'')+""", h)
    h = _r92("L.map(card).join('')", "L.map(v=>card(v,p.img||'')).join('')", h)
    h = _r92("const bg=cover?cov(cover):img;", "const bg=img;", h)
    h = _r92("lock(md()?F[0].id:'',p.img||'','')", "lock('',p.img||'','')", h)
    h = _r92("lock(md()?x.id:'',p.img||'',' k20-sm')", "lock('',p.img||'',' k20-sm')", h)
    h = _r92("Kapak görseli (i.ytimg.com) yalnız medya çerezine izin verildiyse yüklenir.", "Kapakta ürünün kendi görseli durur; YouTube'a yalnız oynat düğmesine basılınca bağlanılır.", h)
    # 5 · bülten onay kutusu (iki form)
    h = _r92('              <label class="chk" for="zNews"><input type="checkbox" id="zNews"><span data-t="m_news"></span></label>\n', '', h)
    h = _r92("""<label class="chk"><input type="checkbox"><span>'+IF.tr('m_news')+'</span></label>""", "", h)
    # 6 · Belge merkezi: yalnız eklenen belgeler; süzgeçler dolu türlere göre
    h, n = _re92.subn(r"\nlet DOCS=\[\['Regenflex BIOPLUS',0\].*?\]\];\n", "\nlet DOCS=[];\n", h, count=1)
    if n != 1:
        raise SystemExit('REVİZE 92: belge listesi')
    h = _r92(" ax.appendChild(chip(IF.tr('dt_all'),CS.dt<0,'',()=>{CS.dt=-1;renderCat();}));\n DT.forEach((t,i)=>ax.appendChild(",
             " const tv=DT.map((t,i)=>DOCS.some(d=>d[1]===i)||CS.dt===i),tek=tv.filter(Boolean).length<2&&CS.dt<0;\n"
             " if(!tek)ax.appendChild(chip(IF.tr('dt_all'),CS.dt<0,'',()=>{CS.dt=-1;renderCat();}));\n DT.forEach((t,i)=>!tek&&tv[i]&&ax.appendChild(", h)
    h = _r92("if(!list.length)catBody.innerHTML='<p class=\"cat-empty\">'+IF.tr('cat_empty')+'</p>';else catBody.appendChild(ul);\n const n=document.createElement('p');n.className='cat-note';n.textContent=IF.tr('d_note');catBody.appendChild(n);\n",
             "if(!list.length){catBody.innerHTML='<p class=\"cat-empty\">'+IF.tr('k92_bos')+'</p>';return;}catBody.appendChild(ul);\n const n=document.createElement('p');n.className='cat-note';n.textContent=IF.tr('k92_not');catBody.appendChild(n);\n", h)

    # listede dosyası olmayan belge yoksa seçim kutusu ve e-posta çubuğu gereksiz: belge doğrudan iner
    h = _r92(" const bar=document.createElement('form');bar.className='dbar';bar.noValidate=true;\n",
             " if(!DOCS.some(d=>!d[2])){ul.classList.add('k92-ind');return;}\n const bar=document.createElement('form');bar.className='dbar';bar.noValidate=true;\n", h)
    i = h.rindex('</style>')
    h = h[:i] + "/* ===== Revize 92 ===== */\nhtml body #cat .dlist.k92-ind input[type=checkbox]{display:none!important}\n@media (max-width:760px){html body #cat :is(.cat-note,.cat-empty){color:#12365f!important}}\n" + h[i:]

    k = h.index('const IF=window.IF=')
    js = ('/* ===== Revize 92 (29.12.2026) ===== */\n'
          'Object.assign(T.tr,' + _json92.dumps(tr, ensure_ascii=False) + ');\n'
          'for(const l of Object.keys(T))Object.assign(T[l],' + _json92.dumps(yeni, ensure_ascii=False) + ');\n')
    return h[:k] + js + h[k:]
