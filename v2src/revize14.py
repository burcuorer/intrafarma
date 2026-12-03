import re, json
# Revize 14 (04.12.2026): Veteriner Hekimlik ayrı (9.) klinik alan — docs/revize-14-veteriner.md
# Sıra: 01–07 aynı, 08 Veteriner Hekimlik, 09 Diğer. Adresler aynı; yeni adres ?alan=veteriner-hekimlik.
# "Diğer" 7 → 8'e kaydığı için sıra numarasıyla tutulan eşleştirmeler (grup varsayılanları, ürün alanları) taşınır.
# Diğer dillerde 8. sıraya TR adı yer tutucu (çeviri tema onayından sonra). transform.py'de revize13'ten sonra.

VET = 7          # yeni alanın sırası
OLD_DIGER = 7    # Diğer'in eski sırası


def _r14(old, new, h, count=1):
    n = h.count(old)
    if n != count:
        raise SystemExit('REVİZE 14 EŞLEŞMEDİ (%d): %s' % (n, old[:100]))
    return h.replace(old, new)


_DIGER2 = {  # Diğer alt başlığı: veteriner çıktı (yalnız kelime silme; yeni çeviri yok)
    'tr': 'Kardiyoloji, İç Hastalıkları, Kulak Burun Boğaz, Yara Bakımı',
    'en': 'Cardiology, Internal Medicine, ENT, Wound Care',
    'es': 'Cardiología, Medicina Interna, Otorrinolaringología, Cuidado de Heridas',
    'fr': 'Cardiologie, Médecine Interne, ORL, Soin des Plaies',
    'ar': 'أمراض القلب، الطب الباطني، الأنف والأذن والحنجرة، العناية بالجروح',
    'it': 'Cardiologia, Medicina Interna, Otorinolaringoiatria, Cura delle Ferite',
    'ru': 'Кардиология, терапия, оториноларингология, лечение ран',
}
_PAW = ('<circle cx="6" cy="10" r="1.8"/><circle cx="10" cy="6" r="1.8"/><circle cx="14" cy="6" r="1.8"/><circle cx="18" cy="10" r="1.8"/>'
        '<path d="M12 11c-3 0-5.5 3.4-5.5 6a2.5 2.5 0 0 0 3.6 2.2c1.2-.5 2.6-.5 3.8 0a2.5 2.5 0 0 0 3.6-2.2c0-2.6-2.5-6-5.5-6z"/>')

_R14_CSS = r'''
/* ===================== Revize 14: 9 klinik alan ===================== */
/* uzmanlik.html ızgarası: masaüstünde 3 × 3, kartlar Revize 11 boyutunda kalır */
@media (min-width:901px){html body .uz-g{grid-template-columns:repeat(3,minmax(0,1fr))!important;max-width:960px;margin-inline:auto}}
'''


def _shift(lst):
    return [x + 1 if x >= OLD_DIGER else x for x in lst]


def revize14(h):
    # alan adları (CA) ve alt başlıklar (CA2): 8. sıraya Veteriner (diğer dillerde TR yer tutucu)
    m = re.search(r'const CA=(\{.*?\});\nconst CA2=(\{.*?\});\n', h, re.S)
    if not m:
        raise SystemExit('REVİZE 14: CA/CA2')
    CA, CA2 = json.loads(m.group(1)), json.loads(m.group(2))
    for l in CA:
        if len(CA[l]) != 8 or len(CA2[l]) != 8:
            raise SystemExit('REVİZE 14: %s alan sayısı 8 değil' % l)
        CA[l].insert(VET, 'Veteriner Hekimlik')
        CA2[l].insert(VET, 'Köpek, Kedi ve At Ortopedisi')
        CA2[l][8] = _DIGER2[l]
    js = lambda v: json.dumps(v, ensure_ascii=False)
    h = h[:m.start()] + 'const CA=%s;\nconst CA2=%s;\n' % (js(CA), js(CA2)) + h[m.end():]
    # grup varsayılan alanları: Diğer 7 → 8
    m = re.search(r'const AXCA=(\[\[.*?\]\]),AXC=', h)
    AXCA = [_shift(x) for x in json.loads(m.group(1))]
    h = h[:m.start(1)] + js(AXCA) + h[m.end(1):]
    # ürüne özel alanlar: Diğer 7 → 8 (Collygen Membran vb.)
    m = re.search(r'const PRODS=(\[.*?\])\.map\(', h, re.S)
    rows = json.loads(m.group(1))
    for r in rows:
        if 'ca' in r:
            r['ca'] = _shift(r['ca'])
    h = h[:m.start(1)] + js(rows) + h[m.end(1):]
    # adres anahtarları, kart/banner anahtarları, ikonlar
    h = _r14("'gogus-hastaliklari', 'oftalmoloji', 'diger'];",
             "'gogus-hastaliklari', 'oftalmoloji', 'veteriner-hekimlik', 'diger'];", h)
    h = _r14("const UA_IMG=['ortopedi','noroloji','uroloji','kadin-sagligi','estetik','gogus','oftalmoloji','diger'];",
             "const UA_IMG=['ortopedi','noroloji','uroloji','kadin-sagligi','estetik','gogus','oftalmoloji','veteriner','diger'];", h)
    h = _r14("'brans/oftalmoloji-banner.webp','brans/diger-banner.webp']", "'brans/oftalmoloji-banner.webp','brans/veteriner-banner.webp','brans/diger-banner.webp']", h)
    m = re.search(r"const UA_IC=\[(.*?)\];\n", h, re.S)
    ic = re.findall(r"'([^']*)'", m.group(1))
    if len(ic) != 8:
        raise SystemExit('REVİZE 14: UA_IC sayısı %d' % len(ic))
    ic.insert(VET, _PAW)
    h = h[:m.start()] + "const UA_IC=[" + ','.join("'" + x + "'" for x in ic) + "];\n" + h[m.end():]
    # yeni alanda da "eşleştirme firma onayıyla kesinleşecek" notu
    h = _r14("{const NOTE=[5,6],", "{const NOTE=[5,6,7],", h)
    # banner odağı
    h = _r14("'diger-banner':'74% 62%'}", "'diger-banner':'74% 62%','veteriner-banner':'72% 45%'}", h)
    if h.count('</style>') != 1:
        raise SystemExit('REVİZE 14: stil bloğu sayısı')
    return h.replace('</style>', _R14_CSS + '</style>')
