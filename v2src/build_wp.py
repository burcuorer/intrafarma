#!/usr/bin/env python3
"""app.html'den WordPress teması (intrafarma-2026) üretir. Kullanım: python3 build_wp.py SURUM CIKTI_KLASORU"""
import io, os, re, sys, shutil, hashlib, json
HERE = os.path.dirname(os.path.abspath(__file__))
VER = sys.argv[1] if len(sys.argv) > 1 else '0.2.0'
DEST = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, 'dist')
SLUG = 'intrafarma-2026'
OUT = os.path.join(DEST, SLUG)
ROOT = os.path.dirname(HERE)
ASSETS = os.path.join(ROOT, 'assets')   # fontlar ve three.js: GitHub sürümüyle aynı dosyalar
PAGES = ['home', 'uzmanlik', 'urunler', 'uretim', 'bilim', 'guncel', 'iletisim', 'hakkimizda', 'kvkk']
TITLES = {'uzmanlik': 'Uzmanlık', 'urunler': 'Ürünler', 'uretim': 'Üretim ve özel marka', 'bilim': 'Bilim', 'guncel': 'Güncel', 'iletisim': 'İletişim', 'hakkimizda': 'Hakkımızda', 'kvkk': 'KVKK aydınlatma metni'}
def need(c, m):
    if not c: sys.exit('TEMA HATASI: ' + m)
s = io.open(os.path.join(HERE, 'app.html'), encoding='utf-8').read()
if os.path.isdir(OUT): shutil.rmtree(OUT)
for d in ['assets/fonts', 'assets/vendor/addons/environments', 'parts']: os.makedirs(os.path.join(OUT, d))
def W(rel, txt):
    io.open(os.path.join(OUT, rel), 'w', encoding='utf-8', newline='\n').write(txt)

styles = re.findall(r'<style>(.*?)</style>', s, re.S); need(len(styles) == 1, 'stil')
W('assets/app.css', styles[0])
sc = list(re.finditer(r'<script([^>]*)>(.*?)</script>', s, re.S)); need(len(sc) == 4, 'betik')
c1, c2, imap, mod = sc
W('assets/app1.js', c1.group(2)); W('assets/app2.js', c2.group(2)); W('assets/cell.js', mod.group(2))
body = s[s.index('<body>') + 6:c1.start()]
body = body.replace('{{BASE}}', '{{THEME}}/')
n = 0
def link(m):
    global n; n += 1
    page = 'home' if m.group(1) == 'index' else m.group(1)
    need(page in PAGES, 'bilinmeyen sayfa ' + page)
    return 'href="{{U:%s}}%s"' % (page, m.group(2) or '')
body = re.sub(r'href="([a-z]+)\.html(#[\w-]+)?"', link, body)
need('.html"' not in body and '.html#' not in body, '.html bağlantısı kaldı')
# KVKK metni: WordPress'te 'kvkk' sayfasının içeriğinden gelir; varsayılanı parts/kvkk.html
_ys = re.search(r'<!--YS-->(.*?)<!--/YS-->', body, re.S); need(_ys, 'KVKK işaretleri')
W('parts/kvkk.html', re.sub(r'>\s+<', '><', _ys.group(1).strip()))
body = body[:_ys.start()] + '{{KVKK}}' + body[_ys.end():]
need('<?' not in body, 'gövdede <?')
W('parts/body.html', body)
fav = re.search(r'<link rel="icon" type="image/png" href="(data:image/png;base64,[^"]+)">', s); need(fav, 'favicon')

# fontlar: 7 dilde gerekmeyen alt kümeler (Yunanca, Vietnamca) pakete girmez; hepsi font-display: swap
shutil.rmtree(os.path.join(OUT, 'assets/fonts')); os.makedirs(os.path.join(OUT, 'assets/fonts'))
_fc = io.open(os.path.join(ASSETS, 'fonts.css'), encoding='utf-8').read()
_ff = [b for b in re.findall(r'@font-face\s*\{.*?\}', _fc, re.S) if not re.search(r'-(greek|vietnamese)-', b) and not re.search(r'IBM Plex Mono|Schibsted', b)]   # sitede kullanılan yazı tipleri: Poppins (yedek IBM Plex Sans, Arapça IBM Plex Sans Arabic)
need(all('font-display: swap' in b for b in _ff), 'font-display')
for b in _ff:
    _f = re.search(r'url\(fonts/([\w.-]+)\)', b).group(1); shutil.copy(os.path.join(ASSETS, 'fonts', _f), os.path.join(OUT, 'assets/fonts', _f))
