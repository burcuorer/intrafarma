# -*- coding: utf-8 -*-
"""Mobil regresyon taraması (Revize 28, kalıcı adım) — her revizenin sonunda çalıştırılır.

390×664'te bütün görünümleri ekran ekran kaydırarak görüntüler; her görünüm için tek şerit PNG üretir,
bölüm yüksekliklerini ve ana sayfa hero'sunun (#vh) görünürlüğünü raporlar.

Kullanım (repo kökünden):
    python3 v2src/mobil_tarama.py                 # Chromium, çıktı: dist/mobil-tarama/
    python3 v2src/mobil_tarama.py --webkit        # WebKit de (kuruluysa: npx playwright install webkit)
    python3 v2src/mobil_tarama.py --out KLASÖR --port 8790

Gerekenler: node + playwright (npm), Python Pillow. Sunucuyu kendisi başlatır (python3 -m http.server).
Çıktı dist/ altında olduğu için repoya eklenmez.
Ürün görünümleri: 05 kurumsal ürün sayfası (Regenflex Kit); 14 Pro ürün kütüphanesi ve 15 Pro ürün penceresi
(sağlık profesyoneli onayı betikle verilir; pencere değil görünümün kendi iç kabı — #catBody, .z-in — adım adım kaydırılır).
Kurallar: iç sayfalarda #vh = 0 olmalı; bölüm > 1 ekran (844 px) olanlar raporda işaretlenir (Revize 26 kuralı)."""
import argparse, json, os, subprocess, sys, time, socket, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

ALANLAR = ['ortopedi-fiziksel-tip', 'noroloji', 'uroloji-androloji', 'kadin-hastaliklari-dogum', 'dermatoloji-medikal-estetik',
           'gogus-hastaliklari', 'oftalmoloji', 'veteriner-hekimlik', 'diger']
GORUNUMLER = [('01-ana-sayfa', 'index.html', None), ('02-klinik-alanlar', 'uzmanlik.html', None)] + \
    [('03-alan-%s' % a, 'uzmanlik.html?alan=' + a, None) for a in ALANLAR] + [
    ('04-urunler', 'urunler.html', None),
    ('05-urun-sayfasi', 'urunler.html?urun=regenflex-kit', None),
    ('06-hakkimizda', 'hakkimizda.html', None),
    ('07-bilim', 'bilim.html', None),
    ('08-guncel', 'guncel.html', None),
    ('09-iletisim', 'iletisim.html', None),
    ('10-uretim', 'uretim.html', None),
    ('11-kvkk', 'kvkk.html', None),
    ('12-pro-giris', 'index.html', 'pro-giris'),
    ('13-pro-ana', 'index.html', 'pro'),
    ('14-pro-urun-kutuphanesi', 'index.html', 'pro-kutuphane'),
    ('15-pro-urun-penceresi', 'index.html', 'pro-urun'),
]
URUN = 'Regenflex Kit'  # Pro ürün penceresi adımında açılan ürün

