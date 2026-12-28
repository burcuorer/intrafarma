<?php
if (!defined('ABSPATH')) { exit; }
/* ===================== Listeler (0.7.0) =====================
 * Hekimler, etkinlikler, duyurular, videolar, soru-cevap, belgeler: eklenip çıkarılabilen, sıralanabilen kayıtlar.
 * Açılış slaytları ve klinik alanlar: sabit kayıtlar (metin, sıra, göster/gizle).
 * Her kayıtta "Sitede göster" anahtarı: gizli kayıt silinmez, sitenin hiçbir yerine (menü, arama, Pro) gönderilmez.
 * Her metin alanı 7 dilli; boş bırakılan dilde Türkçesi görünür.
 * Panelde hiçbir şey kaydedilmemişse liste temanın varsayılanından (data/varsayilan.json → lists) gelir;
 * tema güncellenince panelde kaydedilen liste (wp_options: intrafarma_l_*) olduğu gibi kalır.
 */

/** alan türleri: t7 = 7 dilli kısa metin, a7 = 7 dilli uzun metin, tx = tek metin, url, media, file (PDF), check, sel */
function intrafarma_list_schema() {
    return array(
        'hekim' => array('Hekimler', 'Danışma kurulu. Kurul sayfasında hepsi görünür; ana sayfada "Ana sayfada göster" işaretli olanlar (en fazla 4, bu sırayla).', array(
            'img' => array('media', 'Fotoğraf (kare)'), 'n' => array('t7', 'Ad ve unvan'), 'r' => array('t7', 'Uzmanlık'), 'd' => array('t7', 'Kısa satır (isteğe bağlı)'),
            'site' => array('url', 'Kişisel web sitesi (isteğe bağlı; doluysa kart bu adrese yeni sekmede açılır)'),
            'pos' => array('tx', 'Fotoğraf odak noktası (ör. 50% 20%; boşsa orta)'), 'ana' => array('check', 'Ana sayfada göster'))),
        'etkinlik' => array('Kongre ve etkinlikler', 'Medya Merkezi › Kongre ve Etkinlikler. Liste boşsa bölümde "yakında" kartı görünür.', array(
            'baslik' => array('t7', 'Başlık'), 'tarih' => array('tx', 'Tarih (ör. 12–14 Mart 2027)'), 'yer' => array('t7', 'Yer (şehir, ülke)'), 'metin' => array('a7', 'Kısa açıklama'),
            'img' => array('media', 'Görsel (isteğe bağlı)'), 'link' => array('url', 'Bağlantı (isteğe bağlı)'))),
        'duyuru' => array('Duyurular', 'Medya Merkezi › Duyurular. Liste boşsa bölümde "yakında" kartı görünür.', array(
            'baslik' => array('t7', 'Başlık'), 'tarih' => array('tx', 'Tarih'), 'metin' => array('a7', 'Metin'),
            'img' => array('media', 'Görsel (isteğe bağlı)'), 'link' => array('url', 'Bağlantı (isteğe bağlı)'))),
        'video' => array('Videolar', 'Medya Merkezi › Videolar. YouTube bağlantısı olmayan kayıt görünmez; listede görünür kayıt yoksa bölüm gizlenir.', array(
            'baslik' => array('t7', 'Başlık'), 'yt' => array('url', 'YouTube bağlantısı'), 'metin' => array('a7', 'Kısa açıklama (isteğe bağlı)'))),
        'sss_bilim' => array('Soru-cevap · Bilimsel Platform', 'Bilimsel Platform sayfasındaki sık sorulan sorular. Görünür soru kalmazsa bölüm gizlenir.', array(
            'soru' => array('t7', 'Soru'), 'cevap' => array('a7', 'Cevap'))),
        'sss_kurumsal' => array('Soru-cevap · Kurumsal', 'Kurumsal sayfasındaki sık sorulan sorular. Görünür soru kalmazsa bölüm gizlenir.', array(
            'soru' => array('t7', 'Soru'), 'cevap' => array('a7', 'Cevap'))),
        'belge' => array('Belgeler (Pro)', 'Yalnız Pro › Belge merkezinde listelenir. Dosyası olmayan belge "talep üzerine" gönderilir.', array(
            'urun' => array('tx', 'Ürün ya da belge adı (ör. Regenflex BIOPLUS)'), 'tur' => array('sel', 'Belge türü', array('Kullanım talimatı', 'Teknik dosya', 'Broşür', 'Sertifika', 'Yayın')),
            'baslik' => array('t7', 'Görünen başlık (boşsa "ad — tür")'), 'url' => array('file', 'PDF dosyası'))),
    );
}
/** sabit kayıtlı listeler: slayt (sıra + göster/gizle + metin anahtarları), alan (göster/gizle + ad) */
function intrafarma_slide_keys() {
    return array(
        0 => array('Kurumsal (açılış)', array('k64_s0_h' => 'Başlık', 'k64_s0_p' => 'Metin', 'k64_s0_cta' => 'Düğme')),
        1 => array('Hücreden hücreye', array('k18_s1_h' => 'Başlık', 'k18_s1_p' => 'Metin', 'k18_s1_cta' => 'Düğme')),
        2 => array('Laboratuvar', array('k18_s2_h' => 'Başlık', 'k18_s2_p' => 'Metin', 'k18_s2_cta' => 'Düğme')),
        3 => array('Premium kitler', array('vk_ey' => 'Üst satır', 'kb_slogan' => 'Başlık', 'k18_s3_alt' => 'Alt başlık', 'k18_s3_pr' => 'Ürünler satırı', 'k18_s3_p' => 'Metin', 'vk_cta' => 'Düğme')),
    );
}

