
/* ana sayfa pilotu: video slaytı, ortaklar bandı, kaydırma animasyonları, sayaçlar, sayfa başı */
(()=>{
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const tr=k=>window.IF&&IF.tr?IF.tr(k):k;

/* partners: logos from the current intrafarma.com.tr partners page */
const PT=(window.IF_CMS&&Array.isArray(window.IF_CMS.partners)&&window.IF_CMS.partners.length&&window.IF_CMS.partners)||window.IF_PT50;
const track=$('#ptTrack');
[0,1].forEach(copy=>PT.forEach(([f,n,u,dk])=>{
 if(f&&!/[\/.]/.test(f)&&window.K80_PT&&K80_PT.indexOf(f)<0)f='';
 const a=document.createElement(u?'a':'span');a.className='pt-l'+(dk?' dk':'');
 if(u){a.href=u;a.target='_blank';a.rel='noopener';}
 if(copy){a.setAttribute('aria-hidden','true');if(u)a.tabIndex=-1;}
 if(!f){a.classList.add('pt-tx');a.textContent=n;track.appendChild(a);return;}
 const im=new Image();im.src=/^(https?:)?\/\//.test(f)||f.charAt(0)==='/'?f:(window.IF_BASE||'')+'media/ortaklar/'+f+'.webp';im.alt=copy?'':n;im.dataset.n=n;a.title=n;im.loading='lazy';im.decoding='async';a.appendChild(im);track.appendChild(a);}));

/* video hero: sequential silent clips, arrows, dots, pause */
const vs=$$('.vh-v'),dots=$('#vhDots'),pp=$('#vhPP');let cur=0,playing=!RM,inView=true;
vs.forEach((v,k)=>{const b=document.createElement('button');b.type='button';b.addEventListener('click',()=>go(k,true));dots.appendChild(b);
 v.addEventListener('ended',()=>{if(playing&&k===cur)go(cur+1);});});
function labels(){
 $$('[data-tl]').forEach(el=>el.setAttribute('aria-label',tr(el.dataset.tl)));
 [...dots.children].forEach((b,k)=>{b.setAttribute('aria-label',tr('v_slide')+' '+(k+1));b.classList.toggle('on',k===cur);b.setAttribute('aria-current',k===cur?'true':'false');});
 pp.setAttribute('aria-label',tr(playing?'v_pause':'v_play'));pp.classList.toggle('paused',!playing);
 $('#vhCap').textContent=tr(vs[cur].dataset.cap);$('#vhNum').textContent=String(cur+1).padStart(2,'0')+' / '+String(vs.length).padStart(2,'0');
}
function go(k,user){
 const prev=vs[cur];cur=(k+vs.length)%vs.length;const v=vs[cur];
 K23.po(v);if(v.dataset.srcM&&matchMedia('(max-width:640px)').matches){const s=v.querySelector('source');if(s&&s.getAttribute('src')!==v.dataset.srcM)s.setAttribute('src',v.dataset.srcM);}
 if(v.preload==='none'){v.preload='auto';v.load();}
 const nx=vs[(cur+1)%vs.length];clearTimeout(go.k23);go.k23=setTimeout(()=>K23.po(nx),3000);if(!v.k80t){v.k80t=1;v.addEventListener('timeupdate',()=>{const n=vs[(vs.indexOf(v)+1)%vs.length];if(n===v||n.preload!=='none'||!v.classList.contains('on'))return;if(v.duration&&v.duration-v.currentTime<=2){K23.po(n);if(n.dataset.srcM&&matchMedia('(max-width:640px)').matches){const s=n.querySelector('source');if(s&&s.getAttribute('src')!==n.dataset.srcM)s.setAttribute('src',n.dataset.srcM);}n.preload='auto';n.load();}});}
 vs.forEach(x=>x.classList.toggle('on',x===v));
 try{v.currentTime=0;}catch(e){}
 if(playing&&inView){const p=v.play();if(p&&p.catch)p.catch(()=>{});}
 if(prev!==v)setTimeout(()=>{if(!prev.classList.contains('on'))prev.pause();},1100);
 labels();
}
$('#vhPrev').addEventListener('click',()=>go(cur-1,true));
$('#vhNext').addEventListener('click',()=>go(cur+1,true));
pp.addEventListener('click',()=>{playing=!playing;const v=vs[cur];if(playing){if(v.ended)go(cur+1);else{const p=v.play();if(p&&p.catch)p.catch(()=>{});}}else v.pause();labels();});
new IntersectionObserver(es=>{inView=es[0].isIntersecting;const v=vs[cur];if(!inView)v.pause();else if(playing){const p=v.play();if(p&&p.catch)p.catch(()=>{});}},{threshold:.15}).observe($('#vh'));
if(!window.IFU||IFU.page==='home')go(0);
/* Revize 36: ürün sayfasından gelen bilgi talebi — ürün adı forma */
{const u=new URLSearchParams(location.search).get('urun'),t=document.querySelector('#form textarea[name=not]');if(u&&t&&!t.value){const T0=(window.IF&&IF.T&&IF.T[IF.lang||'tr'])||{};t.value=(new URLSearchParams(location.search).get('konu')==='brosur'?T0.k94_bro_pre||'Broşür talebi: {n}':T0.k36_num_pre||'Bilgi talebi: {n}').replace('{n}',u.slice(0,120))+'\n';}}
/* Revize 34 madde 5: kalite bandı — görünür olunca bir kez oynar (sonsuz döngü yok; hareket azaltmada CSS kapalı) */
{const G=[...document.querySelectorAll('#vHome #qlG,#vHakkimizda .k31-cert3')];if(G.length&&'IntersectionObserver' in window){G.forEach(g=>{[...g.children].forEach((c,i)=>c.style.setProperty('--q',i));g.classList.add('k34-q');});const o=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('k34-in');o.unobserve(e.target);}}),{threshold:.35});G.forEach(g=>o.observe(g));}}


/* keep the second language picker and aria labels in sync with applyLang */
const sel2=$('#langSel2');
sel2.addEventListener('change',e=>{const b=document.querySelector('.site-top [data-lang="'+e.target.value+'"]');if(b)b.click();});
new MutationObserver(()=>{sel2.value=document.documentElement.lang;labels();homeData();splitWords();}).observe(document.documentElement,{attributes:true,attributeFilter:['lang']});
sel2.value=document.documentElement.lang||'tr';

/* outer buttons open things inside the cell stage: bring it into view first */

/* reveal on scroll */
const ioIn=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting)e.target.classList.add('in');}),(matchMedia('(max-width:767px)').matches?{threshold:0,rootMargin:'0px 0px -10% 0px'}:{threshold:.18,rootMargin:'0px 0px -6% 0px'}));
/* once an element has left the screen completely it resets, so coming back to a section plays it again */
const ioOut=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting&&!RM&&e.target.classList.contains('in')){e.target.classList.remove('in');e.target.classList.add('seen');}}),{threshold:0});
const io={observe(el){ioIn.observe(el);ioOut.observe(el);}};
$$('[data-rv]').forEach(el=>io.observe(el));

/* count-up numbers */
{const RK=window.IF_RAKAM=Object.assign({yil:'15',alan:'20+',ortak:'35+',kongre:'299+'},(window.IF_CMS&&IF_CMS.rakam)||{},{urun:String(((window.IFD||{}).PRODS||[]).length||39),ptn:String(window.k50N?k50N():17)});$$('.st-g b[data-rk]').forEach(b=>{const m=String(RK[b.dataset.rk]==null?'':RK[b.dataset.rk]).match(/^(\d+)(.*)$/);if(m){b.dataset.n=m[1];b.dataset.suf=m[2];b.textContent=m[1]+m[2];}});}
const nums=$$('.st-g b[data-n]').map(b=>({b,to:+b.dataset.n,pad:+(b.dataset.pad||0),suf:b.dataset.suf||''}));
const fmt=(n,v)=>String(v).padStart(n.pad,'0')+n.suf;
if(!RM)nums.forEach(n=>{n.b.textContent=fmt(n,0);});
let cRun=0;
if($('.st-g'))new IntersectionObserver(es=>{if(RM)return;const e0=es[0];
 if(!e0.isIntersecting){if(e0.boundingClientRect.bottom<0||e0.boundingClientRect.top>innerHeight){cRun++;nums.forEach(n=>{n.b.textContent=fmt(n,0);});}return;}
 const id=++cRun,t0=performance.now();
 (function step(t){if(id!==cRun)return;const k=Math.min(1,(t-t0)/1700),e=1-Math.pow(1-k,3);nums.forEach(n=>{n.b.textContent=fmt(n,Math.round(n.to*e));});if(k<1)requestAnimationFrame(step);})(t0);},{threshold:[0,.35]}).observe($('.st-g'));

/* hero shrinks slightly as the page scrolls past it */
const vh=$('#vh');let vhq=false;
function vhShrink(){vhq=false;const r=vh.getBoundingClientRect(),p=Math.min(1,Math.max(0,-r.top/(r.height*.85)));
 vh.style.transform=p>0?'scale('+(1-.075*p).toFixed(4)+')':'';vh.style.clipPath=p>0?'inset(0 round '+(p*28).toFixed(1)+'px)':'';}
if(!RM){addEventListener('scroll',()=>{if(!vhq){vhq=true;requestAnimationFrame(vhShrink);}},{passive:true});vhShrink();}

/* expertise cards and product axes from the shared catalogue data */
const UA_IMG=['ortopedi','noroloji','uroloji','kadin-sagligi','estetik','gogus','oftalmoloji','veteriner','diger'];
const UA_IC=['<circle cx="12" cy="12" r="9"/><path d="M8 8.5c2 1 2 3 0 4M16 11.5c-2 1-2 3 0 4M9 12.5h6"/>','<path d="M9 4a3 3 0 0 0-3 3 3 3 0 0 0-2 5 3 3 0 0 0 2 5 3 3 0 0 0 6 1V5a3 3 0 0 0-3-1zM15 4a3 3 0 0 1 3 3 3 3 0 0 1 2 5 3 3 0 0 1-2 5 3 3 0 0 1-6 1"/>','<circle cx="12" cy="12" r="9"/><path d="M5 9c4 1 10 1 14 0M5 15c4-1 10-1 14 0"/>','<path d="M12 3c3 4 6 7 6 11a6 6 0 0 1-12 0c0-4 3-7 6-11z"/>','<circle cx="12" cy="9" r="5"/><path d="M12 14v7M9 18h6"/>','<path d="M12 3v8M12 11c-1 1.2-2.4 1.8-3.6 2M12 11c1 1.2 2.4 1.8 3.6 2"/><path d="M8.6 6.5C6 6.5 4 10.5 4 15.5c0 2.2 1.1 3.5 2.6 3.5 2 0 3.4-1.2 3.4-3.5V9.2c0-1.7-.5-2.7-1.4-2.7zM15.4 6.5C18 6.5 20 10.5 20 15.5c0 2.2-1.1 3.5-2.6 3.5-2 0-3.4-1.2-3.4-3.5V9.2c0-1.7.5-2.7 1.4-2.7z"/>','<path d="M2.5 12S6 6 12 6s9.5 6 9.5 6-3.5 6-9.5 6-9.5-6-9.5-6z"/><circle cx="12" cy="12" r="3"/>','<circle cx="6" cy="10" r="1.8"/><circle cx="10" cy="6" r="1.8"/><circle cx="14" cy="6" r="1.8"/><circle cx="18" cy="10" r="1.8"/><path d="M12 11c-3 0-5.5 3.4-5.5 6a2.5 2.5 0 0 0 3.6 2.2c1.2-.5 2.6-.5 3.8 0a2.5 2.5 0 0 0 3.6-2.2c0-2.6-2.5-6-5.5-6z"/>','<circle cx="12" cy="12" r="9"/><path d="M12 8v8M8 12h8"/>'];
function homeData(){
 const portfolio=document.querySelector('.hp-f img');if(portfolio&&window.IF_CMS&&IF_CMS.home_product_image)portfolio.src=IF_CMS.home_product_image;

 const D=window.IFD;if(!D)return;const L=(window.IF&&IF.lang)||'tr',CA=D.CA[L]||D.CA.en,AX=D.AX[L]||D.AX.en;
 const g=$('#uaG');if(g){const was=!!g.querySelector('.in');g.innerHTML='';CA.forEach((n,i)=>{const a=document.createElement('a');a.href=IFU.alan(i);a.className='ua-c'+(UA_IMG[i]?'':' noimg');a.setAttribute('data-rv',i%3===0?'left':i%3===2?'right':'up');a.style.setProperty('--i',i%3+Math.floor(i/3));if(was)a.classList.add('in');io.observe(a);
  a.innerHTML=(UA_IMG[i]?'<img src="'+(window.IF_BASE||'')+'media/brans/'+UA_IMG[i]+'-kart.webp'+'" alt="" loading="lazy" decoding="async" width="1200" height="1490">':'<svg class="ua-ic" viewBox="0 0 24 24" aria-hidden="true">'+UA_IC[i]+'</svg>')+'<span class="ua-x"><svg class="ua-i" viewBox="0 0 24 24" aria-hidden="true">'+UA_IC[i]+'</svg><span class="ua-tt"><b></b><small></small></span><i aria-hidden="true">→</i></span>';
  IF_CA2(a.querySelector('b'),n);{const s2=((D.CA2||{})[L]||(D.CA2||{}).en||[])[i]||'',sm=a.querySelector('.ua-tt small');if(s2)sm.textContent=s2;else sm.remove();}g.appendChild(a);});}
 const l=$('#hpL');if(l){const was=!!l.querySelector('.in');l.innerHTML='';AX.forEach((n,i)=>{const c=D.PRODS.filter(p=>pIn(p,i)).length;const li=document.createElement('li');li.innerHTML='<a href="'+IFU.ax(i)+'"><b></b><span aria-hidden="true">→</span></a>';li.querySelector('b').textContent=n;li.dataset.rv='up';li.style.setProperty('--i',i+2);if(was)li.classList.add('in');io.observe(li);l.appendChild(li);});}
 const nu=$('#nvUa');if(nu){nu.innerHTML='';CA.forEach((n,i)=>{const a=document.createElement('a');a.href=IFU.alan(i);IF_CA2(a,n);nu.appendChild(a);});const al=document.createElement('a');al.href=IFU.alan(-1);al.className='nv-all';al.textContent=tr('all_areas');nu.appendChild(al);}
 const nh=$('#nvHp');if(nh){nh.innerHTML='';AX.forEach((n,i)=>{const a=document.createElement('a');a.href=IFU.ax(i);a.textContent=n;nh.appendChild(a);});const al=document.createElement('a');al.href=IFU.ax(-1);al.className='nv-all';al.textContent=tr('all_prods');nh.appendChild(al);}
 if(typeof renderAlan==='function')renderAlan();
 const kw=$('#kwT');if(kw){kw.innerHTML='';[0,1].forEach(()=>AX.concat(CA).forEach(n=>{const sp=document.createElement('span');sp.textContent=IF_CAc(n);kw.appendChild(sp);}));}
}
homeData();


/* v3: staggered children, headings rising word by word, colour bands opening while scrolling */
[['.hc','.hc-c'],['.st-g','div'],['.bl-g','article'],['.bk-g','figure'],['.fq-l','details'],['.ev-up ul','li']].forEach(([p,c])=>$$(p).forEach(par=>[...par.children].forEach((el,i)=>{if(!el.matches(c))return;if(!el.dataset.rv){el.dataset.rv='up';io.observe(el);}el.style.setProperty('--i',i);})));
const WSEL='.hs-h h2,.st-h h2,.hp-t h2,.lb-t h2,.pt-head h2,.pg h1';
function splitWords(){if(RM)return;$$(WSEL).forEach(h=>{if(h.querySelector('.wd'))return;let n=0;
 const walk=node=>[...node.childNodes].forEach(ch=>{if(ch.nodeType===3){const fr=document.createDocumentFragment();ch.textContent.split(/(\s+)/).forEach(p=>{if(!p)return;if(/^\s+$/.test(p)){fr.appendChild(document.createTextNode(p));return;}const w=document.createElement('span');w.className='wd';const x=document.createElement('span');x.textContent=p;x.style.setProperty('--w',n++);w.appendChild(x);fr.appendChild(w);});ch.replaceWith(fr);}else if(ch.nodeType===1)walk(ch);});
 walk(h);});}
splitWords();
const bio=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting)e.target.classList.add('bin');}),{threshold:0,rootMargin:'0px 0px -22% 0px'});
const bioOut=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting&&!RM)e.target.classList.remove('bin');}),{threshold:0});
$$('.band').forEach(b=>bioOut.observe(b));
$$('.band').forEach(b=>bio.observe(b));


/* tabs: Bilim (#bilim, #sss) and Güncel (#guncel, #etkinlikler, #blog) are pages of their own; everything else is the home page */
const VIEWS={bilim:'vBilim',kurul:'vBilim',sss:'vBilim',guncel:'vGuncel',etkinlikler:'vGuncel',blog:'vGuncel',uretim:'vUretim',iletisim:'vIletisim'},PAGEH={bilim:1,guncel:1,uretim:1,iletisim:1},siteEl=$('.site');
var alanI=-1;
function renderAlan(){const D=window.IFD;if(!D||alanI<0)return;const L=IF.lang||'tr',CA=D.CA[L]||D.CA.en,AX=D.AX[L]||D.AX.en;
 {const s2=((D.CA2||{})[L]||(D.CA2||{}).en||[])[alanI]||'',hh=$('#alH');IF_CA2(hh,CA[alanI]);if(s2){const sp=document.createElement('span');sp.className='al-h2';sp.textContent=s2;hh.appendChild(sp);}}{const ap=$('#alH').nextElementSibling;if(ap&&ap.tagName==='P'){ap.removeAttribute('data-t');const t=tr('al_p'+alanI);ap.innerHTML=t&&t!=='al_p'+alanI?t:tr('ua_p');}}const g=$('#alG');g.innerHTML='';
 D.AXCA.forEach((areas,ax)=>{if(!D.PRODS.some(p=>pIn(p,ax)&&pCA(p).includes(alanI)))return;const h=document.createElement('h3');h.textContent=AX[ax];g.appendChild(h);const gr=document.createElement('div');gr.className='uc-g al-cards';
  gr.innerHTML=D.PRODS.map((p,i)=>({p,i})).filter(o=>pIn(o.p,ax)&&pCA(o.p).includes(alanI)).map(o=>ucCard(o.p,o.i,L,AX)).join('');g.appendChild(gr);});
 const o=$('#alO');o.innerHTML='';CA.forEach((n,i)=>{if(i===alanI)return;const a=document.createElement('a');a.href=IFU.alan(i);a.innerHTML='<span></span>';IF_CA2(a.firstChild,n);o.appendChild(a);});}
function closeNav(){siteEl.classList.remove('nav-open');document.documentElement.classList.remove('nav-lock');$('#nvBurger').setAttribute('aria-expanded','false');$$('.nv.open').forEach(n=>{n.classList.remove('open');n.firstElementChild.setAttribute('aria-expanded','false');});}
function route(first){const h=decodeURIComponent(location.hash.slice(1));if(h==='pro')return;closeNav();
 const am=/^alan-(\d)$/.exec(h);let v=VIEWS[h]||'';if(am&&+am[1]<6){v='vAlan';alanI=+am[1];renderAlan();}
 const was=siteEl.classList.contains('on-view')?($$('.view').find(x=>!x.hidden)||{}).id:'';
 $$('.view').forEach(x=>{x.hidden=x.id!==v;});siteEl.classList.toggle('on-view',!!v);
 $$('.site-top .pub-nav a[data-nav]').forEach(a=>{const on=a.dataset.nav===v;a.classList.toggle('on',on);if(on)a.setAttribute('aria-current','page');else a.removeAttribute('aria-current');});
 const tgt=h&&!PAGEH[h]&&!am?document.getElementById(h):null;
 if(v||was){requestAnimationFrame(()=>{if(tgt)tgt.scrollIntoView({behavior:'auto',block:'start'});else scrollTo({top:siteEl.getBoundingClientRect().top+scrollY-12,behavior:'auto'});});}
 if(v){$$('#'+v+' [data-rv]').forEach(el=>el.classList.remove('in'));}
}

/* menus: click opens on touch, the burger opens the full menu on small screens */
$$('.nv-tg').forEach(t=>t.addEventListener('click',e=>{const n=t.parentElement,o=!n.classList.contains('open');$$('.nv.open').forEach(x=>{x.classList.remove('open');const g=x.querySelector('.nv-tg');if(g)g.setAttribute('aria-expanded','false');});n.classList.toggle('open',o);t.setAttribute('aria-expanded',o);e.stopPropagation();}));
document.addEventListener('click',e=>{if(!e.target.closest('.nv'))$$('.nv.open').forEach(x=>{x.classList.remove('open');const g=x.querySelector('.nv-tg');if(g)g.setAttribute('aria-expanded','false');});});
$('#nvBurger').addEventListener('click',()=>{const o=!siteEl.classList.contains('nav-open');if(!o){closeNav();return;}siteEl.classList.add('nav-open');document.documentElement.classList.add('nav-lock');$('#nvBurger').setAttribute('aria-expanded','true');});
$('#pubNav').addEventListener('click',e=>{if(e.target.closest('a,[data-cat]'))closeNav();});
addEventListener('keydown',e=>{if(e.key==='Escape')closeNav();});
/* Güncel filters */
$$('#gnF button').forEach(b=>b.addEventListener('click',()=>{const f=b.dataset.f;$$('#gnF button').forEach(x=>x.setAttribute('aria-pressed',x===b));
 $$('#vGuncel [data-k]').forEach(el=>{const k=el.dataset.k;el.hidden=!(f==='all'||k===f||(k==='bl'&&f!=='ev'));});}));
/* cell on phones and tablets: numbered tabs and a swipeable strip, in step with the markers on the cell */
{const tabs=$('#ocTabs'),strip=$('#ocs'),cards=$$('#ocs .oc-c');
 const go=k=>{const c=cards.find(x=>x.dataset.o===k);if(c&&innerWidth<1180)strip.scrollTo({left:c.offsetLeft-(strip.clientWidth-c.offsetWidth)/2,behavior:RM?'auto':'smooth'});};
 cards.forEach((c,i)=>{const b=document.createElement('button');b.type='button';b.dataset.o=c.dataset.o;b.textContent=String(i+1).padStart(2,'0');b.setAttribute('aria-label',c.querySelector('b').textContent||(String(i+1).padStart(2,'0')));b.addEventListener('click',()=>go(c.dataset.o));tabs.appendChild(b);});
 const act=k=>{IF.mobKey=k;[...tabs.children].forEach(b=>b.classList.toggle('on',b.dataset.o===k));if(innerWidth<1180)cards.forEach(c=>c.classList.toggle('on',c.dataset.o===k));};
 const sio=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting&&innerWidth<1180)act(e.target.dataset.o);}),{root:strip,threshold:.6});cards.forEach(c=>sio.observe(c));
 $('#stage').addEventListener('click',e=>{const m=e.target.closest('.mk');if(m)go(m.dataset.o);});
 if(innerWidth<1180)act('o_nuc');}
/* hovering or focusing a cell card lights up its marker on the cell */
$$('.oc-c').forEach(c=>{const on=v=>{const m=document.querySelector('.mk[data-o="'+c.dataset.o+'"]');if(m)m.classList.toggle('hl',v);};
 c.addEventListener('mouseenter',()=>on(true));c.addEventListener('mouseleave',()=>on(false));c.addEventListener('focus',()=>on(true));c.addEventListener('blur',()=>on(false));});

/* scroll progress */
{const pg=$('#prog');let q=false;const up=()=>{q=false;const m=document.documentElement.scrollHeight-innerHeight;pg.style.transform='scaleX('+(m>0?Math.min(1,scrollY/m):0).toFixed(4)+')';};
 addEventListener('scroll',()=>{if(!q){q=true;requestAnimationFrame(up);}},{passive:true});up();}

/* back to top */
const tt=$('#totop');addEventListener('scroll',()=>tt.classList.toggle('show',scrollY>560),{passive:true});

/* ===================== v2: sayfa yönlendirme, sayfa yolu, ürün sayfası, dil seçici ===================== */
const P=IFU.page,D2=()=>window.IFD;
const esc2=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const VMAP={uzmanlik:'vUzmanlik',urunler:'vUrunler',uretim:'vUretim',bilim:'vBilim',guncel:'vGuncel',iletisim:'vIletisim',hakkimizda:'vHakkimizda',kvkk:'vYasal'};
const SEC={uzmanlik:'uzmanlik',urunler:'urunler',uretim:'uretim',hakkimizda:'kurumsal',bilim:'bilim',guncel:'iletisim',iletisim:'iletisim'};
let curView='';
document.documentElement.classList.add('v2');

function v2route(){
 let v=VMAP[P]||'';
 if(P==='uzmanlik'){const a=IFU.AL.indexOf(new URLSearchParams(location.search).get('alan')||'');alanI=a;if(a>=0){v='vAlan';renderAlan();}}
 curView=v;
 $$('.view').forEach(x=>{x.hidden=x.id!==v;});
 siteEl.classList.toggle('on-view',!!v);
 const sec=SEC[P]||'';
 $$('.site-top [data-sec]').forEach(n=>{const on=n.dataset.sec===sec;n.classList.toggle('cur',on);const t=n.matches('a')?n:n.querySelector('.nv-t');if(t){if(on)t.setAttribute('aria-current','page');else t.removeAttribute('aria-current');}});
}

/* ---- ürünler sayfası: eksen, klinik alan ve arama; ürün ayrıntısı aynı sayfada, her durumun kendi adresi var ---- */
const UC={ax:-1,ca:-1,q:'',urun:-1,s:''};
/* Revize 7: alt kategori (?alt=kas-iskelet-sistemi); eski "genital-estetik" grubu Hyaluronik Asitler › Genital Estetik'e gider */
const SUBS=()=>(D2()&&D2().AXSUB)||{},subOf=ax=>Object.keys(SUBS()).filter(k=>SUBS()[k][0]===ax);
function ucRead(){const q=new URLSearchParams(location.search),PR=D2().PRODS;let ek=q.get('eksen')||'',al=q.get('alt')||'';if(ek==='genital-estetik'){ek=IFU.AXS[2];al='genital-estetik';}UC.ax=IFU.AXS.indexOf(ek);UC.s=UC.ax>=0&&SUBS()[al]&&SUBS()[al][0]===UC.ax?al:'';UC.ca=IFU.AL.indexOf(q.get('alan')||'');const u=q.get('urun');UC.urun=u?PR.findIndex(p=>IFU.slug(p.n)===((window.SLU51&&SLU51[u])||u)):-1;}
function ucHref(o){o=o||{};const s=Object.assign({ax:UC.ax,ca:UC.ca,urun:-1,s:('ax' in o)?'':UC.s},o),q=new URLSearchParams();
 if(s.urun>=0)q.set('urun',IFU.slug(D2().PRODS[s.urun].n));else{if(s.ax>=0)q.set('eksen',IFU.AXS[s.ax]);if(s.ax>=0&&s.s)q.set('alt',s.s);if(s.ca>=0)q.set('alan',IFU.AL[s.ca]);}
 const qo={};q.forEach((v,k)=>{qo[k]=v;});return IFU.q(IFU.U.urunler,qo);}
function ucCard(p,i,L,AX){const AXC=IF.AXC||[],open=!!p.open;
 const art=p.img?'<span class="uc-art" aria-hidden="true"><img class="uc-ci" src="'+esc2(p.img)+'" alt="" loading="lazy" decoding="async"></span>'
  :'<span class="uc-art uc-soon" aria-hidden="true"><i></i><em>'+esc2(tr('img_soon'))+'</em></span>';
 const bd=(p.pr?'<em class="uc-bd pr">'+esc2(tr('bdg_pr'))+'</em>':'')+(p.nw?'<em class="uc-bd nw">'+esc2(tr('bdg_nw'))+'</em>':'');
 return '<a class="uc-c'+(p.img?' has-img':' no-img')+'" data-axis="'+p.a+'" href="'+ucHref({urun:i})+'" style="--tc:'+(AXC[p.a]||'#17707A')+'">'+art+(bd?'<span class="uc-bds">'+bd+'</span>':'')+'<span class="uc-t">'+esc2(AX[p.a])+'</span><b>'+k37Nm(k44N(p.n))+k71E(p.n)+'</b><span class="uc-acc'+(open?' open':'')+'"><span class="l">'+esc2(tr(open?'cat_pub':'cat_pro'))+'</span><span class="s">'+esc2(tr(open?'cat_pub_s':'cat_pro_s'))+'</span></span><span class="uc-go" aria-hidden="true">→</span></a>';}

