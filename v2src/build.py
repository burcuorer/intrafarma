#!/usr/bin/env python3
"""app.html'den depo köküne (sabit adres) sayfaları ve ortak dosyaları üretir. Kullanım: python3 build.py"""
V73_71 = ['arthroplus-kit', 'arthrys-2-mg', 'arthrys-5-mg', 'arthrys-regain', 'atrofit', 'chronohyal-time', 'chronohyal-volume', 'collpeak', 'collygen-membran', 'easy-prp', 'inartro', 'intra-type-ii', 'lipocell-mini-svf', 'milliexo', 'nuvohla', 'nuvohla-lift', 'osblass', 'plusflex-kit', 'regenflex-bio-plus', 'regenflex-kit', 'regenflex-starter', 'regenflex-t-m', 'sw-abmc-bmac', 'synchro-forte']  # Revize 71 madde 4
import io, os, re, sys, shutil, hashlib, glob
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..')
NM = '/tmp/claude-0/-home-claude/06ad3418-85a2-578d-a5ea-e5e40f6a3e32/scratchpad/i18n/fonts/node_modules'
BASE = ''
# GitHub önizlemesinde ürün görselleri canlı sitedeki dosyalardan gelir (WordPress'te panelden yönetilir)
import json as _json
_IMG0 = {k: 'https://www.intrafarma.com.tr' + v for k, v in _json.load(io.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'wp_urun_gorselleri.json'), encoding='utf-8')).items()}
# Drive'daki stüdyo fotoğraflarından kırpılan ürün görselleri (media/urun/<adres>.webp) eskilerinin yerine geçer
_UDIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'media', 'urun')
if os.path.isdir(_UDIR):
    for _f in sorted(os.listdir(_UDIR)):
        if _f.endswith('.webp'): _IMG0[_f[:-5]] = 'media/urun/' + _f
# Revize 57: yalnızca 3D render'ı olan ürünler (ör. Easy PRP, PEXT) de görselli sayılır; ana adres yoksa 3D görsel kullanılır
_U3D = os.path.join(_UDIR, '3d')
if os.path.isdir(_U3D):
    for _f in sorted(os.listdir(_U3D)):
        if _f.endswith('.webp') and _f[:-5] not in _IMG0: _IMG0[_f[:-5]] = 'media/urun/3d/' + _f + '?v=68'
# Revize 67 madde 3: SW-ABMC (BMAC) görseli 3B klasöründen (sw-abmc-bmac.webp); eski uzak sw-900x600.jpg kullanılmaz
for _k in [k for k, v in _IMG0.items() if 'sw-900x600' in v]: del _IMG0[_k]
if os.path.isfile(os.path.join(_U3D, 'sw-abmc-bmac.webp')):
    _IMG0['sw-abmc'] = _IMG0['sw-abmc-bmac'] = 'media/urun/3d/sw-abmc-bmac.webp?v=68'
# Revize 68 madde 1: Imag ürün görseli 3B klasöründen (Private Label görseli ayrı, değişmez)
if os.path.isfile(os.path.join(_U3D, 'imag.webp')):
    _IMG0['imag'] = 'media/urun/3d/imag.webp?v=70'  # Revize 70: imag yenilendi
# Revize 70 madde 2: Mezenkimal Kök Hücre görseli 3B klasöründen (temsili); eski sitedeki MKH- fotoğrafı kullanılmaz
for _k in [k for k, v in _IMG0.items() if '/MKH-' in v]: del _IMG0[_k]
if os.path.isfile(os.path.join(_U3D, 'mezenkimal-kok-hucre.webp')):
    _IMG0['mezenkimal-kok-hucre'] = 'media/urun/3d/mezenkimal-kok-hucre.webp?v=70'
# Revize 71 madde 4: kenarı temizlenen 3B görseller ?v=73
for _k, _v in list(_IMG0.items()):
    if _v.startswith('media/urun/3d/') and _v.split('/')[-1].split('.webp')[0] in V73_71:
        _IMG0[_k] = _v.split('?')[0] + '?v=73'
# Revize 79 madde 1: Hipsafe görseli 3B klasöründen (açık hâli ana görsel); eski site bağlantısı kaldırıldı
if os.path.isfile(os.path.join(_U3D, 'hipsafe.webp')):
    _IMG0['hip-safe'] = _IMG0['hipsafe'] = 'media/urun/3d/hipsafe.webp?v=79'