JS = r"""
const pw=require('playwright');const fs=require('fs');const [,,cfgF]=process.argv;const C=JSON.parse(fs.readFileSync(cfgF,'utf8'));
(async()=>{const out={};
for(const eng of C.engines){let b;try{b=await pw[eng].launch(eng==='chromium'?{args:['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist']}:{});}
 catch(e){out[eng]={hata:String(e.message).split('\n')[0]};continue;}
 out[eng]={};
 for(const [ad,url,mod] of C.views){const ctx=await b.newContext({viewport:{width:390,height:664},deviceScaleFactor:1,isMobile:eng==='chromium',hasTouch:true});
  const p=await ctx.newPage();const E=[];p.on('pageerror',e=>E.push(e.message));
  try{
  await p.goto(C.base+url,{waitUntil:'load'});await p.waitForTimeout(1500);
  await p.evaluate(()=>{const k=document.querySelector('.ck-bar button');if(k)k.click();});
  let scr='win';
  const gate=async()=>{await p.waitForTimeout(800);return p.evaluate(()=>{const f=document.getElementById('gForm');if(!f)return false;f.querySelector('input[value=p1]').click();document.getElementById('gDecl').checked=true;f.querySelector('.g-go').click();return true;});};
  const pro=/^pro/.test(mod||'')&&mod!=='pro-giris';
  if(mod==='pro-giris'||pro){await p.evaluate(()=>{const g=[...document.querySelectorAll('[data-gate]')].find(x=>x.offsetParent)||document.querySelector('[data-gate]');g.click();});await p.waitForTimeout(900);scr='gate';}
  if(pro){await gate();await p.waitForFunction(()=>window.IF&&IF.mode==='pro',null,{timeout:15000});await p.waitForTimeout(3000);scr='pro';}
  /* Pro ürün kütüphanesi: Pro üst sekmesindeki "Ürünler"; kendi iç kabı #catBody kaydırılır */
  if(mod==='pro-kutuphane'||mod==='pro-urun'){
   await p.evaluate(()=>{const t=[...document.querySelectorAll('.pro-ui button,.pro-ui [role=tab],.pro-ui a')].find(x=>x.textContent.trim()==='Ürünler'&&x.getClientRects().length);if(t)t.click();});
   await p.waitForFunction(()=>{const e=document.getElementById('catBody');return e&&e.getClientRects().length&&e.querySelector('.pcard');},null,{timeout:10000});await p.waitForTimeout(1500);}
  /* Pro ürün penceresi: ürünü aç; kendi iç kabı .z-in kaydırılır */
  if(mod==='pro-urun'){
   const ok=await p.evaluate(n=>{const c=[...document.querySelectorAll('#catBody .pcard')].find(x=>x.textContent.includes(n));if(!c)return false;c.scrollIntoView({block:'center'});c.click();return true;},C.urun);
   if(!ok)throw new Error('ürün bulunamadı: '+C.urun);
   await p.waitForFunction(()=>{const z=document.querySelector('.z-in');return z&&z.getClientRects().length;},null,{timeout:10000});await p.waitForTimeout(2000);}
  const info=await p.evaluate(()=>{const vh=document.getElementById('vh');const r=vh?vh.getBoundingClientRect():null;
   const secs=[...document.querySelectorAll('#vHome>section,#vHome>.cell-sec,.view>section,.view>.pg,.view>div.pg-sec')].filter(e=>e.offsetHeight>0&&e.offsetParent!==null).map(e=>({id:e.id||(e.className||'').split(' ')[0],h:e.offsetHeight}));
   return {vh:vh?{h:vh.offsetHeight,gorunur:!!(r&&r.height>0&&getComputedStyle(vh).display!=='none')}:null,sayfa:document.documentElement.scrollHeight,bolumler:secs};});
  /* kaydırma kabı: görünümün kendi iç kabı (pencere değil) */
  const el=mod==='pro'?'.pro-ui':mod==='pro-kutuphane'?'#catBody':mod==='pro-urun'?'.z-in':null;
  const [H,step]=await p.evaluate(s=>{const e=s&&[...document.querySelectorAll(s)].find(x=>x.getClientRects().length&&x.scrollHeight>x.clientHeight);if(s&&e){document.querySelectorAll('[data-tarama]').forEach(x=>x.removeAttribute('data-tarama'));e.setAttribute('data-tarama','1');return [e.scrollHeight,e.clientHeight];}return [document.documentElement.scrollHeight,innerHeight];},el);
  const sel=el?'[data-tarama="1"]':null;
  const n=Math.min(C.max,Math.ceil(H/step));const files=[];
  for(let i=0;i<n;i++){await p.evaluate(([s,y])=>{if(s)document.querySelector(s).scrollTo(0,y);else scrollTo(0,y);},[sel,i*step]);await p.waitForTimeout(i?700:300);
   const f=`${C.tmp}/${eng}-${ad}-${String(i).padStart(2,'0')}.png`;await p.screenshot({path:f});files.push(f);}
  out[eng][ad]={url,...info,kareler:files,kirpildi:Math.ceil(H/664)>n,hatalar:E};
  }catch(e){out[eng][ad]={url,hata:String(e.message).split('\n')[0],kareler:[],hatalar:E};}
  await ctx.close();}
 await b.close();}
fs.writeFileSync(C.res,JSON.stringify(out));})();
"""