function intrafarma_list_defaults($type) {
    $d = intrafarma_cms_defaults();
    return isset($d['lists'][$type]) && is_array($d['lists'][$type]) ? $d['lists'][$type] : array();
}
function intrafarma_list_get($type) {
    $o = get_option('intrafarma_l_' . $type);
    return is_array($o) ? array_values($o) : intrafarma_list_defaults($type);
}
/** 7 dilli alanın bir dildeki değeri; boşsa Türkçesi */
function intrafarma_l7($v, $l) {
    if (!is_array($v)) { return (string) $v; }
    if (isset($v[$l]) && trim((string) $v[$l]) !== '') { return (string) $v[$l]; }
    return isset($v['tr']) ? (string) $v['tr'] : '';
}

/* ---------- siteye giden veri ---------- */
/** Listelerin görünür kayıtları: metinler anahtara çevrilir ($tx'e 7 dil eklenir), gizli kayıtlar hiç gönderilmez */
function intrafarma_lists_payload(&$out) {
    $tx = isset($out['tx']) && is_array($out['tx']) ? $out['tx'] : array();
    $put = function ($key, $val) use (&$tx) {
        foreach (INTRAFARMA_LANGS as $l) { $tx[$l][$key] = intrafarma_l7($val, $l); }
        return $key;
    };
    $lists = array(); $glob = array();
    foreach (intrafarma_list_schema() as $type => $cfg) {
        $rows = array(); $i = 0;
        foreach (intrafarma_list_get($type) as $x) {
            if (!is_array($x) || !empty($x['gz'])) { continue; }
            $r = array();
            foreach ($cfg[2] as $f => $fd) {
                $v = isset($x[$f]) ? $x[$f] : '';
                if ($fd[0] === 't7' || $fd[0] === 'a7') { if (trim(intrafarma_l7($v, 'tr')) !== '') { $r[$f] = $put('l77_' . $type . '_' . $i . '_' . $f, $v); } }
                elseif ($fd[0] === 'media' || $fd[0] === 'file') { if ($v !== '') { $r[$f] = preg_match('#^(media|assets)/[\w./-]+$#', $v) ? intrafarma_yol($v) : esc_url_raw(intrafarma_media_url($v)); } }
                elseif ($fd[0] === 'check') { $r[$f] = !empty($v); }
                elseif ($fd[0] === 'sel') { $r[$f] = (int) $v; }
                elseif ($f === 'yt') { $id = intrafarma_yt_id($v); if ($id !== '') { $r['yt'] = $id; } }
                elseif ($v !== '') { $r[$f] = $fd[0] === 'url' ? esc_url_raw($v) : sanitize_text_field($v); }
            }
            if ($type === 'video' && empty($r['yt'])) { continue; }
            if ($type === 'hekim' && empty($r['n'])) { continue; }
            if (($type === 'sss_bilim' || $type === 'sss_kurumsal') && (empty($r['soru']) || empty($r['cevap']))) { continue; }
            if ($type === 'belge' && empty($x['urun']) && empty($r['baslik'])) { continue; }
            if ($type === 'belge') { $r['urun'] = isset($x['urun']) ? sanitize_text_field($x['urun']) : ''; }
            $rows[] = $r; $i++;
        }
        $lists[$type] = $rows;
    }
    // hekimler: sitedeki IF_HEKIM biçimi; ana sayfa en fazla 4
    $H = array(); $ana = array();
    foreach ($lists['hekim'] as $k => $r) {
        $H[] = array('img' => isset($r['img']) ? $r['img'] : '', 'n' => $r['n'], 'r' => isset($r['r']) ? $r['r'] : '', 'd' => isset($r['d']) ? $r['d'] : '', 'pos' => isset($r['pos']) ? $r['pos'] : '', 'site' => isset($r['site']) ? $r['site'] : '');
        if (!empty($r['ana']) && count($ana) < 4) { $ana[] = $k; }
    }
    $glob['IF_HEKIM'] = $H; $glob['IF_HEKIM_ANA'] = $ana;
    if (isset($out['orn']['n_kurul'])) { unset($out['orn']['n_kurul'], $out['orn']['kurul']); }   // kurul artık Hekimler listesinden (eski örnek kartlar çizilmez)
    unset($lists['hekim']);
    // belgeler: [ad, tür, adres, başlık anahtarı]
    $glob['IF_DOCS'] = array_map(function ($r) { return array($r['urun'], (int) (isset($r['tur']) ? $r['tur'] : 0), isset($r['url']) ? $r['url'] : '', isset($r['baslik']) ? $r['baslik'] : ''); }, $lists['belge']);
    unset($lists['belge']);
    // videolar: görünür video varsa Medya Merkezi'nde "Videolar" açılır
    $glob['IF_MEDYA_GIZLI'] = $lists['video'] ? array('basin', 'haber') : array('basin', 'haber', 'video');
    // açılış slaytları: görünür olanlar, sırayla
    $sl = intrafarma_slides_get(); $ord = array();
    foreach ($sl as $s) { if (empty($s['gz'])) { $ord[] = (int) $s['s']; } }
    if ($ord && $ord !== array(0, 1, 2, 3)) { $out['slayt'] = $ord; }
    // klinik alanlar: gizlenenlerin adres anahtarları
    $d = intrafarma_cms_defaults(); $alk = isset($d['alk']) ? $d['alk'] : array(); $gz = array();
    foreach (intrafarma_alan_get() as $a) { if (!empty($a['gz']) && isset($alk[(int) $a['i']])) { $gz[] = $alk[(int) $a['i']]; } }
    if ($gz) { $out['alanGizli'] = $gz; }
    $out['lists'] = $lists;
    $out['tx'] = $tx;
    return $glob;
}