function renderUC(){
 if(P!=='urunler')return;
 const L=IF.lang||'tr',D=D2(),AX=D.AX[L]||D.AX.en,CA=D.CA[L]||D.CA.en,PR=D.PRODS,AXC=IF.AXC||[];
 const det=UC.urun>=0;
 $('#ucBar').hidden=det;{const s=$('#ucSub');if(s&&det)s.hidden=true;}$('#ucCa').hidden=det;$('#ucN').hidden=det;$('#ucG').hidden=det;$('#ucD').hidden=!det;if(window.k58Grp)k58Grp(!det&&IFU.AXS[UC.ax]==='biodekontaminant'&&!UC.q.trim());if(window.k79Grp)k79Grp(!det&&IFU.AXS[UC.ax]==='hipsafe'&&!UC.q.trim());
 const h=$('#ucH'),ey=$('#ucEy'),pp=$('#ucP');
 if(det){const p=PR[UC.urun];h.textContent=p.n;ey.textContent='/ '+AX[p.a]+(p.s&&SUBS()[p.s]?' › '+tr(SUBS()[p.s][1]):'');const ds=p.d&&(p.d[L]||p.d.en||p.d.tr);pp.textContent=ds||tr('d_lede').replace('{n}',p.n).replace('{a}',AX[p.a]);}
 else{h.textContent=UC.ax>=0?AX[UC.ax]:tr('nav3');ey.textContent=tr('hp_ey');const axp=UC.ax>=0?tr('ax_p'+UC.ax):'';pp.textContent=axp&&axp!=='ax_p'+UC.ax?axp:tr('uc_p');}
 if(!det){
  if(UC.ax>=0&&UC.ca>=0&&!PR.some(p=>k68.m(p,UC.ax,UC.ca,UC.s)))UC.ca=-1;
  const ax=$('#ucAx');ax.innerHTML='';
  const chip=(label,href,on,cls)=>{const a=document.createElement('a');a.href=href;a.className='chip'+(cls?' '+cls:'');a.textContent=label;if(on)a.setAttribute('aria-current','true');return a;};
  {const lb=document.createElement('span');lb.className='lab';lb.textContent=tr('k40_grp');ax.appendChild(lb);}ax.appendChild(chip(tr('cat_all'),ucHref({ax:-1}),UC.ax<0));
  {const O=k68.off(PR,UC.ax,UC.ca,'',AX.length,CA.length);AX.forEach((n,i)=>{const cf=UC.ca>=0&&!PR.some(p=>k68.m(p,i,UC.ca,''));const c=chip(n,ucHref(cf?{ax:i,ca:-1}:{ax:i}),UC.ax===i);if(O.a.has(i))k68.dis(c);ax.appendChild(c);});}
  {let sb=$('#ucSub');const ks=UC.ax>=0?subOf(UC.ax):[];if(!sb){sb=document.createElement('div');sb.id='ucSub';sb.className='uc-sub';$('#ucBar').after(sb);}sb.hidden=ks.length<2;sb.innerHTML='';
   if(ks.length>1){sb.appendChild(chip(tr('cat_all'),ucHref({ax:UC.ax,s:''}),!UC.s,'sm'));ks.forEach(k=>sb.appendChild(chip(tr(SUBS()[k][1]),ucHref({ax:UC.ax,s:k}),UC.s===k,'sm')));}}
  const ca=$('#ucCa');ca.innerHTML='<span class="lab">'+esc2(tr('cat_ca'))+'</span>';
  ca.appendChild(chip(tr('cat_all'),ucHref({ca:-1}),UC.ca<0,'sm'));
  const O68=k68.off(PR,UC.ax,UC.ca,UC.s,AX.length,CA.length);CA.forEach((n,i)=>{if(k78E(i)&&UC.ca!==i)return;const cf=UC.ax>=0&&!PR.some(p=>k68.m(p,UC.ax,i,UC.s));const c=chip(IF_CA1(n),ucHref(cf?{ca:i,ax:-1}:{ca:i}),UC.ca===i,'sm');if(O68.c.has(i))k68.dis(c);if(IF_CAs(n))c.title=IF_CAs(n);ca.appendChild(c);});
  const q=UC.q.trim().toLocaleLowerCase(L);
  const list=PR.map((p,i)=>({p,i})).filter(({p})=>(UC.ax<0||pIn(p,UC.ax))&&(!UC.s||p.s===UC.s)&&(UC.ca<0||pCA(p).includes(UC.ca))&&(!q||p.n.toLocaleLowerCase(L).includes(q)));
  $('#ucN').textContent=tr('cat_n').replace('{n}',list.length);
  /* grup seçiliyse alt kategoriler başlıkla: önce alt kategorisi olmayanlar, sonra her alt kategori */
  const ks=UC.ax>=0&&!q?subOf(UC.ax):[],grp=ks.length&&list.some(o=>o.p.s);
  $('#ucG').classList.toggle('uc-grp',!!grp||(UC.ax<0&&list.length>0));
  $('#ucG').innerHTML=!list.length?'':grp?[''].concat(ks).map(k=>{const L2=list.filter(o=>(o.p.s||'')===k&&(!k||o.p.a===UC.ax));if(!k&&UC.ax>=0)L2.push(...list.filter(o=>o.p.a!==UC.ax&&!L2.includes(o)));return L2.length?(k?'<h2 class="uc-sh">'+esc2(tr(k==='genital-estetik'&&tr('k58_gen_h')!=='k58_gen_h'?'k58_gen_h':SUBS()[k][1]))+'</h2>':'')+'<div class="uc-gg">'+L2.map(({p,i})=>ucCard(p,i,L,AX)).join('')+'</div>':'';}).join(''):(UC.ax<0?k68.uc(list,o=>ucCard(o.p,o.i,L,AX)):list.map(({p,i})=>ucCard(p,i,L,AX)).join(''));
  if(!list.length)$('#ucG').innerHTML='<div class="uc-empty"><p>'+esc2(tr('cat_empty'))+'</p><a class="b-sec" href="'+IFU.U.urunler+'">'+esc2(tr('all_prods'))+'</a></div>';
 }else{
  const p=PR[UC.urun],axn=AX[p.a],open=!!p.open;
  const areas=IF_CAl(pCA(p),CA,i=>IFU.alan(i),esc2);
  const pc=pCA(p),all=PR.map((x,i)=>({x,i})).filter(o=>o.i!==UC.urun),dv=x=>/^(hipsafe|wellisair|nuvohla)/i.test(x.n),gs=(a,b)=>(b.x.img?1:0)-(a.x.img?1:0),same=all.filter(o=>o.x.a===p.a).sort(gs),near=dv(p)?[]:all.filter(o=>o.x.a!==p.a&&!dv(o.x)&&pCA(o.x).some(c=>pc.includes(c))).sort(gs);const more=same.concat(near).slice(0,4);
  $('#ucD').innerHTML=
   '<a class="uc-back" href="'+ucHref({ax:p.a,ca:-1})+'"><i aria-hidden="true">←</i><span>'+esc2(axn)+'</span></a>'+
   '<div class="uc-dg"><div class="uc-vis'+(p.img?' has-img':'')+'" style="--tc:'+(AXC[p.a]||'#17707A')+(/^https?:/.test(p.img||'')?';--im:url(&quot;'+esc2(encodeURI(p.img))+'&quot;)':'')+'">'+(p.img?'<img src="'+esc2(p.img)+'" alt="'+esc2(p.n)+'" loading="lazy">':'<div class="uc-soon" aria-hidden="true"><i></i><em>'+esc2(tr('img_soon'))+'</em></div>')+'<small>'+esc2(axn)+'</small><span>'+esc2(p.n)+'</span></div>'+
   '<div class="uc-info"><dl class="uc-meta"><div><dt>'+esc2(tr('d_ax'))+'</dt><dd><a href="'+ucHref({ax:p.a,ca:-1})+'">'+esc2(axn)+'</a></dd></div>'+
   '<div><dt>'+esc2(tr('d_ca'))+'</dt><dd class="uc-areas">'+areas+'</dd></div><div><dt>'+esc2(tr('d_lang'))+'</dt><dd>TR · EN</dd></div></dl>'+
   (open?'<div class="uc-box open"><h2>'+tr('op_t')+'</h2><p>'+tr('op_b')+'</p><button type="button" class="b-pri" data-gate><span>'+esc2(tr('pd_cta'))+'</span><span class="o"></span></button></div>'
        :'<div class="uc-box lock"><h2>'+esc2(tr('k36_lk_t'))+'</h2><p>'+esc2(tr('k36_lk_b'))+'</p><button type="button" class="b-pri" id="ucGate"><span>'+esc2(tr('k36_lk_go'))+'</span><span class="o"></span></button></div>')+
   '</div></div>'+
   (more.length?'<div class="uc-more"><h2>'+esc2(tr('uc_sim'))+'</h2><div class="uc-g">'+more.map(o=>ucCard(o.x,o.i,L,AX)).join('')+'</div></div>':'');
  const g=$('#ucGate');if(g)g.addEventListener('click',()=>{IF.after=p.n;IF.openGate();});ucExtra(p,L);if(window.k20Lock)k20Lock(p);k36Det(p,L,axn);if(window.k51Det)k51Det(p,L);
 }
}

/* Revize 36: ürün detay şablonu — alanlar ürün verisinden (p.k36 ya da UD36[ad]); boş alanın bloğu çizilmez */
const UD36={'ArthroPlus Kit':{slg:'k36_ap_slg',d:'k36_ap_d',
 faz:[['k36_ap_f1g','k36_ap_f1t','k36_ap_f1a'],['k36_ap_f2g','k36_ap_f2t','k36_ap_f2a']],
 oz:[['seq','k36_ap_o1t','k36_ap_o1d'],['syn','k36_ap_o2t','k36_ap_o2d'],['tgt','k36_ap_o3t','k36_ap_o3d'],['doc','k36_ap_o4t','k36_ap_o4d']]}};
const IC36={seq:'<circle cx="6" cy="12" r="3.2"/><circle cx="18" cy="12" r="3.2"/><path d="M9.6 12h4.8M12.6 9.8l2 2.2-2 2.2"/>',
 syn:'<path d="M12 3.5l7 2.8v5.2c0 4.3-3 7.6-7 9-4-1.4-7-4.7-7-9V6.3z"/><path d="M8.8 12.2l2.2 2.2 4.4-4.6"/>',
 tgt:'<circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="4.4"/><circle cx="12" cy="12" r="1.2"/>',
 doc:'<path d="M7 3.5h7l4 4V20.5H7z"/><path d="M14 3.5v4h4M9.5 12.5h6M9.5 15.5h6M9.5 9.5h2.5"/>'};
function k36Det(p,L,axn){const D=$('#ucD');if(!D)return;
 const x=Object.assign({},UD36[p.n]||UD36[p.n0]||{},(window.UD51&&UD51[p.n])||{},p.k36||{}),tv=k=>{if(!k)return'';const v=tr(k);return v&&v!==k?v:'';},R=['I','II','III','IV'];
 const sb=p.s&&SUBS()[p.s]?tr(SUBS()[p.s][1]):'',ey=[axn,sb].filter(Boolean).join(' · ');
 const ds=tv(x.d)||(p.d&&(p.d[L]||p.d.en||p.d.tr))||tr('d_lede').replace('{n}',p.n).replace('{a}',axn),slg=tv(x.slg);
 const faz=(x.faz||[]).map((f,i)=>({g:tv(f[0]),t:tv(f[1]),a:tv(f[2]),i})).filter(f=>f.g||f.t);
 const oz=(x.oz||[]).map(o=>({ic:IC36[o[0]]||IC36.doc,t:tv(o[1]),d:tv(o[2])})).filter(o=>o.t);
 const info=D.querySelector('.uc-info'),dg=D.querySelector('.uc-dg'),box=D.querySelector('.uc-box');if(!info||!dg)return;
 D.insertAdjacentHTML('afterbegin','<nav class="k36-bc" aria-label="'+esc2(tr('bc_l')!=='bc_l'?tr('bc_l'):'Sayfa yolu')+'"><ol></ol></nav>');
 setTimeout(()=>{const s=document.querySelector('#vUrunler .pg-det .bc ol'),t=D.querySelector('.k36-bc ol');if(s&&t)t.innerHTML=s.innerHTML;},0);
 info.insertAdjacentHTML('afterbegin','<div class="k36-hd"><p class="k36-ey">'+esc2(ey)+'</p><h1 class="k36-h">'+k37Nm(k44N(p.n))+k71E(p.n)+'</h1>'
  +(slg?'<p class="k36-slg">'+esc2(slg)+'</p>':'')+'<p class="k36-p">'+esc2(ds)+'</p></div>'
  +(faz.length?'<ol class="k36-faz">'+faz.map(f=>'<li><span class="k36-fn">'+esc2(tr('k36_faz')+' '+R[f.i])+'</span>'+(f.g?'<b>'+esc2(f.g)+'</b>':'')
     +(f.t?'<strong>'+esc2(f.t)+'</strong>':'')+(f.a?'<small>'+esc2(f.a)+'</small>':'')+'</li>').join('')+'</ol>':'')
  +'<div class="k36-cta"><a class="b-pri k36-num" href="'+esc2((U=>U+(U.includes('?')?'&':'?'))((window.IF_URLS&&IF_URLS.iletisim)||'iletisim.html')+'urun='+encodeURIComponent(p.n)+'#form')+'"><span>'+esc2(tr('k36_num'))+'</span><span class="o"></span></a>'
  +((p.docs||[]).some(d=>d&&+d.ty===2&&d.url)?'<button type="button" class="k36-bro"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 4v11M7.5 10.5 12 15l4.5-4.5M5 19.5h14"/></svg><span>'+esc2(tr('k36_bro'))+'</span></button>'
   :'<a class="k36-bro k94-t" href="'+esc2((U=>U+(U.includes('?')?'&':'?'))((window.IF_URLS&&IF_URLS.iletisim)||'iletisim.html')+'urun='+encodeURIComponent(p.n)+'&konu=brosur#form')+'"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 6h16v12H4zM4.500 6.500 12 13l7.500-6.500"/></svg><span>'+esc2(tr('k94_bro'))+'</span></a>')+'</div>');
 const bro=info.querySelector('button.k36-bro');if(bro)bro.addEventListener('click',()=>{IF.after=p.n;IF.openGate();});
 let at=dg;
 if(oz.length){dg.insertAdjacentHTML('afterend','<section class="k36-band" aria-labelledby="k36OzH"><h2 class="k36-sr" id="k36OzH">'+esc2(tr('k36_oz_h'))+'</h2><div class="k36-oz">'
   +oz.map(o=>'<div class="k36-oc"><span class="k36-oi"><svg viewBox="0 0 24 24" aria-hidden="true">'+o.ic+'</svg></span><h3>'+esc2(o.t)+'</h3>'+(o.d?'<p>'+esc2(o.d)+'</p>':'')+'</div>').join('')+'</div></section>');
  at=dg.nextElementSibling;}
 if(box){box.classList.add('k36-lk');at.insertAdjacentElement('afterend',box);}
}
function ucGo(href,push){history[push?'pushState':'replaceState']({ifuc:1},'',href);ucRead();renderUC();crumbs();titleSync();pgMode();}
if(P==='urunler'){
 ['ucEy','ucP'].forEach(id=>{const e=$('#'+id);if(e)e.removeAttribute('data-t');});
 document.addEventListener('click',e=>{const a=e.target.closest('a[href]');if(!a||!IFU.same(a.href,'urunler')||e.defaultPrevented||e.button!==0||e.metaKey||e.ctrlKey||e.shiftKey||e.altKey)return;
  e.preventDefault();closeNav();
  /* filtre düğmeleri (eksen, klinik alan) sayfayı yerinde bırakır; ürün açılınca ya da başka yerden gelinince başa dönülür */
  const inFilter=!!a.closest('.uc-bar,.uc-ca,.uc-ax');const toProd=new URL(a.href).searchParams.has('urun');
  ucGo(a.href,true);if(!inFilter||toProd)scrollTo({top:0,behavior:'auto'});});
 $('#ucQ').addEventListener('input',e=>{UC.q=e.target.value;/* arama her zaman bütün ürünlerde: seçili grup/klinik alan sıfırlanır */if(UC.q.trim()&&(UC.ax>=0||UC.ca>=0)){UC.ax=-1;UC.ca=-1;history.replaceState({ifuc:1},'',IFU.U.urunler);crumbs();titleSync();}renderUC();});
 addEventListener('popstate',()=>{ucRead();renderUC();crumbs();titleSync();pgMode();});
}

/* ---- uzmanlık genel bakış: ana sayfadaki altı kartın aynısı ---- */
function renderUZ(){const g=$('#uzG');if(!g||P!=='uzmanlik')return;g.innerHTML='';$$('#uaG .ua-c').forEach(c=>{const k=c.cloneNode(true);k.removeAttribute('data-rv');k.classList.add('in');g.appendChild(k);});}
/* ---- hakkımızda: iş ortakları logoları (kayan banttaki logoların tekil kopyası) ---- */
/* Revize 12 · Kurumsal: iş ortakları sabit logo ızgarası (kayan şerit ana sayfada kalır), ürün sayısı listeden */
function renderHK12(){const g=$('#hkPt');if(!g||P!=='hakkimizda'||!g.classList.contains('k12-logos'))return false;
 const seen=new Set();g.innerHTML='';
 $$('#ptTrack .pt-l').forEach(l=>{if(l.getAttribute('aria-hidden')==='true')return;const im=l.querySelector('img'),key=im?im.getAttribute('src'):l.textContent;if(seen.has(key))return;seen.add(key);
  const c=document.createElement('div');c.className='k12-lg';if(im){const i=new Image();i.src=im.getAttribute('src');i.alt=im.alt||'';i.decoding='async';c.appendChild(i);}else c.textContent=l.textContent;g.appendChild(c);});
 {const n=null&&document.querySelector('#vHakkimizda .k12-n[data-auto=urun]'),PR=(window.IFD&&IFD.PRODS)||[];if(n&&PR.length)n.textContent=PR.length;}
 if(window.k22Mq)k22Mq(g);
 return true;}
function renderHK(){if(renderHK12())return;
 const g=$('#hkPt');if(!g||P!=='hakkimizda')return;
 const seen=new Set(),out=[];
 $$('#ptTrack .pt-l').forEach(l=>{if(l.getAttribute('aria-hidden')==='true')return;const im=l.querySelector('img'),key=im?im.getAttribute('src'):l.textContent;if(seen.has(key))return;seen.add(key);const c=l.cloneNode(true);c.removeAttribute('tabindex');out.push(c);});
 if(!out.length)return;
 if(g._filmObserver)g._filmObserver.disconnect();
 g.innerHTML='';g.classList.add('hk-film');
 const control=document.createElement('button');control.type='button';control.className='film-control';control.setAttribute('aria-pressed','false');
 const label=()=>{const stopped=g.classList.contains('is-paused');control.textContent=IF.lang==='tr'?(stopped?'Hareketi sürdür':'Hareketi durdur'):(stopped?'Resume motion':'Pause motion');control.setAttribute('aria-pressed',String(stopped));};
 control.onclick=()=>{g.classList.toggle('is-paused');label();};label();g.appendChild(control);
 const size=Math.ceil(out.length/3);
 for(let row=0;row<3;row++){
  const items=out.slice(row*size,(row+1)*size);if(!items.length)continue;
  const rail=document.createElement('div');rail.className='film-rail';
  const belt=document.createElement('div');belt.className='film-track';belt.style.setProperty('--film-duration',(100+row*12)+'s');
  for(let copy=0;copy<2;copy++){const group=document.createElement('div');group.className='film-group';
   if(copy){group.setAttribute('aria-hidden','true');}
   items.forEach(item=>{const c=item.cloneNode(true);c.querySelectorAll('img').forEach(i=>{i.loading='eager';});if(copy){c.tabIndex=-1;const im=c.querySelector('img');if(im)im.alt='';}group.appendChild(c);});belt.appendChild(group);}
  rail.appendChild(belt);g.appendChild(rail);
 }
 /* kayan bant: kart genişliği sabit (CSS --cw), grup genişliği = adet × (kart + boşluk); ölçüm yok, Safari'de de bindirme yok */
 g.querySelectorAll('.film-track').forEach(t=>{const n=t.querySelector('.film-group').children.length;t.style.setProperty('--n',n);});
 const sync=()=>g.classList.toggle('film-active',g.dataset.inview==='true'&&!document.hidden);
 g._filmObserver=new IntersectionObserver(es=>{g.dataset.inview=String(es[0].isIntersecting);sync();},{threshold:.05});g._filmObserver.observe(g);
 if(!g.dataset.visibilityBound){document.addEventListener('visibilitychange',sync);g.dataset.visibilityBound='1';}
 const sec=g.closest('.hk-pt');if(sec)sec.classList.add('in');
}

/* ---- sayfa yolu: her alt sayfada Ana sayfa › Bölüm › Ayrıntı ---- */
function crumbs(){
 $$('.bc').forEach(n=>n.remove());if(!curView)return;
 const L=IF.lang||'tr',D=D2(),CA=D.CA[L]||D.CA.en,AX=D.AX[L]||D.AX.en,items=[[tr('pg_home'),IFU.U.home]];
 if(P==='uzmanlik'){items.push([tr('nav2'),alanI>=0?IFU.U.uzmanlik:null]);if(alanI>=0)items.push([IF_CAc(CA[alanI]),null]);}
 else if(P==='urunler'){const deep=UC.ax>=0||UC.urun>=0;items.push([tr('nav3'),deep?IFU.U.urunler:null]);
  if(UC.urun>=0){const p=D.PRODS[UC.urun];items.push([AX[p.a],ucHref({ax:p.a,ca:-1})]);items.push([p.n,null]);}else if(UC.ax>=0)items.push([AX[UC.ax],null]);}
 else items.push([tr({uretim:'nav_ur',hakkimizda:'nav1',bilim:'nav4',guncel:'nav6',iletisim:'nav5',kvkk:'ft_kvkk'}[P]),null]);
 const nav=document.createElement('nav');nav.className='bc';nav.setAttribute('aria-label',tr('bc'));const ol=document.createElement('ol');
 items.forEach(([t,h])=>{const li=document.createElement('li');let e;if(h){e=document.createElement('a');e.href=h;}else{e=document.createElement('span');e.setAttribute('aria-current','page');}e.textContent=t;li.appendChild(e);ol.appendChild(li);});
 nav.appendChild(ol);const host=$('#'+curView+' .pg-in');if(host)host.insertBefore(nav,host.firstChild);
}
function titleSync(){const L=IF.lang||'tr',D=D2(),AX=D.AX[L]||D.AX.en,CA=D.CA[L]||D.CA.en;let t='';
 if(P==='uzmanlik')t=alanI>=0?IF_CAc(CA[alanI]):tr('nav2');
 else if(P==='urunler')t=UC.urun>=0?D.PRODS[UC.urun].n:(UC.ax>=0?AX[UC.ax]:tr('nav3'));
 else if(P!=='home')t=tr({uretim:'nav_ur',hakkimizda:'nav1',bilim:'nav4',guncel:'nav6',iletisim:'nav5',kvkk:'ft_kvkk'}[P]);
 document.title=t?t+' · Intrafarma':'Intrafarma';if(window.k80Meta)k80Meta();}

/* ---- üst çubuk: her zaman görünür; sayfa kayınca zemin alır ---- */
{const hdr=$('.site-top');const onS=()=>hdr.classList.toggle('scrolled',scrollY>8||P!=='home'&&scrollY>0);addEventListener('scroll',onS,{passive:true});onS();}

/* ---- dil seçici: tek yuvarlak düğme; üzerine gelince ya da dokununca diğer diller soldan sağa açılır ---- */
const lsw=$('#lsw'),lswC=$('#lswCur');
function lswSet(o){lsw.classList.toggle('open',o);lswC.setAttribute('aria-expanded',o);}
lswC.addEventListener('click',e=>{e.stopPropagation();lswSet(!lsw.classList.contains('open'));});
lsw.addEventListener('mouseenter',()=>{if(matchMedia('(hover: hover)').matches)lswSet(true);});
lsw.addEventListener('mouseleave',()=>{if(matchMedia('(hover: hover)').matches)lswSet(false);});
lsw.addEventListener('focusout',e=>{if(!lsw.contains(e.relatedTarget))lswSet(false);});
document.addEventListener('click',e=>{if(!e.target.closest('#lsw'))lswSet(false);});
addEventListener('keydown',e=>{if(e.key==='Escape')lswSet(false);});
$$('#lswOpts [data-lang]').forEach(b=>b.addEventListener('click',()=>{lswSet(false);lswC.focus({preventScroll:true});}));
function lswSync(){const L=IF.lang||'tr';$('#lswCode').textContent=L.toUpperCase();
 $$('#lswOpts [data-lang]').forEach(b=>{b.hidden=b.dataset.lang===L;});
 $$('.lsw-m [data-lang]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.lang===L));}

/* ---- dil değişince yeniden çiz (homeData ile aynı sinyal, ondan sonra çalışır) ---- */
function v2refresh(){renderUC();renderUZ();renderHK();crumbs();lswSync();titleSync();}
new MutationObserver(v2refresh).observe(document.documentElement,{attributes:true,attributeFilter:['lang']});

/* ---- alt sayfa başlığında dönen tek video (geniş ekran; hareket azaltılmışsa yalnız kapak görseli) ---- */
const PGV={urunler:'hero-urun',uretim:'hero-uretim',bilim:'hero-bilim',uzmanlik:'hero-laboratuvar',hakkimizda:'hero-laboratuvar',guncel:'hero-bilim',iletisim:'hero-laboratuvar'};
/* başlık boyu: büyük video yalnız Hakkımızda ve Üretim'de; ürün ayrıntısında video yok (ürünün kendi görseli hemen altta) */
function pgMode(){const pg=curView&&$('#'+curView+' .pg');if(!pg)return;pg.classList.toggle('pg-tall',P==='hakkimizda'||P==='uretim');pg.classList.toggle('pg-det',P==='urunler'&&UC.urun>=0);}
/* alt sayfa başlıkları: aynı videolar yerine sayfaya uygun görsellerin yavaş geçişli döngüsü (firma videoları gelene kadar) */
const PGI={urunler:['genis/hero-urun.webp','genis/portfolio-regenflex-studio.webp','genis/intrafarma-flakon-paket-1200.webp'],
 uretim:['genis/hero-uretim.webp','genis/regenyal-laboratuvar.webp','genis/hero-laboratuvar.webp'],
 bilim:['genis/hero-bilim.webp','genis/hero-laboratuvar.webp','genis/regenyal-laboratuvar.webp'],
 guncel:['genis/hero-bilim.webp','genis/regenyal-laboratuvar.webp','genis/hero-laboratuvar.webp'],
 uzmanlik:['brans/ortopedi-banner.webp','brans/noroloji-banner.webp','brans/uroloji-banner.webp','brans/kadin-sagligi-banner.webp','brans/estetik-banner.webp','brans/gogus-banner.webp','brans/oftalmoloji-banner.webp','brans/veteriner-banner.webp','brans/diger-banner.webp'],
 hakkimizda:['genis/hero-laboratuvar.webp','genis/hero-uretim.webp','genis/regenyal-laboratuvar.webp'],
 iletisim:['genis/lab-eldiven.webp','genis/hero-laboratuvar.webp']};
/* Revize 5: döngü videoları (media/video/<ad>-loop.mp4 + <ad>-poster.jpg). Otomatik, sessiz, döngülü, satır içi.
   Telefonda (≤760 px), "hareketi azalt" açıkken ve veri tasarrufunda video yüklenmez, yalnızca poster görünür; ekran dışındayken durur.
   WordPress: Bölüm görselleri → her bölüm için "Video (MP4)" ve "Poster" alanları → IF_CMS.orn.video = {uretim:{mp4,poster}, …} */
const PGVID={uretim:'uretim',bilim:'bilim'};
function loopMedia(k){const B=window.IF_BASE||'',O=((window.IF_CMS&&IF_CMS.orn&&IF_CMS.orn.video)||{})[k]||{};
 const mp4=O.mp4||B+'media/video/'+k+'-loop.mp4',po=O.poster||B+'media/video/'+k+'-poster.jpg';
 const still=matchMedia('(max-width:760px)').matches||matchMedia('(prefers-reduced-motion: reduce)').matches||!!(navigator.connection&&navigator.connection.saveData);
 if(still){const im=document.createElement('img');im.className='lv-po';im.src=po;im.alt='';im.decoding='async';return im;}
 const v=document.createElement('video');v.className='lv';v.muted=true;v.defaultMuted=true;v.loop=true;v.playsInline=true;v.autoplay=true;
 ['muted','playsinline','autoplay','loop'].forEach(a=>v.setAttribute(a,''));v.preload='auto';v.poster=po;v.src=mp4;slowVid(v,(+O.hiz>=0.3&&+O.hiz<=1)?+O.hiz:(O.mp4?VRATE:LRATE[k]));
 if('IntersectionObserver' in window)new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){const p=v.play();if(p&&p.catch)p.catch(()=>{});}else v.pause();})).observe(v);
 return v;}
/* Revize 6: tüm arka plan videoları yavaş oynar (yeniden kodlama yok; hız panelden IF_CMS.orn.videoHiz ile değişir, 0.3–1) */
const VRATE=(()=>{const r=+((window.IF_CMS&&IF_CMS.orn&&IF_CMS.orn.videoHiz)||0.6);return r>=0.3&&r<=1?r:0.6;})();
function slowVid(v,rate){const R=rate||VRATE,f=()=>{if(v.playbackRate!==R)v.playbackRate=R;};v.defaultPlaybackRate=R;v.playbackRate=R;['loadedmetadata','play'].forEach(e=>v.addEventListener(e,f));}
/* videoya özel hız: kurumsal-loop dosyası ara kare üretilerek %35 hıza (akıcı ağır çekim) kodlandı, tarayıcıda ayrıca yavaşlatılmaz.
   Panelden video değiştirilirse IF_CMS.orn.video.<ad>.hiz ile ayarlanır. */
const LRATE={kurumsal:1};
/* açılış slaytları: yavaşlayan uzun videolar slaytı bekletmesin; en fazla ~9 sn sonra sıradakine geçilir (durdur düğmesine basılınca beklemez) */
$$('.vh-media video').forEach(v=>{slowVid(v);let t=0;v.addEventListener('play',()=>{clearTimeout(t);t=setTimeout(()=>{if(!v.paused&&v.classList.contains('on'))v.dispatchEvent(new Event('ended'));},9000);});v.addEventListener('pause',()=>clearTimeout(t));});
/* açılış slaytlarında panelden gelen video/poster (data-lv: aynı bölüm anahtarı) */
{const V=(window.IF_CMS&&IF_CMS.orn&&IF_CMS.orn.video)||{};$$('.vh-media video[data-lv]').forEach(v=>{const o=V[v.dataset.lv];if(!o)return;if(o.poster){v.dataset.po=o.poster;if(v.getAttribute('poster'))v.poster=o.poster;}const s=v.querySelector('source');if(o.mp4&&s){s.src=o.mp4;if(v.classList.contains('on')&&v.preload!=='none')v.load();}});}
function pgVideo(){return;if(!curView)return;const vk=PGVID[P],L=PGI[P];if(!L&&!vk)return;const pg=$('#'+curView+' .pg');if(!pg||pg.querySelector('.pg-vid'))return;
 if(vk){const f=document.createElement('figure');f.className='pg-vid pg-movie';f.setAttribute('aria-hidden','true');f.appendChild(loopMedia(vk));pg.appendChild(f);pg.classList.add('has-vid');return;}
 const f=document.createElement('figure');f.className='pg-vid pg-loop'+(P==='uzmanlik'?' pg-alan':'')+(P==='iletisim'?' pg-ct':'');f.setAttribute('aria-hidden','true');
 f.innerHTML=L.map((u,i)=>'<img class="pl'+(i?'':' on')+'" src="'+(window.IF_BASE||'')+'media/'+u+'" alt="" decoding="async"'+(i?' loading="lazy"':'')+'>').join('');
 pg.appendChild(f);pg.classList.add('has-vid');
 if(L.length<2||matchMedia('(prefers-reduced-motion: reduce)').matches)return;let k=0;
 const t=setInterval(()=>{const im=f.querySelectorAll('img.pl');if(!im.length||!f.isConnected){clearInterval(t);return;}im[k%im.length].classList.remove('on');k++;im[k%im.length].classList.add('on');},6000);}
ucRead();v2route();v2refresh();pgVideo();pgMode();setTimeout(renderHK,1500);if(location.hash&&location.hash!=='#pro'){const t=document.getElementById(decodeURIComponent(location.hash.slice(1)));if(t)requestAnimationFrame(()=>setTimeout(()=>t.scrollIntoView({block:'start'}),80));}

/* WordPress: gövdedeki .html bağlantıları sayfa adresleriyle değiştirilir (GitHub'da dokunulmaz) */

/* ===== panelden gelen sosyal medya adresleri: boş bırakılan simge gizlenir ===== */
(function(){const S=window.IF_CMS&&window.IF_CMS.set;if(!S)return;
 [['Instagram','instagram'],['Facebook','facebook'],['LinkedIn','linkedin'],['YouTube','youtube']].forEach(([lab,k])=>{
  if(!(k in S))return;
  document.querySelectorAll('.il-soc a[aria-label="'+lab+'"],.site-foot a[aria-label="'+lab+'"]').forEach(a=>{if(S[k]){a.href=S[k];a.hidden=false;}else a.hidden=true;});});
})();

/* ürün görseli yüklenemezse (dosya yoksa) renkli ad kutusuna dön */
document.addEventListener('error',e=>{const im=e.target;if(!(im instanceof HTMLImageElement))return;
 if(im.classList.contains('uc-ci')){const c=im.closest('.uc-c'),art=im.closest('.uc-art');if(c){c.classList.remove('has-img');c.classList.add('no-img');}if(art){art.className='uc-art uc-soon';art.innerHTML='<i></i><em>'+esc2(tr('img_soon'))+'</em>';}else im.remove();}
 else if(im.parentElement&&im.parentElement.classList.contains('uc-vis')){im.parentElement.classList.remove('has-img');im.remove();}},true);

/* ---- mobil menü: açılınca bulunulan bölüm açık gelir; menüdeki sağlık profesyoneli girişi menüyü kapatır ---- */
{const bg=$('#nvBurger');if(bg)bg.addEventListener('click',()=>{if(!siteEl.classList.contains('nav-open'))return;const c=$('.site-top .nv.cur');if(c&&!$('.site-top .nv.open')){c.classList.add('open');const g=c.querySelector('.nv-tg');if(g)g.setAttribute('aria-expanded','true');}const n=$('#pubNav');if(n)n.scrollTop=0;});
 const nh=$('.nv-hcp');if(nh)nh.addEventListener('click',()=>closeNav(),true);}


/* Observe dynamically rendered cards once; do not animate off-screen or hidden tabs. */
(function(){
 const seen=new WeakSet(),visible=new Set();
 const sync=()=>visible.forEach(el=>el.classList.toggle('motion-visible',!document.hidden));
 const ob=new IntersectionObserver(entries=>entries.forEach(({target,isIntersecting})=>{
  if(isIntersecting)visible.add(target);else visible.delete(target);
  target.classList.toggle('motion-visible',isIntersecting&&!document.hidden);
 }),{rootMargin:'30px',threshold:0});
 function scan(root){if(root.nodeType!==1)return;
  const cards=root.matches('.uc-c,.pcard,.ua-c')?[root]:[...root.querySelectorAll('.uc-c,.pcard,.ua-c')];
  cards.forEach(el=>{if(!seen.has(el)){seen.add(el);ob.observe(el);}});
 }
 scan(document.querySelector('.site'));
 new MutationObserver(entries=>{entries.forEach(e=>e.addedNodes.forEach(scan));visible.forEach(el=>{if(!el.isConnected){visible.delete(el);ob.unobserve(el);}});}).observe(document.querySelector('.site'),{childList:true,subtree:true});
 document.addEventListener('visibilitychange',sync);
})();


/* ---- üretim: her fotoğrafın üstünde küçük başlık; hafifçe yükselerek belirir ---- */
{const uf=$('.ur-f');if(uf&&!uf.querySelector('figure'))[...uf.querySelectorAll(':scope>img')].forEach((im,i)=>{const f=document.createElement('figure');f.className='ur-ph';f.dataset.rv='up';f.style.setProperty('--i',i);
 const c=document.createElement('figcaption');c.innerHTML='<i>'+String(i+1).padStart(2,'0')+'</i><span data-t="ur_f'+(i+1)+'"></span>';c.lastChild.textContent=tr('ur_f'+(i+1));
 im.removeAttribute('data-rv');im.classList.remove('in','seen');uf.insertBefore(f,im);f.appendChild(c);f.appendChild(im);io.observe(f);});}