# Revize 83 madde 1: dört eksozom ürününün orijinal görseli (firmanın fotoğrafı) ?v=83
for _s in ('vivexo-5-milyar-5-ml', 'vivexo-5-milyar-2-ml', 'exonish-20-milyar-5-ml', 'exonish-nazal-5-milyar-5-ml'):
    if os.path.isfile(os.path.join(_U3D, _s + '.webp')):
        _IMG0[_s] = 'media/urun/3d/' + _s + '.webp?v=83'
# Revize 84 madde 1: yenilenen 3B görseller (gri perde kalktı, tek tip gölge) ?v=84
_R84 = os.environ.get('R84', '123456')
_V84 = ["arthroplus-kit", "arthrys-2-mg", "arthrys-5-mg", "arthrys-regain", "atrofit", "chronohyal-time", "chronohyal-volume", "collpeak", "collygen-membran", "easy-prp", "exonish-20-milyar-5-ml", "exonish-nazal-5-milyar-5-ml", "hipsafe-kapali", "hipsafe", "imag", "inartro", "intra-type-ii", "lipocell-mini-svf", "mezenkimal-kok-hucre", "milliexo", "nemact", "nuvohla-lift", "nuvohla", "osblass", "pext-kutu", "pext", "plusflex-kit", "regenflex-bio-plus", "regenflex-kit", "regenflex-starter", "regenflex-t-m", "sw-abmc-bmac", "synchro-forte", "vivexo-5-milyar-2-ml", "vivexo-5-milyar-5-ml", "wellisair"]
if '1' in _R84:
    for _k, _v in list(_IMG0.items()):
        if _v.startswith('media/urun/3d/') and '/on/' not in _v and _v.split('/')[-1].split('.webp')[0] in _V84:
            _IMG0[_k] = _v.split('?')[0] + '?v=84'
# Revize 84 madde 6: 3B görseli olan üründe eski kesim (media/urun/<ad>.webp) hiç istenmez; doğrudan 3d/ görseli yazılır (eski dosyalar silinmez)
if '6' in _R84:
    for _k, _v in list(_IMG0.items()):
        _m = re.match(r'^media/urun/([^/?]+)\.webp$', _v)
        if _m and os.path.isfile(os.path.join(_U3D, _m.group(1) + '.webp')):
            _b = _m.group(1)
            _IMG0[_k] = 'media/urun/3d/' + _b + '.webp' + ('?v=84' if _b in _V84 else '?v=73' if _b in V73_71 else '?v=68')
# Revize 86 madde 1: Intra Type II ana görseli yenilendi ?v=86
for _k, _v in list(_IMG0.items()):
    if _v.split('?')[0] == 'media/urun/3d/intra-type-ii.webp':
        _IMG0[_k] = 'media/urun/3d/intra-type-ii.webp?v=86'
# Revize 90: doğru renklerle yenilenen ürün görselleri ?v=90
_V90 = ["arthroplus-kit", "arthrys-2-mg", "arthrys-5-mg", "arthrys-regain", "atrofit", "collpeak", "collygen-membran", "easy-prp", "inartro", "intra-type-ii", "lipocell-mini-svf", "milliexo", "nemact", "osblass", "plusflex-kit", "regenflex-bio-plus", "regenflex-kit", "regenflex-starter", "regenflex-t-m", "sw-abmc-bmac", "synchro-forte", "exonish-20-milyar-5-ml", "exonish-nazal-5-milyar-5-ml", "imag", "mezenkimal-kok-hucre", "pext", "vivexo-5-milyar-2-ml", "vivexo-5-milyar-5-ml"]
for _k, _v in list(_IMG0.items()):
    if _v.startswith('media/urun/3d/') and '/on/' not in _v and _v.split('/')[-1].split('.webp')[0] in _V90:
        _IMG0[_k] = _v.split('?')[0] + '?v=90'
IFIMG = _json.dumps(_IMG0, ensure_ascii=False)
s = io.open(os.path.join(HERE, 'app.html'), encoding='utf-8').read()

PAGES = [  # dosya, sayfa kimliği, ilk başlık (dil seçilince JS günceller)
 ('index.html', 'home', 'Intrafarma'),
 ('uzmanlik.html', 'uzmanlik', 'Klinik Alanlar · Intrafarma'),
 ('urunler.html', 'urunler', 'Ürünler · Intrafarma'),
 ('uretim.html', 'uretim', 'Markanıza Özel Üretim · Intrafarma'),
 ('bilim.html', 'bilim', 'Bilimsel platform · Intrafarma'),
 ('guncel.html', 'guncel', 'Medya Merkezi · Intrafarma'),
 ('iletisim.html', 'iletisim', 'İletişim · Intrafarma'),
 ('hakkimizda.html', 'hakkimizda', 'Hakkımızda · Intrafarma'),
 ('kvkk.html', 'kvkk', 'KVKK aydınlatma metni ve çerez politikası · Intrafarma'),
]
def need(c, m):
    if not c: sys.exit('DERLEME HATASI: ' + m)