function intrafarma_slides_get() {
    $o = get_option('intrafarma_l_slayt');
    if (is_array($o) && $o) { return array_values($o); }
    return array_map(function ($i) { return array('s' => $i, 'gz' => false); }, array_keys(intrafarma_slide_keys()));
}
function intrafarma_alan_get() {
    $o = get_option('intrafarma_l_alan'); $n = intrafarma_ca_n(); $out = array();
    for ($i = 0; $i < $n; $i++) { $out[$i] = array('i' => $i, 'gz' => is_array($o) && !empty($o[$i]['gz'])); }
    return $out;
}

/* ---------- panel ---------- */
add_action('admin_menu', function () {
    foreach (intrafarma_list_schema() as $type => $cfg) {
        add_submenu_page('intrafarma', $cfg[0], $cfg[0], INTRAFARMA_CAP, 'intrafarma-l-' . str_replace('_', '-', $type), function () use ($type) { intrafarma_admin_list($type); });
    }
    add_submenu_page('intrafarma', 'Açılış slaytları', 'Açılış slaytları', INTRAFARMA_CAP, 'intrafarma-l-slayt', 'intrafarma_admin_slides');
    add_submenu_page('intrafarma', 'Klinik alanlar', 'Klinik alanlar', INTRAFARMA_CAP, 'intrafarma-l-alan', 'intrafarma_admin_alan');
}, 11);
add_action('admin_enqueue_scripts', function ($hook) {
    if (strpos((string) $hook, 'intrafarma-l-') === false && strpos((string) $hook, 'intrafarma-urunler') === false) { return; }
    wp_enqueue_media();
    wp_enqueue_script('intrafarma-listeler', get_template_directory_uri() . '/inc/listeler.js', array(), INTRAFARMA_VER, true);
});

