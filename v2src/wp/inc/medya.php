<?php
if (!defined('ABSPATH')) { exit; }
/* ===================== Bölüm medyası ve rakamlar =====================
 * Sayfalardaki her görsel ve video (data/medya.json: derlemede sayfa gövdesinden çıkarılan liste) yerinde değiştirilebilir;
 * yerleşim aynı kalır. Değişen dosya sayfa basılırken adresiyle değiştirilir. Boş = temadaki varsayılan.
 * Ayrıca: açılış slaytlarının perdesi, Rakamlar, tanıtım filmi (YouTube), Regenyal bağlantısı, kalite belgeleri.
 */
function intrafarma_medya_list() {
    static $l = null; if ($l !== null) { return $l; }
    $f = get_template_directory() . '/data/medya.json';
    $l = is_readable($f) ? json_decode((string) file_get_contents($f), true) : array();
    return is_array($l) ? $l : array();
}
function intrafarma_medya_get() { $o = get_option('intrafarma_medya'); return is_array($o) ? $o : array(); }
function intrafarma_ek_get() { $o = get_option('intrafarma_ek'); return is_array($o) ? $o : array(); }
define('INTRAFARMA_VEIL', array('mikro' => '1. slayt', 'siringa' => '2. slayt', 'premium' => '3. slayt'));
define('INTRAFARMA_RAKAM', array('yil' => 'Yıllık deneyim', 'alan' => 'Klinik alan', 'ortak' => 'İş ortağı', 'kongre' => 'Kongre / etkinlik'));

/** Sayfa gövdesine uygulanır: değiştirilen dosyalar ve slayt perdeleri */
function intrafarma_medya_apply($body) {
    $o = intrafarma_medya_get();
    foreach ($o as $p => $x) {
        if (empty($x['u']) || !preg_match('#^media/[\w./-]+$#', $p)) { continue; }
        $body = str_replace('{{THEME}}/' . $p, esc_url(intrafarma_media_url($x['u'])), $body);
    }
    $v = get_option('intrafarma_veil');
    if (is_array($v)) {
        foreach (INTRAFARMA_VEIL as $k => $n) {
            if (empty($v[$k]) || !in_array($v[$k], array('koyu', 'acik'), true)) { continue; }
            $body = preg_replace_callback('#<video\b[^>]*\bdata-lv="' . $k . '"[^>]*>#', function ($m) use ($v, $k) {
                $t = preg_replace('# data-veil="[a-z]*"#', '', $m[0]);
                return substr($t, 0, -1) . ' data-veil="' . $v[$k] . '">';
            }, $body);
        }
    }
    return $body;
}
/** Sitede kullanılan ek içerik: odak noktaları, rakamlar ve orn alanları */
function intrafarma_medya_payload(&$out) {
    $od = array();
    foreach (intrafarma_medya_get() as $p => $x) {
        if (empty($x['fp']) || !preg_match('/^\d{1,3}% \d{1,3}%$/', $x['fp'])) { continue; }
        $u = !empty($x['u']) ? $x['u'] : $p;
        $k = preg_replace('/\.[a-z0-9]+$/i', '', basename(strtok($u, '?#')));
        if ($k !== '') { $od[$k] = $x['fp']; }
    }
    if ($od) { $out['odak'] = $od; }
    $e = intrafarma_ek_get();
    if (!empty($e['rakam']) && is_array($e['rakam'])) { $r = array_filter(array_diff_key($e['rakam'], array('urun' => 1)), 'strlen');   // ürün sayısı sitede ürün listesinden otomatik
    if ($r) { $out['rakam'] = $r; } }
    $orn = isset($out['orn']) && is_array($out['orn']) ? $out['orn'] : array();
    if (!empty($e['tanitim'])) { $orn['tanitim'] = $e['tanitim']; }
    if (!empty($e['ortakUrl'])) { $orn['ortakUrl'] = $e['ortakUrl']; }
    if (!empty($e['belge']) && is_array($e['belge'])) {
        $b = array(); $any = false;
        foreach ($e['belge'] as $x) { $r = array(); if (!empty($x['img'])) { $r['img'] = esc_url_raw(intrafarma_media_url($x['img'])); $any = true; } if (!empty($x['ad'])) { $r['ad'] = $x['ad']; } if (!empty($x['var'])) { $r['var'] = true; $any = true; } $b[] = $r; }
        if ($any) { $orn['belge'] = $b; }
    }
    if ($orn) { $out['orn'] = $orn; }
}