/* ---- örnek içerik (sunum için): yer tutucuların yerine örnek metin ve "Örnektir" işaretli görseller.
        Tüm metinler dil anahtarıdır; WordPress'te Intrafarma → Metinler ekranından değiştirilir. ---- */
{const T2=k=>{const v=tr(k);return v===k?'':v;},sp=(k,tagName,cls)=>'<'+(tagName||'span')+(cls?' class="'+cls+'"':'')+' data-t="'+k+'">'+T2(k)+'</'+(tagName||'span')+'>';
 /* WordPress → Intrafarma → Bölüm görselleri: kart sayıları, fotoğraflar, bağlantılar, "Örnektir" etiketi */
 const O=(window.IF_CMS&&window.IF_CMS.orn)||{},ON=O.tag!==false;
 const n=(k,max)=>{const v=parseInt(O['n_'+k],10);return Array.from({length:isNaN(v)?0:Math.max(0,Math.min(max,v))},(_,i)=>i+1);};
 const at=(arr,i)=>(Array.isArray(arr)&&arr[i-1])||{};
 const safe=u=>{u=String(u||'').trim();return u&&(/^https?:\/\//i.test(u)||!/^[a-z][a-z0-9+.-]*:/i.test(u))?esc2(u):'';};
 const tag=k=>ON?'<em class="ornek" data-t="'+(k||'ornek')+'">'+T2(k||'ornek')+'</em>':'';
 const AV='<svg viewBox="0 0 120 120" aria-hidden="true"><circle cx="60" cy="45" r="20"/><path d="M17 121c2-27 19-41 43-41s41 14 43 41z"/><path class="c" d="M47 81l13 17 13-17"/></svg>';
 const note=ON?'<p class="mk-note"><i aria-hidden="true"></i>'+sp('ornek_note')+'</p>':'';
 const img=u=>'<img src="'+safe(u)+'" alt="" loading="lazy" decoding="async">';
 const lnk=(u,inner,cls)=>safe(u)?'<a'+(cls?' class="'+cls+'"':'')+' href="'+safe(u)+'" target="_blank" rel="noopener">'+inner+'</a>':inner;
 const put=(sel,html,count)=>{const p=$(sel);if(!p||!count)return;const d=document.createElement('div');d.className='orn-b'+(ON?'':' orn-off');d.innerHTML=html;p.replaceWith(d);d.querySelectorAll('[data-rv]').forEach(e=>io.observe(e));};
 const B=window.IF_BASE||'';
 /* bilim: danışma kurulu */
 {const L=n('kurul',4);put('#kurul .pend-card',sp('bk_lede','p','mk-lede')+'<div class="bk-g mk-bk">'+L.map((i,j)=>{const ph=at(O.kurul,i).img;return '<figure data-rv="up" style="--i:'+j+'"><div class="mk-av a'+i+(ph?' has-img':'')+'">'+(ph?img(ph):AV)+tag()+'</div><figcaption>'+sp('bk'+i+'_n','b')+sp('bk'+i+'_r','span')+sp('bk'+i+'_d','small')+'</figcaption></figure>';}).join('')+'</div>'+note,L.length);}
 /* bilim: sık sorulan sorular */
 $$('#sss .fq-l details').forEach((d,i)=>{const a=d.querySelector('p');if(a&&a.dataset.t==='fq_a'&&T2('fq_a'+(i+1))){a.dataset.t='fq_a'+(i+1);a.innerHTML=T2('fq_a'+(i+1));}});
 /* güncel: etkinlikler */
 {const L=n('etkinlik',3);put('#etkinlikler .pend-card','<div class="mk-ev">'+L.map((i,j)=>'<article data-rv="up" style="--i:'+j+'">'+sp('ev'+i+'_d','time')+'<div>'+lnk(at(O.etkinlik,i).url,sp('ev'+i+'_t','b'))+sp('ev'+i+'_p','small')+'</div>'+tag()+'</article>').join('')+'</div><a class="hc-m mk-cta" href="'+IFU.U.iletisim+'">'+sp('ev_cta')+'<svg viewBox="0 0 16 16" aria-hidden="true"><path d="m6 3 5 5-5 5"/></svg></a>',L.length);}
 /* güncel: yazılar */
 {const L=n('yazi',3);put('#yayinlar .pend-card','<div class="bl-g mk-bl">'+L.map((i,j)=>{const x=at(O.yazi,i);return '<article data-rv="up" style="--i:'+j+'"><div class="mk-cov c'+i+(x.img?' has-img':'')+'">'+(x.img?img(x.img):'')+tag(x.img?'ornek':'ornek_img')+sp('bl_c'+i,'span','bl-c')+'</div>'+lnk(x.url,sp('bl'+i+'_t','h3'),'mk-h')+sp('bl'+i+'_p','p')+'<footer>'+sp('bl'+i+'_m','small')+lnk(x.url,'<span class="mk-more">'+sp('bl_read')+' →</span>')+'</footer></article>';}).join('')+'</div>'+note,L.length);}
 /* hakkımızda: medya ve basın */
 {const L=n('basin',3),F=O.film||{};put('.hk-med .pend-card','<div class="mk-md">'+lnk(F.url,'<figure class="mk-film" data-rv="up">'+img(F.img||B+'media/genis/intrafarma-egitim-1200.webp')+'<span class="mk-play" aria-hidden="true"></span>'+tag()+'<figcaption>'+sp('md_film','b')+sp('md_film_p','span')+'</figcaption></figure>','mk-film-a')+(L.length?'<ul class="mk-press">'+L.map((i,j)=>'<li data-rv="up" style="--i:'+(j+1)+'">'+sp('md'+i+'_s','small')+lnk(at(O.basin,i).url,sp('md'+i+'_t','b'))+sp('md'+i+'_d','time')+tag()+'</li>').join('')+'</ul>':'')+'</div>'+note,(F.url||L.length)?1:0);}
 /* üretim: adım açıklamaları */
 $$('.ur-g article p').forEach((a,i)=>{if(T2('ur_p'+(i+1))){a.dataset.t='ur_p'+(i+1);a.textContent=T2('ur_p'+(i+1));}});
}

/* ===== Ürün sayfası ekleri (panelden): uzun açıklama, öne çıkanlar, video; Pro: fotoğraf, teknik bilgi, belgeler ===== */
function pTx(p,k,L){const o=p&&p[k]||{};return String(o[L]||o.en||o.tr||'').trim();}
function pParas(t){return t?t.split(/\n\s*\n/).map(x=>'<p>'+esc2(x.trim()).replace(/\n/g,'<br>')+'</p>').join(''):'';}
function pLines(t){return t?t.split('\n').map(x=>x.replace(/^\s*[-•*]\s*/,'').trim()).filter(Boolean):[];}
function pRows(t){return pLines(t).map(x=>{const i=x.indexOf(':');return i>0?[x.slice(0,i).trim(),x.slice(i+1).trim()]:['',x];});}
function pVid(u){u=String(u||'').trim();if(!u)return null;let m=u.match(/(?:youtu\.be\/|youtube(?:-nocookie)?\.com\/(?:watch\?(?:.*&)?v=|embed\/|shorts\/|live\/))([\w-]{6,})/i);if(m)return {k:'yt',src:'https://www.youtube-nocookie.com/embed/'+m[1]+'?autoplay=1&playsinline=1&rel=0&modestbranding=1'};
 m=u.match(/vimeo\.com\/(?:video\/)?(\d+)/i);if(m)return {k:'vm',src:'https://player.vimeo.com/video/'+m[1]+'?autoplay=1&playsinline=1&dnt=1'};return /^(https?:)?\/\/|^\//i.test(u)?{k:'mp4',src:u}:null;}
function vidBox(p,cls){const v=pVid(p.v);if(!v)return '';const im=/^https?:/.test(p.img||'')?' style="--im:url(&quot;'+esc2(encodeURI(p.img))+'&quot;)"':'';
 return '<div class="'+cls+(p.img?' has-img':'')+'"'+im+' data-vk="'+v.k+'" data-vs="'+esc2(v.src)+'"><button type="button" class="vplay"><i aria-hidden="true"></i><span data-t="ux_play">'+esc2(tr('ux_play'))+'</span></button>'+(v.k==='mp4'?'':'<small data-t="ux_vnote">'+esc2(tr('ux_vnote'))+'</small>')+'</div>';}
document.addEventListener('click',e=>{const b=e.target.closest('.vplay');if(!b)return;const box=b.parentElement,k=box.dataset.vk,src=box.dataset.vs;
 if(k==='mp4'){box.textContent='';const v=document.createElement('video');v.controls=true;v.playsInline=true;v.setAttribute('playsinline','');v.muted=false;v.src=src;box.appendChild(v);box.classList.add('on');
  const p=v.play();if(p&&p.catch)p.catch(()=>{v.muted=true;const q=v.play();if(q&&q.catch)q.catch(()=>{});});return;}
 box.innerHTML='<iframe src="'+esc2(src)+'" title="Video" allow="autoplay; fullscreen; picture-in-picture" allowfullscreen></iframe>';box.classList.add('on');});
function ucExtra(p,L){const u=pTx(p,'u',L),f=pLines(pTx(p,'f',L)),vb=vidBox(p,'ux-vid');if(!u&&!f.length&&!vb)return;
 const s=document.createElement('section');s.className='ux'+(vb?'':' nov');
 s.innerHTML='<div class="ux-txt">'+(u?'<h2 data-t="ux_about">'+esc2(tr('ux_about'))+'</h2>'+pParas(u):'')+(f.length?'<h3 data-t="ux_feat">'+esc2(tr('ux_feat'))+'</h3><ul class="ux-feat">'+f.map(x=>'<li>'+esc2(x)+'</li>').join('')+'</ul>':'')+'</div>'+(vb?'<div class="ux-v"><h3 data-t="ux_vid">'+esc2(tr('ux_vid'))+'</h3>'+vb+'</div>':'');
 const dg=$('#ucD .uc-dg');if(dg)dg.after(s);}
/* Pro ürün sayfası: örnek (Regenflex) kartın yerine ürünün kendi bilgileri */
{let ORIG=null;const Q=s=>document.querySelector(s);
 const keep=()=>{if(ORIG)return;ORIG={tiles:Q('#zoom .tiles').innerHTML,docs:Q('#zoom .docs').innerHTML,pub:Q('#zoom [data-pane="2"]').innerHTML,lede:Q('#zoom .z-lede').innerHTML};};
 window.proRestore=()=>{if(!ORIG)return;Q('#zoom .tiles').innerHTML=ORIG.tiles;Q('#zoom .docs').innerHTML=ORIG.docs;Q('#zoom [data-pane="2"]').innerHTML=ORIG.pub;const l=Q('#zoom .z-lede');l.innerHTML=ORIG.lede;l.dataset.t='z_lede';
  const tg=Q('#zoom .z-body>.tag');if(tg)tg.hidden=false;const st=Q('#zoom .pstage');st.classList.remove('has-ph');st.querySelectorAll('.pph').forEach(x=>x.remove());window.IF_CUR='';};
 window.proExtra=p=>{keep();const L=IF.lang||'tr',D=window.IFD,AX=(D.AX[L]||D.AX.en),CA=(D.CA[L]||D.CA.en);window.IF_CUR=p.n;
  const ds=pTx(p,'d',L)||pTx(p,'u',L).split(/\n\s*\n/)[0];const l=Q('#zoom .z-lede');if(ds){l.textContent=ds;delete l.dataset.t;}
  const real=!!(pTx(p,'t',L)||(p.docs&&p.docs.length)||pTx(p,'u',L));const tg=Q('#zoom .z-body>.tag');if(tg)tg.hidden=real;
  const st=Q('#zoom .pstage');st.querySelectorAll('.pph').forEach(x=>x.remove());
  if(p.img||p.v){const ph=document.createElement('div');ph.className='pph';ph.innerHTML=(p.img?'<img src="'+esc2(p.img)+'" alt="'+esc2(p.n)+'">':'')+vidBox(p,'pph-v');st.appendChild(ph);st.classList.add('has-ph');}else{const ph=document.createElement('div');ph.className='pph k84-soon';ph.innerHTML='<span class="uc-soon" aria-hidden="true"><i></i><em>'+esc2(IF.tr('img_soon'))+'</em></span>';st.appendChild(ph);st.classList.add('has-ph');}
  const T=(k,v,acc)=>'<div class="tile'+(acc?' acc':'')+'"><span>'+esc2(k)+'</span><b>'+esc2(v)+'</b></div>';
  const rows=pRows(pTx(p,'t',L));
  Q('#zoom .tiles').innerHTML=T(tr('dt1'),AX[p.a])+'<div class="tile k52-t"><span>'+esc2(tr('d_ca'))+'</span><b>'+IF_CAl(pCA(p),CA,null,esc2)+'</b></div>'+T(tr('dt4'),p.open?tr('z_open'):tr('dd4'),true)+(rows.length?rows.map(r=>T(r[0]||tr('tab1'),r[1])).join(''):T(tr('tab1'),tr('z_notech')));
  const docs=(p.docs||[]).filter(d=>d&&d.n),DTN=['ifu','tds','bro','cert','pub'];
  const li=d=>'<li><span class="fi">PDF</span><div><b>'+esc2(d.n)+'</b><small>'+esc2(tr('dt_'+DTN[+d.ty||0]))+'</small></div>'+(d.url?'<a class="gbtn lt" href="'+esc2(d.url)+'" target="_blank" rel="noopener">'+esc2(tr('d_dl'))+'</a>':'<button class="gbtn lt" type="button" data-mailjump>'+esc2(tr('d_get'))+'</button>')+'</li>';
  const nd=docs.filter(d=>+d.ty!==4),pd=docs.filter(d=>+d.ty===4);
  Q('#zoom .docs').innerHTML=nd.length?nd.map(li).join(''):'<li class="none"><div><b>'+esc2(tr('z_nodoc'))+'</b></div></li>';
  if(pd.length)Q('#zoom [data-pane="2"]').innerHTML='<ul class="docs">'+pd.map(li).join('')+'</ul>';
  if(window.IF&&IF.setInds)IF.setInds();};
}

/* Bölüm görselleri (panel): klinik alan görselleri ve üretim fotoğrafları */
{const O2=(window.IF_CMS&&window.IF_CMS.orn)||{},al=Array.isArray(O2.alan)?O2.alan:[],ur=Array.isArray(O2.uretim)?O2.uretim:[],K=['ortopedi','spor-hekimligi','estetik','uroloji','kadin-sagligi','veteriner'];
 const sw=()=>{$$('img[src*="media/alan/"]').forEach(im=>{const m=im.getAttribute('src').match(/media\/alan\/([a-z-]+)\.webp/);const i=m?K.indexOf(m[1]):-1;if(i>=0&&al[i])im.src=al[i];});$$('.ur-f img').forEach((im,i)=>{if(ur[i])im.src=ur[i];});};
 if(al.some(Boolean)||ur.some(Boolean)){sw();if(IF.onLang)IF.onLang.push(sw);}}

/* telefonda "Test sürümü" etiketi yalnız sayfanın başında görünür */
if(matchMedia('(max-width:640px)').matches){addEventListener('scroll',()=>{const d=document.querySelector('.draft-chip');if(d)d.classList.toggle('dc-hide',scrollY>140);},{passive:true});}

/* ===================== Revize 1 (19.11): firmanın yorumlarına göre eklenenler ===================== */
/* site araması: sağ üstteki büyüteç ya da "/" tuşu; ürün, ürün grubu ve uzmanlık alanı arar */
{const D=window.IFD;const box=document.createElement('div');box.className='srch-o';box.hidden=true;box.setAttribute('role','dialog');box.setAttribute('aria-modal','true');box.setAttribute('aria-labelledby','srchL');
 box.innerHTML='<div class="srch-p"><label class="srch-f" id="srchL"><svg viewBox="0 0 20 20" aria-hidden="true"><circle cx="8.5" cy="8.5" r="5.5"/><path d="m13 13 4.5 4.5"/></svg><input type="search" id="srchQ" autocomplete="off" enterkeyhint="search"></label><button type="button" class="srch-x" data-tl="close"><span aria-hidden="true">×</span></button><div class="srch-r" id="srchR"></div></div>';
 document.body.appendChild(box);
 const q=box.querySelector('input'),R=box.querySelector('.srch-r'),btn=$('#nvSrch');let back=null;
 const norm=s=>String(s).toLocaleLowerCase('tr').replace(/ı/g,'i').normalize('NFD').replace(/[̀-ͯ]/g,'');
 function run(){const L=IF.lang||'tr',v=norm(q.value.trim()),AXl=D.AX[L]||D.AX.en,CAl=D.CA[L]||D.CA.en;q.placeholder=tr('srch_ph');q.setAttribute('aria-label',tr('srch'));
  if(!v){const pr=D.PRODS.filter(p=>p.pr||p.nw).slice(0,6);
   R.innerHTML=(pr.length?'<h3>'+esc2(tr('srch_pop'))+'</h3><ul class="srch-p1">'+pr.map(p=>'<li><a href="'+esc2(IFU.prod(p))+'">'+(p.img?'<img src="'+esc2(p.img)+'" alt="" loading="lazy">':'<i aria-hidden="true"></i>')+'<b>'+esc2(k44N(p.n))+'</b><small>'+esc2(AXl[p.a]||'')+'</small></a></li>').join('')+'</ul>':'')
    +'<h3>'+esc2(tr('srch_g'))+'</h3><ul class="srch-sg">'+AXl.map((n,i)=>'<li><a href="'+esc2(IFU.ax(i))+'">'+esc2(n)+'</a></li>').join('')+'</ul>';return;}
  const P=D.PRODS.filter(p=>norm(p.n).includes(v)||norm(AXl[p.a]||'').includes(v)).slice(0,9),G=AXl.map((n,i)=>({n,i})).filter(o=>norm(o.n).includes(v)),A=CAl.map((n,i)=>({n,i})).filter(o=>norm(o.n).includes(v));
  let h='';
  if(P.length)h+='<h3>'+esc2(tr('nav3'))+'</h3><ul class="srch-p1">'+P.map(p=>'<li><a href="'+esc2(IFU.prod(p))+'">'+(p.img?'<img src="'+esc2(p.img)+'" alt="" loading="lazy">':'<i aria-hidden="true"></i>')+'<b>'+esc2(k44N(p.n))+'</b><small>'+esc2(AXl[p.a]||'')+'</small></a></li>').join('')+'</ul>';
  if(G.length)h+='<h3>'+esc2(tr('srch_g'))+'</h3><ul class="srch-p2">'+G.map(o=>'<li><a href="'+esc2(IFU.ax(o.i))+'">'+esc2(o.n)+'</a></li>').join('')+'</ul>';
  if(A.length)h+='<h3>'+esc2(tr('n_uzm'))+'</h3><ul class="srch-p2">'+A.map(o=>'<li><a href="'+esc2(IFU.alan(o.i))+'">'+IF_CAh(o.n,esc2)+'</a></li>').join('')+'</ul>';
  R.innerHTML=h||'<p class="srch-0">'+esc2(tr('srch_none'))+'</p>';}
 function open(){back=document.activeElement;box.hidden=false;document.documentElement.classList.add('srch-on');run();setTimeout(()=>q.focus(),30);}
 function close(){if(box.hidden)return;box.hidden=true;document.documentElement.classList.remove('srch-on');if(back&&back.focus)back.focus();}
 q.addEventListener('input',run);box.querySelector('.srch-x').addEventListener('click',close);box.addEventListener('click',e=>{if(e.target===box)close();});
 q.addEventListener('keydown',e=>{if(e.key==='Enter'){const a=R.querySelector('a');if(a){e.preventDefault();location.href=a.href;}}});
 document.addEventListener('keydown',e=>{if(e.key==='Escape')close();else if(e.key==='/'&&box.hidden&&!/INPUT|TEXTAREA|SELECT/.test((document.activeElement||{}).tagName||'')&&!document.documentElement.classList.contains('pro-on')){e.preventDefault();open();}});
 if(btn){btn.addEventListener('click',open);btn.setAttribute('aria-label',tr('srch'));}
 $$('[data-srch]').forEach(x=>x.addEventListener('click',()=>{const st=document.querySelector('.site');if(st&&st.classList.contains('nav-open')){const bg=$('#nvBurger');if(bg)bg.click();}open();}));
 IF.onLang.push(()=>{if(btn)btn.setAttribute('aria-label',tr('srch'));if(!box.hidden)run();});}

/* ana sayfa: premium kitler ürün portföyü bölümünün görselinde reklam gibi döner (panelde "premium bant" kutusu) */
{const F=$('section.hp .hp-f');if(F&&window.IFD){const K=IFD.PRODS.filter(p=>p.pr&&p.img);let cur=0,tm=null;
 if(K.length){F.classList.add('kb-on');F.setAttribute('aria-live','polite');
 const draw=()=>{const L=IF.lang||'tr',ey=tr('kb_ey').replace(/^\/\s*/,'');
  F.innerHTML=K.map((p,i)=>'<a class="kb-c'+(i===cur?' on':'')+'" href="'+esc2(IFU.prod(p))+'"'+(i===cur?'':' tabindex="-1" aria-hidden="true"')+'><img src="'+esc2(p.img)+'" alt="" decoding="async"'+(i?' loading="lazy"':'')+'><span class="kb-tx"><small>'+esc2(ey)+'</small><b>'+esc2(k44N(p.n))+'</b><span class="kb-go">'+esc2(tr('kb_go'))+' →</span></span></a>').join('')+'<p class="kb-sl" data-t="kb_slogan">'+esc2(tr('kb_slogan'))+'</p>'+(K.length>1?'<div class="kb-dots" role="group">'+K.map((p,i)=>'<button type="button" aria-label="'+esc2(p.n)+'" aria-pressed="'+(i===cur)+'"></button>').join('')+'</div>':'');
  F.querySelectorAll('.kb-dots button').forEach((b,i)=>b.addEventListener('click',e=>{e.preventDefault();go(i);stop();}));};
 const go=i=>{cur=(i+K.length)%K.length;F.querySelectorAll('.kb-c').forEach((c,j)=>{const on=j===cur;c.classList.toggle('on',on);if(on){c.removeAttribute('tabindex');c.removeAttribute('aria-hidden');}else{c.setAttribute('tabindex','-1');c.setAttribute('aria-hidden','true');}});F.querySelectorAll('.kb-dots button').forEach((b,j)=>b.setAttribute('aria-pressed',j===cur));};
 const play=()=>{if(matchMedia('(prefers-reduced-motion: reduce)').matches||K.length<2||tm)return;tm=setInterval(()=>go(cur+1),5200);};
 const stop=()=>{clearInterval(tm);tm=null;};
 draw();play();F.addEventListener('mouseenter',stop);F.addEventListener('mouseleave',play);F.addEventListener('focusin',stop);IF.onLang.push(draw);}}}

/* yukarı kaydırırken girişler daha hızlı ve yarı büyüklükte (aşağı inerken büyük hareket kalır) */
{let y0=scrollY,up=false;const H=document.documentElement;
 addEventListener('scroll',()=>{const y=scrollY,d=y-y0;if(Math.abs(d)<6)return;const u=d<0;if(u!==up){up=u;H.classList.toggle('rv-up',u);}y0=y;},{passive:true});}

/* ana sayfa: bilimsel danışma kurulundan bir kesit (Bölüm görselleri → Danışma kurulu ile aynı veriler) */
{const g=$('#krG');if(g){const O=(window.IF_CMS&&IF_CMS.orn)||{},ON=O.tag!==false,v=parseInt(O.n_kurul,10),HN=Math.max(4,(window.IF_HEKIM||[]).length),N=Math.min(4,isNaN(v)?4:Math.max(0,v));/* Revize 74: ana sayfada en fazla 4 hekim (n_kurul) */
 const AV='<svg viewBox="0 0 120 120" aria-hidden="true"><circle cx="60" cy="45" r="20"/><path d="M17 121c2-27 19-41 43-41s41 14 43 41z"/><path class="c" d="M47 81l13 17 13-17"/></svg>';
 if(!N)$('#kurul-ozet').hidden=true;
 const HA=Array.isArray(window.IF_HEKIM_ANA)?IF_HEKIM_ANA.filter(i=>IF_HEKIM[i]):null,HL=HA?HA.length:IF_HEKIM.length;const K49=HL?Math.max(1,Math.min(N,HL)):Math.max(N,1);g.style.setProperty('--k49n',K49);g.innerHTML=Array.from({length:K49},(_,j)=>{const i=j+1;return j<HL?k36Dr(HA?HA[j]:j,'ana',tr,esc2):'<figure class="kr32-s" data-rv="up" aria-hidden="true" style="--i:'+j+'"><div class="mk-av a'+i+'">'+AV+'</div><figcaption><b data-t="soon_t">'+esc2(tr('soon_t'))+'</b></figcaption></figure>';}).join('');
 g.querySelectorAll('[data-rv]').forEach(e=>io.observe(e));}}

/* Pro: ürün kataloğu yalnızca Pro alanında indirilir (WordPress → İletişim ve sosyal medya → Ürün kataloğu) */
{const k=$('#katDl');if(k){const S=(window.IF_CMS&&IF_CMS.set)||{},ok=u=>/^(https?:)?\/\/|^\//i.test(String(u||''));
 const ln=(u,key)=>ok(u)?'<a class="gbtn lt" href="'+esc2(u)+'" target="_blank" rel="noopener" download><span data-t="'+key+'">'+esc2(tr(key))+'</span></a>':'';
 const L=ln(S.katalog_tr,'kat_tr')+ln(S.katalog_en,'kat_en');
 k.innerHTML='<div class="kat-c lg"><span class="fi">PDF</span><div><b data-t="kat_h">'+esc2(tr('kat_h'))+'</b><small data-t="kat_p">'+esc2(tr('kat_p'))+'</small></div><div class="kat-b">'+(L||'<small class="kat-soon" data-t="kat_soon">'+esc2(tr('kat_soon'))+'</small>')+'</div></div>';}}

/* uzmanlık alanı sayfası: başlık bandının sağındaki videonun yerine alanın fotoğrafı (Bölüm görselleri → Klinik alan görselleri) */
{const draw=()=>{const pg=$('#vAlan .pg');if(!pg)return;const i=IFU.AL.indexOf(new URLSearchParams(location.search).get('alan')||'');
  const O=(window.IF_CMS&&IF_CMS.orn)||{},u=i<0?'':((Array.isArray(O.alan)&&O.alan[i]&&!/media\/(alan|alan-genis|banner)\//.test(O.alan[i])&&O.alan[i])||(UA_IMG[i]?(window.IF_BASE||'')+'media/brans/'+UA_IMG[i]+'-banner.webp':''));
  pg.classList.toggle('al-ph',!!u);pg.classList.toggle('al-noimg',i>=0&&!u);let f=pg.querySelector('.pg-vid');
  if(!u){if(f&&i>=0)f.remove();return;}
  if(!f){f=document.createElement('figure');f.className='pg-vid';f.setAttribute('aria-hidden','true');pg.appendChild(f);pg.classList.add('has-vid');}
  if(f.dataset.u===u)return;f.dataset.u=u;f.querySelectorAll('video,img.pl').forEach(v=>{try{v.pause&&v.pause();}catch(e){}v.remove();});f.classList.remove('pg-loop','pg-alan');
  const old=f.querySelector('img.al-img');if(old)old.remove();const im=document.createElement('img');im.className='al-img';im.alt='';im.decoding='async';if(/brans\/[a-z-]+-banner\.webp$/.test(u)){im.srcset=u.replace(/\.webp$/,'-1200.webp')+' 1200w, '+u+' 2400w';im.sizes='(max-width:760px) 100vw, 60vw';}im.src=u;f.insertBefore(im,f.firstChild);
  const cap=f.querySelector('.pg-cap span');if(cap){cap.removeAttribute('data-t');IF_CA2(cap,(IFD.CA[IF.lang||'tr']||IFD.CA.en)[i]||'');}};
 draw();setTimeout(draw,400);setTimeout(draw,1500);addEventListener('popstate',()=>setTimeout(draw,50));IF.onLang.push(()=>setTimeout(draw,30));}

/* formlar: iletişim, bayilik başvurusu, iş birliği başvurusu → WordPress Talepler + e-posta (otomatik yanıt yok) */
/* ürün seçim listeleri (yan etki bildirimi) */
$$('select[data-urun]').forEach(sel=>{const add=(v,t,k)=>{const o=document.createElement('option');o.value=v;o.textContent=t;if(k)o.dataset.t=k;sel.appendChild(o);};(IFD.PRODS||[]).forEach(p=>add(p.n,p.n));add('diger',tr('f_r5'),'f_r5');});
const fErr=(x,k)=>{x.classList.add('err');x.setAttribute('aria-invalid','true');const l=x.closest('.fld2');if(l&&!l.querySelector('.f-er')){const e=document.createElement('small');e.className='f-er';e.dataset.t=k;e.textContent=tr(k);e.id='er'+Math.random().toString(36).slice(2,8);x.setAttribute('aria-describedby',e.id);l.appendChild(e);}};
const fOk=x=>{x.classList.remove('err');x.removeAttribute('aria-invalid');const l=x.closest('.fld2'),e=l&&l.querySelector('.f-er');if(e)e.remove();x.removeAttribute('aria-describedby');};
$$('.if-fm-f').forEach(f=>{f.querySelectorAll('input,textarea,select').forEach(x=>x.addEventListener(x.tagName==='SELECT'?'change':'input',()=>{if(x.classList.contains('err')&&x.value.trim())fOk(x);}));
 f.addEventListener('submit',e=>{e.preventDefault();const m=f.querySelector('.if-fm-m'),d={tur:f.dataset.tur};
 let bad=null;f.querySelectorAll('input,textarea,select').forEach(x=>{if(x.type==='checkbox')return;const v=x.value.trim();fOk(x);if(x.required&&!v){fErr(x,'f_er_req');bad=bad||x;}d[x.name]=v;});
 const em=f.querySelector('input[type=email]');if(em&&em.value&&!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(em.value.trim())){fErr(em,'f_er_mail');bad=bad||em;}
 const ok=f.querySelector('input[name=onay]');m.classList.remove('ok');
 if(bad){m.textContent=tr('f_req');bad.scrollIntoView({block:'center',behavior:'smooth'});setTimeout(()=>bad.focus({preventScroll:true}),250);return;}
 if(!ok.checked){m.textContent=tr('e_kvkk');ok.closest('.chk').classList.add('err');ok.focus();return;}ok.closest('.chk').classList.remove('err');
 d.onay=1;const b=f.querySelector('button[type=submit]');b.disabled=true;m.textContent='…';
 IF_SEND(d).then(r=>{m.classList.add('ok');m.textContent=IF_OKTX('f_ok',r);f.querySelectorAll('input:not([type=checkbox]),textarea,select').forEach(x=>{if(x.name!=='web')x.value='';});},()=>{m.textContent=tr('rq_fail');}).finally(()=>{b.disabled=false;});});});

/* üst çubuk sığma denetimi: dil değişince ya da pencere boyutu değişince */
{const top=document.querySelector('.site-top'),H=document.documentElement;
 const CS5=['nv-c1','nv-c2','nv-c3','nv-c4','nv-c5'];
 const fit=()=>{if(!top)return;H.classList.remove(...CS5);if(innerWidth<=1100)return;const over=()=>{const r=top.getBoundingClientRect(),cs=getComputedStyle(top),rtl=cs.direction==='rtl',k=[...top.children,...top.querySelectorAll('.nv')].filter(c=>c.offsetWidth&&getComputedStyle(c).position!=='fixed').map(c=>c.getBoundingClientRect());if(!k.length)return false;
   if(rtl?Math.min(...k.map(b=>b.left))<r.left+parseFloat(cs.paddingLeft)-1:Math.max(...k.map(b=>b.right))>r.right-parseFloat(cs.paddingRight)+1)return true;
   /* Revize 3: tek satırda menü kendi alanından taşıp dil/Pro/arama düğmelerine binmesin */
   const nv=top.querySelector('.pub-nav');if(!nv)return false;const nr=nv.getBoundingClientRect(),q=[...nv.children].filter(c=>c.offsetWidth&&getComputedStyle(c).position!=='fixed').map(c=>c.getBoundingClientRect());if(!q.length)return false;
   /* öğeler space-between ile dağıldığı için kenara değil, genişlik toplamına bakılır (en az CSS gap kadar ara + 4 px pay) */
   const gp=parseFloat(getComputedStyle(nv).columnGap)||0,need=q.reduce((s,b)=>s+b.width,0)+gp*(q.length-1);
   return need>nr.width-4;};
  for(const c of CS5){if(!over())break;H.classList.add(c);}};
 /* kaydırma çubuğu sonradan çıkınca da (genişlik değişir, resize olayı gelmez) yeniden hesapla */
 if(top&&window.ResizeObserver){let w0=0;new ResizeObserver(es=>{const w=Math.round(es[0].contentRect.width);if(w!==w0){w0=w;requestAnimationFrame(fit);}}).observe(top);}
 fit();addEventListener('resize',fit);if(document.fonts&&document.fonts.ready)document.fonts.ready.then(fit);IF.onLang.push(()=>requestAnimationFrame(fit));}

/* ürünler sayfası filtresi: ürün grubu satırına da etiket (klinik alan satırıyla aynı hizada) */
{const bar=$('#ucBar');if(bar&&!bar.querySelector('.uf-lab')){const l=document.createElement('span');l.className='uf-lab';l.setAttribute('data-t','srch_g');l.textContent=tr('srch_g');bar.insertBefore(l,bar.firstChild);}}

/* ürünler sayfası: grup ve klinik alan seçimi iki açılır kutuda (tek satır); kutular mevcut bağlantıları kullanır */
{const bar=$('#ucBar'),ax=$('#ucAx'),ca=$('#ucCa');
 if(bar&&ax&&ca){const row=document.createElement('div');row.className='uf-row';
  const mk=(lab)=>{const w=document.createElement('label');w.className='uf-sel';w.innerHTML='<span></span><select></select>';w.firstChild.textContent=lab;return w;};
  const sA=mk(''),sC=mk('');row.appendChild(sA);row.appendChild(sC);bar.insertBefore(row,bar.firstChild);
  const fill=(w,src,labKey)=>{w.firstChild.textContent=tr(labKey);const s=w.lastChild,ch=[...src.querySelectorAll('.chip')];
   s.innerHTML=ch.map((c,i)=>'<option value="'+i+'"'+(c.getAttribute('aria-pressed')==='true'||c.classList.contains('on')||c.getAttribute('aria-current')?' selected':'')+'>'+esc2(c.textContent)+'</option>').join('');
   s.onchange=()=>{const c=src.querySelectorAll('.chip')[+s.value];if(c)c.click();};};
  const sync=()=>{fill(sA,ax,'srch_g');fill(sC,ca,'cat_ca');};
  sync();new MutationObserver(sync).observe(ax,{childList:true,subtree:true,attributes:true});new MutationObserver(sync).observe(ca,{childList:true,subtree:true,attributes:true});}}

/* Medya: içerik gelene kadar tek satırlık not yerine "Yakında" iskelet kartları */
function soonCards(){['#haberler','#etkinlikler','#duyurular','#kurul','#blog'].forEach(id=>{if(id!=='#kurul'&&window.k80Bos&&k80Bos(id))return;const pc=$(id+' > .pend-card');if(!pc)return;const sp=pc.querySelector('span[data-t]'),k=sp?sp.dataset.t:'';
 const d=document.createElement('div');d.className='soon-w';
 const kk=id==='#kurul';d.className='soon-w'+(kk?' soon-kur':'');d.innerHTML='<div class="soon-g"'+(kk?' style="--k49n:'+(IF_HEKIM.length||4)+'"':' aria-hidden="true"')+'>'+(kk?(IF_HEKIM.length?IF_HEKIM.map((_,j)=>j):[0,1,2,3]):[0,1,2]).map(j=>kk&&j<IF_HEKIM.length?k36Dr(j,'kur',tr,esc2):'<div class="soon-c"'+(kk?' aria-hidden="true"':'')+' style="--i:'+j+'"><span class="soon-im"><em data-t="soon_t">'+esc2(tr('soon_t'))+'</em></span><i></i><i></i><i class="s"></i></div>').join('')+'</div>'+(kk&&IF_HEKIM.length?'':'<p class="soon-n"><span'+(k?' data-t="'+k+'"':'')+'>'+esc2(k?tr(k):'')+'</span></p>');
 pc.replaceWith(d);});}
soonCards();
/* Hakkımızda: tanıtım filmi/basın içeriği yoksa tek satırlık notla bölüm açmayalım */
{const pc=$('.hk-med .pend-card');if(pc){const sec=pc.closest('section')||pc.parentElement;if(sec)sec.hidden=true;}}
/* Telefon: alt gezinme çubuğu (ürünler, arama, Pro) — iletişim çağrısı içermez */
{const nb=document.createElement('nav');nb.className='mb-bar';nb.setAttribute('aria-label',tr('mb_lab'));
 nb.innerHTML='<a href="'+esc2(IFU.U.urunler)+'"><svg viewBox="0 0 20 20" aria-hidden="true"><rect x="3" y="3" width="6" height="6" rx="1.5"/><rect x="11" y="3" width="6" height="6" rx="1.5"/><rect x="3" y="11" width="6" height="6" rx="1.5"/><rect x="11" y="11" width="6" height="6" rx="1.5"/></svg><span data-t="nav3">'+esc2(tr('nav3'))+'</span></a>'
  +'<a href="'+esc2(IFU.U.uzmanlik||'uzmanlik.html')+'" class="mb-uz"><svg viewBox="0 0 20 20" aria-hidden="true"><circle cx="10" cy="10" r="7"/><path d="M10 3v14M3 10h14"/></svg><span data-t="n_uzm">'+esc2(tr('n_uzm'))+'</span></a>'
  +'<button type="button" data-srch><svg viewBox="0 0 20 20" aria-hidden="true"><circle cx="8.5" cy="8.5" r="5.5"/><path d="m13 13 4.5 4.5"/></svg><span data-t="srch">'+esc2(tr('srch'))+'</span></button>'
  +'<button type="button" class="mb-pro"><svg viewBox="0 0 20 20" aria-hidden="true"><rect x="4" y="9" width="12" height="8" rx="2"/><path d="M7 9V6.5a3 3 0 0 1 6 0V9"/></svg><span data-t="mb_pro">'+esc2(tr('mb_pro'))+'</span></button>';
 document.body.appendChild(nb);
 const sb=nb.querySelector('[data-srch]');sb.addEventListener('click',()=>{const b=$('#nvSrch');if(b)b.click();});
 nb.querySelector('.mb-pro').addEventListener('click',()=>{if(IF.openGate)IF.openGate();});
 if(P==='urunler')nb.querySelector('a').setAttribute('aria-current','page');if(P==='uzmanlik')nb.querySelector('.mb-uz').setAttribute('aria-current','page');
 IF.onLang.push(()=>{nb.setAttribute('aria-label',tr('mb_lab'));nb.querySelectorAll('[data-t]').forEach(e=>e.textContent=tr(e.dataset.t));});}
/* Revize 2 · mega menü: her başlık tam genişlikte, yukarıdan açılan panel; alt öğeler görselli kart.
   Görseli olmayan kart nötr yer tutucuyla görünür (gerçek fotoğraf gelince MG_IMG'ye ya da panelden IF_CMS.orn.menu'ya eklenir). */
{const MG_IMG={nav_kurul:'assets/img/bp-kurul.webp',nv_yay:'assets/img/bp-kutuphane.webp',ft_sss:'assets/img/bp-sss.webp',nv_urg:'genis/intrafarma-depo-1200.webp',nv_urs:'genis/intrafarma-flakon-paket-1200.webp',nv_ozc:'genis/ozel-uretim-menu.webp',nv_ilk:'genis/ozel-uretim-ilk-adim.webp',kurumsal:'genis/intrafarma-lobi-1200.webp',iletisim:'genis/intrafarma-bina-1200.webp'};

 const B=()=>window.IF_BASE||'',mgO=()=>(window.IF_CMS&&IF_CMS.orn&&IF_CMS.orn.menu)||{};
 const im=(s,u,fit)=>{s.classList.toggle('mg-ph',!u);s.classList.toggle('mg-fit',!!(u&&fit));s.innerHTML=u?'<img '+(s.closest('.k80-ac')||document.documentElement.classList.contains('k80-mga')?'src':'data-k80m')+'="'+esc2(u)+'" alt="" loading="lazy" decoding="async">':'';
  const g=s.firstChild;if(g)g.addEventListener('error',()=>{g.remove();s.classList.remove('mg-fit');s.classList.add('mg-ph');},{once:true});};
 const card=(href,txt,u,fit)=>{const a=document.createElement('a');a.className='mg-c';a.href=href;a.innerHTML='<span class="mg-im" aria-hidden="true"></span><span class="mg-tx"></span>';a.lastChild.textContent=txt;im(a.firstChild,u,fit);return a;};
 const ua=$('#nvUa'),hp=$('#nvHp');
 function megaBuild(){const D=window.IFD;if(!D)return;const L=IF.lang||'tr',O=mgO();
  $$('.mg-c[data-mg]').forEach(a=>{const k=a.dataset.mg,u=O[k]||(MG_IMG[k]?(/^assets\//.test(MG_IMG[k])?(window.IF_TEMA||B()):B()+'media/')+MG_IMG[k]:''),s=a.querySelector('.mg-im');if(s&&s.dataset.u!==u){s.dataset.u=u;im(s,u);}});
  $$('.mg-im[data-mgk]').forEach(s=>{const k=s.dataset.mgk,u=O[k]||(MG_IMG[k]?(/^assets\//.test(MG_IMG[k])?(window.IF_TEMA||B()):B()+'media/')+MG_IMG[k]:'');if(s.dataset.u!==u){s.dataset.u=u;im(s,u);}});
  /* Revize 15 · Klinik Alanlar: solda 01–09 liste, sağda öne çıkan 3 alan (WordPress: IF_CMS.orn.oneAlan = alan anahtarları) */
  if(ua){const CA=D.CA[L]||D.CA.en,C2=(D.CA2||{})[L]||(D.CA2||{}).en||[],AK=Array.isArray(O.alanKart)?O.alanKart:[];
   const lst=document.createElement('ul');lst.className='mg-gl';
   CA.forEach((n,i)=>{const li=document.createElement('li'),a=document.createElement('a');a.className='mg-gi';a.href=IFU.alan(i);a.innerHTML='<span></span>';IF_CA2(a.querySelector('span'),n);li.appendChild(a);lst.appendChild(li);});
   const ONE=(Array.isArray(O.oneAlan)&&O.oneAlan.length?O.oneAlan:['ortopedi-fiziksel-tip','dermatoloji-medikal-estetik']).map(k=>IFU.AL.indexOf(k)).filter(i=>i>=0).slice(0,2);
   const pw=document.createElement('div');pw.className='mg-pk';pw.innerHTML='<p class="mg-h"></p><div class="mg-pkg"></div>';pw.firstChild.textContent=tr('k15_one');
   ONE.forEach(i=>{const c=card(IFU.alan(i),'',AK[i]||(UA_IMG[i]?B()+'media/brans/'+UA_IMG[i]+'-kart.webp':''));const no=document.createElement('span');no.className='mg-no';
    const t=c.querySelector('.mg-tx');t.innerHTML='<b></b><small></small>';{const sk='k13_s'+i,sv=L==='tr'?tr(sk):'';t.firstChild.textContent=sv&&sv!==sk?sv:String(CA[i]).split(/\s[\/&]\s/)[0];}const k='k15_alt_'+IFU.AL[i],s=tr(k);t.lastChild.textContent=s&&s!==k?s:(C2[i]||'');pw.lastChild.appendChild(c);});
   {const l2=document.createElement('ul');l2.className='mg-gl mg-gl2';[...lst.children].slice(4).forEach(li=>l2.appendChild(li));ua.replaceChildren(lst,l2,pw);}}
  /* Revize 7 · Ürünler: solda 9 grubun listesi (Hyaluronik Asitler'in üzerine gelince yanda alt kategoriler; telefonda dokununca alt alta),
     yanda premium kitler. WordPress: grup adları ve alt kategoriler Ürünler panelinden, premium işareti üründen. */
  if(hp){const AX=D.AX[L]||D.AX.en,SB=D.AXSUB||{},PR=(D.PRODS||[]).filter(p=>p.pr);
   const lst=document.createElement('ul');lst.className='mg-gl';
   AX.forEach((n,i)=>{const ks=Object.keys(SB).filter(k=>SB[k][0]===i),li=document.createElement('li'),a=document.createElement('a');a.className='mg-gi';a.href=IFU.ax(i);
    a.innerHTML='<span></span>';a.querySelector('span').textContent=n;li.appendChild(a);
    if(ks.length>1){li.classList.add('has-sub');const b=document.createElement('button');b.type='button';b.className='mg-sbt';b.setAttribute('aria-expanded','false');b.setAttribute('aria-label',tr('mg_open')+': '+n);
     b.innerHTML='<svg viewBox="0 0 16 16" aria-hidden="true"><path d="m6 3 5 5-5 5"/></svg>';li.appendChild(b);
     const ul=document.createElement('ul');ul.className='mg-sub';ks.forEach(k=>{const l2=document.createElement('li'),s2=document.createElement('a');s2.href=IFU.q(IFU.U.urunler,{eksen:IFU.AXS[i],alt:k});s2.textContent=tr(SB[k][1]);l2.appendChild(s2);ul.appendChild(l2);});li.appendChild(ul);
     const tog=o=>{li.classList.toggle('sub-open',o);b.setAttribute('aria-expanded',String(o));};
     b.addEventListener('click',e=>{e.preventDefault();e.stopPropagation();tog(!li.classList.contains('sub-open'));});
     li.addEventListener('mouseenter',()=>{if(hov.matches&&innerWidth>1100)tog(true);});li.addEventListener('mouseleave',()=>{if(hov.matches&&innerWidth>1100)tog(false);});
     li.addEventListener('focusin',e=>{if(innerWidth>1100&&e.target.matches(':focus-visible'))tog(true);});li.addEventListener('focusout',e=>{if(!li.contains(e.relatedTarget))tog(false);});}
    lst.appendChild(li);});
   const kids=[lst];
   if(PR.length){const pw=document.createElement('div');pw.className='mg-pk';pw.innerHTML='<p class="mg-h"></p><div class="mg-pkg"></div>';pw.firstChild.textContent=tr('mg_prem');
    PR.slice(0,3).forEach(p=>pw.lastChild.appendChild(card(IFU.prod(p),p.n,p.img||'',1)));kids.push(pw);}
   hp.replaceChildren(...kids);}}
 /* eski çizim (düz bağlantılar) araya girerse kartlara geri dön */
 [ua,hp].forEach(el=>{if(el)new MutationObserver(()=>{if([...el.children].some(c=>!c.classList.contains('mg-c')&&!c.classList.contains('mg-gl')&&!c.classList.contains('mg-pk')))megaBuild();}).observe(el,{childList:true});});
 const hov=matchMedia('(hover:hover) and (pointer:fine)');
 megaBuild();IF.onLang.push(()=>setTimeout(megaBuild,0));
 /* Revize 4: başlık bağlantısı bölümün sayfasına gider; panel masaüstünde fareyle (kısa gecikmeyle) ve klavye odağıyla açılır,
    ok düğmesi her ekranda açar/kapatır. Aynı anda tek panel; Esc kapatır. */
 const shut=x=>{x.classList.remove('open');const g=x.querySelector('.nv-tg');if(g)g.setAttribute('aria-expanded','false');};
 const show=nv=>{$$('.site-top .nv.open').forEach(x=>{if(x!==nv)shut(x);});nv.classList.add('open');const g=nv.querySelector('.nv-tg');if(g)g.setAttribute('aria-expanded','true');};
 const desk=()=>innerWidth>1100;
 $$('.site-top .nv').forEach(nv=>{let tOpen=0,tShut=0;
  nv.addEventListener('mouseenter',()=>{if(!desk()||!hov.matches)return;clearTimeout(tShut);clearTimeout(tOpen);
   tOpen=setTimeout(()=>show(nv),$('.site-top .nv.open')?0:110);});
  nv.addEventListener('mouseleave',()=>{if(!desk()||!hov.matches)return;clearTimeout(tOpen);clearTimeout(tShut);
   tShut=setTimeout(()=>{if(!nv.querySelector(':focus-visible'))shut(nv);},320);});
  /* klavye: başlığa Tab ile gelince açılır, odak bölümden çıkınca kapanır */
  nv.addEventListener('focusin',e=>{if(desk()&&e.target.matches(':focus-visible'))show(nv);});
  nv.addEventListener('focusout',e=>{if(desk()&&!nv.contains(e.relatedTarget))setTimeout(()=>{if(!nv.matches(':hover'))shut(nv);},0);});});
 addEventListener('keydown',e=>{if(e.key!=='Escape')return;const a=document.activeElement,nv=a&&a.closest&&a.closest('.site-top .nv');if(!$('.site-top .nv.open'))return;$$('.site-top .nv.open').forEach(shut);if(nv){const g=nv.querySelector('.nv-tg');if(g)g.focus();}});
 /* ok düğmesinin erişilebilir adı: "Alt menüyü aç: Kurumsal" (dil değişince yenilenir) */
 const lab=()=>$$('.site-top .nv-tg').forEach(g=>{const t=g.parentElement.querySelector('.nv-t');g.setAttribute('aria-label',tr('mg_open')+': '+(t?t.textContent:''));});
 /* WordPress: Görünüm → Menüler → "Üst menü" konumu; öğeler data-menu ile eşleşir ({kurumsal:{url,title}, …}) */
 const wpm=()=>{const M=window.IF_CMS&&IF_CMS.ustMenu;if(!M)return;$$('.site-top [data-menu]').forEach(a=>{const o=M[a.dataset.menu];if(!o)return;
   if(o.url)a.href=o.url;if(o.title){a.removeAttribute('data-t');a.textContent=o.title;}});};
 wpm();lab();IF.onLang.push(()=>setTimeout(()=>{wpm();lab();},0));}

/* İletişim sayfası: tek form kartı (sekmeli), solda sonraki adımlar, altta bilgi kartları ve harita */
function ctBuild(){const v=$('#vIletisim');if(!v||v.querySelector('.ct'))return;
 const secs=[...v.querySelectorAll('section.if-fm')],g=v.querySelector('.il-g'),soc=v.querySelector('.il-soc');if(secs.length<2)return;
 const T=k=>esc2(tr(k));
 const w=document.createElement('div');w.className='ct';
 w.innerHTML='<aside class="ct-st" data-rv="up"><h2 data-t="ct_sh">'+T('ct_sh')+'</h2><p data-t="ct_sp">'+T('ct_sp')+'</p><ol>'+[1,2,3].map(i=>'<li><b data-t="ct_s'+i+'">'+T('ct_s'+i)+'</b><span data-t="ct_s'+i+'p">'+T('ct_s'+i+'p')+'</span></li>').join('')+'</ol></aside>'
  +'<div class="ct-card" data-rv="up"><div class="ct-tabs" role="tablist">'+secs.map(x=>{const k={form:'nv_ilf',bayilik:'nv_bay','yan-etki':'nv_ae'}[x.id]||'nv_ilf';return '<button type="button" role="tab" data-p="'+x.id+'" data-t="'+k+'"'+(x.id==='yan-etki'?' class="ct-ae"':'')+'>'+T(k)+'</button>';}).join('')+'</div><div class="ct-panes"></div></div>';
 const panes=w.querySelector('.ct-panes');
 secs.forEach(sec=>{const pn=document.createElement('div');pn.className='ct-pane';pn.id=sec.id;sec.removeAttribute('id');const hp=sec.querySelector('.if-fm-h p');if(hp){hp.className='ct-lede';pn.appendChild(hp);}const fm=sec.querySelector('form');if(fm)pn.appendChild(fm);else [...sec.children].filter(x=>!x.classList.contains('if-fm-h')).forEach(x=>pn.appendChild(x));panes.appendChild(pn);sec.remove();});
 const sec=g?g.closest('section'):v.querySelector('.pg-sec');sec.insertBefore(w,sec.firstChild);
 if(soc)soc.hidden=true;
 if(g){g.classList.add('ct-info');[['il_t','tel'],['il_m','mail'],['il_a','pin']].forEach(([k,ic],i)=>{});const ord=['il_t','il_m','il_a'],ics={il_t:'<path d="M5 4h3l2 5-2 1a11 11 0 0 0 6 6l1-2 5 2v3a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/>',il_m:'<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',il_a:'<path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>'};
  ord.forEach(k=>{const h=g.querySelector('h3[data-t="'+k+'"]');if(!h)return;const d=h.parentElement;d.removeAttribute('data-rv');d.classList.add('in');if(!d.querySelector('svg')){const s2=document.createElementNS('http://www.w3.org/2000/svg','svg');s2.setAttribute('viewBox','0 0 24 24');s2.setAttribute('aria-hidden','true');s2.innerHTML=ics[k];d.insertBefore(s2,d.firstChild);}g.appendChild(d);});
  w.after(g);
  const adr=(g.querySelector('[data-t="il_av"]')||{}).textContent||'Intrafarma Beylikdüzü İstanbul';
  /* Revize 87: 3B şehir maketi; haritaya dokununca telefonun harita uygulaması açılır (iPhone: Apple Haritalar, diğerleri: Google Haritalar) */
  const H=Object.assign({lat:41.0095299,lng:28.6548917,pid:'ChIJIyYSAStftRQR8uvuXMwpLGc',ad:'Intrafarma'},(window.IF_CMS&&IF_CMS.harita)||{}),ll=H.lat+','+H.lng,E=encodeURIComponent,hq=E(H.ad+', '+String(IF.tr('il_av')||adr).replace(/<[^>]*>/g,' ').replace(/\s+/g,' ').trim());
  const L={g:'https://www.google.com/maps/search/?api=1&query='+hq+(H.pid?'&query_place_id='+E(H.pid):''),gd:'https://www.google.com/maps/dir/?api=1&destination='+hq+(H.pid?'&destination_place_id='+E(H.pid):''),
   a:'https://maps.apple.com/?q='+E(H.ad)+'&ll='+ll,ad:'https://maps.apple.com/?daddr='+ll+'&q='+E(H.ad),y:'https://yandex.com.tr/harita/?pt='+H.lng+','+H.lat+'&z=17&l=map'};
  const ios=/iPad|iPhone|iPod/.test(navigator.userAgent)||(/Mac/.test(navigator.platform||'')&&navigator.maxTouchPoints>1);
  const ln=(c,u,k,t)=>'<a class="'+c+'" href="'+u.replace(/&/g,'&amp;')+'" target="_blank" rel="noopener"'+(k?' data-t="'+k+'"':'')+'>'+(t||T(k))+'</a>';
  const m=document.createElement('div');m.className='ct-map k87-map';
  m.innerHTML='<div class="k87-gr"><picture><source media="(max-width:760px)" srcset="'+(window.IF_BASE||'')+'media/gorsel/harita/adres-m.webp?v=87"><img src="'+(window.IF_BASE||'')+'media/gorsel/harita/adres.webp?v=87" alt="" loading="lazy" decoding="async"></picture><i class="k87-nb" aria-hidden="true"></i></div>'
   +ln('k87-tum',ios?L.a:L.g,'k87_ac')
   +'<div class="k87-kart"><b>'+H.ad.replace(/[&<>"]/g,'')+'</b><p data-t="il_av"></p>'+ln('k87-yol',ios?L.ad:L.gd,'k87_yol')
   +'<div class="k87-uy"><span data-t="k87_uy">'+T('k87_uy')+'</span>'+ln('',L.g,'','Google')+ln('',L.a,'','Apple')+ln('',L.y,'','Yandex')+'</div></div>'
   +ln('k87-osm','https://www.openstreetmap.org/copyright','k87_osm');
  m.querySelector('[data-t="il_av"]').innerHTML=(IF.tr('il_av')||adr);
  IF.onLang.push(()=>setTimeout(()=>{const p=m.querySelector('[data-t="il_av"]');if(p)p.innerHTML=IF.tr('il_av');m.querySelectorAll('[data-t^="k87_"]').forEach(e=>{e.textContent=IF.tr(e.dataset.t);});},0));
  g.after(m);}
 const tabs=[...w.querySelectorAll('.ct-tabs button')],ps=[...w.querySelectorAll('.ct-pane')];
 const sel=id=>{tabs.forEach(b=>{const on=b.dataset.p===id;b.setAttribute('aria-selected',on);b.tabIndex=on?0:-1;});ps.forEach(p=>p.hidden=p.id!==id);};
 tabs.forEach(b=>b.addEventListener('click',()=>{sel(b.dataset.p);history.replaceState(history.state,'','#'+b.dataset.p);}));
 const fromHash=()=>{const h=location.hash.slice(1);if(ps.some(p=>p.id===h)){sel(h);requestAnimationFrame(()=>w.scrollIntoView({block:'start'}));}else sel('form');};
 fromHash();addEventListener('hashchange',fromHash);
 v.querySelectorAll('.ct [data-rv]').forEach(e=>e.classList.add('in'));
 IF.onLang.push(()=>{w.querySelectorAll('[data-t]').forEach(e=>{const k=e.dataset.t;e.textContent=tr(k)+(k==='ct_map'?' →':'');});const mb=document.querySelector('.ct-mapb');if(mb)mb.textContent=tr('ct_map')+' →';});}
ctBuild();
/* Pro / katalog tam ekran: sahne yüksekliğini pencereye piksel olarak sabitle (Safari'de alt kısım beyaz kalıyordu) */
{const st=$('#stage'),H=document.documentElement;let on=false;
 const fit=()=>{if(!st)return;const full=H.classList.contains('stage-full');
  if(full){const vv=window.visualViewport,h=Math.max(innerHeight||0,H.clientHeight||0,vv?Math.round(vv.height*(vv.scale||1)):0);st.style.setProperty('height',h+'px','important');st.style.setProperty('top','0','important');st.style.setProperty('bottom','auto','important');}
  else{st.style.removeProperty('height');st.style.removeProperty('top');st.style.removeProperty('bottom');}
  if(full!==on){on=full;requestAnimationFrame(()=>dispatchEvent(new Event('resize')));setTimeout(()=>dispatchEvent(new Event('resize')),350);}};
 new MutationObserver(fit).observe(H,{attributes:true,attributeFilter:['class']});
 addEventListener('resize',()=>{if(on)fit();});if(window.visualViewport)visualViewport.addEventListener('resize',()=>{if(on)fit();});fit();}
/* KVKK sayfası: içindekiler, metindeki başlıklardan üretilir (metin WordPress'te değişse de güncel kalır) */
{const nav=document.querySelector('#vYasal .ys-toc'),doc=document.querySelector('#vYasal .ys-doc');
 if(nav&&doc){let n=0;doc.querySelectorAll('h2,h3').forEach(h=>{const t=(h.dataset.toc||h.textContent).trim();if(!t)return;
  if(!h.id)h.id='ys-b'+(++n);const a=document.createElement('a');a.href='#'+h.id;a.textContent=t;if(h.tagName==='H3')a.className='ys-sub';
  const art=h.tagName==='H2'&&h.closest('article');if(art&&art.id&&art.firstElementChild===h)a.href='#'+art.id;nav.appendChild(a);});}}

/* Pro telefon: hücre sayfayla birlikte kayar (kaydırma miktarı hücre çizimine iletilir) */
{const pu=$('.pro-ui');if(pu)pu.addEventListener('scroll',()=>{IF.proSY=innerWidth<760?pu.scrollTop:0;},{passive:true});}
/* Pro genel bakış: katalog şeridi aramanın altına, başlık bloğunun içine */
{const k=$('#katDl'),h=$('.pro-hero');if(k&&h&&k.parentElement!==h)h.appendChild(k);}

/* Üretim: iş birliği formu İletişim düzeninde (bant + bindirmeli kart + süreç adımları) */
function urBuild(){const v=$('#vUretim');if(!v||v.querySelector('.ur-ct'))return;const sec=v.querySelector('section.if-fm#isbirligi');if(!sec)return;
 const T=k=>esc2(tr(k)),h=sec.querySelector('.if-fm-h'),fm=sec.querySelector('form');if(!fm)return;
 const w=document.createElement('section');w.className='ur-cta';w.id='isbirligi';sec.removeAttribute('id');
 const img=new URL((window.IF_BASE||'')+'media/genis/intrafarma-ambalaj-1200.webp',location.href).href;
 w.innerHTML='<div class="ur-band" style="--im:url(&quot;'+img+'&quot;)"><div class="ur-band-in"><p class="eyebrow" data-t="ur_ey">'+T('ur_ey')+'</p><h2 data-t="isb_h">'+T('isb_h')+'</h2><p data-t="isb_p">'+T('isb_p')+'</p></div></div>'
  +'<div class="ct ur-ct"><aside class="ct-st"><h2 data-t="ur_sh">'+T('ur_sh')+'</h2><p data-t="ur_sp">'+T('ur_sp')+'</p><ol>'+[1,2,3].map(i=>'<li><b data-t="ur_s'+i+'">'+T('ur_s'+i)+'</b><span data-t="ur_s'+i+'p">'+T('ur_s'+i+'p')+'</span></li>').join('')+'</ol></aside>'
  +'<div class="ct-card"><div class="ct-pane"></div></div></div>';
 w.querySelector('.ct-pane').appendChild(fm);sec.replaceWith(w);}
urBuild();
{const st=$('#stage');if(st)st.addEventListener('scroll',()=>{if(st.scrollLeft)st.scrollLeft=0;if(st.scrollTop)st.scrollTop=0;},{passive:true});}

/* ===== Revize 13 ===== */
/* ana sayfa Klinik Alanlar: kayan şerit — oklar, haplar, sayaç, ilerleme; otomatik oynatma yok */
{const sec=$('#uzmanlik.k13-ua'),g=sec&&$('#uaG'),ch=$('#uaChips');
 if(sec&&g&&ch){const step=()=>{const c=g.querySelector('.ua-c');if(!c)return 288;const s=getComputedStyle(g);return c.getBoundingClientRect().width+(parseFloat(s.columnGap||s.gap)||18);};
  const cards=()=>[...g.querySelectorAll('.ua-c:not(.k16-cl)')],rtl=()=>document.documentElement.dir==='rtl';
  let sel=-1;const idx=()=>Math.round(Math.abs(g.scrollLeft)/step())%Math.max(1,cards().length);
  const go=i=>{const n=cards().length;i=Math.max(0,Math.min(n-1,i));g.scrollTo({left:(rtl()?-1:1)*i*step(),behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth'});};
  const chips=()=>{const D=window.IFD;if(!D)return;const L=IF.lang||'tr',CA=D.CA[L]||D.CA.en;ch.innerHTML='';
   CA.forEach((n,i)=>{const b=document.createElement('button');b.type='button';b.className='k13-chip';if(window.k78E&&k78E(i))b.style.display='none';const k='k13_s'+i,s=L==='tr'?tr(k):'';b.textContent=s&&s!==k?s:IF_CA1(n);if(IF_CAs(n))b.title=IF_CAs(n);b.addEventListener('click',()=>{sel=i;go(i);});ch.appendChild(b);});sync();};
  const sync=()=>{const n=cards().length,i0=idx(),end=Math.abs(g.scrollLeft)+g.clientWidth>=g.scrollWidth-4,i=end&&sel>i0?sel:i0,vis=Math.max(1,Math.min(n,Math.round(g.clientWidth/step())));
   $('#uaCur').textContent=String(i+1).padStart(2,'0');$('#uaTot').textContent=String(n).padStart(2,'0');
   $('#uaBar').style.width=Math.min(100,Math.round((Math.min(n,i+vis))/Math.max(1,n)*100))+'%';
   [...ch.children].forEach((b,k)=>b.setAttribute('aria-pressed',String(k===i)));
   $('#uaPrev').disabled=i<=0;$('#uaNext').disabled=false;};
  $('#uaPrev').addEventListener('click',()=>{sel=-1;go(idx()-1);});$('#uaNext').addEventListener('click',()=>{sel=-1;go(idx()+1);});g.addEventListener('pointerdown',()=>{sel=-1;},{passive:true});
  let t=0;g.addEventListener('scroll',()=>{cancelAnimationFrame(t);t=requestAnimationFrame(sync);},{passive:true});addEventListener('resize',sync);
  const flat=()=>cards().forEach(c=>{c.removeAttribute('data-rv');c.classList.add('in');});/* şeritte giriş efekti yok (yatayda yanlış tetikleniyordu) */
  new MutationObserver(()=>{flat();chips();}).observe(g,{childList:true});
  flat();chips();IF.onLang.push(()=>setTimeout(chips,0));}}
/* Kalite ve Belgeler bandı: WordPress'te belge yüklenince daire belgenin görseline döner (IF_CMS.orn.belge[i].img); yoksa "yakında" */
{const G=$('#qlG');if(G){const B=(window.IF_CMS&&IF_CMS.orn&&Array.isArray(IF_CMS.orn.belge))?IF_CMS.orn.belge:[];
 G.querySelectorAll('.k13-ql-c').forEach(c=>{const b=B[+c.dataset.i]||{};if(b.img){const r=c.querySelector('.k13-ql-r');r.classList.add('has-img');r.innerHTML='<img src="'+esc2(b.img)+'" alt="'+esc2(b.ad||r.querySelector('b').textContent)+'">';}
  else if(b.var){const s=c.querySelector('small');s.dataset.t='ql_d'+(+c.dataset.i+1);s.textContent=tr(s.dataset.t);}});}}
/* İş birlikleri başlık satırı: "35+ ortak" */
/* Revize 73 madde 1: .k13-pt-n (17 ortak) eklenmez */
/* ===== Revize 15 ===== */
/* rakamlar: tek kaynak (WordPress: IF_CMS.rakam) — [data-rk] öğeleri dil değişince de güncellenir */
window.IF_RAKAM=window.IF_RAKAM||Object.assign({yil:'15',alan:'20+',ortak:'35+',kongre:'299+'},(window.IF_CMS&&IF_CMS.rakam)||{},{urun:String(((window.IFD||{}).PRODS||[]).length||39),ptn:String(window.k50N?k50N():17)});
{const fill=()=>$$('[data-rk]').forEach(e=>{if(e.closest('.st-g'))return;const v=IF_RAKAM[e.dataset.rk];if(v!=null)e.textContent=v;});fill();IF.onLang.push(()=>setTimeout(fill,0));}
/* hero: telefonda dikey video; perde etkin slayta göre (koyu / açık) */
{const vh=$('#vh');if(vh){if(matchMedia('(max-width:640px)').matches)vh.querySelectorAll('video[data-src-m]').forEach(v=>{const s=v.querySelector('source');if(s)s.src=v.dataset.srcM;});
 const sync=()=>{const v=vh.querySelector('.vh-v.on');vh.dataset.veil=(v&&v.dataset.veil)||'';};
 new MutationObserver(sync).observe(vh.querySelector('.vh-media'),{subtree:true,attributes:true,attributeFilter:['class']});sync();}}
/* arka plan videoları: ekrandayken oynar; telefonda, hareket azaltmada ve veri tasarrufunda yalnız poster */
{const off=()=>matchMedia('(max-width:760px)').matches||matchMedia('(prefers-reduced-motion: reduce)').matches||(navigator.connection&&navigator.connection.saveData);
 const ld=v=>{K23.po(v);if(!off()&&!v.getAttribute('src')&&v.dataset.src)v.src=v.dataset.src;};
 const n=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting&&!K23.hid(e.target)){ld(e.target);n.unobserve(e.target);}}),{rootMargin:'300px 0px'});
 const o=new IntersectionObserver(es=>es.forEach(e=>{const v=e.target;if(e.isIntersecting&&!K23.hid(v)){ld(v);if(off())return;const p=v.play();if(p&&p.catch)p.catch(()=>{});}else v.pause();}),{threshold:.1});
 $$('video.k15-bgv').forEach(v=>{n.observe(v);o.observe(v);});}
/* ızgaralar birlikte görünür: gözlemci kartlara değil ızgaraya bağlı; 80 ms aralık; 1,5 sn güvenlik ağı */
{const SEL='#krG,.hk-g4,.bk-g,.uc-g,.bl-g,#hkPt,.k12-val-g,.st-g';
 const run=g=>{const k=[...g.children].filter(c=>c.matches('[data-rv]'));if(!k.length)return;
  k.forEach(c=>{try{ioIn.unobserve(c);ioOut.unobserve(c);}catch(e){}});
  const go=()=>{k.forEach((c,i)=>setTimeout(()=>c.classList.add('in'),i*80));setTimeout(()=>k.forEach(c=>c.classList.add('in')),1500);};
  const ob=new IntersectionObserver(es=>{if(es.some(e=>e.isIntersecting)){ob.disconnect();go();}},matchMedia('(max-width:767px)').matches?{threshold:0,rootMargin:'0px 0px -10% 0px'}:{threshold:.12});ob.observe(g);g.classList.add('k15-grp');};
 const scan=()=>$$(SEL).forEach(g=>{if(!g.dataset.k15){g.dataset.k15='1';run(g);}});
 scan();setTimeout(scan,600);}
/* iş birlikleri logoları: çok açık (beyaz) logolar koyulaştırılır ki beyaz kutuda görünsün */
{const chk=im=>{try{const c=document.createElement('canvas'),w=c.width=32,h=c.height=32,x=c.getContext('2d');x.drawImage(im,0,0,w,h);const d=x.getImageData(0,0,w,h).data;let s=0,n=0;
  for(let i=0;i<d.length;i+=4){if(d[i+3]>40){s+=(d[i]*.299+d[i+1]*.587+d[i+2]*.114)/255;n++;}}if(n&&s/n>.8)im.closest('.pt-l,.k12-lg').classList.add('lg-light');}catch(e){}};
 const scan=()=>$$('.pt-l img,.k12-lg img').forEach(im=>{if(im.dataset.k15)return;im.dataset.k15='1';if(im.complete&&im.naturalWidth)chk(im);else im.addEventListener('load',()=>chk(im),{once:true});});
 scan();setTimeout(scan,1200);}
/* hücre: 8 sn dokunulmazsa kendiliğinden anlatım (oturumda bir kez); "Dokun" ipucu */
{const sec=$('#hucre'),st=$('#stage');
 if(sec&&st){const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
  const tip=document.createElement('span');tip.className='k15-dokun';tip.setAttribute('aria-hidden','true');tip.innerHTML='<i></i><b data-t="k15_dokun"></b>';tip.querySelector('b').textContent=tr('k15_dokun');st.appendChild(tip);
  const pn=document.createElement('aside');pn.className='k15-pn';pn.hidden=true;pn.setAttribute('aria-live','polite');
  pn.innerHTML='<div class="k15-pn-hd"><span data-t="k15_c_ey"></span><button type="button" class="k15-pn-x"><span aria-hidden="true">×</span></button></div><b class="k15-pn-h" data-t="k15_c_h"></b><ol>'
   +[1,2,3].map(i=>'<li><i>'+i+'</i><span data-t="k15_c'+i+'"></span></li>').join('')+'</ol><div class="k15-pn-bar"><i></i></div>';
  const txt=()=>{pn.querySelectorAll('[data-t]').forEach(e=>e.textContent=tr(e.dataset.t));pn.querySelector('.k15-pn-x').setAttribute('aria-label',tr('x_close'));tip.querySelector('b').textContent=tr('k15_dokun');};txt();IF.onLang.push(txt);
  st.appendChild(pn);
  let vis=false,idle=0,tm=[],auto=false,done=false;try{done=sessionStorage.getItem('if_c3auto')==='1';}catch(e){}
  const step=i=>pn.querySelectorAll('li').forEach((l,k)=>l.classList.toggle('on',k<=i));
  const stop=()=>{tm.forEach(clearTimeout);tm=[];auto=false;};
  const close=()=>{stop();pn.classList.remove('on');setTimeout(()=>{pn.hidden=true;},350);};
  pn.querySelector('.k15-pn-x').addEventListener('click',e=>{e.stopPropagation();close();});
  const start=()=>{if(done||IF.mode!=='public')return;done=true;try{sessionStorage.setItem('if_c3auto','1');}catch(e){}
   pn.hidden=false;st.classList.add('k15-acted');requestAnimationFrame(()=>pn.classList.add('on'));
   if(RM){step(2);pn.classList.add('static');return;}
   auto=true;step(0);pn.classList.add('run');if(window.IF.c3)IF.c3.emit();
   tm.push(setTimeout(()=>step(1),2800),setTimeout(()=>{step(2);if(window.IF.c3)IF.c3.emit();},5600),setTimeout(()=>{auto=false;},8400));};
  st.addEventListener('pointerdown',e=>{if(e.target.closest('.k15-pn'))return;idle=0;st.classList.add('k15-acted');if(auto)close();},true);
  new IntersectionObserver(es=>{vis=es[0].intersectionRatio>=.5;},{threshold:[0,.5,1]}).observe(st);
  setInterval(()=>{if(done||!vis||document.hidden||IF.overlay)return;const a=window.IF.c3&&IF.c3.info().acted;if(a){done=true;return;}idle+=500;},500);}}
/* ===== Revize 16 ===== */
/* ana sayfa Klinik Alanlar şeridi: sonsuz döngü (klonlar), 4 sn'de bir kayma, sürükleme, giriş hareketi */
{const sec=$('#uzmanlik.k13-ua'),g=sec&&$('#uaG');
 if(g){const RM=matchMedia('(prefers-reduced-motion: reduce)').matches,rtl=()=>document.documentElement.dir==='rtl';
  const orig=()=>[...g.querySelectorAll('.ua-c:not(.k16-cl)')];
  const step=()=>{const c=g.querySelector('.ua-c');if(!c)return 380;const s=getComputedStyle(g);return c.getBoundingClientRect().width+(parseFloat(s.columnGap||s.gap)||20);};
  const clone=()=>{if(g.querySelector('.k16-cl')||!orig().length)return;orig().forEach(c=>{const k=c.cloneNode(true);k.classList.add('k16-cl','in');k.setAttribute('aria-hidden','true');k.tabIndex=-1;k.querySelectorAll('a,button').forEach(x=>x.tabIndex=-1);g.appendChild(k);});};
  new MutationObserver(()=>clone()).observe(g,{childList:true});clone();
  const span=()=>orig().length*step();
  const wrap=()=>{const L=Math.abs(g.scrollLeft),S=span();if(S&&L>=S-2){g.classList.add('k16-jump');g.scrollLeft=(rtl()?-1:1)*(L-S);requestAnimationFrame(()=>g.classList.remove('k16-jump'));}};
  let st=0;g.addEventListener('scroll',()=>{clearTimeout(st);st=setTimeout(wrap,140);},{passive:true});
  /* otomatik kayma: fare üstündeyken, sekme gizliyken, hareket azaltmada durur */
  let hov=false,drag=null,vis=false;g.addEventListener('mouseenter',()=>hov=true);g.addEventListener('mouseleave',()=>hov=false);
  new IntersectionObserver(es=>{vis=es[0].isIntersecting;if(vis&&!sec.classList.contains('k16-in')){sec.classList.add('k16-in');}},{threshold:.25}).observe(g);
  /* yumuşak kayış: yavaş başlar, yavaş durur (ease-in-out), 1,6 sn */
  let anim=0;const ease=t=>t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2;
  const glide=(dx,dur)=>{cancelAnimationFrame(anim);const s0=g.scrollLeft,t0=performance.now();g.classList.add('k16-jump','k16-gl');
   const f=now=>{const t=Math.min(1,(now-t0)/dur);g.scrollLeft=s0+dx*ease(t);if(t<1)anim=requestAnimationFrame(f);else{anim=0;g.classList.remove('k16-jump','k16-gl');wrap();}};anim=requestAnimationFrame(f);};
  if(!RM)setInterval(()=>{if(hov||drag||anim||!vis||document.hidden)return;glide((rtl()?-1:1)*step(),1600);},5500);
  /* sürükleme (fare) */
  g.addEventListener('pointerdown',e=>{if(e.pointerType!=='mouse'||e.button!==0)return;cancelAnimationFrame(anim);anim=0;g.classList.remove('k16-gl');drag={x:e.clientX,l:g.scrollLeft,m:0};g.classList.add('k16-drag');});
  addEventListener('pointermove',e=>{if(!drag)return;const d=e.clientX-drag.x;drag.m=Math.max(drag.m,Math.abs(d));g.scrollLeft=drag.l-d;});
  addEventListener('pointerup',()=>{if(!drag)return;const m=drag.m;drag=null;g.classList.remove('k16-drag');
   const i=Math.round(Math.abs(g.scrollLeft)/step());glide((rtl()?-1:1)*i*step()-g.scrollLeft,650);
   if(m>6){const stop=ev=>{ev.preventDefault();ev.stopPropagation();};g.addEventListener('click',stop,{capture:true,once:true});setTimeout(()=>g.removeEventListener('click',stop,true),60);}});
  g.addEventListener('dragstart',e=>e.preventDefault());
  /* oklar da aynı yumuşak hareketle */
  [['#uaPrev',-1],['#uaNext',1]].forEach(([q,d])=>{const bt=$(q);if(bt)bt.addEventListener('click',e=>{e.stopImmediatePropagation();const k=Math.round(Math.abs(g.scrollLeft)/step())+d;glide((rtl()?-1:1)*Math.max(0,k)*step()-g.scrollLeft,1000);},true);});}}
/* Kurumsal: Vizyon / Misyon / Kalite sekmeleri (ok tuşlarıyla gezinme) */
{const tl=document.querySelector('.k16-tabs');if(tl){const tabs=[...tl.querySelectorAll('[role=tab]')];
 const sel=t=>{tabs.forEach(x=>{const on=x===t,p=document.getElementById(x.getAttribute('aria-controls'));x.setAttribute('aria-selected',String(on));x.tabIndex=on?0:-1;
   if(on){p.hidden=false;p.classList.remove('k16-on');void p.offsetWidth;p.classList.add('k16-on');}else p.hidden=true;});};
 tabs.forEach((t,i)=>{t.addEventListener('click',()=>sel(t));t.addEventListener('keydown',e=>{const k={ArrowRight:1,ArrowLeft:-1,ArrowDown:1,ArrowUp:-1}[e.key];if(e.key==='Home'||e.key==='End'){e.preventDefault();const n=tabs[e.key==='Home'?0:tabs.length-1];sel(n);n.focus();return;}
  if(!k)return;e.preventDefault();const d=document.documentElement.dir==='rtl'&&(e.key==='ArrowRight'||e.key==='ArrowLeft')?-k:k,n=tabs[(i+d+tabs.length)%tabs.length];sel(n);n.focus();});});}}
/* ===== Revize 17 ===== */
/* iç sayfa hero görselleri (tek bileşen .k17-hero); ana sayfa hero'su ayrı, dokunulmaz */
{const B=window.IF_BASE||'',RM=matchMedia('(prefers-reduced-motion: reduce)').matches||!!(navigator.connection&&navigator.connection.saveData);
 const M={bilim:{v:'lab-tezgah',fp:'60% 50%'},urunler:{v:'lab-siringa',vm:'lab-siringa-dikey',fp:'70% 50%'},uretim:{i:'genis/ozel-uretim-hero.webp',fp:'74% 64%'}};
 const pg=document.querySelector('.view:not([hidden])>.pg.k17-hero'),key=(document.documentElement.dataset.page||'').toLowerCase(),o=M[key];
 if(pg&&o&&!pg.querySelector('.k17-m')){const f=document.createElement('figure');f.className='k17-m';f.setAttribute('aria-hidden','true');
  if(o.v){if(o.vm&&matchMedia('(max-width:600px)').matches){o.v=o.vm;o.fp='50% 50%';}const po=B+'media/video/'+o.v+'-poster.webp?v=80';
   if(RM){f.innerHTML='<img src="'+po+'" alt="" decoding="async">';}
   else{const v=document.createElement('video');v.muted=true;v.defaultMuted=true;v.loop=true;v.playsInline=true;v.autoplay=true;v.preload='metadata';v.poster=po;
    ['muted','playsinline','autoplay','loop'].forEach(a=>v.setAttribute(a,''));v.src=B+'media/video/'+o.v+'.mp4?v=80';f.appendChild(v);
    new IntersectionObserver(es=>{es.forEach(e=>{if(e.isIntersecting){const p=v.play();if(p&&p.catch)p.catch(()=>{});}else v.pause();});}).observe(f);}}
  else f.innerHTML='<img src="'+B+'media/'+o.i+'" alt="" decoding="async" fetchpriority="high">';
  f.firstElementChild.style.setProperty('--fp',o.fp);pg.appendChild(f);pg.classList.add('k17-has');}
 /* Klinik Alanlar yelpazesi: alan sayısı listedeki karttan */
 const n=document.getElementById('k17FanN'),g=document.getElementById('uzG');
 if(n&&g){const up=()=>{const c=g.querySelectorAll('.ua-c').length;if(c)n.textContent=c;};up();new MutationObserver(up).observe(g,{childList:true});}
 /* madde 3: iki panelli kompakt form kartı (.k17-fc). Gönderim mantığı aynen; yalnız düzen ve görünüm */
 const ub=document.querySelector('#vUretim .ur-band');if(ub)ub.remove();
 const T=k=>esc2(tr(k)),IC={tel:'<path d="M5 4h3l2 5-2 1a11 11 0 0 0 6 6l1-2 5 2v3a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/>',mail:'<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',pin:'<path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>'};
 const PH={kurum:'k17_ph_firma',ad:'k17_ph_ad',eposta:'k17_ph_mail',tel:'k17_ph_tel'};
 const fForm=(f,isUr)=>{if(!f||f.classList.contains('k17-f'))return;f.classList.add('k17-f');
  f.querySelectorAll('input[name],textarea[name]').forEach(x=>{const k=PH[x.name];if(k){x.placeholder=tr(k);x.dataset.tp=k;}});
  const ta=f.querySelector('textarea');if(ta){ta.rows=3;if(isUr){ta.placeholder=tr('k17_ph_fikir');ta.dataset.tp='k17_ph_fikir';const l=ta.closest('.fld2');const s=l&&l.querySelector('.lb>span[data-t]');if(s){s.dataset.t='k17_fikir';s.textContent=tr('k17_fikir');}}}
  const chk=f.querySelector('.chk'),act=f.querySelector('.if-fm-a');if(chk&&act){const s=chk.querySelector('span[data-t]');if(s){s.dataset.t='k17_onay';s.innerHTML=tr('k17_onay');}
   const bar=document.createElement('div');bar.className='k17-bar';act.before(bar);bar.appendChild(chk);bar.appendChild(act);act.classList.remove('full');}
  const m=f.querySelector('.if-fm-m'),b=f.querySelector('button[type=submit]');
  if(m&&b){const bs=b.querySelector('span[data-t]');new MutationObserver(()=>{const ok=m.classList.contains('ok');f.classList.toggle('k17-done',ok);if(bs){bs.dataset.t=ok?'k17_sent':'f_send';bs.textContent=tr(bs.dataset.t);}if(ok)b.disabled=true;}).observe(m,{attributes:true,attributeFilter:['class']});
   f.addEventListener('input',()=>{if(f.classList.contains('k17-done')){m.classList.remove('ok');m.textContent='';b.disabled=false;}});}};
 const card=(ct,o)=>{if(!ct||ct.classList.contains('k17-fc'))return;ct.classList.add('k17-fc');const st=ct.querySelector('.ct-st'),cc=ct.querySelector('.ct-card');if(!st||!cc)return;
  st.classList.add('k17-fl');st.removeAttribute('data-rv');cc.classList.add('k17-fr');cc.removeAttribute('data-rv');
  st.innerHTML='<img class="k17-im" src="'+(window.IF_BASE||'')+'media/'+o.img+'" alt="" loading="lazy" decoding="async"><div class="k17-veil"></div>'
   +'<div class="k17-tx"><p class="k17-ey" data-t="'+o.ey+'">'+T(o.ey)+'</p><h2 data-t="'+o.h+'">'+tr(o.h)+'</h2><p data-t="'+o.p+'">'+T(o.p)+'</p></div>'
   +'<ol class="k17-ls">'+o.ls.map((r,i)=>'<li><span class="k17-no" aria-hidden="true">'+(r.ic?'<svg viewBox="0 0 24 24">'+IC[r.ic]+'</svg>':(i+1))+'</span><span><b data-t="'+r.b+'">'+T(r.b)+'</b><span data-t="'+r.t+'">'+tr(r.t)+'</span></span></li>').join('')+'</ol>';
  if(o.hd){const C=(window.IF_CMS&&IF_CMS.formNot)||'';cc.insertAdjacentHTML('afterbegin','<div class="k17-hd"><h2 data-t="k17_fm_h">'+T('k17_fm_h')+'</h2><span class="k17-rq"><b>*</b> <span data-t="k17_zor">'+T('k17_zor')+'</span></span></div>'+(C?'<p class="k17-nt">'+esc2(C)+'</p>':''));}
  cc.querySelectorAll('.if-fm-f').forEach(f=>fForm(f,o.ur));
  const band=ct.closest('section');if(band)band.classList.add('k17-band');};
 const ur=document.querySelector('#vUretim .ur-ct');
 if(ur){const cta=ur.closest('.ur-cta'),hero=document.querySelector('#vUretim>.pg.k17-hero');if(cta&&hero){hero.after(cta);}
  card(ur,{ur:1,hd:1,img:'genis/ozel-uretim-hero.webp',ey:'k17_ur_ey',h:'k17_ur_h',p:'ur_sp',ls:[1,2,3].map(i=>({b:'ur_s'+i,t:'ur_s'+i+'p'}))});}
 const ic=document.querySelector('#vIletisim .ct:not(.ur-ct)');
 if(ic)card(ic,{img:'genis/lab-eldiven.webp',ey:'k17_il_ey',h:'k17_il_h',p:'ct_sp',ls:[{ic:'pin',b:'k17_adr',t:'il_av'},{ic:'tel',b:'k17_tel',t:'il_tv'},{ic:'mail',b:'k17_mail',t:'il_mv'}]});
 IF.onLang.push(()=>{document.querySelectorAll('.k17-fc [data-t]').forEach(e=>{const k=e.dataset.t;if(/^(k17_ur_h|k17_il_h|k17_onay|il_av|il_tv|il_mv)$/.test(k))e.innerHTML=tr(k);else e.textContent=tr(k);});document.querySelectorAll('.k17-f [data-tp]').forEach(x=>x.placeholder=tr(x.dataset.tp));});}
/* ===== Revize 18 ===== */
/* 1 · hero: 3 slayt, her slaytın kendi metin bloğu (etkin videoya göre) */
{const vh=$('#vh');if(vh){const vs=[...vh.querySelectorAll('.vh-v')],C=[...vh.querySelectorAll('.vh-copy.k18-c')];
 const sync=()=>{const i=Math.max(0,vs.findIndex(v=>v.classList.contains('on')));vh.dataset.s=i;
  C.forEach(c=>{const on=+c.dataset.s===i;c.setAttribute('aria-hidden',String(!on));c.querySelectorAll('a').forEach(a=>{if(on)a.removeAttribute('tabindex');else a.setAttribute('tabindex','-1');});});};
 new MutationObserver(sync).observe(vh.querySelector('.vh-media'),{subtree:true,attributes:true,attributeFilter:['class']});sync();
 const b=vh.querySelector('[data-k18=hucre]');if(b)b.addEventListener('click',e=>{const s=$('#hucre');if(!s)return;e.preventDefault();
  s.scrollIntoView({behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth',block:'start'});
  setTimeout(()=>dispatchEvent(new CustomEvent('k18-hucre')),900);});}}
/* 2 · ana sayfa Ürünler: başlığın altında alt başlık */
{const h=$('#hpH');if(h&&!$('#urunler .k18-hp-alt')){const p=document.createElement('p');p.className='k18-hp-alt';p.dataset.t='k18_hp_alt';p.textContent=tr('k18_hp_alt');h.after(p);IF.onLang.push(()=>{p.textContent=tr('k18_hp_alt');});}}
/* 3 · ürün görsellerinde CSS 3D kutu. Veri: ürün.kutu (true/false), ürün.kutu3d (gerçek 3D render; doluysa kutu yerine o görsel).
   Varsayılan: adında "Kit" geçenler ve düz önden kutu fotoğrafı olanlar. */
{const KUTU=['regenflex-kit','arthroplus-kit','plusflex-kit','arthrys','arthrys-regain','regenflex-bio-plus','regenflex-starter','inartro','milliexo','moveura','hyalint'];
 const base=u=>String(u||'').split(/[?#]/)[0].split('/').pop().replace(/\.[a-z0-9]+$/i,'');
 let PM=null;const pmap=()=>{if(PM)return PM;PM={};((window.IFD&&IFD.PRODS)||[]).forEach(p=>{if(p&&p.img)PM[base(p.img)]=p;});return PM;};
 const isBox=p=>p.kutu!=null&&p.kutu!==''?!!p.kutu&&p.kutu!=='0'&&p.kutu!=='false':(/\bkit\b/i.test(p.n||'')||KUTU.includes(base(p.img)));
 const INFO={};
 const info=src=>INFO[src]||(INFO[src]=new Promise(res=>{const im=new Image();im.decoding='async';
  im.onload=()=>{try{const W=im.naturalWidth,H=im.naturalHeight,k=Math.min(1,360/Math.max(W,H)),w=Math.max(2,Math.round(W*k)),h=Math.max(2,Math.round(H*k));
   const c=document.createElement('canvas');c.width=w;c.height=h;const x=c.getContext('2d',{willReadFrequently:true});x.drawImage(im,0,0,w,h);const d=x.getImageData(0,0,w,h).data;
   let x0=w,y0=h,x1=-1,y1=-1;for(let y=0;y<h;y++)for(let i=0;i<w;i++)if(d[(y*w+i)*4+3]>60){if(i<x0)x0=i;if(i>x1)x1=i;if(y<y0)y0=y;if(y>y1)y1=y;}
   if(x1<x0||y1<y0)return res(null);
   const avg=(ax,ay,bx,by)=>{let r=0,g=0,b=0,n=0;for(let y=ay;y<=by;y++)for(let i=ax;i<=bx;i++){const q=(y*w+i)*4;if(d[q+3]>200){r+=d[q];g+=d[q+1];b+=d[q+2];n++;}}return n?[r/n,g/n,b/n]:[205,212,220];};
   const sw=Math.max(1,Math.round((x1-x0)*.04)),sh=Math.max(1,Math.round((y1-y0)*.05));
   res({A:W/H,bx:x0/w,by:y0/h,bw:(x1-x0+1)/w,bh:(y1-y0+1)/h,sd:avg(x1-sw,y0,x1,y1),tp:avg(x0,y0,x1,y0+sh)});}catch(e){res(null);}};
  im.onerror=()=>res(null);im.src=src;}));
 const rgb=(c,m,add)=>'rgb('+c.map(v=>Math.round(Math.min(255,v*m+add))).join(',')+')';
 const RO=window.ResizeObserver?new ResizeObserver(es=>es.forEach(e=>{const f=e.target.__b3;if(f)f();})):null;
 const make=(img,I)=>{const par=img.parentElement;if(!par)return;if(getComputedStyle(par).position==='static')par.style.position='relative';
  let bx=par.querySelector(':scope>.box3d');if(!bx){bx=document.createElement('span');bx.className='box3d';bx.setAttribute('aria-hidden','true');bx.innerHTML='<span class="b3-r"><span class="b3-t"></span><span class="b3-s"></span><span class="b3-f"></span></span>';par.appendChild(bx);}
  const f=bx.querySelector('.b3-f'),src=img.currentSrc||img.src;
  f.style.backgroundImage='url("'+src.replace(/"/g,'%22')+'")';
  f.style.backgroundSize=(100/I.bw)+'% '+(100/I.bh)+'%';
  f.style.backgroundPosition=(I.bw<1?I.bx/(1-I.bw)*100:0)+'% '+(I.bh<1?I.by/(1-I.bh)*100:0)+'%';
  bx.style.setProperty('--sc',rgb(I.sd,.82,0));bx.style.setProperty('--tc',rgb(I.tp,.75,64));
  img.classList.add('b3-src');par.classList.add('b3-on');
  const place=()=>{if(!img.isConnected)return;const cs=getComputedStyle(img),num=v=>parseFloat(v)||0;
   const pl=num(cs.paddingLeft),pr=num(cs.paddingRight),pt=num(cs.paddingTop),pb=num(cs.paddingBottom);
   const cw=img.offsetWidth-pl-pr,ch=img.offsetHeight-pt-pb;if(cw<4||ch<4){bx.style.display='none';return;}bx.style.display='';
   let dw=cw,dh=ch;if(cs.objectFit!=='fill'){if(cw/ch>I.A){dh=ch;dw=ch*I.A;}else{dw=cw;dh=cw/I.A;}}
   const op=cs.objectPosition.split(' ').map(v=>/%$/.test(v)?parseFloat(v)/100:.5);
   const ox=(cw-dw)*(op[0]==null?.5:op[0]),oy=(ch-dh)*(op[1]==null?.5:op[1]);
   const W=dw*I.bw*.86,H=dh*I.bh*.86;
   const L=img.offsetLeft+pl+ox+dw*I.bx+dw*I.bw*.06,T=img.offsetTop+pt+oy+dh*I.by+dh*I.bh*.08;
   Object.assign(bx.style,{left:L+'px',top:T+'px',width:W+'px',height:H+'px'});bx.style.setProperty('--d',Math.round(Math.min(W,H*1.6)*.22)+'px');};
  img.__b3=place;place();if(RO&&!img.__b3o){img.__b3o=1;RO.observe(img);}};
 const scan=()=>{const M=pmap();
  $$('.uc-art>img.uc-ci,.uc-vis>img:not(.u29-x),.kb-c>img,.mg-im>img,.srch-r img,.pthumb>img,.pph>img:not(.u29-x),.u29-th>img').forEach(img=>{if(img.closest('.u29-th'))return;if(img.dataset.b3==='1'&&img.parentElement.querySelector(':scope>.box3d'))return;
   const p=M[base(img.getAttribute('src'))];if(!p)return;img.dataset.b3='1';
   {const K3D=["arthroplus-kit", "arthrys-2-mg", "arthrys-5-mg", "arthrys-regain", "atrofit", "chronohyal-time", "chronohyal-volume", "collpeak", "collygen-membran", "easy-prp", "exonish-20-milyar-5-ml", "exonish-nazal-5-milyar-5-ml", "hipsafe", "hipsafe-kapali", "hyalint", "hyaluaura", "hyaluzen", "imag", "inartro", "intra-type-ii", "lipocell-mini", "lipocell-mini-svf", "mezenkimal-kok-hucre", "milliexo", "moveura", "nemact", "nemplus", "nuvohla", "nuvohla-lift", "osblass", "osblass-sase", "pext", "pext-kutu", "plusflex-kit", "regenflex-bio-plus", "regenflex-kit", "regenflex-starter", "regenflex-t-m", "sw-abmc-bmac", "synchro-forte", "vivexo-5-milyar-2-ml", "vivexo-5-milyar-5-ml", "wellisair"],sl=window.IFU&&IFU.slug?IFU.slug(p.n):'';if(p.own){window.IF29&&IF29.mark(img,p,sl);return;}const k3=p.kutu3d||(sl&&K3D.includes(sl)?(window.IF_BASE||'')+'media/urun/3d/'+sl+'.webp'+(['arthroplus-kit', 'arthrys-2-mg', 'arthrys-5-mg', 'arthrys-regain', 'atrofit', 'collpeak', 'collygen-membran', 'easy-prp', 'inartro', 'intra-type-ii', 'lipocell-mini-svf', 'milliexo', 'nemact', 'osblass', 'plusflex-kit', 'regenflex-bio-plus', 'regenflex-kit', 'regenflex-starter', 'regenflex-t-m', 'sw-abmc-bmac', 'synchro-forte', 'exonish-20-milyar-5-ml', 'exonish-nazal-5-milyar-5-ml', 'imag', 'mezenkimal-kok-hucre', 'pext', 'vivexo-5-milyar-2-ml', 'vivexo-5-milyar-5-ml'].includes(sl)?'?v=90':['intra-type-ii'].includes(sl)?'?v=86':['arthroplus-kit', 'arthrys-2-mg', 'arthrys-5-mg', 'arthrys-regain', 'atrofit', 'chronohyal-time', 'chronohyal-volume', 'collpeak', 'collygen-membran', 'easy-prp', 'exonish-20-milyar-5-ml', 'exonish-nazal-5-milyar-5-ml', 'hipsafe-kapali', 'hipsafe', 'imag', 'inartro', 'intra-type-ii', 'lipocell-mini-svf', 'mezenkimal-kok-hucre', 'milliexo', 'nemact', 'nuvohla-lift', 'nuvohla', 'osblass', 'pext-kutu', 'pext', 'plusflex-kit', 'regenflex-bio-plus', 'regenflex-kit', 'regenflex-starter', 'regenflex-t-m', 'sw-abmc-bmac', 'synchro-forte', 'vivexo-5-milyar-2-ml', 'vivexo-5-milyar-5-ml', 'wellisair'].includes(sl)?'?v=84':['arthroplus-kit','arthrys-2-mg','arthrys-5-mg','arthrys-regain','atrofit','chronohyal-time','chronohyal-volume','collpeak','collygen-membran','easy-prp','inartro','intra-type-ii','lipocell-mini-svf','milliexo','nuvohla','nuvohla-lift','osblass','plusflex-kit','regenflex-bio-plus','regenflex-kit','regenflex-starter','regenflex-t-m','sw-abmc-bmac','synchro-forte'].includes(sl)?'?v=73':['vivexo-5-milyar-5-ml', 'vivexo-5-milyar-2-ml', 'exonish-20-milyar-5-ml', 'exonish-nazal-5-milyar-5-ml'].includes(sl)?'?v=83':['pext','imag','mezenkimal-kok-hucre'].includes(sl)?'?v=70':'?v=68'):'');if(k3){if(img.getAttribute('src')!==k3)img.src=k3;img.classList.add('u3d');img.parentElement.classList.add('has-u3d');window.IF29&&IF29.mark(img,p,sl);return;}}
   return; /* Revize 21: CSS 3D kutu kaldırıldı (gerçek render gelene kadar düz fotoğraf) */
   const go=()=>info(img.getAttribute('src')).then(I=>{if(I)make(img,I);});
   if(img.complete&&img.naturalWidth)go();else img.addEventListener('load',go,{once:true});});};
 let q=0;new MutationObserver(()=>{if(!q){q=1;requestAnimationFrame(()=>{q=0;scan();});}}).observe(document.body,{childList:true,subtree:true});
 scan();addEventListener('resize',()=>$$('img.b3-src').forEach(i=>i.__b3&&i.__b3()));}
/* 5 · hücre: yönlendirme, 3 adım, otomatik anlatım (hücreden kopan eksozom → büyüteç ve bilgi kartı → alıcı hücre) */
{const sec=$('#hucre'),st=$('#stage'),cw=sec&&sec.querySelector('.cw');
 if(false&&sec&&st&&cw){const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
  const IC=['<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 4.5v-2M4.6 6.1 3.2 4.7M3 10.5H1M13.4 6.1l1.4-1.4"/><path d="m9 9 11 4.2-4.6 1.6 3.8 3.8-1.8 1.8-3.8-3.8L12 21.2z"/></svg>',
   '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5"/><path d="m15.5 15.5 5 5M10.5 7.5v6M7.5 10.5h6"/></svg>',
   '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="5.5" cy="12" r="3.5"/><circle cx="18.5" cy="12" r="3.5"/><path d="M9 12h6"/><circle cx="12" cy="12" r="1.2"/></svg>'];
  const S=document.createElement('ol');S.className='k18-steps';S.setAttribute('aria-label',tr('c_ey')||'');
  S.innerHTML=[1,2,3].map(i=>'<li><span class="k18-si">'+IC[i-1]+'</span><span class="k18-sx"><small data-t="k18_c'+i+'_e"></small><b data-t="k18_c'+i+'_h"></b><span data-t="k18_c'+i+'_p"></span></span></li>').join('');
  cw.after(S);
  const txt=()=>S.querySelectorAll('[data-t]').forEach(e=>{e.textContent=tr(e.dataset.t);});txt();IF.onLang.push(txt);
  const step=i=>S.querySelectorAll('li').forEach((l,k)=>l.classList.toggle('on',k===i));
  if(RM)S.classList.add('k18-all');
  /* alıcı hücre ve yolculuk eden eksozom (DOM katmanı) */
  const R=document.createElement('div');R.className='k18-rx';R.setAttribute('aria-hidden','true');R.innerHTML='<i class="k18-rc"><i class="k18-rw"></i></i><i class="k18-bb"></i>';st.appendChild(R);
  const bb=R.querySelector('.k18-bb'),rc=R.querySelector('.k18-rc');
  const C3=()=>window.IF&&IF.c3,pub=()=>IF.mode==='public'&&!IF.overlay&&!document.documentElement.classList.contains('stage-full');
  const receive=()=>{if(RM)return;const W=st.clientWidth,H=st.clientHeight,desk=W>=760,c=IF.cell&&IF.cell.x?IF.cell:{x:W*.5,y:H*.5};
   const r0=Math.min(W,H)*(desk?.13:.16),sx=c.x+Math.min(W,H)*.2,sy=c.y-Math.min(W,H)*.06,tx=desk?W*.86:W*.78,ty=desk?H*.66:H*.8;
   rc.style.cssText='left:'+tx+'px;top:'+ty+'px;width:'+(r0*2)+'px;height:'+(r0*2)+'px';
   bb.style.cssText='left:'+sx+'px;top:'+sy+'px;--tx:'+(tx-sx-r0*.55)+'px;--ty:'+(ty-sy)+'px';
   R.classList.remove('go','hit');void R.offsetWidth;R.classList.add('on','go');
   T.push(setTimeout(()=>R.classList.add('hit'),2500),setTimeout(()=>R.classList.remove('go'),3200),setTimeout(()=>R.classList.remove('on','hit'),4200));};
  let T=[],auto=false,vis=false,idle=0,armed=true,lastN=0,lastF=0,shown=false;
  const clear=()=>{T.forEach(clearTimeout);T=[];};
  const stopAuto=()=>{if(!auto)return;auto=false;clear();R.classList.remove('on','go','hit');st.classList.remove('k18-auto');};
  const run=()=>{if(!auto)return;const c=C3();if(!c)return stopAuto();
   step(0);c.close();c.emit();
   T.push(setTimeout(()=>{if(!auto)return;step(1);c.open();},3000),
    setTimeout(()=>{if(!auto)return;c.close();step(2);receive();},9000),
    setTimeout(()=>{if(auto)run();},14000));};
  const startAuto=()=>{if(auto||!pub()||!C3())return;if(RM){if(!shown){shown=true;const c=C3();c.emit();setTimeout(()=>c.open(),1200);}return;}
   auto=true;armed=false;idle=0;st.classList.add('k18-auto');run();};
  st.addEventListener('pointerdown',()=>{idle=0;armed=true;if(auto)stopAuto();},true);
  addEventListener('keydown',e=>{if(e.key==='Escape')idle=0;});
  addEventListener('k18-hucre',()=>{idle=0;stopAuto();if(C3())return startAuto();
   const pb=sec.querySelector('.cell-poster button');if(pb)pb.click();let k=0;const w=setInterval(()=>{if(C3()||++k>40){clearInterval(w);if(C3())setTimeout(startAuto,600);}},200);});
  new IntersectionObserver(es=>{vis=es[0].intersectionRatio>=.5;if(!vis)stopAuto();},{threshold:[0,.5,1]}).observe(st);
  /* el ile kullanımda adımlar: eksozom salındı → 1, büyüteç açıldı → 2, büyüteç kapandı → 3 + alıcı hücre */
  setInterval(()=>{const c=C3();if(!c)return;const f=c.info();
   if(!auto){if(f.n>lastN&&!f.focus)step(0);if(f.focus&&!lastF)step(1);if(!f.focus&&lastF){step(2);if(vis&&pub())receive();}}
   lastN=f.n;lastF=f.focus;
   if(auto||!vis||document.hidden||!pub())return;if(f.focus){idle=0;return;}idle+=300;
   if(idle>=(armed&&!f.acted?6000:20000))startAuto();},300);}}
/* 6 · Pro giriş penceresi: "Diğer Sağlık Profesyoneli" seçilince unvan alanı açılır (zorunlu) */
{const W=$('#k18UnvW'),I=$('#k18Unvan');if(W&&I){const lab=W.querySelector('label');
 const upd=()=>{const c=$('#gForm input[name=prof]:checked'),on=!!(c&&c.value==='p7');W.classList.toggle('on',on);I.required=on;I.tabIndex=on?0:-1;W.setAttribute('aria-hidden',String(!on));if(on)setTimeout(()=>I.focus({preventScroll:true}),260);};
 $$('#gForm input[name=prof]').forEach(r=>r.addEventListener('change',upd));I.addEventListener('input',()=>{$('#gErr').textContent='';});
 const ph=()=>{I.placeholder=tr('k18_unv');lab.textContent=tr('k18_unv');};ph();IF.onLang.push(ph);upd();}}
/* ===== Revize 19 ===== */
/* 1 · İngilizce terimler: Türkçe sayfada büyük harfe çevrilen yazılarda <span lang="en"> (PRİVATE → PRIVATE) */
{const TERMS=['Private Label','Private','Premium','Science','Clinical','Laboratories','Studio','Bio','Regain','Online','Media'];
 let RX=null;const esc=s=>s.replace(/[.*+?^${}()|[\]\\]/g,'\\$&');
 const rx=()=>{if(RX)return RX;const P=((window.IFD&&IFD.PRODS)||[]).map(p=>p&&p.n).filter(n=>n&&/i/.test(n));
  const L=[...new Set(P.concat(TERMS))].sort((a,b)=>b.length-a.length).map(esc);RX=new RegExp('(^|[^\\p{L}])('+L.join('|')+')(?=$|[^\\p{L}])','gu');return RX;};
 const LOG=window.K19_EN=[];
 const run=()=>{const lg=(document.documentElement.lang||'tr').slice(0,2);if(lg!=='tr'&&lg!=='az')return;const R=rx();
  const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT,{acceptNode:n=>{const p=n.parentElement;if(!p||/^(SCRIPT|STYLE|TEXTAREA|OPTION)$/.test(p.tagName)||p.closest('[lang=en],[contenteditable]'))return 2;R.lastIndex=0;return R.test(n.data)?1:2;}});
  const ns=[];while(w.nextNode())ns.push(w.currentNode);
  ns.forEach(n=>{const p=n.parentElement;if(getComputedStyle(p).textTransform!=='uppercase')return;const f=document.createDocumentFragment();let i=0,m;R.lastIndex=0;const s=n.data;
   while((m=R.exec(s))){const a=m.index+m[1].length;if(a>i)f.appendChild(document.createTextNode(s.slice(i,a)));const sp=document.createElement('span');sp.lang='en';sp.textContent=m[2];f.appendChild(sp);i=a+m[2].length;
    LOG.push((p.closest('[id]')||{}).id+' · '+(p.className||p.tagName)+' · '+m[2]);}
   if(i<s.length)f.appendChild(document.createTextNode(s.slice(i)));n.replaceWith(f);});};
 let t=0;const q=()=>{clearTimeout(t);t=setTimeout(run,250);};
 q();IF.onLang.push(q);new MutationObserver(q).observe(document.body,{childList:true,subtree:true,characterData:true});}
/* 2 · videolar: sessiz + satır içi + resim içinde resim yok; görünürken oynat, reddedilirse poster kalır */
{const io='IntersectionObserver' in window?new IntersectionObserver(es=>es.forEach(e=>{const v=e.target;if(e.isIntersecting){if(v.currentSrc||v.getAttribute('src')||v.querySelector('source')){const p=v.play();if(p&&p.catch)p.catch(()=>{});}}else if(!v.paused)v.pause();}),{threshold:.15}):null;
 const fx=v=>{if(v.controls||v.dataset.k19v)return;v.dataset.k19v=1;v.muted=true;v.defaultMuted=true;v.playsInline=true;
  ['muted','playsinline','disablepictureinpicture','disableremoteplayback'].forEach(a=>v.setAttribute(a,''));try{v.disablePictureInPicture=true;}catch(e){}
  if(v.classList.contains('vh-v'))return; /* açılış slaytlarını kendi düzeni oynatır */
  v.setAttribute('autoplay','');if(!v.dataset.k19once)v.setAttribute('loop','');if(io)io.observe(v);};
 document.querySelectorAll('video').forEach(fx);
 new MutationObserver(ms=>ms.forEach(m=>m.addedNodes.forEach(n=>{if(n.nodeType!==1)return;if(n.tagName==='VIDEO')fx(n);else n.querySelectorAll&&n.querySelectorAll('video').forEach(fx);}))).observe(document.body,{childList:true,subtree:true});}
/* 4 · iç sayfa hero görselleri: Kurumsal (bina videosu), İletişim (bina akşam), Medya (hekim eğitimi) */
{const B=window.IF_BASE||'',key=(document.documentElement.dataset.page||'').toLowerCase(),pg=document.querySelector('.view:not([hidden])>.pg.k17-hero');
 const still=matchMedia('(max-width:760px)').matches||matchMedia('(prefers-reduced-motion: reduce)').matches||!!(navigator.connection&&navigator.connection.saveData);
 const ss=n=>'src="'+B+'media/genis/'+n+'.webp" srcset="'+B+'media/genis/'+n+'-1200.webp 1200w, '+B+'media/genis/'+n+'.webp 2400w" sizes="(max-width:760px) 100vw, 60vw"';
 const IM={iletisim:['intrafarma-bina-gece','60% 55%'],guncel:['intrafarma-egitim','50% 45%']};
 if(pg&&IM[key]&&!pg.querySelector('.k17-m')){const f=document.createElement('figure');f.className='k17-m';f.setAttribute('aria-hidden','true');
  f.innerHTML='<img '+ss(IM[key][0])+' alt="" decoding="async" fetchpriority="high">';f.firstElementChild.style.setProperty('--fp',IM[key][1]);
  pg.classList.remove('k17-sade');pg.appendChild(f);pg.classList.add('k17-has');}
 /* Kurumsal: sağ yarıda bina videosu (10 sn; sonu başına bağlanmadığı için son 0,6 sn'de hafif solma ile başa döner). Telefonda yalnız poster. */
 const fm=key==='hakkimizda'&&pg&&pg.querySelector('.k17-m');
 if(fm&&!(matchMedia('(prefers-reduced-motion: reduce)').matches||!!(navigator.connection&&navigator.connection.saveData))&&!fm.querySelector('video')){const v=document.createElement('video');v.preload='metadata';v.poster=B+'media/video/hakkimizda-acilis-poster.webp';
  v.muted=true;v.loop=true;v.autoplay=true;v.playsInline=true;['muted','loop','autoplay','playsinline'].forEach(x=>v.setAttribute(x,''));
  v.src=B+'media/video/hakkimizda-acilis-loop.mp4';v.style.setProperty('--fp','50% 50%');v.className='k19-bv';
  v.addEventListener('playing',()=>{const im=fm.querySelector('img');if(im)im.remove();},{once:true});fm.appendChild(v);}
 /* Tanıtım Filmi kartı: tıklanınca aynı kartta sesli ve kontrollü oynar. Panelde YouTube linki doluysa YouTube (nocookie) */
 /* Revize 53 · tanıtım filmi: kaynak tek sabitte (YouTube'a geçişte yalnız bu satır değişir) */
 window.IF_FILM_SRC=window.IF_FILM_SRC||'media/video/intrafarma-tanitim-filmi.mp4?v=7';
 document.querySelectorAll('.k19-fc[data-k53]').forEach(fc=>{const b=fc.querySelector(':scope>button');if(!b||fc.k53)return;fc.k53=1;
  b.addEventListener('click',()=>{if(fc.classList.contains('on'))return;fc.classList.add('on');
   const fs=String(window.IF_FILM_SRC||''),yt=String(((window.IF_CMS&&IF_CMS.orn)||{}).tanitim||'').trim()||fs,
    id=(yt.match(/(?:youtu\.be\/|v=|\/shorts\/|\/embed\/)([\w-]{11})/)||[])[1]||(/^[\w-]{11}$/.test(yt)?yt:'');
   if(id){fc.insertAdjacentHTML('beforeend','<iframe src="https://www.youtube-nocookie.com/embed/'+id+'?autoplay=1&playsinline=1&rel=0" title="'+esc2(tr('k35_film'))+'" allow="autoplay; encrypted-media; fullscreen" allowfullscreen></iframe>');return;}
   const v=document.createElement('video');v.setAttribute('aria-label',tr('k35_film'));v.controls=true;v.preload='none';v.playsInline=true;v.setAttribute('playsinline','');v.muted=false;
   v.poster=fc.dataset.po;v.src=/^(https?:)?\/\//.test(fs)?fs:B+fs;fc.appendChild(v);const p=v.play();if(p&&p.catch)p.catch(()=>{});});});
 const fc=null;
 if(fc){const yt=String(((window.IF_CMS&&IF_CMS.orn)||{}).tanitim||'').trim(),id=(yt.match(/(?:youtu\.be\/|v=|\/shorts\/|\/embed\/)([\w-]{11})/)||[])[1]||(/^[\w-]{11}$/.test(yt)?yt:'');
  fc.querySelector('button').addEventListener('click',()=>{if(fc.classList.contains('on'))return;fc.classList.add('on');
   if(id){fc.insertAdjacentHTML('beforeend','<iframe src="https://www.youtube-nocookie.com/embed/'+id+'?autoplay=1&playsinline=1&rel=0" title="'+esc2(tr('k19_film_h'))+'" allow="autoplay; encrypted-media; fullscreen" allowfullscreen></iframe>');return;}
   const v=document.createElement('video');v.setAttribute('aria-label',tr('k35_film'));v.controls=true;v.playsInline=true;v.setAttribute('playsinline','');v.muted=false;v.poster=fc.dataset.po;v.src=fc.dataset.src;fc.appendChild(v);const p=v.play();if(p&&p.catch)p.catch(()=>{v.muted=true;const q=v.play();if(q&&q.catch)q.catch(()=>{});});});}}
/* 3 · hero kaydırma efekti: görsel katman hafif yukarı çekilir ve küçülür, yazı katmanı hafif yükselir */
{if(!matchMedia('(prefers-reduced-motion: reduce)').matches){
 const SD=!!(window.CSS&&CSS.supports&&CSS.supports('animation-timeline: view()')&&CSS.registerProperty);
 if(SD)document.documentElement.classList.add('k19-sd');
 const mark=()=>{document.querySelectorAll('#vh, .view:not([hidden])>.pg.k17-hero').forEach(h=>{h.classList.add('k19-hh');
  const m=h.id==='vh'?h.querySelector('.vh-media'):h.querySelector(':scope>.k17-m, :scope>.pg-vid');if(m)m.classList.add('k19-hm');
  (h.id==='vh'?h.querySelectorAll('.vh-copy'):h.querySelectorAll(':scope>.pg-in')).forEach(x=>x.classList.add('k19-ht'));});};
 mark();setTimeout(mark,1200);
 if(!SD){let on=0;const tick=()=>{on=0;document.querySelectorAll('.k19-hh').forEach(h=>{const r=h.getBoundingClientRect();if(r.bottom<-50||r.top>innerHeight)return;
   const p=Math.min(1,Math.max(0,-r.top/Math.max(1,r.height)));h.style.setProperty('--k19p',p.toFixed(4));});};
  addEventListener('scroll',()=>{if(!on){on=1;requestAnimationFrame(tick);}},{passive:true});tick();}}}
/* 5 · hücre: başlık ve adımların arkasına yerel koyu zemin (bölüm karartılmaz) */
/* Revize 22: başlık kartı kaldırıldı (k19-loc eklenmez) */
/* ===== Revize 20 · ürün uygulama videoları (YouTube) =====
   Veri: ürün.videolar = [{baslik, youtube (tam link ya da kimlik), sure, alan (klinik alan anahtarı), dil}] — en fazla 6.
   Alan hiç yoksa prototipte 2 boş kayıt (yer tutucu). Kapakta ürünün kendi görseli durur; YouTube'a yalnız oynat düğmesine basılınca bağlanılır. */

/* ===== Revize 82 madde 3 · ürün uygulama videoları (YouTube, firmanın kanalı) — mevcut `videolar` alanına =====
   Başlık 7 dilde (anahtar), süre firmanın tablosundan. Hipsafe'e eklenmez; Nuvohla'da bağlantı gelene kadar bölüm görünmez. */
(function(){const V=[["Milliexo", "jFzhzk4QdVs", "k82_v_mx", "3:56"], ["Lipocell Mini", "Jru7kRykw64", "k82_v_lm", "4:59"], ["Regenflex T&M", "7BefifmxnBk", "k82_v_tm", "17:27"], ["Arthrys 2 mg", "bB5fAuBKQ_4", "k82_v_ar", "2:51"], ["Arthrys 5 mg", "bB5fAuBKQ_4", "k82_v_ar", "2:51"], ["Arthrys Regain", "bB5fAuBKQ_4", "k82_v_ar", "2:51"], ["SW-ABMC (BMAC)", "oUOB09WUFIo", "k82_v_sw", "3:23"], ["Wellisair", "o6DROrm51mk", "k82_v_wl", "5:45"], ["Easy PRP", "M2y3dc56xpU", "k82_v_ep", "4:25"]];
 const P=(window.IFD&&IFD.PRODS)||[];
 V.forEach(([n,id,k,s])=>{const p=P.find(x=>x.n===n);if(!p)return;const L=Array.isArray(p.videolar)?p.videolar:(p.videolar=[]);
  const Q=L.find(o=>o&&o.youtube===id);if(Q){if(window.IF_CMS&&window.IF&&(!Q.baslik||(IF.T&&IF.T.tr&&Q.baslik===IF.T.tr[k])))Object.defineProperty(Q,'baslik',{configurable:true,get(){const t=IF.tr(k);return t&&t!==k?t:'';}});return;}if(window.IF_CMS)return;
  L.push({youtube:id,sure:s,get baslik(){const t=window.IF&&IF.tr?IF.tr(k):'';return t&&t!==k?t:'';}});});
})();
{const ytId=u=>{u=String(u||'').trim();if(!u)return '';const m=u.match(/(?:youtu\.be\/|[?&]v=|\/shorts\/|\/embed\/|\/live\/)([\w-]{11})/);return m?m[1]:(/^[\w-]{11}$/.test(u)?u:'');};
 const VL=p=>{const v=Array.isArray(p&&p.videolar)?p.videolar:[];return v.slice(0,6).map((o,i)=>({t:String(o&&o.baslik||'').trim()||tr('k20_def')+' '+(i+1),id:ytId(o&&o.youtube),s:String(o&&o.sure||'').trim(),a:String(o&&o.alan||'').trim()})).filter(x=>x.id);}; /* Revize 70 madde 3: bağlantı yoksa bölüm yok */
 const md=()=>{try{const c=IF.consent&&IF.consent();return !!(c&&(c.md||(window.IF_CK&&IF_CK.simple)));}catch(e){return false;}};
 const PLAY='<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="10.5"/><path d="M10 8.2v7.6l6-3.8z"/></svg>';
 const LOCK='<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="5" y="10.5" width="14" height="10" rx="2.5"/><path d="M8 10.5V8a4 4 0 0 1 8 0v2.5"/></svg>';
 const card=(v,im)=>v.id?'<figure class="k20-v"><div class="yt" data-yt="'+esc2(v.id)+'" data-title="'+esc2(v.t)+'"'+(im?' data-poster="'+esc2(im)+'"':'')+'></div><figcaption><b>'+esc2(v.t)+'</b>'+(v.s?'<small>'+esc2(v.s)+'</small>':'')+'</figcaption></figure>'
  :'<figure class="k20-v k20-ph" aria-disabled="true"><div class="k20-ph-b">'+PLAY+'<span data-t="k20_soon">'+esc2(tr('k20_soon'))+'</span></div><figcaption><b>'+esc2(v.t)+'</b></figcaption></figure>';
 /* Pro ürün penceresi */
 const Q=s=>document.querySelector(s);let CUR=null;
 const proDraw=p=>{const old=Q('#zoom .k20-pv');if(old)old.remove();if(!p)return;const L=VL(p);if(!L.length)return;const tb=Q('#zTabs');if(!tb)return;
  const s=document.createElement('section');s.className='k20-pv'+(L.length>2?' k20-sc':'');s.setAttribute('aria-labelledby','k20PvH');
  s.innerHTML='<h4 id="k20PvH" data-t="k20_h">'+esc2(tr('k20_h'))+'</h4><div class="k20-g">'+L.map(v=>card(v,p.img||'')).join('')+'</div>';tb.before(s);if(IF.ytInit)IF.ytInit();};
 const pe=window.proExtra;if(pe)window.proExtra=p=>{pe(p);CUR=p;proDraw(p);};
 const pr=window.proRestore;if(pr)window.proRestore=()=>{pr();CUR=null;proDraw(null);};
 const z=Q('#zoom');if(z){let was=false;new MutationObserver(()=>{const on=!z.hidden&&z.classList.contains('open');if(was&&!on&&Q('#zoom .k20-pv iframe'))proDraw(CUR);was=on;}).observe(z,{attributes:true,attributeFilter:['hidden','class']});}
 /* Kurumsal ürün detayı: kilitli kart (dolu video yoksa hiç yok) */
 const lock=(cover,img,extra)=>{const bg=img;return '<div class="k20-lk'+(extra||'')+'"><span class="k20-lk-bg"'+(bg?' style="background-image:url(&quot;'+esc2(encodeURI(bg))+'&quot;)"':'')+'></span>'
  +'<div class="k20-lk-in">'+LOCK+'<b data-t="k20_lock">'+esc2(tr('k20_lock'))+'</b><button type="button" class="k20-go"><span data-t="g_go">'+esc2(tr('g_go'))+'</span></button></div></div>';};
 window.k20Lock=p=>{const o=document.querySelector('#ucD .k20-lk');if(o)o.remove();const F=VL(p).filter(v=>v.id);if(!F.length)return;
  const at=document.querySelector('#ucD .ux')||document.querySelector('#ucD .uc-dg');if(!at)return;
  at.insertAdjacentHTML('afterend',lock('',p.img||'',''));const b=document.querySelector('#ucD .k20-lk .k20-go');
  if(b)b.addEventListener('click',()=>{IF.after=p.n;IF.openGate();});};
 {const u=new URLSearchParams(location.search).get('urun');const P=(window.IFD&&IFD.PRODS)||[];if(u&&window.IFU&&IFU.slug){const p=P.find(x=>IFU.slug(x.n)===u);if(p&&document.querySelector('#ucD .uc-dg')&&!document.querySelector('#ucD .k20-lk'))k20Lock(p);}}
 /* Klinik alan sayfası: bu alandaki dolu videolar (kilitli kartlar), yoksa şerit yok */
 const alanStrip=()=>{const v=document.getElementById('vAlan');if(!v)return;const o=v.querySelector('.k20-as');if(o)o.remove();
  const k=new URLSearchParams(location.search).get('alan')||'';if(!k)return;const P=((window.IFD&&IFD.PRODS)||[]);const L=[];
  P.forEach(p=>VL(p).forEach(x=>{if(x.id&&x.a===k)L.push({p,x});}));if(!L.length)return;
  const s=document.createElement('section');s.className='k20-as';
  s.innerHTML='<div class="k20-as-in"><h2 data-t="k20_alan_h">'+esc2(tr('k20_alan_h'))+'</h2><div class="k20-as-g">'+L.map(({p,x})=>'<figure class="k20-v">'+lock('',p.img||'',' k20-sm')+'<figcaption><b>'+esc2(x.t)+'</b><small>'+esc2(k44N(p.n))+(x.s?' · '+esc2(x.s):'')+'</small></figcaption></figure>').join('')+'</div></div>';
  const last=[...v.querySelectorAll('.al-g')].pop();if(last)last.after(s);else v.appendChild(s);
  s.querySelectorAll('.k20-go').forEach((b,i)=>b.addEventListener('click',()=>{IF.after=L[i].p.n;IF.openGate();}));};
 window.k20Alan=alanStrip;setTimeout(alanStrip,600);
 IF.onLang.push(()=>{if(CUR)proDraw(CUR);alanStrip();});}
/* ===== Revize 22 ===== */
/* 1c · "Eksozom salgılat": hikâye bir kez — eksozom kopar, büyür ve açılır pencere açılır; pencere ✕ ya da hücreye tıklanınca kapanır,
   kapanınca alıcı hücreyle birleşme (Revize 18'in el ile kullanım adımları). Etkileşimsiz otomatik oynatma aynı. */
{const st=$('#stage');if(st){let tm=[];
 st.addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('#emitBtn');if(!b)return;e.stopPropagation();e.preventDefault();
  const c=window.IF&&IF.c3;if(!c)return;tm.forEach(clearTimeout);tm=[];if(c.act)c.act();c.close();const n0=c.info().n;c.emit();
  const t0=Date.now(),wait=()=>{if(IF.mode!=='public')return;const f=c.info();if(f.n>n0&&Date.now()-t0>2400){c.open();return;}if(Date.now()-t0<6000)tm.push(setTimeout(wait,150));};
  tm.push(setTimeout(wait,400));},true);}}
/* 1a · başlık bloğu (2 sütun) için alanlar */
{const h=$('#hucre>.hs-h');if(h)h.classList.add('k22-hh');}
/* 2a · Tanıtım filmi: sessiz döngü önizleme; ▶ ya da "Filmi İzleyin" ile sesli ve kontrollü baştan */
{const fc=$('#vHakkimizda .k19-fc');if(fc){if(fc.dataset.srcM&&matchMedia('(max-width:600px)').matches){fc.dataset.src=fc.dataset.srcM;fc.dataset.po=fc.dataset.poM;const im=fc.querySelector(':scope>img');if(im)im.src=fc.dataset.po;}const pb=fc.querySelector('button'),RM=matchMedia('(prefers-reduced-motion: reduce)').matches;let pv=null;
 if(pb&&!RM&&fc.dataset.src){pv=document.createElement('video');pv.className='k22-pv';pv.muted=true;pv.loop=false;pv.dataset.k19once=1;pv.setAttribute('aria-label',tr('k35_film'));pv.playsInline=true;pv.preload='none';
  ['muted','playsinline','disablepictureinpicture'].forEach(a=>pv.setAttribute(a,''));pv.setAttribute('aria-hidden','true');pv.tabIndex=-1;if(fc.dataset.po)pv.dataset.po=fc.dataset.po;fc.insertBefore(pv,pb);
  new IntersectionObserver(es=>es.forEach(en=>{if(!pv)return;if(en.isIntersecting){K23.po(pv);if(!pv.getAttribute('src'))pv.src=fc.dataset.src;const p=pv.play();if(p&&p.catch)p.catch(()=>{});}else pv.pause();}),{threshold:.2}).observe(fc);}
 if(pb)pb.addEventListener('click',()=>{if(pv){pv.pause();pv.remove();pv=null;}});
 const fb=$('#vHakkimizda .k22-fb');if(fb&&pb)fb.addEventListener('click',()=>{if(!fc.classList.contains('on'))pb.click();if(innerWidth<900)fc.scrollIntoView({block:'center',behavior:RM?'auto':'smooth'});});}}
/* 2b · Global İş Birliklerimiz: 3 satır, dönüşümlü yön (sağa / sola / sağa), farklı hız; klonlar aria-hidden */
window.k22Mq=g=>{const it=[...g.querySelectorAll(':scope>.k12-lg')];if(!it.length)return;g.classList.add('k22-mq');g.innerHTML='';
 const R=[[],[],[]];it.forEach((x,i)=>R[i%3].push(x));const D=[38,34,40];
 R.forEach((r,ri)=>{if(!r.length)return;const row=document.createElement('div');row.className='k22-mr '+(ri%2?'k22-l':'k22-r');row.style.setProperty('--d',D[ri]+'s');
  const t=document.createElement('div');t.className='k22-mt';const rep=Math.max(2,Math.ceil(1700/(r.length*152)));
  for(let half=0;half<2;half++)for(let k=0;k<rep;k++)r.forEach(x=>{const c=(half||k)?x.cloneNode(true):x;if(half||k){c.setAttribute('aria-hidden','true');c.classList.add('k22-cl');}t.appendChild(c);});
  row.appendChild(t);g.appendChild(row);});
 const sync=()=>g.querySelectorAll('.k22-mr').forEach(row=>{const a=[...row.querySelectorAll('.k12-lg:not(.k22-cl)')];row.querySelectorAll('.k22-cl').forEach((c,i)=>{const o=a[i%a.length];if(o)c.classList.toggle('lg-light',o.classList.contains('lg-light'));});});
 setTimeout(sync,1600);setTimeout(sync,3200);};
{const g=$('#hkPt');if(g&&!g.classList.contains('k22-mq')&&g.querySelector(':scope>.k12-lg'))k22Mq(g);}
/* 4 · soru-cevap: tek düzen (Bilim örneği). Pro'daki SSS hariç */
$$('section.fq, #vHakkimizda section.k12-sss').forEach(s=>{if(!s.closest('#pro'))s.classList.add('k22-qa');});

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
 const gs=g&&(g.currentSrc||g.getAttribute('src')||g.dataset.k80s);if(gs){const i=document.createElement('img');i.src=gs;i.alt='';i.loading='lazy';im.appendChild(i);}
 if(l)c.href=l.getAttribute('href');
});};
document.addEventListener('DOMContentLoaded',()=>{k24Fill();setTimeout(k24Fill,600);});

/* ===== Revize 26 · mobil: kaydırma durumları, menü paneli, film ikonu, Regenyal bağlantısı, Pro mobil hücre ===== */
(function(){
 const D=document,de=D.documentElement,mq=matchMedia('(max-width:767px)'),mqN=matchMedia('(max-width:1100px)');
 /* 1 · kaydırma durumu: TEST etiketi yalnız ilk ekranda, "yukarı çık" bir ekran kaydırınca */
 let tk=0;const sc=()=>{tk=0;const y=scrollY,h=innerHeight;de.classList.toggle('k26-s0',y>h*.35);de.classList.toggle('k26-s1',y>h*.9);};
 addEventListener('scroll',()=>{if(!tk){tk=1;requestAnimationFrame(sc);}},{passive:true});addEventListener('resize',sc);sc();

 /* 2 · hamburger: soldan açılan panel — arka perde, odak tuzağı, sola sürükleyerek kapatma */
 const site=D.querySelector('.site'),nav=D.getElementById('pubNav'),bg=D.getElementById('nvBurger');
 if(site&&nav&&bg){
  const scr=D.createElement('div');scr.className='k26-scr';scr.setAttribute('aria-hidden','true');(nav.parentElement||D.body).insertBefore(scr,nav);
  const open=()=>site.classList.contains('nav-open');const close=()=>{if(open())bg.click();};
  scr.addEventListener('click',close);
  new MutationObserver(()=>{const o=open();de.classList.toggle('k26-nv',o&&mqN.matches);if(o&&mqN.matches){const f=nav.querySelector('a,button');if(f)setTimeout(()=>f.focus({preventScroll:true}),60);}}).observe(site,{attributes:true,attributeFilter:['class']});
  D.addEventListener('keydown',e=>{if(e.key!=='Tab'||!open()||!mqN.matches)return;
   const L=[bg,...nav.querySelectorAll('a[href],button,input,[tabindex]:not([tabindex="-1"])')].filter(x=>x.offsetParent&&!x.disabled);if(!L.length)return;
   const i=L.indexOf(D.activeElement),n=e.shiftKey?(i<=0?L.length-1:i-1):(i<0||i>=L.length-1?0:i+1);e.preventDefault();L[n].focus();});
  let sx=0,sy=0,dx=0,dr=false;const rtl=()=>de.dir==='rtl';
  nav.addEventListener('touchstart',e=>{const t=e.touches[0];sx=t.clientX;sy=t.clientY;dx=0;dr=false;},{passive:true});
  nav.addEventListener('touchmove',e=>{const t=e.touches[0];dx=(t.clientX-sx)*(rtl()?-1:1);const dy=t.clientY-sy;
   if(!dr&&Math.abs(dx)>12&&Math.abs(dx)>Math.abs(dy)*1.4)dr=true;if(dr&&dx<0)nav.style.transform='translateX('+(rtl()?-dx:dx)+'px)';},{passive:true});
  nav.addEventListener('touchend',()=>{nav.style.transform='';if(dr&&dx<-70)close();dr=false;});
 }

 /* 3 · tanıtım filmi: sessiz önizleme oynarken ▶ köşeye küçülür ("Filmi sesli izle"); poster dururken ortada */
 const fc=()=>D.querySelectorAll('.k19-fc');
 const bind=f=>{if(f.k26)return;const v=f.querySelector('video.k22-pv');if(!v)return;f.k26=1;const b=f.querySelector(':scope>button');
  const a0=b?b.getAttribute('aria-label'):null;
  const st=()=>{const on=!v.paused&&!v.ended&&v.readyState>2&&v.isConnected;f.classList.toggle('k26-pv',on);
   if(b){if(on)b.setAttribute('aria-label','Filmi sesli izle');else if(a0!==null)b.setAttribute('aria-label',a0);else b.removeAttribute('aria-label');}};
  ['playing','pause','ended','emptied','waiting'].forEach(x=>v.addEventListener(x,st));st();};
 const scan=()=>fc().forEach(f=>{bind(f);if(f.k26&&!f.querySelector('video.k22-pv'))f.classList.remove('k26-pv');});
 new MutationObserver(scan).observe(D.body,{childList:true,subtree:true});scan();

 /* 4 · Regenyal hapı: adres panelden (IF_CMS.orn.ortakUrl) */
 const ou=window.IF_CMS&&IF_CMS.orn&&IF_CMS.orn.ortakUrl;if(ou)D.querySelectorAll('a.k26-ort').forEach(a=>a.href=ou);

 /* 6 · Pro genel bakış (telefon): hücre aramanın / Ürün kataloğu kartının altında, yer tutucuyu kaydırmayla izler */
 const pro=D.getElementById('pro');
 window.k26Ph=function(){const hero=pro&&pro.querySelector('.pro-hero');if(!hero)return null;let ph=pro.querySelector('.k26-ph');
  if(!ph){ph=D.createElement('div');ph.className='k26-ph';ph.setAttribute('aria-hidden','true');}
  if(ph.previousElementSibling!==hero)hero.after(ph);return ph;};
 if(pro){let raf=0;
  const upd=()=>{raf=0;if(!(window.IF&&IF.k26Pro))return;
   if(innerWidth>=760||!de.classList.contains('stage-full')){if(IF.k26P){IF.k26P=null;}return;}
   const ph=pro.querySelector('.k26-ph');if(!ph||!ph.offsetParent)return;const st=D.getElementById('stage');
   const r=ph.getBoundingClientRect(),s=st?st.getBoundingClientRect():{top:0,height:innerHeight},H=s.height||innerHeight;
   const pu=ph.closest('.pro-ui'),sy=pu?pu.scrollTop:0;/* hücre zaten IF.proSY ile içerikle birlikte kayar: konum kaydırma 0'a göre */
   const K={fy:(r.top+sy+r.height/2-s.top)/H,rf:(r.height*.35)/H},P=IF.k26P;if(!P||Math.abs(P.fy-K.fy)>.001||Math.abs(P.rf-K.rf)>.001){IF.k26P=K;IF.k26Pro();}};
  const q=()=>{if(!raf)raf=requestAnimationFrame(upd);};
  addEventListener('resize',q);
  new MutationObserver(q).observe(de,{attributes:true,attributeFilter:['class']});
  setTimeout(()=>{dispatchEvent(new Event('resize'));},0);
  (function loop(){q();setTimeout(loop,400);})();}
})();

/* ===== Revize 27 · hücre bölümü: sakin arka plan (0.4×, Safari'de döngüde yeniden), vinyet merkezi, hale konumu, mobil blur kapatma, yedek durağan zoom ===== */
(function(){
 const sec=document.getElementById('hucre');if(!sec)return;
 const R=.4,V=[...sec.querySelectorAll(':scope>.k16-hv-lab video,:scope>.k15-hv video')];
 const fix=v=>{try{if(v.defaultPlaybackRate!==R)v.defaultPlaybackRate=R;if(Math.abs(v.playbackRate-R)>.01)v.playbackRate=R;}catch(e){}};
 V.forEach(v=>{fix(v);['loadedmetadata','play','playing','seeked','ratechange'].forEach(x=>v.addEventListener(x,()=>fix(v)));
  let lt=0;v.addEventListener('timeupdate',()=>{if(v.currentTime<lt)fix(v);lt=v.currentTime;});});
 /* yedek: poster + yavaş zoom */
 V.forEach(v=>{const l=v.parentElement,po=v.dataset.po||v.getAttribute('poster');if(l&&po)l.style.setProperty('--k27po','url("'+po+'")');});
 try{if(/[?&]k27=still\b/.test(location.search))sec.classList.add('k27-still');}catch(e){}
 if(sec.classList.contains('k27-still'))V.forEach(v=>{const s=()=>{try{v.pause();}catch(e){}};s();v.addEventListener('play',s);});
 /* vinyet ve hale: hücrenin bulunduğu yere göre */
 const st=document.getElementById('stage'),ha=st&&st.querySelector('.k27-halo');
 let vis=false,raf=0;
 const place=()=>{raf=0;if(!st||!vis||document.documentElement.classList.contains('stage-full'))return;
  const sr=st.getBoundingClientRect(),hr=sec.getBoundingClientRect();const c=window.IF&&IF.cell;
  const x=c&&c.r>0?c.x:sr.width/2,y=c&&c.r>0?c.y:sr.height*.42,r=c&&c.r>0?c.r:Math.min(sr.width,sr.height)*.32;
  sec.style.setProperty('--k27x',Math.round(sr.left-hr.left+x)+'px');sec.style.setProperty('--k27y',Math.round(sr.top-hr.top+y)+'px');
  if(ha){const d=Math.round(r*2.8);ha.style.width=ha.style.height=d+'px';ha.style.left=Math.round(x-d/2)+'px';ha.style.top=Math.round(y-d/2)+'px';}
  raf=requestAnimationFrame(place);};
 new IntersectionObserver(es=>{vis=es[0].isIntersecting;if(vis&&!raf)raf=requestAnimationFrame(place);}).observe(sec);
 /* mobil: kare hızı düşerse blur kapanır, yalnız opaklık kalır */
 if(matchMedia('(max-width:767px)').matches){let done=false;new IntersectionObserver(es=>{if(done||!es[0].isIntersecting)return;done=true;
  let n=0;const t0=performance.now();const f=()=>{n++;const dt=performance.now()-t0;if(dt<2000)requestAnimationFrame(f);else if(n/(dt/1000)<40)sec.classList.add('k27-nb');};
  setTimeout(()=>requestAnimationFrame(f),1200);}).observe(sec);}
})();

/* ===== Revize 28 · mobil: organel kartı yalnız daireye dokununca açılır (varsayılan kapalı) ===== */
(function(){
 const sec=document.getElementById('hucre'),tabs=document.getElementById('ocTabs'),st=document.getElementById('stage');
 if(!sec||!tabs)return;
 const mq=matchMedia('(max-width:767px)');let cur=null;
 const sync=()=>{[...tabs.children].forEach(b=>b.setAttribute('aria-expanded',String(mq.matches?(sec.classList.contains('r28-oc')&&b.dataset.o===cur):true)));};
 tabs.addEventListener('click',e=>{const b=e.target.closest('button');if(!b||!mq.matches)return;
  if(sec.classList.contains('r28-oc')&&cur===b.dataset.o){sec.classList.remove('r28-oc');cur=null;e.stopPropagation();sync();return;}
  sec.classList.add('r28-oc');cur=b.dataset.o;sync();},true);
 if(st)st.addEventListener('click',e=>{const m=mq.matches&&e.target.closest&&e.target.closest('.mk');if(m){sec.classList.add('r28-oc');cur=m.dataset.o;sync();}},true);
 setTimeout(sync,0);
})();
/* ===== Revize 28 · mobil: eksozom kartı alt sayfa (body'de; Pro'da ve masaüstünde sahnede kalır) ===== */
(function(){
 const st=document.getElementById('stage');if(!st)return;
 const mq=matchMedia('(max-width:767px)'),de=document.documentElement;
 const fit=()=>{const xi=document.querySelector('aside.x-info');if(!xi)return;
  const sheet=mq.matches&&!de.classList.contains('stage-full')&&de.dataset.page==='home';
  if(sheet&&xi.parentNode!==document.body){document.body.appendChild(xi);xi.classList.add('r28-sheet');}
  else if(!sheet&&xi.parentNode!==st){st.appendChild(xi);xi.classList.remove('r28-sheet');}};
 new MutationObserver(fit).observe(st,{attributes:true,attributeFilter:['class']});
 new MutationObserver(fit).observe(de,{attributes:true,attributeFilter:['class']});
 (mq.addEventListener?mq.addEventListener('change',fit):mq.addListener(fit));
 addEventListener('load',fit);fit();
})();

/* ===== Revize 29 · ürün 3D: galeri (3/4 + karşıdan) ve döndürülebilir model (model-viewer, düğmeyle yüklenir) ===== */
(function(){
 const ON=["arthroplus-kit", "arthrys-2-mg", "arthrys-5-mg", "arthrys-regain", "atrofit", "chronohyal-time", "chronohyal-volume", "collpeak", "collygen-membran", "easy-prp", "hipsafe", "hyalint", "hyaluaura", "hyaluzen", "imag", "inartro", "intra-type-ii", "lipocell-mini", "lipocell-mini-svf", "mezenkimal-kok-hucre", "milliexo", "moveura", "nemact", "nemplus", "nuvohla", "nuvohla-lift", "osblass", "osblass-sase", "pext", "plusflex-kit", "regenflex-bio-plus", "regenflex-kit", "regenflex-starter", "regenflex-t-m", "sw-abmc-bmac", "synchro-forte", "wellisair"],GLB=["arthroplus-kit", "arthrys-2-mg", "arthrys-5-mg", "arthrys-regain", "atrofit", "chronohyal-time", "chronohyal-volume", "collpeak", "collygen-membran", "easy-prp", "exonish-20-milyar-5-ml", "exonish-nazal-5-milyar-5-ml", "hyalint", "hyaluaura", "hyaluzen", "imag", "inartro", "intra-type-ii", "lipocell-mini", "lipocell-mini-svf", "mezenkimal-kok-hucre", "milliexo", "moveura", "nemact", "nemplus", "nuvohla", "nuvohla-lift", "osblass", "osblass-sase", "pext", "plusflex-kit", "regenflex-bio-plus", "regenflex-kit", "regenflex-starter", "regenflex-t-m", "sw-abmc-bmac", "synchro-forte", "vivexo-5-milyar-2-ml", "vivexo-5-milyar-5-ml", "wellisair"],B=()=>window.IF_BASE||'';
 const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
 const T=()=>{const l=(document.documentElement.lang||'tr').slice(0,2);return {
  on:{tr:'Karşıdan',en:'Front'}[l]||'Karşıdan',ic:{tr:'Kutu içeriği',en:'Box contents',ar:'محتويات العلبة',it:'Contenuto della confezione',ru:'Содержимое упаковки',es:'Contenido de la caja',fr:'Contenu de la boîte'}[l]||'Kutu içeriği',tq:{tr:'3/4 görünüm',en:'3/4 view'}[l]||'3/4 görünüm',
  d3:{tr:'3D modeli göster',en:'Show 3D model'}[l]||'3D modeli göster',im:{tr:'Görsele dön',en:'Back to image'}[l]||'Görsele dön'};};
 let lib=null;const load=()=>lib||(lib=new Promise((res,rej)=>{if(window.customElements&&customElements.get('model-viewer'))return res();
  const s=document.createElement('script');s.type='module';s.src=(window.IF_TEMA||B())+'assets/vendor/model-viewer/model-viewer.min.js';
  s.onload=()=>customElements.whenDefined('model-viewer').then(res);s.onerror=()=>{lib=null;rej(new Error('model-viewer'));};document.head.appendChild(s);}));
 /* galeri: .uc-vis (kurumsal ürün sayfası) ve .pph (Pro ürün penceresi) */
 const mark=(img,p,sl)=>{const c=img.parentElement;if(!c||!c.matches('.uc-vis,.pph'))return;
  if(c.dataset.u29===sl)return;c.dataset.u29=sl;
  c.querySelectorAll(':scope>.u29-x,:scope>.u29-bar,:scope>model-viewer').forEach(e=>e.remove());c.classList.remove('u29-3d-on');img.hidden=false;
  const G3=(p&&p.gz3)||[],on=G3.includes('on')?'':p&&p.on3d?p.on3d:ON.includes(sl)?B()+'media/urun/3d/on/'+sl+'.webp'+(['arthroplus-kit', 'arthrys-2-mg', 'arthrys-5-mg', 'arthrys-regain', 'atrofit', 'collpeak', 'collygen-membran', 'easy-prp', 'inartro', 'intra-type-ii', 'lipocell-mini-svf', 'milliexo', 'nemact', 'osblass', 'plusflex-kit', 'regenflex-bio-plus', 'regenflex-kit', 'regenflex-starter', 'regenflex-t-m', 'sw-abmc-bmac', 'synchro-forte'].includes(sl)?'?v=90':['intra-type-ii'].includes(sl)?'?v=86':['nuvohla', 'nuvohla-lift'].includes(sl)?'?v=85':['arthroplus-kit', 'arthrys-2-mg', 'arthrys-5-mg', 'arthrys-regain', 'atrofit', 'chronohyal-time', 'chronohyal-volume', 'collpeak', 'collygen-membran', 'easy-prp', 'hipsafe', 'imag', 'inartro', 'intra-type-ii', 'lipocell-mini-svf', 'mezenkimal-kok-hucre', 'milliexo', 'nemact', 'osblass', 'pext', 'plusflex-kit', 'regenflex-bio-plus', 'regenflex-kit', 'regenflex-starter', 'regenflex-t-m', 'sw-abmc-bmac', 'synchro-forte'].includes(sl)?'?v=84':['arthroplus-kit','arthrys-2-mg','arthrys-5-mg','arthrys-regain','atrofit','chronohyal-time','chronohyal-volume','collpeak','collygen-membran','easy-prp','inartro','intra-type-ii','lipocell-mini-svf','milliexo','nuvohla','nuvohla-lift','osblass','plusflex-kit','regenflex-bio-plus','regenflex-kit','regenflex-starter','regenflex-t-m','sw-abmc-bmac','synchro-forte'].includes(sl)?'?v=73':['vivexo-5-milyar-5-ml', 'vivexo-5-milyar-2-ml', 'exonish-20-milyar-5-ml', 'exonish-nazal-5-milyar-5-ml'].includes(sl)?'?v=83':['pext','imag','mezenkimal-kok-hucre'].includes(sl)?'?v=70':'?v=68'):'',glb=G3.includes('glb')?'':(p&&p.model3d)||(GLB.includes(sl)?B()+'media/urun/3d/glb/'+sl+'.glb'+(['arthroplus-kit', 'arthrys-2-mg', 'arthrys-5-mg', 'arthrys-regain', 'atrofit', 'collpeak', 'collygen-membran', 'easy-prp', 'inartro', 'intra-type-ii', 'lipocell-mini-svf', 'milliexo', 'nemact', 'osblass', 'plusflex-kit', 'regenflex-bio-plus', 'regenflex-kit', 'regenflex-starter', 'regenflex-t-m', 'sw-abmc-bmac', 'synchro-forte'].includes(sl)?'?v=90':['arthrys-2-mg', 'arthrys-5-mg', 'arthrys-regain', 'atrofit', 'intra-type-ii', 'regenflex-starter', 'regenflex-t-m', 'exonish-nazal-5-milyar-5-ml'].includes(sl)?'?v=86':['exonish-20-milyar-5-ml', 'vivexo-5-milyar-2-ml', 'vivexo-5-milyar-5-ml'].includes(sl)?'?v=85':['arthrys-2-mg', 'arthrys-5-mg', 'arthrys-regain', 'atrofit', 'collpeak', 'collygen-membran', 'easy-prp', 'intra-type-ii', 'lipocell-mini-svf', 'milliexo', 'osblass-sase', 'osblass', 'sw-abmc-bmac', 'synchro-forte'].includes(sl)?'?v=84':['arthroplus-kit','arthrys-2-mg','arthrys-5-mg','arthrys-regain','atrofit','chronohyal-time','chronohyal-volume','collpeak','collygen-membran','easy-prp','inartro','intra-type-ii','lipocell-mini-svf','milliexo','nuvohla','nuvohla-lift','osblass','plusflex-kit','regenflex-bio-plus','regenflex-kit','regenflex-starter','regenflex-t-m','sw-abmc-bmac','synchro-forte'].includes(sl)?'?v=73':['vivexo-5-milyar-5-ml', 'vivexo-5-milyar-2-ml', 'exonish-20-milyar-5-ml', 'exonish-nazal-5-milyar-5-ml'].includes(sl)?'?v=83':['pext','imag','mezenkimal-kok-hucre'].includes(sl)?'?v=70':'?v=68'):'');
  const t=T(),bar=document.createElement('div');bar.className='u29-bar';
  const fr=[img];if(on){const i2=document.createElement('img');i2.className='u29-x u3d';i2.src=on;i2.alt=(img.alt||'')+' · '+t.on;i2.loading='lazy';i2.decoding='async';i2.hidden=true;img.after(i2);fr.push(i2);}
  const ic=G3.includes('ic')?'':p&&p.ic3d?p.ic3d:['arthrys-2-mg', 'arthrys-5-mg', 'arthrys-regain', 'atrofit', 'intra-type-ii', 'regenflex-starter', 'regenflex-t-m'].includes(sl)?B()+'media/urun/3d/icerik/'+sl+'.webp?v=90':'';/* Revize 86 madde 1 */
  if(ic){const i3=document.createElement('img');i3.className='u29-x u3d';i3.src=ic;i3.dataset.ic='1';i3.alt=(img.alt||'')+' · '+t.ic;i3.loading='lazy';i3.decoding='async';i3.hidden=true;fr[fr.length-1].after(i3);fr.push(i3);}
  if(fr.length<2&&!glb)return;
  let cur=0;const show=k=>{cur=k;fr.forEach((f,j)=>f.hidden=j!==k);th.forEach((b,j)=>b.setAttribute('aria-pressed',String(j===k)));};
  const th=fr.length>1?fr.map((f,k)=>{const b=document.createElement('button');b.type='button';b.className='u29-th';b.setAttribute('aria-label',!k?t.tq:f.dataset.ic?t.ic:t.on);
   b.innerHTML='<img alt="" src="'+(k?f.src:img.getAttribute('src'))+'">';b.addEventListener('click',e=>{e.preventDefault();e.stopPropagation();close3();show(k);});bar.appendChild(b);return b;}):[];
  let mv=null;const btn=glb?document.createElement('button'):null;
  const close3=()=>{if(!mv)return;mv.remove();mv=null;c.classList.remove('u29-3d-on');if(btn){btn.textContent='3D';btn.setAttribute('aria-label',t.d3);btn.setAttribute('aria-pressed','false');}show(cur);};
  const fail=()=>{close3();if(btn)btn.remove();};
  if(btn){btn.type='button';btn.className='u29-3d';btn.textContent='3D';btn.setAttribute('aria-label',t.d3);btn.setAttribute('aria-pressed','false');
   btn.addEventListener('click',e=>{e.preventDefault();e.stopPropagation();if(mv){close3();return;}
    btn.classList.add('ld');load().then(()=>{btn.classList.remove('ld');
     mv=document.createElement('model-viewer');mv.className='u29-mv';
     const A={src:glb,alt:(p&&p.n?p.n:'Ürün')+' 3D model','camera-controls':'','touch-action':'pan-y','shadow-intensity':'0.6',exposure:'0.85','tone-mapping':'neutral','environment-image':'neutral',
      'interaction-prompt':'none','camera-orbit':(sl==='wellisair'?'12deg 80deg auto':'12deg 75deg auto'),'min-camera-orbit':'auto 30deg auto','max-camera-orbit':'auto 88deg auto',
      'min-field-of-view':'27deg','max-field-of-view':'30deg','field-of-view':'30deg','disable-pan':'',loading:'eager'};
     if(!RM){A['auto-rotate']='';A['auto-rotate-delay']='3000';A['rotation-per-second']='8deg';}
     Object.keys(A).forEach(k=>mv.setAttribute(k,A[k]));
     mv.addEventListener('error',fail);
     /* Revize 81: ziyaretçi modele dokununca/sürükleyince kendiliğinden dönme kalıcı olarak durur */
     mv.addEventListener('camera-change',ev=>{if(ev.detail&&ev.detail.source==='user-interaction')mv.removeAttribute('auto-rotate');});
     mv.addEventListener('pointerdown',()=>mv.removeAttribute('auto-rotate'),{once:true});
     mv.addEventListener('load',()=>{try{const r=mv.getCameraOrbit().radius;mv.minCameraOrbit='auto 30deg '+(r*1.05).toFixed(3)+'m';mv.maxCameraOrbit='auto 88deg '+(r*1.4).toFixed(3)+'m';}catch(e){}},{once:true});
     fr.forEach(f=>f.hidden=true);fr[0].after(mv);c.classList.add('u29-3d-on');
     btn.innerHTML='<svg viewBox="0 0 16 16" width="16" height="16" aria-hidden="true"><path d="M3 3l10 10M13 3L3 13" stroke="currentColor" stroke-width="2" stroke-linecap="round" fill="none"/></svg>';btn.setAttribute('aria-label',t.im);btn.setAttribute('aria-pressed','true');}).catch(()=>{btn.classList.remove('ld');fail();});});
   bar.appendChild(btn);}
  c.appendChild(bar);};
 window.IF29={mark};
 /* görsel yeniden kullanılırsa (src değişirse) işaret ve galeri sıfırlanır; tarama yeniden tetiklenir */
 new MutationObserver(ms=>{let k=false;ms.forEach(m=>{const i=m.target;if(i.tagName!=='IMG'||i.classList.contains('u29-x'))return;
  if(i.classList.contains('u3d')&&!/\/3d\//.test(i.getAttribute('src')||i.getAttribute('data-k80s')||'')){i.classList.remove('u3d');const c=i.parentElement;if(c){c.classList.remove('has-u3d','u29-3d-on');delete c.dataset.u29;c.querySelectorAll(':scope>.u29-x,:scope>.u29-bar,:scope>model-viewer').forEach(e=>e.remove());}}
  k=true;});if(k){const n=document.createComment('u29');document.body.appendChild(n);n.remove();}}).observe(document.body,{attributes:true,attributeFilter:['src'],subtree:true});
})();
/* Revize 3 · görsel odak noktası: başlık, alan ve menü görselleri dosya adına göre kırpılır ("yatay% dikey%").
   Varsayılan CSS'te 50% 25%. WordPress'te her görselin "Odak noktası" alanı IF_CMS.odak olarak gelir ve bu listenin üzerine yazar. */
{const IF_ODAK={'premium-poster':'72% 50%','diger-banner':'74% 62%','veteriner-banner':'72% 45%'};
 const all=()=>Object.assign({},IF_ODAK,(window.IF_CMS&&IF_CMS.odak)||{});
 const key=u=>String(u||'').split(/[?#]/)[0].split('/').pop().replace(/\.[a-z0-9]+$/i,'');
 const ok=v=>/^\s*-?\d+(\.\d+)?%\s+-?\d+(\.\d+)?%\s*$/.test(String(v||''));
 const apply=el=>{const f=all()[key(el.getAttribute('src')||el.getAttribute('poster')||'')];if(ok(f))el.style.setProperty('--fp',f.trim());};
 const SEL='.vh-media video,.pg-vid img,.pg-vid video,.lbs-vid img,.lbs-vid video,.mg-im img,.mg-fig img,.ua-c img';
 const scan=r=>{if(r.matches&&r.matches(SEL))apply(r);if(r.querySelectorAll)r.querySelectorAll(SEL).forEach(apply);};
 scan(document);
 new MutationObserver(ms=>ms.forEach(m=>{if(m.type==='attributes'){if(m.target.matches(SEL))apply(m.target);}else m.addedNodes.forEach(n=>{if(n.nodeType===1)scan(n);});}))
  .observe(document.body,{childList:true,subtree:true,attributes:true,attributeFilter:['src']});}

/* ===== Revize 7 ===== */
/* açılış slaytları: premium kit karesinde metin bloğu sloganla değişir (kare WordPress'te Bölüm görselleri → video "premium") */
{const vh=$('#vh'),K=vh&&vh.querySelector('.vh-kit'),M=vh&&vh.querySelector('.vh-copy:not(.vh-kit)');
 if(0&&vh&&K&&M){const sync=()=>{const v=vh.querySelector('.vh-v.on'),on=!!(v&&v.dataset.copy==='kit');vh.classList.toggle('kit-on',on);
   K.setAttribute('aria-hidden',String(!on));M.setAttribute('aria-hidden',String(on));
   K.querySelectorAll('a').forEach(a=>{if(on)a.removeAttribute('tabindex');else a.setAttribute('tabindex','-1');});
   M.querySelectorAll('a').forEach(a=>{if(on)a.setAttribute('tabindex','-1');else a.removeAttribute('tabindex');});};
  new MutationObserver(sync).observe(vh.querySelector('.vh-media'),{subtree:true,attributes:true,attributeFilter:['class']});sync();}}
/* yeni klinik alanlar (Göğüs Hastalıkları, Oftalmoloji): ürün eşleştirmesi firma onayı bekliyor — sayfada küçük not (WordPress: IF_CMS.orn.alanNot=false kapatır) */
{const NOTE=[5,6,7],draw=()=>{const g=$('#alG');if(!g)return;const i=IFU.AL.indexOf(new URLSearchParams(location.search).get('alan')||'');let n=$('#alNote');
  const on=NOTE.includes(i)&&!(window.k78E&&!k78E(i))&&!(window.IF_CMS&&IF_CMS.orn&&IF_CMS.orn.alanNot===false);
  if(!on){if(n)n.remove();return;}if(!n){n=document.createElement('p');n.id='alNote';n.className='al-note';g.before(n);}n.textContent=tr('al_ph_note');};
 if(P==='uzmanlik'){draw();IF.onLang.push(draw);}}


/* Revize 8 · ana sayfa hücresi: etkileşim kaçırılmasın — hücreye tıklayınca eksozom kopar, eksozoma tıklayınca büyüteç açılır.
   Yönergeye tıklanınca bir eksozom salgılatılır; "Eksozom salgılat" düğmesi ilk eksozom açılana kadar hafifçe nabız atar. */
{const sec=$('#hucre'),cw=sec&&sec.querySelector('.cw');
 if(cw){const touch=matchMedia('(hover: none)').matches,b=document.createElement('button');b.type='button';b.className='cell-tip';
  const lab=()=>{b.innerHTML=(touch?'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 11V5.5a1.5 1.5 0 0 1 3 0V11m0-1.5a1.5 1.5 0 0 1 3 0V12m0-1a1.5 1.5 0 0 1 3 0v4.5a6 6 0 0 1-6 6h-.6a6 6 0 0 1-4.9-2.5L4.3 15a1.5 1.5 0 0 1 2.4-1.8L9 15.5"/><path class="k18-wv" d="M5.6 4.6a5 5 0 0 1 6.8-1.3"/></svg>':'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m9 9 11 4.2-4.6 1.6 3.8 3.8-1.8 1.8-3.8-3.8L12 21.2z"/><path class="k18-wv" d="M9 4.5v-2M4.6 6.1 3.2 4.7M3 10.5H1M13.4 6.1l1.4-1.4"/></svg>')+'<span></span>';b.lastChild.textContent=tr('k18_tip');};lab();IF.onLang.push(lab);
  cw.parentNode.insertBefore(b,cw);document.documentElement.classList.add('tip-on');
  const st=$('#stage'),off=()=>document.documentElement.classList.remove('tip-on');
  if(st)new MutationObserver(()=>{if(st.classList.contains('x-open'))off();}).observe(st,{attributes:true,attributeFilter:['class']});
  b.addEventListener('click',()=>{const e=window.IF.c3?{click:()=>IF.c3.emit()}:$('#emitBtn'),p=sec.querySelector('.cell-poster button');
   cw.scrollIntoView({block:'center',behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth'});
   if(p&&p.offsetParent)p.click();else if(e)e.click();});}}

/* Revize 8 · Pro: kürenin bir hücre değil eksozom olduğunu anlatan kısa not (bilgisayarda kürenin altında, telefonda metin panelinin başında) */
{const pro=$('#pro'),hero=pro&&pro.querySelector('.pro-hero');
 if(pro&&hero){const n=document.createElement('div');n.className='ex-cap';n.innerHTML='<b data-t="ex_h"></b><p data-t="ex_p"></p>';
  const txt=()=>{n.firstChild.textContent=tr('ex_h');n.lastChild.textContent=tr('ex_p');};txt();IF.onLang.push(txt);
  const put=()=>{const W=innerWidth,H=innerHeight;
   if(W>900){if(n.parentNode!==pro)pro.appendChild(n);const R=Math.min(.23,.34*W/H)*H,rtl=document.documentElement.dir==='rtl';
    n.classList.add('ex-abs','k22-cap');n.style.transform='none';
    /* Revize 22: hücreyle arası ≥24 px, alttaki kartlara ≥40 px; sığmazsa hücre biraz küçülür / yukarı kayar */
    {const cd=pro.querySelector('.pro-ui>.cards'),nv=document.getElementById('proNav'),pt=pro.getBoundingClientRect().top,ch=n.offsetHeight;
     let r=R,cy=.44*H;if(cd&&cd.offsetParent&&ch){const lim=cd.getBoundingClientRect().top-pt-40-ch-24,top=Math.max((nv?nv.getBoundingClientRect().bottom-pt:80)+64,cy-R-60);
      if(cy+R>lim){r=Math.max(R*.62,Math.min(R,(lim-top)/2));cy=Math.min(cy,lim-r);}
      const K={fy:cy/H,rf:r/H},P0=IF.k22P;if(r<R-.5||P0){if(!P0||Math.abs(P0.fy-K.fy)>.001||Math.abs(P0.rf-K.rf)>.001){IF.k22P=(r<R-.5)?K:null;if(IF.relayout)IF.relayout();}}}
     n.style.top=Math.round(cy+r+24)+'px';const w=n.offsetWidth,cx=(rtl?.37:.63)*W;
     const al=()=>{const a=document.getElementById('an6'),ar=a&&+getComputedStyle(a).opacity>.5?a.getBoundingClientRect():null;
      let x=ar?(rtl?ar.right-w:ar.left):(rtl?cx+r*1.6-w:cx-r*1.6);x=Math.max(24,Math.min(W-w-24,x));n.style.left=Math.round(x)+'px';};
     al();requestAnimationFrame(()=>requestAnimationFrame(al));setTimeout(al,700);}}
   else{n.classList.remove('ex-abs','k22-cap');n.style.top=n.style.left=n.style.transform='';if(IF.k22P){IF.k22P=null;if(IF.relayout)IF.relayout();}const ph=W<760&&window.k26Ph?k26Ph():null;if(ph){if(n.previousElementSibling!==ph)ph.after(n);}else{const ey=hero.querySelector('.eyebrow');if(n.nextSibling!==ey||n.parentNode!==(ey||hero).parentNode)(ey?ey.parentNode:hero).insertBefore(n,ey||hero.firstChild);}}};
  put();addEventListener('resize',put);IF.onLang.push(put);new MutationObserver(()=>requestAnimationFrame(put)).observe(pro,{attributes:true,attributeFilter:['hidden','class']});}}

labels();
})();

/* ===== Çerez onayı (KVKK Çerez Rehberi + Google Consent Mode v2, temel mod) =====
   - Zorunlu dışındaki hiçbir çerez/etiket, ziyaretçi izin vermeden yüklenmez.
   - Kabul ve Reddet eşit ağırlıkta; tercih her an alt bilgideki "Çerez tercihleri"nden değişir.
   - Google etiketleri yalnızca canlı alan adında yüklenir (IF_CK.live); test ve önizlemede bant çalışır, etiket yüklenmez.
   - YouTube videoları tıklanınca yüklenir (youtube-nocookie). */
(function(){
const C=Object.assign({ga:'',ads:'',live:[],log:'',policy:'',nec:[],simple:false},window.IF_CK||{});
const CK='if_consent',AGE=15552000; /* 180 gün */
const host=location.hostname.replace(/^www\./,'');
const LIVE=C.live.some(h=>String(h).trim().replace(/^www\./,'')===host);
const CATS=['an'].concat(C.ads?['mk']:[]).concat(['md']);
const ROWS={
 nec:[['if_consent','Intrafarma','ck_m6'],['if_lang','Intrafarma','ck_ls']].concat(C.nec||[]),
 an:[['_ga','Google','ck_y2'],['_ga_'+(C.ga||'G-').replace(/^G-/,''),'Google','ck_y2']],
 mk:[['_gcl_au','Google','ck_d90'],['IDE · test_cookie (doubleclick.net)','Google','ck_m13']],
 md:[['YSC','YouTube (Google)','ck_ses'],['VISITOR_INFO1_LIVE','YouTube (Google)','ck_m6'],['yt-remote-*','YouTube (Google)','ck_ls']]};
const t=k=>IF.tr(k);
const esc=v=>String(v).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));

function read(){try{const m=document.cookie.match(/(?:^|;\s*)if_consent=([^;]+)/);if(!m)return null;const o=JSON.parse(decodeURIComponent(m[1]));return o&&o.c?o:null;}catch(e){return null;}}
function uid(){try{return crypto.randomUUID();}catch(e){return 'x'+Date.now().toString(36)+Math.random().toString(36).slice(2,10);}}
let S=read();
const has=k=>!!(S&&S.c&&S.c[k]);
const complete=()=>S&&CATS.every(k=>k in S.c);

function delCookies(re){
 const parts=location.hostname.split('.');const doms=[''];for(let i=0;i<parts.length-1;i++)doms.push('; domain=.'+parts.slice(i).join('.'));
 document.cookie.split(';').map(x=>x.split('=')[0].trim()).filter(n=>re.test(n)).forEach(n=>doms.forEach(d=>{document.cookie=n+'=; max-age=0; path=/'+d;}));
}
function save(c,src){
 const prev=S;S={id:(prev&&prev.id)||uid(),t:Date.now(),v:1,c:{}};CATS.forEach(k=>{S.c[k]=c[k]?1:0;});
 document.cookie=CK+'='+encodeURIComponent(JSON.stringify(S))+'; max-age='+AGE+'; path=/; SameSite=Lax'+(location.protocol==='https:'?'; Secure':'');
 if(C.log){try{fetch(C.log,{method:'POST',keepalive:true,headers:{'Content-Type':'application/json'},body:JSON.stringify({id:S.id,c:S.c,src:src||'',lang:IF.lang,page:location.pathname})});}catch(e){}}
 hideBanner();say(t('ck_saved'));
 /* daha önce verilmiş bir izin geri alındıysa: çerezleri sil, yüklenmiş betikler gitsin diye sayfayı yenile */
 const lost=prev&&Object.keys(prev.c).some(k=>prev.c[k]&&!S.c[k]);
 if(lost){if(!S.c.an)delCookies(/^_ga/);if(!S.c.mk)delCookies(/^_gcl/);setTimeout(()=>location.reload(),300);return;}
 google();if(S.c.md)document.querySelectorAll('.yt[data-yt]').forEach(el=>ytEmbed(el));
}

/* ---- Google etiketi: yalnızca canlıda ve yalnızca izin varsa (temel mod) ---- */
let gLoaded=false;const gConf={};
function google(){
 const an=has('an')&&C.ga,mk=has('mk')&&C.ads;
 if(!an&&!mk)return;
 if(!LIVE){console.info('[çerez] canlı alan adı değil: Google etiketi yüklenmedi',{analitik:!!an,pazarlama:!!mk});return;}
 window.dataLayer=window.dataLayer||[];window.gtag=window.gtag||function(){dataLayer.push(arguments);};
 if(!gLoaded){
  gtag('consent','default',{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'denied',functionality_storage:'granted',security_storage:'granted'});
  gtag('set','ads_data_redaction',true);gtag('js',new Date());
  const s=document.createElement('script');s.async=true;s.src='https://www.googletagmanager.com/gtag/js?id='+encodeURIComponent(an?C.ga:C.ads);document.head.appendChild(s);gLoaded=true;
 }
 gtag('consent','update',{analytics_storage:an?'granted':'denied',ad_storage:mk?'granted':'denied',ad_user_data:mk?'granted':'denied',ad_personalization:mk?'granted':'denied'});
 if(an&&!gConf.ga){gtag('config',C.ga,{allow_google_signals:false});gConf.ga=1;}
 if(mk&&!gConf.ads){gtag('config',C.ads);gConf.ads=1;}
}

/* ---- canlı bölge (ekran okuyucu) ---- */
const live=document.createElement('p');live.className='vh-hid';live.setAttribute('aria-live','polite');document.body.appendChild(live);
function say(m){live.textContent='';setTimeout(()=>{live.textContent=m;},50);}

/* ---- bant ---- */
let bar=null;
function banner(){
 if(bar)return;bar=document.createElement('section');bar.className='ck-bar';bar.setAttribute('aria-labelledby','ckT');
 if(C.simple){bar.className='ck-bar ck-simple';bar.innerHTML='<div class="ck-tx"><p data-t="ck_ps"></p></div><div class="ck-bt"><button type="button" class="ck-b ck-pri" data-ck="none" data-t="ck_ok"></button></div>';fill(bar);document.body.appendChild(bar);document.documentElement.classList.add('ck-on');return;}
 bar.innerHTML='<div class="ck-tx"><h2 id="ckT" data-t="ck_t"></h2><p data-t="ck_p"></p></div>'+
  '<div class="ck-bt"><button type="button" class="ck-b ck-pri" data-ck="all" data-t="ck_acc"></button><button type="button" class="ck-b ck-pri" data-ck="none" data-t="ck_rej"></button><button type="button" class="ck-b" data-ck="prefs" data-t="ck_set"></button></div>';
 fill(bar);document.body.appendChild(bar);document.documentElement.classList.add('ck-on');
}
function hideBanner(){if(bar){bar.remove();bar=null;}document.documentElement.classList.remove('ck-on');}
function fill(root){root.querySelectorAll('[data-t]').forEach(el=>{el.innerHTML=t(el.dataset.t);});}
const all=v=>{const o={};CATS.forEach(k=>{o[k]=v;});return o;};

/* ---- tercihler penceresi ---- */
let dlg=null;
function table(k){return '<details class="ck-det"><summary><span data-t="ck_list"></span> ('+ROWS[k].length+')</summary><table><thead><tr><th data-t="ck_name"></th><th data-t="ck_prov"></th><th data-t="ck_dur"></th></tr></thead><tbody>'+
 ROWS[k].map(r=>'<tr><td><code>'+esc(r[0])+'</code></td><td>'+esc(r[1])+'</td><td data-t="'+esc(r[2])+'"></td></tr>').join('')+'</tbody></table></details>';}
function prefs(){
 if(!dlg){
  dlg=document.createElement('dialog');dlg.className='ck-dlg';dlg.setAttribute('aria-labelledby','ckH');
  const cat=(k,fixed)=>'<div class="ck-cat"><div class="ck-row"><h3 id="ckc_'+k+'" data-t="ck_c_'+k+'"></h3>'+
   (fixed?'<span class="ck-on" data-t="ck_on"></span>':'<label class="ck-sw"><input type="checkbox" role="switch" name="'+k+'" aria-labelledby="ckc_'+k+'"><i aria-hidden="true"></i></label>')+
   '</div><p data-t="ck_d_'+k+'"></p>'+table(k)+'</div>';
  dlg.innerHTML='<form method="dialog"><div class="ck-hd"><h2 id="ckH" data-t="ck_h"></h2><button type="button" class="ov-x ck-x" data-ck="close"><span data-t="close"></span><i aria-hidden="true">×</i></button></div>'+
   '<div class="ck-bd"><p class="ck-in" data-t="ck_in"></p>'+cat('nec',1)+CATS.map(k=>cat(k,0)).join('')+'<p class="ck-ab" data-t="ck_abroad"></p>'+
   (C.policy?'<p class="ck-ab"><a href="'+esc(C.policy)+'" data-t="ck_pol"></a></p>':'')+'</div>'+
   '<div class="ck-ft"><button type="button" class="ck-b ck-pri" data-ck="none" data-t="ck_rej"></button><button type="button" class="ck-b" data-ck="save" data-t="ck_save"></button><button type="button" class="ck-b ck-pri" data-ck="all" data-t="ck_acc"></button></div></form>';
  document.body.appendChild(dlg);
  dlg.addEventListener('click',e=>{if(e.target===dlg)dlg.close();});
 }
 fill(dlg);CATS.forEach(k=>{dlg.querySelector('input[name="'+k+'"]').checked=has(k);});
 if(dlg.showModal)dlg.showModal();else dlg.setAttribute('open','');
}
function closePrefs(){if(dlg&&dlg.open)dlg.close();}

document.addEventListener('click',e=>{
 const b=e.target.closest('[data-ck]');if(b){
  const a=b.dataset.ck;
  if(a==='all'){save(all(1),'all');closePrefs();}
  else if(a==='none'){save(all(0),'none');closePrefs();}
  else if(a==='prefs')prefs();
  else if(a==='close')closePrefs();
  else if(a==='save'){const o={};CATS.forEach(k=>{o[k]=dlg.querySelector('input[name="'+k+'"]').checked;});save(o,'save');closePrefs();}
  return;}
 if(e.target.closest('.ck-open')&&!C.simple){e.preventDefault();prefs();}
});

/* ---- YouTube: tıklayınca yükle ----
   Kullanım: <div class="yt" data-yt="VIDEO_KIMLIGI" data-title="Başlık" data-poster="media/....jpg"></div> */
function ytEmbed(el){
 if(el.querySelector('iframe'))return;
 const f=document.createElement('iframe');
 f.src='https://www.youtube-nocookie.com/embed/'+encodeURIComponent(el.dataset.yt)+'?autoplay=1&rel=0&modestbranding=1&hl='+(IF.lang||'tr');
 f.title=el.dataset.title||'YouTube';f.allow='autoplay; encrypted-media; picture-in-picture; fullscreen';f.allowFullscreen=true;f.loading='lazy';
 el.innerHTML='';el.appendChild(f);el.classList.add('yt-on');
}
function ytInit(){
 document.querySelectorAll('.yt[data-yt]').forEach(el=>{
  if(el.dataset.ready)return;el.dataset.ready='1';
  const poster=el.dataset.poster?(/^(https?:|\/)/.test(el.dataset.poster)?el.dataset.poster:(window.IF_BASE||'')+el.dataset.poster):'';
  el.innerHTML=(poster?'<img src="'+esc(poster)+'" alt="" loading="lazy">':'')+
   '<button type="button" class="yt-play"><i aria-hidden="true"></i><span class="vh-hid" data-t="v_play"></span>'+(el.dataset.title?'<b>'+esc(el.dataset.title)+'</b>':'')+'</button>'+
   '<div class="yt-ask" hidden><p class="yt-h" data-t="yt_h"></p><p data-t="yt_p"></p><div class="yt-bt"><button type="button" class="ck-b ck-pri" data-yt-go="1" data-t="yt_once"></button><button type="button" class="ck-b" data-yt-go="2" data-t="yt_always"></button></div>'+
   '<a class="yt-ext" target="_blank" rel="noopener" href="https://www.youtube.com/watch?v='+encodeURIComponent(el.dataset.yt)+'" data-t="yt_open"></a></div>';
  fill(el);
  el.querySelector('.yt-play').addEventListener('click',()=>{if(has('md')||C.simple)ytEmbed(el);else{el.querySelector('.yt-play').hidden=true;el.querySelector('.yt-ask').hidden=false;el.querySelector('[data-yt-go]').focus();}});
  el.querySelectorAll('[data-yt-go]').forEach(b=>b.addEventListener('click',()=>{
   if(b.dataset.ytGo==='2'){const o={};CATS.forEach(k=>{o[k]=has(k);});o.md=1;save(o,'yt');}
   ytEmbed(el);}));
 });
}
IF.ytInit=ytInit;IF.cookiePrefs=prefs;IF.consent=()=>S&&Object.assign({},S.c);

/* dil değişince açık bant/pencere/video kutuları kendini çevirir: applyLang zaten [data-t] öğelerini doldurur */
ytInit();
if(complete())google();else banner();
})();

/* ===== Revize 25 · hücre bölümü iki sütun: sol sütunda butonlar. Kopyalar sahnedeki özgün düğmelere tıklar,
   özgünler sahnede kalır (Pro geçişi ve kapı aynı). Açılır pencere masaüstünde baloncuğun yanında, en fazla 300 px ===== */
{const sec=document.getElementById('hucre'),cw=sec&&sec.querySelector('.cw'),st=document.getElementById('stage'),
  g=document.querySelector('#pub .pub-hero [data-gate]'),hb=g&&g.parentElement,ob=()=>document.getElementById('emitBtn')||document.getElementById('tourBtn'),em=ob();
 if(sec&&cw&&st&&g&&hb&&em&&!sec.querySelector('.k25-btns')){
  const kopya=o=>{const c=o.cloneNode(true);['id','data-gate','data-magnet'].forEach(a=>c.removeAttribute(a));c.querySelectorAll('[id]').forEach(x=>x.removeAttribute('id'));return c;};
  const box=document.createElement('div');box.className='k25-btns';
  const cg=kopya(g),ce=kopya(em);ce.classList.add('k25-em');box.append(cg,ce);
  cg.addEventListener('click',e=>{e.preventDefault();g.click();});
  ce.addEventListener('click',e=>{e.preventDefault();const o=ob();if(o)o.click();});
  /* özgün "Eksozom salgılat" düğmesinin durumu (etiket, oynuyor / durdu) kopyaya yansır. Hücre modülü yüklenince
     tourBtn yerini emitBtn'e bırakır; bu yüzden düğmelerin kapsayıcısı izlenir */
  const esle=()=>{const o=ob();if(!o)return;const c=kopya(o);ce.className=c.className+' k25-em';ce.innerHTML=c.innerHTML;
   ['aria-label','aria-pressed','title'].forEach(a=>{if(o.hasAttribute(a))ce.setAttribute(a,o.getAttribute(a));else ce.removeAttribute(a);});};
  esle();new MutationObserver(esle).observe(hb,{attributes:true,childList:true,subtree:true,characterData:true});
  cw.after(box);sec.classList.add('k25');
  /* açılır pencere konumu: halkanın (büyüteç) yanında; sığmazsa altında. Sol sütuna taşabilir, sayfa dışına taşmaz */
  const desk=matchMedia('(min-width:1024px)');let raf=0;
  const yerlestir=()=>{raf=0;const xi=st.querySelector('.x-info'),ring=st.querySelector('.x-ring');
   if(!xi)return;const on=desk.matches&&!document.documentElement.classList.contains('stage-full')&&xi.classList.contains('on')&&ring;
   xi.classList.toggle('k25-xi',!!on);if(!on)return;
   const S=st.getBoundingClientRect(),R=ring.getBoundingClientRect(),W=300,G=16,H=xi.offsetHeight||260,vw=document.documentElement.clientWidth;
   let x=R.left-S.left-W-G;                /* halkanın solunda */
   if(S.left+x<16)x=R.right-S.left+G;      /* sığmazsa sağında */
   let y=R.top-S.top+R.height/2-H/2;
   if(S.left+x+W>vw-16){x=Math.min(Math.max(R.left-S.left+R.width/2-W/2,16-S.left),vw-16-W-S.left);y=R.bottom-S.top+G;}
   y=Math.max(8,Math.min(y,S.height-H-8));
   xi.style.setProperty('--k25x',Math.round(x)+'px');xi.style.setProperty('--k25y',Math.round(y)+'px');
   raf=requestAnimationFrame(yerlestir);};
  new MutationObserver(()=>{if(!raf)raf=requestAnimationFrame(yerlestir);}).observe(st,{attributes:true,attributeFilter:['class'],subtree:true});
 }}



/* ===== Revize 42 · madde 1: hücre bölümü — "keşfedin" düğmesi akışı başlatır; başlık pencereleri; azaltılmış hareket ===== */
{const sec=document.getElementById('hucre'),cw=sec&&sec.querySelector('.cw'),st=document.getElementById('stage'),bx=sec&&sec.querySelector('.k25-btns');
 if(sec&&cw&&st&&bx){const tr=k=>IF.tr(k),B=window.IF_BASE||'',D=document.documentElement,RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
  D.classList.remove('tip-on');sec.querySelectorAll('.cell-tip,.k18-steps').forEach(e=>e.remove());bx.querySelectorAll('.k25-em').forEach(e=>e.remove());
  sec.classList.add('k42');
  const go=document.createElement('button');go.type='button';go.className='k42-go';go.innerHTML='<svg viewBox="0 0 24 24" aria-hidden="true"></svg><span class="k48-vh"></span><span></span>';
  const ICO={p48:'<circle cx="12" cy="12" r="12" class="c"/><path d="M9.4 6.9v10.2l8.2-5.1z" class="p"/>',z48:'<circle cx="12" cy="12" r="12" class="c"/><path d="M8.3 7.2h2.6v9.6H8.3zM13.1 7.2h2.6v9.6h-2.6z" class="p"/>',idle:'<path d="m6 4 13 5.2-5.6 1.9 4.4 4.4-2.2 2.2-4.4-4.4L9.3 19z"/>',play:'<path d="M8 5.5v13l10-6.5z" class="f"/>',again:'<path d="M5 12a7 7 0 1 0 2.2-5.1"/><path d="M4.6 4.2v4h4"/>'};
  let gs='idle',cs=-1;
  const lab=()=>{const pl=gs==='play';go.querySelector('svg').innerHTML=pl?ICO.z48:ICO.p48;go.lastChild.textContent=String(tr('k18_tip')||'').replace(/[.。]\s*$/,'');
   go.querySelector('.k48-vh').textContent=tr(pl?'k48_pause':'k48_play')+': ';
   go.classList.toggle('play',pl);go.classList.toggle('paused',gs==='pause');go.classList.remove('again');go.setAttribute('aria-pressed',String(pl));};
  lab();bx.prepend(go);
  const mk=()=>{const c=document.createElement('div');c.className='k42-card';c.setAttribute('role','status');
   c.innerHTML='<small></small><b></b><span class="k42-pg" aria-hidden="true"><i></i><i></i><i></i></span><button type="button" class="k42-x"><span aria-hidden="true">×</span></button>';
   c.querySelector('.k42-x').addEventListener('click',e=>{e.stopPropagation();c.classList.remove('on');c.dataset.x='1';});return c;};
  const slot=document.createElement('div');slot.className='k42-slot';const cA=mk(),cB=mk();cB.classList.add('k42-cb');slot.appendChild(cA);cw.appendChild(cB);
  const mq=matchMedia('(max-width:1023px)');const put=()=>{if(mq.matches){if(cs===3)cw.after(slot);else cw.before(slot);}else bx.after(slot);};put();mq.addEventListener('change',put);
  const fill=c=>{if(cs<0)return;c.querySelector('small').textContent=tr('k42_e'+(cs+1));c.querySelector('b').textContent=tr('k42_h'+(cs+1));
   c.querySelectorAll('.k42-pg i').forEach((x,k)=>x.classList.toggle('on',k<=cs));c.querySelector('.k42-x').setAttribute('aria-label',tr('x_close'));};
  let k45t=0;const card=s=>{clearTimeout(k45t);const was=[cA,cB].find(c=>c.classList.contains('on')),c=s<0?null:((s===2&&!mq.matches)?cB:cA);
   [cA,cB].forEach(x=>{x.classList.remove('on');x.dataset.x='';});sec.classList.toggle('k42-on',s>=0||!!was);
   const show=()=>{cs=s;put();slot.dataset.s=s;sec.classList.toggle('k42-on',s>=0);if(!c)return;fill(c);requestAnimationFrame(()=>c.classList.add('on'));};
   if(was&&was===c)k45t=setTimeout(show,230);else show();};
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
  go.addEventListener('click',e=>{e.preventDefault();const c3=IF.c3,st3=c3&&c3.story&&c3.story();
   /* Revize 48: oynarken duraklat, duraklatılmışken kaldığı yerden devam; bitince baştan */
   if(!(RM||off())&&c3&&c3.pause&&st3&&st3.on){if(gs==='play'){c3.pause(true);gs='pause';lab();return;}if(gs==='pause'){c3.pause(false);gs='play';lab();return;}}
   if(gs==='play'&&!(RM||off()))return;start();});
  addEventListener('k18-hucre',()=>setTimeout(start,250));
  {const po=sec.querySelector('.cell-poster');if(po)po.addEventListener('click',e=>{if(e.target.closest('button'))return;po.classList.add('busy');if(IF.loadCell)IF.loadCell();});}
 }}

/* ===== Revize 43 madde 4: telefon posterinde organel etiketleri (Çekirdek, Mitokondri, Eksozom) ===== */
{const po=document.querySelector('#hucre .cell-poster');
 if(po&&!po.querySelector('.k43-pl')){const P=[['k42_nuc',40,-9,52,38],['k42_mito',13,109,22,80],['k42_exm',88,-8,86,21]];
  const d=document.createElement('div');d.className='k43-pl';d.setAttribute('aria-hidden','true');
  d.innerHTML='<svg viewBox="0 0 100 100" preserveAspectRatio="none">'+P.map(q=>'<line x1="'+q[1]+'" y1="'+(q[2]+(q[2]<0?4:-4))+'" x2="'+q[3]+'" y2="'+q[4]+'"/>').join('')+'</svg>'
   +P.map(q=>'<span class="k42-lb" data-k="'+q[0]+'" style="left:'+q[1]+'%;top:'+q[2]+'%"><i></i><b></b></span>').join('');
  po.appendChild(d);const f=()=>{d.querySelectorAll('[data-k]').forEach(e=>{e.lastChild.textContent=IF.tr(e.dataset.k);});};f();(IF.onLang=IF.onLang||[]).push(f);}}

/* ===== Revize 43c: hücre bölümünün altında "Eksozom ürünlerini keşfet" (katalog › Eksozom Formları) ===== */
{const sec=document.getElementById('hucre');
 if(sec&&!sec.querySelector('.k43-cta')){const d=document.createElement('div');d.className='k43-cta';
  d.innerHTML='<a class="b-pri" href="urunler.html?eksen=hucresel-tedaviler&amp;alt=eksozom-formlari"><span></span><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg></a>';
  sec.appendChild(d);const f=()=>{d.querySelector('span').textContent=IF.tr('k43_exo_cta');};f();(IF.onLang=IF.onLang||[]).push(f);}}

/* ===== Revize 46 madde 1: mobilde klinik alan başlığı en fazla 3 satır — kesmek yerine yazı boyu küçülür (en az 24 px) ===== */
{const fit=()=>{const h=document.querySelector('#site .pg.al-ph.k19-hh>.pg-in>h1');if(!h)return;h.style.removeProperty('--h46');
  if(!matchMedia('(max-width:1023px)').matches)return;let fs=parseFloat(getComputedStyle(h).fontSize);
  for(let k=0;k<16;k++){const lh=parseFloat(getComputedStyle(h).lineHeight)||fs*1.1;if(h.scrollHeight<=lh*3+2||fs<=24)break;fs-=1;h.style.setProperty('--h46',fs+'px');}};
 const go=()=>requestAnimationFrame(fit);addEventListener('resize',go);(window.IF&&IF.onLang||[]).push(go);
 if(document.fonts&&document.fonts.ready)document.fonts.ready.then(go);setTimeout(go,60);setTimeout(go,800);
 new MutationObserver(go).observe(document.getElementById('alH')||document.body,{childList:true,characterData:true,subtree:true});}

/* ===== Revize 48b: kart yuvası yüksekliği = en uzun Sonuç kartı (7 dil) + boşluk; sahneden sahneye bölüm yüksekliği değişmez ===== */

/* ===== Revize 72 madde 3–4: hücre anlatım şeridi (masaüstü >=1024) — Salgılanma / Eksozom / Transfer; cümle kelime kelime.
   Telefon/tablette eski kartlar sürer (CSS ile gizlenir/gösterilir). ===== */
{const sec=document.getElementById('hucre'),U=IF.k42;
 if(sec&&U&&U.slot&&U.card){const mq=matchMedia('(min-width:1024px)'),tr=k=>IF.tr(k),d=document.createElement('div');d.className='k72';
  d.innerHTML='<ol aria-hidden="true"></ol><p class="k72-s" role="status"><span class="k72-vh"></span><b aria-hidden="true"></b></p>';
  U.slot.appendChild(d);const ol=d.querySelector('ol'),b=d.querySelector('b'),vh=d.querySelector('.k72-vh');let li=[],w=0,cur=0;
  const adim=()=>{ol.innerHTML=[1,2,3].map(i=>'<li><i></i><span></span></li>').join('');li=[...ol.children];li.forEach((e,i)=>{e.lastChild.textContent=tr('k42_e'+(i+1));});};
  const yaz=s=>{cur=s;const t=String(tr('k42_h'+(s+1))||''),sp=document.createElement('span');vh.textContent=t;
   t.split(/\s+/).filter(Boolean).forEach((k,n)=>{const e=document.createElement('em');e.textContent=k;e.style.setProperty('--n',n);sp.append(e,' ');});
   b.classList.remove('go','x');b.classList.toggle('uz',s===3);b.replaceChildren(sp);void b.offsetWidth;b.classList.add('go');};
  adim();yaz(0);
  const oc=U.card;U.card=s=>{oc(s);if(s<0||s===cur)return;clearTimeout(w);b.classList.add('x');w=setTimeout(()=>yaz(s),300);};
  (IF.onLang=IF.onLang||[]).push(()=>{adim();clearTimeout(w);yaz(cur);});
  const T=[[0,6.5],[6.5,14.5],[14.5,24]];
  (function f(){requestAnimationFrame(f);if(!mq.matches)return;const s=IF.c3&&IF.c3.story&&IF.c3.story();if(!s)return;
   li.forEach((e,i)=>{const p=s.on?Math.max(0,Math.min(1,(s.t-T[i][0])/(T[i][1]-T[i][0]))):s.mode===2?1:0,on=s.on&&s.t>=T[i][0]&&s.t<T[i][1];
    e.firstChild.style.setProperty('--p',p.toFixed(4));e.classList.toggle('on',on||(!s.on&&s.mode===2));e.classList.toggle('run',on);});})();
  /* kapanış metni en uzun hâliyle ölçülür; şerit yüksekliği sabit kalır (bölüm zıplamaz) */
  const fit=()=>{if(!mq.matches){sec.style.removeProperty('--k72h');return;}const c=d.cloneNode(true);c.style.cssText='position:absolute;visibility:hidden;left:0;top:0;width:'+d.offsetWidth+'px';
   const bb=c.querySelector('b');bb.className='uz go';bb.textContent=tr('k42_h4');U.slot.appendChild(c);const hh=c.offsetHeight;c.remove();if(hh>0)sec.style.setProperty('--k72h',Math.ceil(hh)+'px');};
  fit();mq.addEventListener('change',fit);IF.onLang.push(()=>requestAnimationFrame(fit));if(document.fonts&&document.fonts.ready)document.fonts.ready.then(fit);addEventListener('resize',()=>requestAnimationFrame(fit));
  /* madde 4: "Eksozom ürünlerini keşfet" sarmalayıcısı masaüstünde düğme ızgarasına taşınır; altında eski yerine döner */
  const c=sec.querySelector('.k43-cta'),bx=sec.querySelector('.k25-btns');
  if(c&&bx&&1){const yer=document.createComment('k43-cta');c.before(yer);
   const tas=()=>{if(mq.matches){if(c.parentNode!==bx)bx.append(c);}else if(c.parentNode===bx)yer.after(c);};tas();mq.addEventListener('change',tas);}}}
{const sec=document.getElementById('hucre'),K=IF.k42;
 if(sec&&K&&K.slot&&K.cA){const mq=matchMedia('(min-width:1024px)');
  const fit=()=>{if(!mq.matches){sec.style.removeProperty('--k48h');return;}
   const sl=K.slot,c=K.cA.cloneNode(true);c.classList.add('on');c.style.cssText='position:absolute;visibility:hidden;left:0;top:0;transition:none';
   const s0=sl.dataset.s;sl.dataset.s='3';sl.appendChild(c);let mx=0,m0=0;
   try{m0=parseFloat(getComputedStyle(c).marginTop)||0;Object.keys(T).forEach(l=>{const d=T[l]||{};c.querySelector('small').textContent=d.k42_e4||T.tr.k42_e4||'';c.querySelector('b').textContent=d.k42_h4||T.tr.k42_h4||'';mx=Math.max(mx,c.offsetHeight);});}catch(e){}
   c.remove();if(s0==null)delete sl.dataset.s;else sl.dataset.s=s0;
   if(mx>0)sec.style.setProperty('--k48h',Math.max(150,Math.ceil(mx+m0+4))+'px');};
  fit();mq.addEventListener('change',fit);(IF.onLang||[]).push(()=>requestAnimationFrame(fit));if(document.fonts&&document.fonts.ready)document.fonts.ready.then(fit);}}

/* ===== Revize 93: uzun soru listesi ===== */
addEventListener('load',()=>{const L=document.querySelector('#sss .fq-l');if(!L||L.querySelector('.k93-tum'))return;const N=6,D=[...L.querySelectorAll(':scope>details')];if(D.length<=N+2)return;
 const b=document.createElement('button');b.type='button';b.className='k93-tum';let a=false;
 const yaz=()=>{D.forEach((d,i)=>d.classList.toggle('k93-gz',!a&&i>=N));b.setAttribute('aria-expanded',a);b.textContent=IF.tr(a?'k93_az':'k93_tum')+(a?'':' ('+D.length+')');};
 b.addEventListener('click',()=>{a=!a;yaz();if(a)D.forEach(d=>d.classList.add('in','seen'));if(a)D[N].querySelector('summary').focus({preventScroll:true});else L.scrollIntoView({block:'start'});});L.appendChild(b);yaz();if(IF.onLang)IF.onLang.push(yaz);});