A = os.path.join(OUT, 'assets')
os.makedirs(os.path.join(A, 'fonts'), exist_ok=True)
os.makedirs(os.path.join(A, 'vendor', 'addons', 'environments'), exist_ok=True)
def W(rel, txt):
    p = os.path.join(A, rel); io.open(p, 'w', encoding='utf-8', newline='\n').write(txt)
    return hashlib.sha1(txt.encode()).hexdigest()[:8]

styles = re.findall(r'<style>(.*?)</style>', s, re.S); need(len(styles) == 1, 'stil sayısı %d' % len(styles))
h_css = W('app.css', styles[0])
sc = list(re.finditer(r'<script([^>]*)>(.*?)</script>', s, re.S)); need(len(sc) == 4, 'betik sayısı %d' % len(sc))
c1, c2, imap, mod = sc
need(c1.group(1) == '' and c2.group(1) == '' and 'importmap' in imap.group(1) and 'cellMod' in mod.group(1), 'betik sırası')
h_1 = W('app1.js', c1.group(2)); h_2 = W('app2.js', c2.group(2)); h_m = W('cell.js', mod.group(2))
need("'three'" in mod.group(2), 'modül three içe aktarımı')

head = s[:s.index('<body>')]
head = re.sub(r'<style>.*?</style>', '', head, flags=re.S)
need('<title>' in head or True, '')
head = re.sub(r'<title>.*?</title>', '', head, flags=re.S)
head = head.replace('<link rel="stylesheet" href="assets/fonts.css">', '')
need('fonts.googleapis' not in head, 'google fonts kaldı')
b0 = s.index('<body>') + len('<body>')
body = s[b0:c1.start()]
need('{{BASE}}media/' in body, 'medya yer tutucusu')
body = body.replace('{{BASE}}', BASE)
need('{{' not in body, 'çözülmemiş yer tutucu')
imap_txt = imap.group(0)
cellmod = '<script type="text/x-cell-module" id="cellMod" data-src="assets/cell.js?v=%s"></script>' % h_m

# fontlar yerel
if os.path.isdir(NM):
    FONTS = {'ibm-plex-mono': [400, 500], 'ibm-plex-sans': [400, 500, 600], 'ibm-plex-sans-arabic': [400, 500, 600, 700], 'schibsted-grotesk': [500, 600, 700, 800], 'poppins': [400, 500, 600, 700]}
    fcss = []
    for pkg, ws in FONTS.items():
        for w in ws:
            p = '%s/@fontsource/%s/%d.css' % (NM, pkg, w); need(os.path.exists(p), 'font ' + p)
            t = io.open(p, encoding='utf-8').read()
            t = re.sub(r",\s*url\(\./files/[^)]+\.woff\) format\('woff'\)", '', t)
            for f in set(re.findall(r'url\(\./files/([^)]+\.woff2)\)', t)):
                shutil.copy('%s/@fontsource/%s/files/%s' % (NM, pkg, f), os.path.join(A, 'fonts', f))
            fcss.append(t.replace('url(./files/', 'url(fonts/'))
    h_f = W('fonts.css', re.sub(r'/\*.*?\*/\s*', '', '\n'.join(fcss), flags=re.S))
    # three.js yerel
    shutil.copy(NM + '/three/build/three.module.js', os.path.join(A, 'vendor', 'three.module.js'))
    shutil.copy(NM + '/three/examples/jsm/environments/RoomEnvironment.js', os.path.join(A, 'vendor', 'addons', 'environments', 'RoomEnvironment.js'))
    shutil.copy(NM + '/three/LICENSE', os.path.join(A, 'vendor', 'THREE-LICENSE.txt'))
else:
    # Tracked fonts and vendor files make a clean checkout buildable offline.
    for rel in ('fonts.css', 'vendor/three.module.js', 'vendor/addons/environments/RoomEnvironment.js'):
        need(os.path.isfile(os.path.join(A, rel)), 'eksik yerel dosya: ' + rel)
    h_f = hashlib.sha1(open(os.path.join(A, 'fonts.css'), 'rb').read()).hexdigest()[:8]