/** 7 dilli alan: Türkçe görünür, diğer 6 dil açılır kutuda */
function intrafarma_f7($name, $val, $long, $attr = 'data-k') {
    $val = is_array($val) ? $val : array('tr' => (string) $val);
    $inp = function ($l) use ($name, $val, $long, $attr) {
        $v = isset($val[$l]) ? (string) $val[$l] : ''; $dir = $l === 'ar' ? ' dir="rtl"' : '';
        return $long ? '<textarea rows="3" class="large-text" ' . $attr . '="' . esc_attr($name) . '" data-l="' . $l . '"' . $dir . '>' . esc_textarea($v) . '</textarea>'
            : '<input type="text" class="large-text" ' . $attr . '="' . esc_attr($name) . '" data-l="' . $l . '" value="' . esc_attr($v) . '"' . $dir . '>';
    };
    $h = '<div class="l77-f7"><span class="l77-lg">TR</span>' . $inp('tr') . '<details class="l77-ol"><summary>Diğer diller</summary>';
    foreach (INTRAFARMA_LANG_NAMES as $l => $ln) { if ($l === 'tr') { continue; } $h .= '<label><span class="l77-lg">' . strtoupper($l) . '</span>' . $inp($l) . '</label>'; }
    return $h . '<p class="description">Boş bırakılan dilde Türkçesi görünür.</p></details></div>';
}
function intrafarma_list_row($type, $x) {
    $cfg = intrafarma_list_schema(); $F = $cfg[$type][2]; $x = (array) $x;
    $first = ''; foreach ($F as $f => $fd) { if ($fd[0] === 't7' || $fd[0] === 'tx') { $first = trim(intrafarma_l7(isset($x[$f]) ? $x[$f] : '', 'tr')); if ($first !== '') { break; } } }
    $gz = !empty($x['gz']);
    $h = '<details class="if-item l77-it' . ($gz ? ' l77-gz' : '') . '"' . ($first === '' ? ' open' : '') . '><summary><span class="if-title">' . ($first !== '' ? esc_html($first) : 'Yeni kayıt') . '</span><span class="l77-gzt">gizli</span>'
        . '<span class="if-tools"><button type="button" class="button l77-up" aria-label="Yukarı taşı">↑</button><button type="button" class="button l77-down" aria-label="Aşağı taşı">↓</button><button type="button" class="button-link-delete l77-del">Sil</button></span></summary><div class="if-body">';
    $h .= '<p><label class="if-check"><input type="checkbox" data-k="goster"' . checked(!$gz, true, false) . '> <b>Sitede göster</b></label> <span class="description">İşaret kaldırılırsa kayıt silinmez; sitenin hiçbir yerinde görünmez.</span></p><div class="l77-fs">';
    foreach ($F as $f => $fd) {
        $v = isset($x[$f]) ? $x[$f] : '';
        $h .= '<div class="l77-row"><label class="l77-lab">' . esc_html($fd[1]) . '</label><div>';
        switch ($fd[0]) {
            case 't7': $h .= intrafarma_f7($f, $v, false); break;
            case 'a7': $h .= intrafarma_f7($f, $v, true); break;
            case 'check': $h .= '<label class="if-check"><input type="checkbox" data-k="' . $f . '"' . checked(!empty($v), true, false) . '> evet</label>'; break;
            case 'sel': $h .= '<select data-k="' . $f . '">'; foreach ($fd[2] as $oi => $on) { $h .= '<option value="' . $oi . '"' . selected((int) $v, $oi, false) . '>' . esc_html($on) . '</option>'; } $h .= '</select>'; break;
            case 'media': case 'file':
                $pv = $v === '' ? '' : (preg_match('#^(media|assets)/#', $v) ? intrafarma_yol($v) : intrafarma_media_url($v));
                $h .= '<div class="l77-md">' . ($fd[0] === 'media' ? '<span class="l77-pv">' . ($pv ? '<img src="' . esc_url($pv) . '" alt="">' : '') . '</span>' : '')
                    . '<input type="text" class="large-text" data-k="' . $f . '" value="' . esc_attr($v) . '" placeholder="' . ($fd[0] === 'file' ? 'Dosya yok: talep üzerine gönderilir' : 'Görsel yok') . '">'
                    . '<button type="button" class="button l77-pick" data-type="' . ($fd[0] === 'file' ? 'application/pdf' : 'image') . '">' . ($fd[0] === 'file' ? 'PDF seç' : 'Görsel seç') . '</button></div>'; break;
            default: $h .= '<input type="' . ($fd[0] === 'url' ? 'url' : 'text') . '" class="large-text" data-k="' . $f . '" value="' . esc_attr(is_array($v) ? '' : $v) . '"' . ($fd[0] === 'url' ? ' placeholder="https://"' : '') . '>';
        }
        $h .= '</div></div>';
    }
    return $h . '</div></div></details>';
}
function intrafarma_admin_list($type) {
    $cfg = intrafarma_list_schema(); $c = $cfg[$type]; $list = intrafarma_list_get($type);
    intrafarma_admin_head($c[0], $c[1] . ' Sıra, sitedeki sıradır (↑ ↓).');
    echo '<form method="post" action="' . esc_url(admin_url('admin-post.php')) . '" class="if-form l77-form">';
    wp_nonce_field('intrafarma_save_list');
    echo '<input type="hidden" name="action" value="intrafarma_save_list"><input type="hidden" name="type" value="' . esc_attr($type) . '"><input type="hidden" name="json" value="">';
    echo '<p class="if-count"><span class="l77-n">' . count($list) . '</span> kayıt</p><div class="if-list l77-list">';
    foreach ($list as $x) { echo intrafarma_list_row($type, $x); }
    echo '</div><template class="l77-tpl">' . intrafarma_list_row($type, array()) . '</template>';
    echo '<p><button type="button" class="button l77-add">+ Kayıt ekle</button></p><div class="if-save"><button class="button button-primary button-hero">Kaydet</button></div></form>';
    intrafarma_reset_form('intrafarma_reset_list', 'İlk listeye dön', array('type' => $type));
    echo '</div>';
}
add_action('admin_post_intrafarma_save_list', function () {
    intrafarma_admin_guard('intrafarma_save_list');
    $type = isset($_POST['type']) ? sanitize_key(wp_unslash($_POST['type'])) : '';
    $S = intrafarma_list_schema(); if (!isset($S[$type])) { wp_die('Liste yok'); }
    $in = json_decode(isset($_POST['json']) ? wp_unslash($_POST['json']) : '', true);
    $out = array();
    foreach (is_array($in) ? $in : array() as $x) {
        $r = array('gz' => empty($x['goster'])); $any = false;
        foreach ($S[$type][2] as $f => $fd) {
            $v = isset($x[$f]) ? $x[$f] : '';
            if ($fd[0] === 't7' || $fd[0] === 'a7') {
                $t = array();
                foreach (INTRAFARMA_LANGS as $l) { $s = isset($v[$l]) ? ($fd[0] === 'a7' ? sanitize_textarea_field($v[$l]) : sanitize_text_field($v[$l])) : ''; if ($s !== '') { $t[$l] = $s; } }
                $r[$f] = $t; if ($t) { $any = true; }
            } elseif ($fd[0] === 'check') { $r[$f] = !empty($v); }
            elseif ($fd[0] === 'sel') { $r[$f] = max(0, min(count($fd[2]) - 1, (int) $v)); }
            elseif ($fd[0] === 'url' || $fd[0] === 'media' || $fd[0] === 'file') { $s = trim((string) $v); $r[$f] = $s === '' ? '' : (preg_match('#^(https?:)?//|^/#', $s) ? esc_url_raw($s) : sanitize_text_field($s)); if ($r[$f] !== '') { $any = true; } }
            else { $r[$f] = sanitize_text_field((string) $v); if ($r[$f] !== '') { $any = true; } }
        }
        if ($any) { $out[] = $r; }                 // tamamen boş satır alınmaz
    }
    update_option('intrafarma_l_' . $type, $out);
    intrafarma_purge_cache();
    intrafarma_admin_back('intrafarma-l-' . str_replace('_', '-', $type), array('kayit' => 1));
});
add_action('admin_post_intrafarma_reset_list', function () {
    intrafarma_admin_guard('intrafarma_reset_list');
    $type = isset($_POST['type']) ? sanitize_key(wp_unslash($_POST['type'])) : '';
    if (in_array($type, array_merge(array_keys(intrafarma_list_schema()), array('slayt', 'alan')), true)) { delete_option('intrafarma_l_' . $type); }
    intrafarma_purge_cache();
    intrafarma_admin_back('intrafarma-l-' . str_replace('_', '-', $type), array('kayit' => 'sifir'));
});