W('assets/fonts.css', '\n'.join(re.sub(r'\s*\n\s*', '', b) for b in _ff) + '\n')
shutil.copytree(os.path.join(ASSETS, 'img'), os.path.join(OUT, 'assets/img'))   # sitede kullanılan küçük görseller (hekim, Bilimsel Platform kartları)
shutil.rmtree(os.path.join(OUT, 'assets/vendor')); shutil.copytree(os.path.join(ASSETS, 'vendor'), os.path.join(OUT, 'assets/vendor'))
# medya (0.7.0): ürün görselleri ve 3D dosyaları dahil; "-orijinal" kaynak klasörleri, eski logo arşivi ve sitede hiç geçmeyen büyük dosyalar girmez
_ref = s + io.open(os.path.join(HERE, 'cms_defaults.json'), encoding='utf-8').read()
_DYN = ('brans', 'genis', 'urun', 'alan')        # adı betikte parçalardan kurulan klasörler: hepsi alınır
def _skip(d, fs):
    rel = os.path.relpath(d, os.path.join(ROOT, 'media')).replace(os.sep, '/')
    out = []
    for f in fs:
        fp = os.path.join(d, f)
        if os.path.isdir(fp):
            if f in ('urun-orijinal', 'banner-orijinal', '_arsiv'): out.append(f)
            continue
        stem = os.path.splitext(f)[0]
        if os.path.getsize(fp) > 150e3 and rel.split('/')[0] not in _DYN and not re.search(r'[/\'"]' + re.escape(stem) + r'[.\'"]', _ref): out.append(f)
    return out
MEDIA_OUT = os.path.join(DEST, 'intrafarma-medya', 'media')
if os.path.isdir(os.path.dirname(MEDIA_OUT)): shutil.rmtree(os.path.dirname(MEDIA_OUT))
shutil.copytree(os.path.join(ROOT, 'media'), os.path.join(OUT, 'media'), ignore=_skip)
import base64
open(os.path.join(OUT, 'assets', 'favicon.png'), 'wb').write(base64.b64decode(fav.group(1).split(',', 1)[1]))

# PHP, şablonlar ve panel dosyaları v2src/wp/ altında elle yazılır; burada kopyalanır
SRC = os.path.join(HERE, 'wp')
for d, _, fs in os.walk(SRC):
    for f in fs:
        rel = os.path.relpath(os.path.join(d, f), SRC)
        os.makedirs(os.path.dirname(os.path.join(OUT, rel)) or OUT, exist_ok=True)
        txt = io.open(os.path.join(d, f), encoding='utf-8').read()
        W(rel, txt.replace('__VER__', VER))
for slug in [p for p in PAGES if p != 'home']:
    W('page-%s.php' % slug, "<?php if (!defined('ABSPATH')) { exit; } intrafarma_render('%s');\n" % slug)
W('front-page.php', "<?php if (!defined('ABSPATH')) { exit; } intrafarma_render(intrafarma_view() !== '' ? intrafarma_view() : 'home');\n")
# panelin varsayılan içeriği: derlenmiş siteden dump_cms.js ile çıkarılır
CD = os.path.join(HERE, 'cms_defaults.json')
need(os.path.exists(CD) and os.path.getmtime(CD) >= os.path.getmtime(os.path.join(HERE, 'app.html')), 'cms_defaults.json eski: önce dump_cms.js çalıştır')
os.makedirs(os.path.join(OUT, 'data'), exist_ok=True)
_d = json.load(io.open(CD, encoding='utf-8'))
# 0.7.0: ürün görselleri ve 3D dosyaları pakette (sitedeki IF_IMG eşlemesiyle aynı); eski site bağlantısı girmez
# ürün görseli eşlemesi (sitedeki window.IF_IMG): yalnız paketteki yerel dosyalar; eski siteye bağlantı girmez
_ix = re.search(r'window\.IF_IMG=(\{.*?\});', io.open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()); need(_ix, 'IF_IMG')
_d['ifimg'] = {k: v for k, v in json.loads(_ix.group(1)).items() if v.startswith('media/')}
need(len(_d['ifimg']) > 25, 'IF_IMG yerel görsel sayısı')
# 0.7.1: ürünlerin hazır 3D görselleri ve modelleri (panel önizlemesi için; sitedeki listelerle aynı)
def _dizi(rx):
    m = re.search(rx, s); need(m, 'ürün listesi ' + rx[:20]); return set(re.findall(r'[\'"]([a-z0-9-]+)[\'"]', m.group(1)))