JS_YER = r"""
const pw=require('playwright');const fs=require('fs');const C=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));
(async()=>{const b=await pw.chromium.launch({args:['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist']});const out=[];
for(const w of C.widths){const mob=w<768;
 const ctx=await b.newContext({viewport:{width:w,height:mob?844:900},deviceScaleFactor:mob?2:1,isMobile:mob,hasTouch:mob});
 const P=async u=>{const p=await ctx.newPage();await p.goto(C.base+u,{waitUntil:'load'});await p.waitForTimeout(1500);await p.evaluate(()=>{const k=document.querySelector('.ck-bar button');if(k)k.click();});return p;};
 const has=(p,sel)=>p.evaluate(([s,sl])=>{const e=document.querySelector(s);return !!(e&&e.getClientRects().length&&[...e.querySelectorAll('img')].some(i=>(i.currentSrc||i.src).includes(sl)));},[sel,C.slug]);
 const shot=async(p,ad,sel,full)=>{const f=`${C.out}/${ad}-${w}.png`;let ok=false;
  try{if(full){await p.screenshot({path:f});ok=true;}else{const e=await p.$(sel);if(e){await e.scrollIntoViewIfNeeded();await p.waitForTimeout(700);await e.screenshot({path:f});ok=true;}}}catch(e){}
  const im=await p.evaluate(sl=>[...document.querySelectorAll('img')].filter(i=>(i.currentSrc||i.src).includes(sl)&&i.getBoundingClientRect().width>0).map(i=>{const r=i.getBoundingClientRect();return (i.currentSrc||i.src).replace(/.*media\//,'')+' '+Math.round(r.width)+'x'+Math.round(r.height)+(i.className?' .'+i.className.split(' ').join('.'):'')}),C.slug);
  out.push({w,ad,ok:ok,dosya:ok?f:null,gorseller:im});};
 const card=s=>`a.uc-c:has(img[src*="${C.slug}"])`;
 // 1 ana sayfa premium kit kaydırıcısı
 let p=await P('index.html');
 await p.evaluate(sl=>{const s=document.getElementById('urunler');s.scrollIntoView();const cs=[...document.querySelectorAll('#urunler .kb-c')];const i=cs.findIndex(a=>(a.getAttribute('href')||'').includes(sl));const d=document.querySelectorAll('#urunler .kb-dots button');if(i>=0&&d[i])d[i].click();},C.slug);
 await p.waitForTimeout(1600);await shot(p,'1-ana-sayfa-kit','#urunler .hp-f');
 // 2 mega menü (masaüstü)
 if(!mob){await p.evaluate(()=>scrollTo(0,0));await p.hover('a.nv-t[data-menu=urunler]');await p.waitForTimeout(900);
  const sel=await p.evaluate(sl=>{const a=[...document.querySelectorAll('a.mg-c')].find(x=>x.getAttribute('href').includes(sl)&&x.getClientRects().length);if(!a)return null;const g=a.closest('.mg-pkg')||a;g.setAttribute('data-yer','mg');return '[data-yer=mg]';},C.slug);
  if(sel)await shot(p,'2-mega-menu',sel);else out.push({w,ad:'2-mega-menu',ok:false,gorseller:[],not:'menüde kart yok'});}
 else out.push({w,ad:'2-mega-menu',ok:false,gorseller:[],not:'telefonda mega menü kartı yok (akordeon menü)'});
 await p.close();
 // 3 ürünler sayfası kartı, 4 klinik alan kartı
 p=await P('urunler.html');await shot(p,'3-urunler-kart',card());await p.close();
 p=await P('uzmanlik.html?alan='+C.alan);await shot(p,'4-alan-kart',card());await p.close();
 // 5 ürün sayfası
 p=await P('urunler.html?urun='+C.slug);await shot(p,'5-urun-sayfasi','.uc-dg .uc-vis');await p.close();
 // 6 arama
 p=await P('index.html');
 try{await p.evaluate(()=>{const t=[...document.querySelectorAll('#nvSrch,button,a')].find(x=>x.getClientRects().length&&(x.id==='nvSrch'||(x.getAttribute('aria-label')||x.textContent||'').trim()==='Ara')&&getComputedStyle(x).visibility!=='hidden');if(t)t.click();});
  await p.waitForTimeout(800);await p.fill('#srchQ',C.ad,{timeout:5000});await p.waitForTimeout(1200);await shot(p,'6-arama','.srch-p');}catch(e){out.push({w,ad:'6-arama',ok:false,gorseller:[],not:'arama açılamadı: '+String(e.message).split('\n')[0]});}
 await p.close();
 // 7–9 Pro: onay betikle
 p=await P('index.html');
 await p.evaluate(()=>{const g=[...document.querySelectorAll('[data-gate]')].find(x=>x.offsetParent)||document.querySelector('[data-gate]');g.click();});await p.waitForTimeout(900);
 await p.evaluate(()=>{const f=document.getElementById('gForm');f.querySelector('input[value=p1]').click();document.getElementById('gDecl').checked=true;f.querySelector('.g-go').click();});
 await p.waitForFunction(()=>window.IF&&IF.mode==='pro',null,{timeout:15000});await p.waitForTimeout(2500);
 const tab=n=>p.evaluate(n=>{const t=[...document.querySelectorAll('.pro-ui button,.pro-ui [role=tab],.pro-ui a')].find(x=>x.textContent.trim()===n&&x.getClientRects().length);if(t)t.click();return !!t;},n);
 await tab('Ürünler');await p.waitForFunction(()=>{const e=document.getElementById('catBody');return e&&e.querySelector('.pcard');},null,{timeout:10000});await p.waitForTimeout(1500);
 await p.evaluate(n=>{const c=[...document.querySelectorAll('#catBody .pcard')].find(x=>x.textContent.includes(n));if(c){c.setAttribute('data-yer','pc');c.scrollIntoView({block:'center'});}},C.ad);await p.waitForTimeout(1500);
 await shot(p,'7-pro-liste','[data-yer=pc]');
 await p.click('[data-yer=pc]');await p.waitForFunction(()=>{const z=document.querySelector('.z-in');return z&&z.getClientRects().length;},null,{timeout:10000});await p.waitForTimeout(2500);
 await shot(p,'8-pro-pencere',null,true);
 await p.evaluate(()=>{const x=[...document.querySelectorAll('button')].find(b=>/Kapat/.test(b.textContent)&&b.getClientRects().length&&b.closest('.zoom'));if(x)x.click();});await p.waitForTimeout(800);
 await p.evaluate(()=>{const x=[...document.querySelectorAll('button')].find(b=>/Kapat/.test(b.textContent)&&b.getClientRects().length);if(x)x.click();});await p.waitForTimeout(800);
 await tab('Belgeler');await p.waitForTimeout(1800);await shot(p,'9-pro-katalog',null,true);
 await p.close();await ctx.close();}
await b.close();fs.writeFileSync(C.res,JSON.stringify(out));})();
"""