/* açılış slaytları: sıra, göster/gizle, metinler (Metinler ekranındaki aynı anahtarlar) */
function intrafarma_admin_slides() {
    $K = intrafarma_slide_keys();
    intrafarma_admin_head('Açılış slaytları', 'Ana sayfanın üstündeki dört slaytın metinleri, sırası ve görünürlüğü. Slayt videoları tasarımın parçasıdır, buradan değişmez. En az bir slayt görünür kalmalıdır.');
    echo '<form method="post" action="' . esc_url(admin_url('admin-post.php')) . '" class="if-form l77-form">';
    wp_nonce_field('intrafarma_save_slides');
    echo '<input type="hidden" name="action" value="intrafarma_save_slides"><input type="hidden" name="json" value=""><div class="if-list l77-list">';
    foreach (intrafarma_slides_get() as $s) {
        $i = (int) $s['s']; if (!isset($K[$i])) { continue; } $gz = !empty($s['gz']);
        echo '<details class="if-item l77-it' . ($gz ? ' l77-gz' : '') . '"><summary><span class="if-title">' . ($i + 1) . '. slayt · ' . esc_html($K[$i][0]) . '</span><span class="l77-gzt">gizli</span><span class="if-tools"><button type="button" class="button l77-up" aria-label="Yukarı taşı">↑</button><button type="button" class="button l77-down" aria-label="Aşağı taşı">↓</button></span></summary><div class="if-body">';
        echo '<input type="hidden" data-k="s" value="' . $i . '"><p><label class="if-check"><input type="checkbox" data-k="goster"' . checked(!$gz, true, false) . '> <b>Sitede göster</b></label></p><div class="l77-fs">';
        foreach ($K[$i][1] as $key => $lab) {
            $v = array(); foreach (INTRAFARMA_LANGS as $l) { $v[$l] = intrafarma_cms_text($l, $key); }
            echo '<div class="l77-row"><label class="l77-lab">' . esc_html($lab) . '</label><div>' . intrafarma_f7($key, $v, strpos($key, '_p') !== false, 'data-tx') . '</div></div>';
        }
        echo '</div></div></details>';
    }
    echo '</div><div class="if-save"><button class="button button-primary button-hero">Kaydet</button></div></form>';
    intrafarma_reset_form('intrafarma_reset_list', 'Sırayı ve görünürlüğü ilk haline döndür', array('type' => 'slayt'));
    echo '</div>';
}
/** panelde metin anahtarı değişikliği: varsayılandan farklıysa kaydedilir, aynıysa kayıt silinir (tema güncellemesindeki yeni metin gelebilsin) */
function intrafarma_tx_merge($tx) {
    $O = intrafarma_cms_tx(); $D = intrafarma_cms_defaults();
    foreach ((array) $tx as $key => $vals) {
        $key = sanitize_key($key); if ($key === '' || !is_array($vals)) { continue; }
        foreach (INTRAFARMA_LANGS as $l) {
            if (!isset($vals[$l])) { continue; }
            $v = wp_kses_post(trim((string) $vals[$l])); $def = isset($D['tx'][$l][$key]) ? (string) $D['tx'][$l][$key] : '';
            if ($v === '' || $v === $def) { unset($O[$l][$key]); } else { $O[$l][$key] = $v; }
        }
    }
    update_option('intrafarma_tx', $O);
}
add_action('admin_post_intrafarma_save_slides', function () {
    intrafarma_admin_guard('intrafarma_save_slides');
    $in = json_decode(isset($_POST['json']) ? wp_unslash($_POST['json']) : '', true); $out = array(); $tx = array(); $vis = 0;
    foreach (is_array($in) ? $in : array() as $x) {
        $i = isset($x['s']) ? (int) $x['s'] : -1; if (!isset(intrafarma_slide_keys()[$i])) { continue; }
        $out[] = array('s' => $i, 'gz' => empty($x['goster'])); if (!empty($x['goster'])) { $vis++; }
        if (!empty($x['_tx']) && is_array($x['_tx'])) { $tx += $x['_tx']; }
    }
    if ($out && !$vis) { $out[0]['gz'] = false; }          // en az bir slayt görünür kalır
    if ($out) { update_option('intrafarma_l_slayt', $out); }
    intrafarma_tx_merge($tx);
    intrafarma_purge_cache();
    intrafarma_admin_back('intrafarma-l-slayt', array('kayit' => 1));
});