_K3, _ON, _GL, _IC = _dizi(r'const K3D=(\[.*?\])'), _dizi(r'const ON=(\[.*?\])'), _dizi(r',GLB=(\[.*?\])'), _dizi(r"p\.ic3d\?p\.ic3d:(\[.*?\])\.includes")
_d['gor'] = {}
for _s in _K3 | _ON | _GL:
    _g = {a: p % _s for a, p, L in (('img', 'media/urun/3d/%s.webp', _K3), ('on', 'media/urun/3d/on/%s.webp', _ON), ('ic', 'media/urun/3d/icerik/%s.webp', _IC), ('glb', 'media/urun/3d/glb/%s.glb', _GL)) if _s in L}
    if _s == 'hipsafe': _g['on'] = 'media/urun/3d/on/hipsafe.webp'
    for _p in _g.values(): need(os.path.isfile(os.path.join(ROOT, _p)), 'dosya yok ' + _p)
    _d['gor'][_s] = _g
# sayfa başlığı ve açıklaması: GitHub sürümünün sayfalarından
import html as _html
_meta = {}
for _pg in PAGES:
    _hs = io.open(os.path.join(ROOT, ('index' if _pg == 'home' else _pg) + '.html'), encoding='utf-8').read()
    _meta[_pg] = [_html.unescape(re.search(r'<meta property="og:title" content="([^"]*)"', _hs).group(1)), _html.unescape(re.search(r'<meta name="description" content="([^"]*)"', _hs).group(1))]
io.open(os.path.join(OUT, 'data', 'meta.json'), 'w', encoding='utf-8').write(json.dumps(_meta, ensure_ascii=False))
io.open(os.path.join(OUT, 'data', 'varsayilan.json'), 'w', encoding='utf-8').write(json.dumps(_d, ensure_ascii=False))
# bölüm medyası listesi: sayfa gövdesindeki her görsel ve video, sayfa ve bölüm adıyla
VIEWS = {'vHome': 'Ana sayfa', 'vHakkimizda': 'Kurumsal', 'vUzmanlik': 'Klinik alanlar', 'vAlan': 'Klinik alanlar', 'vUrunler': 'Ürünler', 'vUretim': 'Özel üretim',
         'vBilim': 'Bilim', 'vGuncel': 'Güncel', 'vIletisim': 'İletişim', 'vYasal': 'KVKK'}
SEC = {'hucre': 'Hücre bölümü', 'tanitim': 'Tanıtım filmi', 'bilim-uretim': 'Bilim ve üretim', 'kalite-belgeler': 'Kalite ve belgeler', 'vh': 'Açılış slaytları',
       'urunler': 'Ürünler bölümü', 'ozel-uretim': 'Özel üretim bölümü', 'uzmanlik': 'Klinik alanlar bölümü', 'biz': 'Biz kimiz', 'isbirligi': 'İş birliği', 'kalite': 'Kalite',
       'degerler': 'Değerlerimiz', 'vizyon': 'Vizyon ve misyon', 'is-ortaklari': 'İş ortakları', 'kurul': 'Danışma kurulu', 'bayilik': 'Bayilik', 'form': 'Form', 'sss-kurumsal': 'Soru-cevap', 'sss': 'Soru-cevap'}
_med = {}; _views = [(m.start(), m.group(1)) for m in re.finditer(r'id="(v[A-Z][a-zA-Z]+)"', body)]
_secs = sorted([(m.start(), m.group(1)) for m in re.finditer(r'<(?:section|header)\b[^>]*\bid="([\w-]+)"', body)] + [(m.start(), 'hucre') for m in re.finditer(r'<div\b[^>]*\bid="hucre"', body)])
for m in re.finditer(r'\{\{THEME\}\}/(media/[\w./-]+\.(webp|jpe?g|png|mp4|svg))', body):
    pth, ext = m.group(1), m.group(2)
    if pth.startswith('media/urun/'): continue
    v = [x for x in _views if x[0] < m.start()]; sc = [x for x in _secs if x[0] < m.start()]
    pg = VIEWS.get(v[-1][1], 'Genel') if v else 'Genel (menü, üst bölüm)'
    sid = sc[-1][1] if sc and (not v or sc[-1][0] > v[-1][0]) else ''
    b = SEC.get(sid, sid.replace('-', ' ').capitalize() if sid else 'Sayfa girişi')
    it = _med.setdefault(pth, {'p': pth, 't': 'video' if ext == 'mp4' else 'image', 's': pg, 'b': b, 'yer': []})
    if pg + ' · ' + b not in it['yer']: it['yer'].append(pg + ' · ' + b)