/* Betiklerin sonradan eklediği görseller (sayfa girişleri, menü kartları, alan bannerları): tarayıcıda aynı eşlemeyle değişir */
add_action('wp_head', function () {
    if (intrafarma_view() === '') { return; }
    $map = array();
    foreach (intrafarma_medya_get() as $p => $x) { if (!empty($x['u']) && preg_match('#^media/[\w./-]+$#', $p)) { $map[intrafarma_uri() . '/' . $p] = intrafarma_media_url($x['u']); } }
    if (!$map) { return; }
    echo "<script data-no-optimize=\"1\">(function(M){var K=Object.keys(M),A=['src','poster','data-po','data-src','data-src-m','srcset','style'];"
        . "function fx(s){if(!s||s.indexOf('/media/')<0)return s;K.forEach(function(k){if(s.indexOf(k)>=0)s=s.split(k).join(M[k]);});return s;}"
        . "function el(e){if(!e.getAttribute)return;A.forEach(function(a){var v=e.getAttribute(a);if(v){var n=fx(v);if(n!==v)e.setAttribute(a,n);}});}"
        . "new MutationObserver(function(ms){ms.forEach(function(m){if(m.type==='attributes')el(m.target);else m.addedNodes.forEach(function(n){if(n.nodeType===1){el(n);if(n.querySelectorAll)n.querySelectorAll('[src],[poster],[data-po],[data-src],[style],[srcset]').forEach(el);}});});})"
        . ".observe(document.documentElement,{subtree:true,childList:true,attributes:true,attributeFilter:A});})(" . wp_json_encode($map, JSON_UNESCAPED_SLASHES) . ");</script>\n";
}, 1);

add_action('admin_menu', function () {
    add_submenu_page('intrafarma', 'Bölüm medyası', 'Bölüm medyası', INTRAFARMA_CAP, 'intrafarma-medya', 'intrafarma_admin_medya');
    add_submenu_page('intrafarma', 'Rakamlar ve bağlantılar', 'Rakamlar ve bağlantılar', INTRAFARMA_CAP, 'intrafarma-rakam', 'intrafarma_admin_rakam');
}, 11);