# Revize 80 madde 5: o sayfada görünmeyen görünümlerdeki (ve başka sayfalarda ana sayfa bölümündeki) görseller
# ilk yüklemede istenmez: src/srcset/poster -> data-k80s/data-k80ss/data-k80p. Görünür olunca app JS geri yazar.
K80_ON = {'home': ('vHome',), 'uzmanlik': ('vUzmanlik', 'vAlan'), 'urunler': ('vUrunler',), 'uretim': ('vUretim',),
          'bilim': ('vBilim',), 'guncel': ('vGuncel',), 'iletisim': ('vIletisim',), 'hakkimizda': ('vHakkimizda',), 'kvkk': ('vYasal',)}
def _k80_tag(m):
    t = m.group(0)
    if 'data-k80keep' in t:
        return t
    t = re.sub(r'\s(src|srcset|poster)="', lambda x: ' data-k80%s="' % {'src': 's', 'srcset': 'ss', 'poster': 'p'}[x.group(1)], t)
    return t.replace(' fetchpriority="high"', '')
def k80_body(b, pid):
    on = K80_ON[pid]
    marks = [(m.start(), m.group(1)) for m in re.finditer(r'<div (?:class="view" )?id="(v[A-Z][a-zA-Z]+)"', b)]
    need(marks and marks[0][1] == 'vHome' and len(marks) >= 10, 'görünüm sınırları')
    end = b.index('<footer class="site-foot"')
    out, last = [], 0
    for i, (a, vid) in enumerate(marks):
        z = marks[i + 1][0] if i + 1 < len(marks) else end
        out.append(b[last:a])
        seg = b[a:z]
        if vid not in on:
            seg = re.sub(r'<(?:img|source|video)\b[^>]*>', _k80_tag, seg)
        out.append(seg)
        last = z
    out.append(b[last:])
    r = ''.join(out)
    need(len(r) >= len(b), 'k80 gövde')
    return r

# Revize 80 madde 6: sayfa açıklaması + paylaşım etiketleri (metin sayfanın kendi girişinden; 155 karakter sınırı).
# Ürün sayfasında başlık etiketleri çalışma anında ürün adıyla güncellenir (k80Meta). noindex prototipte kalır.
K80_URL = 'https://burcuorer.github.io/intrafarma/'
K80_META = {
 'home': ('Intrafarma', 'Uluslararası iş birliklerimizi bilimsel uzmanlığımızla buluşturuyor; bilgiyi sağlık profesyonelleriyle paylaşarak rejeneratif tıbbın gelişimini destekliyoruz.'),
 'uzmanlik': ('Klinik Alanlar · Intrafarma', 'Ortopediden oftalmolojiye, klinik alanınıza göre seçilmiş ürünler ve teknik belgeler. Alanınızı seçin.'),
 'urunler': ('Ürünler · Intrafarma', 'Kök hücre ve eksozom ürünlerinden hyaluronik asitlere, PRP kitlerinden takviye edici gıdalara sekiz grupta düzenlenmiş ürün portföyü. Grup ya da klinik alan seçerek ilgilendiğiniz ürünlere hızla ulaşabilirsiniz.'),
 'uretim': ('Markanıza Özel Üretim · Intrafarma', 'Oral takviye gıdalarda formül geliştirmeden ambalaj tasarımına kadar tüm süreci üstleniyor, markanıza özel ürünler üretiyoruz. Ruhsat dosyası, etiket ve tedarik planlaması tek ekipte.'),
 'bilim': ('Bilimsel Platform · Intrafarma', "Avrupa'daki üretim ortaklarımızın temiz odalarında hazırlanan her ürün, belgeleri ve izlenebilirliğiyle birlikte hekime ulaşır."),
 'guncel': ('Medya Merkezi · Intrafarma', 'Katıldığımız kongre ve fuarlar, düzenlediğimiz toplantılar ve duyurular.'),
 'iletisim': ('İletişim · Intrafarma', 'Ürünlerimiz, özel marka üretimi ya da iş birliği fırsatları hakkında sorularınız için bize ulaşın. Ekibimiz en kısa sürede size geri dönüş yapar.'),
 'hakkimizda': ('Hakkımızda · Intrafarma', 'Kas-iskelet sisteminden üreme sağlığına, göğüs hastalıklarından oftalmolojiye kadar geniş bir uzmanlık yelpazesinde bilimsel yenilikleri klinik uygulamalarla buluşturuyoruz.'),
 'kvkk': ('KVKK Aydınlatma Metni · Intrafarma', 'www.intrafarma.com.tr internet sitesinde kişisel verilerinizin nasıl işlendiği ve hangi çerezlerin kullanıldığı.'),
}
def k80_kisa(t, n=155):
    if len(t) <= n:
        return t
    c = t.split('. ')[0].rstrip('.') + '.'
    if len(c) <= n:
        return c
    c = t[:n - 1]
    return c[:c.rfind(' ')].rstrip(',;:') + '…'