# betiklerin eklediği görseller (sayfa girişleri, menü kartları, klinik alan bannerları): inc/medya.js tarayıcıda değiştirir
_js = io.open(os.path.join(OUT, 'assets/app1.js'), encoding='utf-8').read() + io.open(os.path.join(OUT, 'assets/app2.js'), encoding='utf-8').read()
for _m in sorted(set(re.findall(r"['\"/(]((?:genis|gorsel|brans|video|ortaklar)/[\w.-]+\.(?:webp|jpe?g|png|mp4))", _js))):
    _p = 'media/' + _m
    if _p in _med or not os.path.exists(os.path.join(ROOT, _p)): continue
    _med[_p] = {'p': _p, 't': 'video' if _p.endswith('.mp4') else 'image', 's': 'Sayfa girişleri ve menü', 'b': 'Klinik alan bannerları' if '/brans/' in _p else ('Videolar' if '/video/' in _p else 'Sayfa girişi ve menü görselleri'), 'yer': ['Sayfa girişleri, mega menü kartları, klinik alan sayfaları']}
_order = list(VIEWS.values()) + ['Sayfa girişleri ve menü']
_ml = sorted(_med.values(), key=lambda x: (_order.index(x['s']) if x['s'] in _order else 99, x['b']))
io.open(os.path.join(OUT, 'data', 'medya.json'), 'w', encoding='utf-8').write(json.dumps(_ml, ensure_ascii=False))
need(len(_ml) > 20, 'medya listesi')
for f in ['functions.php', 'sayfa.php', 'index.php', 'style.css', 'inc/icerik.php', 'inc/cerez.php', 'inc/yonlendirme.php', 'inc/talep.php', 'inc/editor.php', 'inc/medya.php', 'inc/yazilar.php', 'inc/yazilar.js', 'data/medya.json', 'inc/admin.js', 'inc/admin.css', 'inc/listeler.php', 'inc/listeler.js']:
    need(os.path.exists(os.path.join(OUT, f)), 'eksik ' + f)
need(not re.search(r'intrafarma\.com\.tr/wp-content', open(os.path.join(OUT, 'parts/body.html'), encoding='utf-8').read() + open(os.path.join(OUT, 'data/varsayilan.json'), encoding='utf-8').read()), 'eski site bağlantısı')
# CSS/JS küçültme (yalnız boşluk ve sözdizimi; adlar korunur, betikler birbirinin adlarını kullanır). Adreslerde ?ver=SÜRÜM (functions.php)
ESB = os.environ.get('ESBUILD', 'esbuild')
for f, ld in (('assets/app.css', 'css'), ('assets/app1.js', 'js'), ('assets/app2.js', 'js'), ('assets/fonts.css', 'css')):
    fp = os.path.join(OUT, f); import subprocess
    r_ = subprocess.run([ESB, '--minify-whitespace', '--minify-syntax', '--loader=' + ld, '--charset=utf8', '--log-level=warning'] + (['--target=es2020'] if ld == 'js' else []), input=open(fp, 'rb').read(), capture_output=True)
    need(r_.returncode == 0 and len(r_.stdout) > 1000, 'küçültme ' + f + ' ' + r_.stderr.decode()[:300])
    open(fp, 'wb').write(r_.stdout)
tot = sum(os.path.getsize(os.path.join(d, f)) for d, _, fs in os.walk(OUT) for f in fs)
# 60 MB üstü: medya ayrı pakete (wp-content/uploads/intrafarma-medya/ altına açılır; tema güncellemesinde silinmez)
LIM = 60e6; split = tot > LIM
if split:
    os.makedirs(os.path.dirname(MEDIA_OUT)); shutil.move(os.path.join(OUT, 'media'), MEDIA_OUT)
    io.open(os.path.join(os.path.dirname(MEDIA_OUT), 'SURUM.txt'), 'w').write(VER + '\n')
    # stil dosyasındaki ../media/ yolları medya paketini göstersin (wp-content/themes/…/assets → wp-content/uploads/…)
    _cp = os.path.join(OUT, 'assets/app.css'); _ct = io.open(_cp, encoding='utf-8').read(); W('assets/app.css', _ct.replace('../media/', '../../../uploads/intrafarma-medya/media/'))
    mz = shutil.make_archive(os.path.join(DEST, 'intrafarma-medya-%s' % VER), 'zip', DEST, 'intrafarma-medya')
zp = shutil.make_archive(os.path.join(DEST, '%s-%s' % (SLUG, VER)), 'zip', DEST, SLUG)
print('tema %s hazır: %.1f MB açık, %d sayfa bağlantısı, %d medya, %s (%.1f MB)' % (VER, tot / 1e6, n, len(_ml), os.path.basename(zp), os.path.getsize(zp) / 1e6))
if split: print('medya ayrı: %s (%.1f MB)' % (os.path.basename(mz), os.path.getsize(mz) / 1e6))