function intrafarma_medya_row($it, $x) {
    $p = $it['p']; $vid = $it['t'] === 'video';
    $def = intrafarma_uri() . '/' . $p; $cur = !empty($x['u']) ? intrafarma_media_url($x['u']) : '';
    $show = $cur ? $cur : $def;
    $fp = isset($x['fp']) ? (string) $x['fp'] : ''; $fx = 50; $fy = 50;
    if (preg_match('/^(\d+)% (\d+)%$/', $fp, $m)) { $fx = (int) $m[1]; $fy = (int) $m[2]; }
    $big = (bool) preg_match('#(banner|hero|genis/)#', $p);
    $h = '<div class="if-mr' . ($cur ? ' if-changed' : '') . '" data-p="' . esc_attr($p) . '" data-t="' . ($vid ? 'video' : 'image') . '" data-big="' . ($big ? 1 : 0) . '" data-def="' . esc_attr($def) . '">';
    $h .= '<div class="if-mprev">' . ($vid ? '<video src="' . esc_url($show) . '" muted preload="metadata" playsinline></video>' : '<img src="' . esc_url($show) . '" alt="" loading="lazy">') . '</div>';
    $h .= '<div class="if-minfo"><b>' . esc_html(isset($it['ad']) ? $it['ad'] : basename($p)) . '</b><small>' . esc_html(implode(' · ', (array) $it['yer'])) . '</small><code>' . esc_html(basename($p)) . '</code>';
    $h .= '<input type="hidden" name="m[' . esc_attr($p) . '][u]" value="' . esc_attr(!empty($x['u']) ? $x['u'] : '') . '">';
    $h .= '<p><button type="button" class="button if-mpick">' . ($vid ? 'Videoyu değiştir' : 'Görseli değiştir') . '</button> <button type="button" class="button-link if-mdef"' . ($cur ? '' : ' hidden') . '>Varsayılana dön</button>' . ($cur ? ' <span class="if-badge">Değiştirildi</span>' : '') . '</p>';
    if (!$vid) {
        $h .= '<p class="if-fp"><label>Odak noktası <input type="number" min="0" max="100" step="1" data-ax="x" value="' . $fx . '">% yatay</label> <label><input type="number" min="0" max="100" step="1" data-ax="y" value="' . $fy . '">% dikey</label>';
        $h .= '<input type="hidden" name="m[' . esc_attr($p) . '][fp]" value="' . esc_attr($fp) . '"> <button type="button" class="button-link if-fpdef">Ortala</button></p><p class="description">Görselin dar alanlarda (telefon) kesilirken korunacak noktası. Önizlemede tıklayarak da seçebilirsiniz.</p>';
    } else {
        $h .= '<p class="description">MP4 (H.264), sessiz, en fazla 25 MB; 4 MB üstü yavaş açılır. Uzun videolar için YouTube kullanın. Posteri (ilk kare görseli) aşağıdaki aynı adlı “-poster” satırından değiştirin.</p>';
    }
    $h .= '<p class="if-warn" hidden></p></div></div>';
    return $h;
}
function intrafarma_admin_medya() {
    $L = intrafarma_medya_list(); $O = intrafarma_medya_get();
    intrafarma_admin_head('Bölüm medyası', 'Sayfalardaki görseller ve videolar. Her dosya kendi yerinde değişir; bölümlerin yeri, boyu ve sırası değişmez. “Varsayılana dön” ilk dosyayı geri getirir.');
    if (!$L) { echo '<div class="notice notice-error"><p>Medya listesi okunamadı (data/medya.json). Temayı yeniden yükleyin.</p></div></div>'; return; }
    $pages = array(); foreach ($L as $it) { $pages[$it['s']][] = $it; }
    $sel = isset($_GET['sayfa']) ? sanitize_text_field(wp_unslash($_GET['sayfa'])) : '';
    if (!isset($pages[$sel])) { $sel = key($pages); }
    echo '<nav class="nav-tab-wrapper if-tabs">';
    foreach ($pages as $pg => $items) {
        $n = 0; foreach ($items as $it) { if (!empty($O[$it['p']]['u'])) { $n++; } }
        echo '<a class="nav-tab' . ($pg === $sel ? ' nav-tab-active' : '') . '" href="' . esc_url(intrafarma_admin_url('intrafarma-medya', array('sayfa' => $pg))) . '">' . esc_html($pg) . ($n ? ' <span class="if-n">' . $n . '</span>' : '') . '</a>';
    }
    echo '</nav><form method="post" action="' . esc_url(admin_url('admin-post.php')) . '" class="if-form if-medya">';
    wp_nonce_field('intrafarma_save_medya');
    echo '<input type="hidden" name="action" value="intrafarma_save_medya"><input type="hidden" name="sayfa" value="' . esc_attr($sel) . '">';
    if ($sel === 'Ana sayfa') {
        $v = get_option('intrafarma_veil'); $v = is_array($v) ? $v : array();
        echo '<h2>Açılış slaytları · perde</h2><p class="description">Slayt sayısı sabittir (3). Her slaytın videosu ve posteri aşağıda, yazıları Metinler → Ana sayfa (k18_s1_…, k18_s2_…, k18_s3_…) ekranındadır. Perde, yazının okunması için videonun üstündeki renk katmanıdır.</p><table class="form-table"><tbody>';
        foreach (INTRAFARMA_VEIL as $k => $n) {
            $c = isset($v[$k]) ? $v[$k] : '';
            echo '<tr><th>' . esc_html($n) . '</th><td><select name="veil[' . $k . ']"><option value="">Varsayılan</option><option value="koyu"' . selected($c, 'koyu', false) . '>Koyu perde (açık renk yazı)</option><option value="acik"' . selected($c, 'acik', false) . '>Açık perde (koyu renk yazı)</option></select></td></tr>';
        }
        echo '</tbody></table>';
    }
    $sec = '';
    foreach ($pages[$sel] as $it) {
        $g = isset($it['b']) ? $it['b'] : '';
        if ($g !== $sec) { if ($sec !== '') { echo '</div>'; } echo '<h2>' . esc_html($g) . '</h2><div class="if-mgrid">'; $sec = $g; }
        echo intrafarma_medya_row($it, isset($O[$it['p']]) ? (array) $O[$it['p']] : array());
    }
    if ($sec !== '') { echo '</div>'; }
    echo '<div class="if-save"><button class="button button-primary button-hero">Kaydet</button></div></form>';
    intrafarma_reset_form('intrafarma_reset_medya', 'Bu sayfadaki bütün görselleri ve videoları varsayılana döndür', array('sayfa' => $sel));
    echo '</div>';
}
add_action('admin_post_intrafarma_save_medya', function () {
    intrafarma_admin_guard('intrafarma_save_medya');
    $known = array(); foreach (intrafarma_medya_list() as $it) { $known[$it['p']] = $it; }
    $O = intrafarma_medya_get();
    $in = isset($_POST['m']) && is_array($_POST['m']) ? wp_unslash($_POST['m']) : array();
    foreach ($in as $p => $x) {
        if (!isset($known[$p]) || !is_array($x)) { continue; }
        $u = isset($x['u']) ? esc_url_raw(trim((string) $x['u'])) : '';
        $fp = isset($x['fp']) && preg_match('/^\d{1,3}% \d{1,3}%$/', (string) $x['fp']) ? (string) $x['fp'] : '';
        if ($fp === '50% 50%') { $fp = ''; }
        $r = array(); if ($u !== '') { $r['u'] = $u; } if ($fp !== '') { $r['fp'] = $fp; }
        if ($r) { $O[$p] = $r; } else { unset($O[$p]); }
    }
    update_option('intrafarma_medya', $O);
    if (isset($_POST['veil']) && is_array($_POST['veil'])) {
        $v = array(); foreach (INTRAFARMA_VEIL as $k => $n) { $c = isset($_POST['veil'][$k]) ? sanitize_key($_POST['veil'][$k]) : ''; if (in_array($c, array('koyu', 'acik'), true)) { $v[$k] = $c; } }
        update_option('intrafarma_veil', $v);
    }
    intrafarma_admin_back('intrafarma-medya', array('sayfa' => isset($_POST['sayfa']) ? sanitize_text_field(wp_unslash($_POST['sayfa'])) : '', 'kayit' => 1));
});
add_action('admin_post_intrafarma_reset_medya', function () {
    intrafarma_admin_guard('intrafarma_reset_medya');
    $sel = isset($_POST['sayfa']) ? sanitize_text_field(wp_unslash($_POST['sayfa'])) : '';
    $O = intrafarma_medya_get();
    foreach (intrafarma_medya_list() as $it) { if ($it['s'] === $sel) { unset($O[$it['p']]); } }
    update_option('intrafarma_medya', $O);
    if ($sel === 'Ana sayfa') { delete_option('intrafarma_veil'); }
    intrafarma_admin_back('intrafarma-medya', array('sayfa' => $sel, 'kayit' => 'sifir'));
});