def k80_meta(pid, fn):
    import html as _h
    t, d = K80_META[pid]
    d = k80_kisa(d)
    need(len(d) <= 155, 'açıklama uzun: ' + pid)
    u = K80_URL + ('' if fn == 'index.html' else fn)
    e = lambda x: _h.escape(x, quote=True)
    return ('<meta name="description" content="%s">\n<meta property="og:type" content="website">\n<meta property="og:site_name" content="Intrafarma">\n'
            '<meta property="og:locale" content="tr_TR">\n<meta property="og:title" content="%s">\n<meta property="og:description" content="%s">\n'
            '<meta property="og:url" content="%s">\n<meta property="og:image" content="%smedia/gorsel/paylasim.jpg">\n'
            '<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n<meta name="twitter:card" content="summary_large_image">\n'
            '<meta name="twitter:title" content="%s">\n<meta name="twitter:description" content="%s">\n<meta name="twitter:image" content="%smedia/gorsel/paylasim.jpg">\n'
            ) % (e(d), e(t), e(d), e(u), K80_URL, e(t), e(d), K80_URL)
need(os.path.isfile(os.path.join(os.path.dirname(HERE), 'media', 'gorsel', 'paylasim.jpg')), 'paylaşım görseli')

for fn, pid, title in PAGES:
    h = re.sub(r'<html lang="tr"[^>]*>', '<html lang="tr" data-page="%s">' % pid, head, count=1)
    need('data-page="%s"' % pid in h, 'html etiketi')
    h = h.replace('</head>', '<title>%s</title>\n<link rel="preload" href="assets/fonts/poppins-latin-700-normal.woff2" as="font" type="font/woff2" crossorigin>\n<link rel="preload" href="assets/fonts/poppins-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>\n<link rel="stylesheet" href="assets/fonts.css?v=%s">\n<link rel="stylesheet" href="assets/app.css?v=%s">\n<script>window.IF_BASE=%r;window.IF_IMG=__IFIMG__;window.IF_CK={ga:\"\",ads:\"\",live:[\"intrafarma.com.tr\",\"www.intrafarma.com.tr\"],log:\"\",policy:\"kvkk.html#cerez\",simple:true};</script>\n</head>' % (title, h_f, h_css, BASE)).replace('__IFIMG__', IFIMG)
    h = h.replace('</head>', k80_meta(pid, fn) + '</head>', 1)
    if pid == 'home':  # Revize 64: yalnız ilk slaydın posteri öncelikli
        h = h.replace('</head>', '<link rel="preload" as="image" href="media/video/hero-firma-poster.webp" fetchpriority="high" media="(min-width:641px)">\n<link rel="preload" as="image" href="media/video/hero-firma-dikey-poster.webp" fetchpriority="high" media="(max-width:640px)">\n</head>', 1)
    if '</head>' not in head:
        sys.exit('head kapanışı yok')
    html = (h + '<body>' + k80_body(body, pid) +
            '<script src="assets/app1.js?v=%s"></script>\n<script src="assets/app2.js?v=%s"></script>\n' % (h_1, h_2) +
            imap_txt + '\n' + cellmod + '\n</body></html>\n')
    io.open(os.path.join(OUT, fn), 'w', encoding='utf-8', newline='\n').write(html)
tot = sum(os.path.getsize(os.path.join(d, f)) for d, _, fs in os.walk(A) for f in fs)
print('v2 hazır: %d sayfa, %.1f MB, sayfa başına %.0f KB işaretleme' % (len(PAGES), tot / 1e6, len(body) / 1e3))

# eski /v2/ adresi sabit adrese yönlenir
os.makedirs(os.path.join(OUT, 'v2'), exist_ok=True)
for fn, _, _ in PAGES:
    io.open(os.path.join(OUT, 'v2', fn), 'w', encoding='utf-8').write('<!doctype html><meta charset="utf-8"><meta name="robots" content="noindex"><title>Intrafarma</title><script>location.replace("../%s"+location.search+location.hash)</script><a href="../%s">Intrafarma</a>\n' % (fn, fn))
