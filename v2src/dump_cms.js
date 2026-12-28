/* Sitenin varsayılan içeriğini (metinler, ürünler, iş ortakları) WordPress paneli için JSON'a döker.
   Kullanım: derlenmiş siteyi 127.0.0.1:8770'te sun, sonra: NODE_PATH=$(npm root -g) node dump_cms.js */
const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage();
 await p.goto(process.argv[2]||'http://127.0.0.1:8770/index.html');await p.waitForTimeout(1800);
 /* Pro belge listesi kaynak koddan (sayfada dışarıdan okunamaz) */
 const DS=/\nlet DOCS=(\[.*?\]);\n/.exec(fs.readFileSync(path.join(__dirname,'app.html'),'utf8'));
 await p.evaluate(d=>{window.__DOCS=d;},DS?JSON.parse(DS[1].replace(/'/g,'"')):[]);
 const out=await p.evaluate(()=>{
  const T=IF.T,D=window.IFD,langs=Object.keys(T).filter(l=>l!=='ro');
  const tx={};langs.forEach(l=>{tx[l]={};Object.keys(T.tr).forEach(k=>{tx[l][k]=typeof T[l][k]==='string'?T[l][k]:String(T.tr[k]);});
   D.AX.tr.forEach((_,i)=>{tx[l]['ax_'+i]=(D.AX[l]||D.AX.en)[i];});D.CA.tr.forEach((_,i)=>{tx[l]['ca_'+i]=(D.CA[l]||D.CA.en)[i];});});
  /* her metnin sitede nerede durduğu */
  const G=[['header.site-top','Menü'],['footer','Alt bilgi'],['.ck-bar,.ck-dlg','Çerez bandı ve video'],['#gate','Sağlık çalışanı girişi'],
   ['.pro,#cat,#zoom,.pro-top','Sağlık çalışanları alanı (Pro)'],['#vUzmanlik,#vAlan','Uzmanlık'],['#vUrunler','Ürünler'],['#vHakkimizda','Hakkımızda'],
   ['#vUretim','Üretim'],['#vIletisim','İletişim'],['#vBilim','Bilim'],['#vGuncel','Güncel'],['#vHome','Ana sayfa']];
  const grp={};
  document.querySelectorAll('[data-t],[data-tl],[data-tp]').forEach(el=>{const k=el.dataset.t||el.dataset.tl||el.dataset.tp;
   for(const [sel,name] of G){if(el.closest(sel)){if(!grp[k]||name==='Menü')grp[k]=name;break;}}});
  const PF=[[/^(ax|ca)_/,'Ürünler'],[/^(ck_|yt_)/,'Çerez bandı ve video'],[/^hk_/,'Hakkımızda'],[/^(al_|ua_)/,'Uzmanlık'],[/^(uc_|cat_|d_ax|d_ca|d_lang|d_lede|op_|lk_|hp_)/,'Ürünler'],
   [/^(ur\d|ur_|lb_)/,'Üretim'],[/^(il_|pgi_)/,'İletişim'],[/^(ev_|bl_|gn_|pgg_)/,'Güncel'],[/^(bk_|fq|pgb_)/,'Bilim'],[/^(g_|p[1-7]$|c[1-6]$|e_)/,'Sağlık çalışanı girişi'],
   [/^(rq_|dt_|dq|d_|d\d|s_|m_|pub_|ps_|k\d|z_|tab|dd|dt\d|pn|pc_|pd_|pr_|p_|via|logout|pro_)/,'Sağlık çalışanları alanı (Pro)'],
   [/^(ft_)/,'Alt bilgi'],[/^(nav|n_|nv_|srch|hcp|pg_home|all_|bc|ov$|close|totop|draft|pend|prog)/,'Menü'],[/./,'Ana sayfa']];
  /* form, KVKK ve yan etki metinleri tek yerde: İletişim */
  Object.keys(tx.tr).forEach(k=>{if(/^(f_|yan_|ys_|ft_kvkk|ft_cookie|rq_kvkk|ck_ps|ck_ok)/.test(k))grp[k]=/^(ck_|ft_)/.test(k)?(k.startsWith('ck_')?'Çerez bandı ve video':'Alt bilgi'):'İletişim';});
  Object.keys(tx.tr).forEach(k=>{if(!grp[k]){for(const [re,name] of PF){if(re.test(k)){grp[k]=name;break;}}}});
  const prods=D.PRODS.map(p=>{const o={n:p.n,a:p.a,open:!!p.open};if(p.pr)o.pr=true;if(p.nw)o.nw=true;['s','k','kutu','kutu3d'].forEach(k=>{if(p[k])o[k]=p[k];});['ca','xa','videolar','docs'].forEach(k=>{if(Array.isArray(p[k])&&p[k].length)o[k]=p[k];});['d','u','f','t'].forEach(k=>{if(p[k]&&Object.keys(p[k]).length)o[k]=p[k];});return o;});
  /* 0.7.0 listeleri: sitedeki varsayılanlar, 7 dilli metinleriyle */
  const t7=k=>{const o={};if(!k)return o;langs.forEach(l=>{const v=tx[l][k];if(typeof v==='string'&&v!==''&&v!==k)o[l]=v;});return o;};
  const ETK=window.IF_ETK71||{};prods.forEach(o=>{if(ETK[o.n])o.etk=t7(ETK[o.n]);});
  const hekim=(window.IF_HEKIM||[]).map((H,i)=>({img:H.img||'',n:t7(H.n),r:t7(H.r),d:t7(H.d),pos:H.pos||'',site:H.site||'',ana:i<4,gz:false}));
  const fq=(sel,q,a)=>[...document.querySelectorAll(sel)].map(d=>({soru:t7(d.querySelector(q).dataset.t),cevap:t7(d.querySelector(a).dataset.t),gz:false}));
  const pubn=i=>{const o={};langs.forEach(l=>{o[l]=String(tx[l].d_pubn||tx.tr.d_pubn).replace('{i}',i);});return o;};
  const belge=(window.__DOCS||[]).map(d=>d[1]===4?{urun:'',tur:4,baslik:pubn(d[0]),url:'',gz:false}:String(d[0]).startsWith('d_')?{urun:'',tur:d[1],baslik:t7(d[0]),url:'',gz:false}:{urun:d[0],tur:d[1],baslik:{},url:d[2]||'',gz:false});
  const etkinlik=(window.IF_ETKINLIK||[]).map(x=>({baslik:t7(x.baslik),tarih:x.tarih||'',yer:t7(x.yer),metin:t7(x.metin),img:x.img||'',link:x.link||'',gz:false}));
  const lists={hekim,etkinlik,duyuru:[],video:[],sss_bilim:fq('#sss .fq-l>details','summary','p'),sss_kurumsal:fq('#sss-kurumsal .k12-sss-l>details','summary b','p'),belge};
  const partners=(window.IF_PT50||[]).map(([f,n,u,dk])=>({f,n,u:u||'',dk:!!dk}));
  return {langs,tx,grp,prods,axca:D.AXCA,alk:(window.IFU&&IFU.AL)||[],sla:window.SLA51||{},rakam:window.IF_RAKAM||{},lists,partners};});
 fs.writeFileSync(path.join(__dirname,'cms_defaults.json'),JSON.stringify(out));
 const c={};Object.values(out.grp).forEach(g=>{c[g]=(c[g]||0)+1;});
 console.log('metin',Object.keys(out.tx.tr).length,'× dil',out.langs.length,'| ürün',out.prods.length,'| ortak',out.partners.length,'| listeler',Object.entries(out.lists).map(([k,v])=>k+':'+v.length).join(' '));console.log(c);
 await b.close();})();