/* ---------- Rakamlar ve bağlantılar ---------- */
function intrafarma_admin_rakam() {
    $e = intrafarma_ek_get(); $D = intrafarma_cms_defaults();
    $R = isset($D['rakam']) && is_array($D['rakam']) ? $D['rakam'] : array();
    intrafarma_admin_head('Rakamlar ve bağlantılar', 'Sitedeki sayaçlar (ana sayfa ve Kurumsal), tanıtım filmi, Regenyal bağlantısı ve kalite belgeleri. Boş bırakılan alan varsayılanı gösterir.');
    echo '<form method="post" action="' . esc_url(admin_url('admin-post.php')) . '" class="if-form">';
    wp_nonce_field('intrafarma_save_rakam');
    echo '<input type="hidden" name="action" value="intrafarma_save_rakam"><h2>Rakamlar</h2><p class="description">Sayı ve isteğe bağlı ek: <code>34+</code>, <code>196+</code>, <code>15</code>. Sayaç animasyonu sayıdan başlar.</p><table class="form-table"><tbody>';
    foreach (INTRAFARMA_RAKAM as $k => $n) {
        $v = isset($e['rakam'][$k]) ? $e['rakam'][$k] : '';
        echo '<tr><th><label for="if_rk_' . $k . '">' . esc_html($n) . '</label></th><td><input id="if_rk_' . $k . '" type="text" class="small-text" name="ek[rakam][' . $k . ']" value="' . esc_attr($v) . '" placeholder="' . esc_attr(isset($R[$k]) ? $R[$k] : '') . '" pattern="\d+[^\d]{0,3}"> <span class="description">varsayılan ' . esc_html(isset($R[$k]) ? $R[$k] : '') . '</span></td></tr>';
    }
    echo '</tbody></table><h2>Tanıtım filmi <span class="if-sub">· Kurumsal</span></h2><table class="form-table"><tbody><tr><th><label for="if_tan">YouTube bağlantısı</label></th><td><input id="if_tan" type="url" class="large-text" name="ek[tanitim]" value="' . esc_attr(isset($e['tanitim']) ? $e['tanitim'] : '') . '" placeholder="https://www.youtube.com/watch?v=…"><p class="description">Doluysa “Filmi izleyin” YouTube videosunu (çerezsiz) oynatır. Boşsa kartta temadaki film oynar. Kartın kapak ve sessiz önizleme videosu: Bölüm medyası → Kurumsal.</p></td></tr></tbody></table>';
    echo '<h2>Regenyal bağlantısı <span class="if-sub">· Kurumsal</span></h2><table class="form-table"><tbody><tr><th><label for="if_ort">Web adresi</label></th><td><input id="if_ort" type="url" class="large-text" name="ek[ortakUrl]" value="' . esc_attr(isset($e['ortakUrl']) ? $e['ortakUrl'] : '') . '" placeholder="https://www.regenyal.eu"></td></tr></tbody></table>';
    echo '<h2>Kalite ve belgeler <span class="if-sub">· ana sayfa ve Kurumsal</span></h2><p class="description">Dört belge hapı. Görsel yüklenince hapta belgenin logosu görünür; “Belge var” işaretliyse “yakında” yazısı kalkar. Adlar Metinler ekranından değişir.</p><table class="form-table"><tbody>';
    for ($i = 0; $i < 4; $i++) {
        $b = isset($e['belge'][$i]) ? $e['belge'][$i] : array();
        echo '<tr><th>' . ($i + 1) . '. belge<br><small>' . esc_html(intrafarma_cms_text('tr', 'ql_n' . ($i + 1)) ?: '') . '</small></th><td>' . intrafarma_orn_media('ek[belge][' . $i . '][img]', isset($b['img']) ? $b['img'] : '', 'Logo') . '<p><label><input type="checkbox" name="ek[belge][' . $i . '][var]" value="1"' . checked(!empty($b['var']), true, false) . '> Belge var</label></p></td></tr>';
    }
    echo '</tbody></table><div class="if-save"><button class="button button-primary button-hero">Kaydet</button></div></form>';
    intrafarma_reset_form('intrafarma_reset_rakam', 'Bu sayfadaki her şeyi varsayılana döndür');
    echo '</div>';
}
add_action('admin_post_intrafarma_save_rakam', function () {
    intrafarma_admin_guard('intrafarma_save_rakam');
    $in = isset($_POST['ek']) && is_array($_POST['ek']) ? wp_unslash($_POST['ek']) : array();
    $out = array('rakam' => array(), 'belge' => array());
    foreach (INTRAFARMA_RAKAM as $k => $n) { $v = isset($in['rakam'][$k]) ? trim(sanitize_text_field($in['rakam'][$k])) : ''; if (preg_match('/^\d+\D{0,3}$/u', $v)) { $out['rakam'][$k] = $v; } }
    foreach (array('tanitim', 'ortakUrl') as $k) { $v = isset($in[$k]) ? esc_url_raw(trim((string) $in[$k])) : ''; if ($v !== '') { $out[$k] = $v; } }
    for ($i = 0; $i < 4; $i++) { $b = isset($in['belge'][$i]) ? $in['belge'][$i] : array(); $out['belge'][] = array('img' => isset($b['img']) ? esc_url_raw(trim((string) $b['img'])) : '', 'var' => !empty($b['var'])); }
    update_option('intrafarma_ek', $out);
    intrafarma_admin_back('intrafarma-rakam', array('kayit' => 1));
});
add_action('admin_post_intrafarma_reset_rakam', function () {
    intrafarma_admin_guard('intrafarma_reset_rakam'); delete_option('intrafarma_ek');
    intrafarma_admin_back('intrafarma-rakam', array('kayit' => 'sifir'));
});