def bos_port(p):
    with socket.socket() as s:
        return s.connect_ex(('127.0.0.1', p)) != 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', default=os.path.join(ROOT, 'dist', 'mobil-tarama'))
    ap.add_argument('--port', type=int, default=8790)
    ap.add_argument('--webkit', action='store_true')
    ap.add_argument('--sadece', default='', help='yalnız adı bu metni içeren görünümler (ör. pro)')
    ap.add_argument('--urun-yerleri', default='', metavar='SLUG', help='bir ürünün göründüğü 9 yer (1440 + 390 px), ör. regenflex-kit')
    ap.add_argument('--max', type=int, default=16, help='görünüm başına en fazla ekran')
    a = ap.parse_args()
    from PIL import Image, ImageDraw
    os.makedirs(a.out, exist_ok=True)
    srv = None
    if bos_port(a.port):
        srv = subprocess.Popen([sys.executable, '-m', 'http.server', str(a.port)], cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        time.sleep(1)
    tmp = tempfile.mkdtemp(prefix='mobil-tarama-')
    if a.urun_yerleri:
        return urun_yerleri(a, tmp, srv)
    cfg = dict(urun=URUN, base='http://127.0.0.1:%d/' % a.port, views=[g for g in GORUNUMLER if a.sadece in g[0]], engines=['chromium'] + (['webkit'] if a.webkit else []),
               tmp=tmp, res=os.path.join(tmp, 'sonuc.json'), max=a.max)
    open(os.path.join(tmp, 'cfg.json'), 'w').write(json.dumps(cfg))
    open(os.path.join(tmp, 'tara.js'), 'w').write(JS)
    try:
        subprocess.run(['node', os.path.join(tmp, 'tara.js'), os.path.join(tmp, 'cfg.json')], check=True, cwd=tmp,
                       env=dict(os.environ, NODE_PATH=subprocess.run(['npm', 'root', '-g'], capture_output=True, text=True).stdout.strip()))
    finally:
        if srv:
            srv.terminate()
    res = json.load(open(cfg['res']))
    rap = ['# Mobil tarama (390×664) — %s' % time.strftime('%d.%m.%Y %H:%M'), '']
    sorun = 0
    for eng, gs in res.items():
        rap.append('## %s' % eng)
        if 'hata' in gs:
            rap += ['- çalışmadı: %s' % gs['hata'], '']
            continue
        rap += ['', '| Görünüm | #vh | Sayfa | > 1 ekran (844 px) bölümler | Hata |', '|---|---|---|---|---|']
        for ad, g in gs.items():
            ks = [Image.open(f) for f in g['kareler']]
            if ks:
                w, h, gap = 195, 332, 8
                S = Image.new('RGB', (len(ks) * (w + gap) - gap, h + 24), '#d9e0e7')
                d = ImageDraw.Draw(S)
                for i, k in enumerate(ks):
                    S.paste(k.resize((w, h)), (i * (w + gap), 24))
                d.text((4, 5), '%s  %s  (%d ekran%s)' % (ad, g['url'], len(ks), ', kırpıldı' if g.get('kirpildi') else ''), fill='#12365F')
                S.save(os.path.join(a.out, '%s-%s.png' % (eng, ad)))
            vh = g.get('vh')
            ic = not ad.startswith(('01-', '12-', '13-', '14-', '15-'))
            vhs = '-' if not vh else ('%d px%s' % (vh['h'], ' ✗' if (ic and vh['gorunur']) else ''))
            if ic and vh and vh['gorunur']:
                sorun += 1
            uz = ', '.join('%s %d' % (b['id'], b['h']) for b in g.get('bolumler', []) if b['h'] > 844) or '—'
            hata = g.get('hata') or ('; '.join(g['hatalar'])[:120] if g['hatalar'] else '')
            if hata:
                sorun += 1
            rap.append('| %s | %s | %s | %s | %s |' % (ad, vhs, g.get('sayfa', '-'), uz, hata))
        rap.append('')
    rap.append('Sorun: %d (iç sayfada görünen #vh ya da sayfa hatası). Şeritler: %s' % (sorun, a.out))
    open(os.path.join(a.out, 'rapor.md'), 'w', encoding='utf-8').write('\n'.join(rap) + '\n')
    print('\n'.join(rap))
    return 1 if sorun else 0


URUN_ADI = {'regenflex-kit': ('Regenflex Kit', 'ortopedi-fiziksel-tip')}


def urun_yerleri(a, tmp, srv):
    """Bir ürünün sitede göründüğü 9 yer: ana sayfa kit kaydırıcısı, mega menü, Ürünler kartı, klinik alan kartı,
    ürün sayfası, arama, Pro liste, Pro ürün penceresi, Pro katalog. 1440 ve 390 px; çıktı: <out>/yerler/."""
    from PIL import Image, ImageDraw
    ad, alan = URUN_ADI.get(a.urun_yerleri, (a.urun_yerleri, 'ortopedi-fiziksel-tip'))
    out = os.path.join(a.out, 'yerler'); os.makedirs(out, exist_ok=True)
    cfg = dict(base='http://127.0.0.1:%d/' % a.port, slug=a.urun_yerleri, ad=ad, alan=alan, widths=[1440, 390], out=out, res=os.path.join(tmp, 'yer.json'))
    open(os.path.join(tmp, 'yer.json.cfg'), 'w').write(json.dumps(cfg)); open(os.path.join(tmp, 'yer.js'), 'w').write(JS_YER)
    try:
        subprocess.run(['node', os.path.join(tmp, 'yer.js'), os.path.join(tmp, 'yer.json.cfg')], check=True, cwd=tmp,
                       env=dict(os.environ, NODE_PATH=subprocess.run(['npm', 'root', '-g'], capture_output=True, text=True).stdout.strip()))
    finally:
        if srv:
            srv.terminate()
    res = json.load(open(cfg['res']))
    rap = ['# %s: göründüğü yerler — %s' % (ad, time.strftime('%d.%m.%Y %H:%M')), '', '| Yer | Genişlik | Görsel(ler) |', '|---|---|---|']
    for r in res:
        rap.append('| %s | %d | %s |' % (r['ad'], r['w'], '; '.join(r['gorseller']) or r.get('not', '—')))
    open(os.path.join(out, 'rapor.md'), 'w', encoding='utf-8').write('\n'.join(rap) + '\n')
    print('\n'.join(rap))
    return 0


if __name__ == '__main__':
    sys.exit(main())