/* klinik alanlar: ad (7 dil) ve göster/gizle; sıra ve sayfa yapısı tasarımın parçası */
function intrafarma_admin_alan() {
    intrafarma_admin_head('Klinik alanlar', 'Klinik alanların adları ve görünürlüğü. Gizlenen alan menüde, Ürünler süzgecinde ve klinik alan listelerinde görünmez; ürünler silinmez. Yeni klinik alan sayfası eklemek tasarım değişikliğidir (yazılımcı).');
    echo '<form method="post" action="' . esc_url(admin_url('admin-post.php')) . '" class="if-form l77-form">';
    wp_nonce_field('intrafarma_save_alan');
    echo '<input type="hidden" name="action" value="intrafarma_save_alan"><input type="hidden" name="json" value=""><div class="if-list l77-list l77-fixed">';
    foreach (intrafarma_alan_get() as $a) {
        $i = $a['i']; $v = array(); foreach (INTRAFARMA_LANGS as $l) { $v[$l] = intrafarma_cms_text($l, 'ca_' . $i); }
        echo '<details class="if-item l77-it' . (!empty($a['gz']) ? ' l77-gz' : '') . '"><summary><span class="if-title">' . esc_html(str_replace(' / ', ' · ', $v['tr'])) . '</span><span class="l77-gzt">gizli</span></summary><div class="if-body">';
        echo '<input type="hidden" data-k="i" value="' . $i . '"><p><label class="if-check"><input type="checkbox" data-k="goster"' . checked(empty($a['gz']), true, false) . '> <b>Sitede göster</b></label></p>';
        echo '<div class="l77-row"><label class="l77-lab">Ad <small>(iki parçalı adlarda " / " ile ayırın)</small></label><div>' . intrafarma_f7('ca_' . $i, $v, false, 'data-tx') . '</div></div></div></details>';
    }
    echo '</div><div class="if-save"><button class="button button-primary button-hero">Kaydet</button></div></form>';
    intrafarma_reset_form('intrafarma_reset_list', 'Görünürlüğü ilk haline döndür', array('type' => 'alan'));
    echo '</div>';
}
add_action('admin_post_intrafarma_save_alan', function () {
    intrafarma_admin_guard('intrafarma_save_alan');
    $in = json_decode(isset($_POST['json']) ? wp_unslash($_POST['json']) : '', true); $out = array(); $tx = array();
    foreach (is_array($in) ? $in : array() as $x) {
        $i = isset($x['i']) ? (int) $x['i'] : -1; if ($i < 0 || $i >= intrafarma_ca_n()) { continue; }
        $out[$i] = array('gz' => empty($x['goster']));
        if (!empty($x['_tx']) && is_array($x['_tx'])) { $tx += $x['_tx']; }
    }
    update_option('intrafarma_l_alan', $out);
    intrafarma_tx_merge($tx);
    intrafarma_purge_cache();
    intrafarma_admin_back('intrafarma-l-alan', array('kayit' => 1));
});
