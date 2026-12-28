<?php
/**
 * Intrafarma 2026 teması.
 * parts/, assets/ ve data/ altındaki dosyalar v2src/build_wp.py ile üretilir; elle düzenlenmez.
 * İçerik (metinler, ürünler, iş ortakları, iletişim) yönetim panelindeki "Intrafarma" menüsünden düzenlenir.
 */
if (!defined('ABSPATH')) { exit; }
define('INTRAFARMA_VER', wp_get_theme()->get('Version'));
define('INTRAFARMA_PAGES', array('uzmanlik' => 'Uzmanlık', 'urunler' => 'Ürünler', 'uretim' => 'Üretim ve özel marka', 'bilim' => 'Bilim', 'guncel' => 'Güncel', 'iletisim' => 'İletişim', 'hakkimizda' => 'Hakkımızda', 'kvkk' => 'KVKK aydınlatma metni'));
define('INTRAFARMA_LANGS', array('tr', 'en', 'es', 'fr', 'ar', 'it', 'ru'));

function intrafarma_uri() { return untrailingslashit(get_template_directory_uri()); }

/** Tasarım sayfasının WordPress'teki kaydı (yalnızca üst düzey, yayımlanmış sayfa) */
function intrafarma_page($slug) {
    $p = get_page_by_path($slug);
    return ($p && $p->post_status === 'publish') ? $p : null;
}

/** Sayfa adresleri. Sayfa kaydı olsun olmasın her zaman çalışan bir adres döner. */
function intrafarma_urls() {
    static $u = null; if ($u !== null) { return $u; }
    $pretty = (string) get_option('permalink_structure') !== '';
    $u = array('home' => home_url('/'));
    foreach (INTRAFARMA_PAGES as $slug => $title) {
        if ($pretty) { $u[$slug] = home_url(user_trailingslashit('/' . $slug)); continue; }
        $p = intrafarma_page($slug);
        $u[$slug] = $p ? get_permalink($p) : add_query_arg('if_sayfa', $slug, home_url('/'));
    }
    return $u;
}

/** İstek yolunun parçaları: site kökü, index.php ve dil öneki (Polylang) ayıklanmış */
function intrafarma_segments() {
    static $s = null; if ($s !== null) { return $s; }
    $path = (string) wp_parse_url(isset($_SERVER['REQUEST_URI']) ? $_SERVER['REQUEST_URI'] : '/', PHP_URL_PATH);
    $base = (string) wp_parse_url(home_url('/'), PHP_URL_PATH);
    if ($base !== '' && $base !== '/' && stripos($path, $base) === 0) { $path = substr($path, strlen($base)); }
    $path = trim(strtolower(rawurldecode($path)), '/');
    $path = preg_replace('#^index\.php/?#', '', $path);
    $seg = $path === '' ? array() : explode('/', $path);
    $s = array('all' => $seg, 'lang' => '');
    if (isset($seg[0], $seg[1]) && $seg[0] === 'language' && in_array($seg[1], INTRAFARMA_LANGS, true)) { $s['lang'] = $seg[1]; $seg = array_slice($seg, 2); }
    elseif (isset($seg[0]) && in_array($seg[0], INTRAFARMA_LANGS, true)) { $s['lang'] = $seg[0]; $seg = array_slice($seg, 1); }
    $s['rest'] = array_values($seg);
    return $s;
}

/**
 * Bu istek hangi tasarım sayfası: 'home', slug ya da ''.
 * Önce adres yoluna bakılır; böylece WordPress'te sayfa kaydı eksik olsa da, dil eklentisi sayfayı gizlese de tasarım açılır.
 */
function intrafarma_view() {
    static $v = null; if ($v !== null) { return $v; }
    if (is_admin()) { return ''; }
    $r = '';
    $q = isset($_GET['if_sayfa']) ? sanitize_key(wp_unslash($_GET['if_sayfa'])) : '';
    $seg = intrafarma_segments(); $rest = $seg['rest'];
    if ($q !== '' && ($q === 'home' || isset(INTRAFARMA_PAGES[$q]))) { $r = $q; }
    elseif (count($rest) === 1 && isset(INTRAFARMA_PAGES[$rest[0]])) { $r = $rest[0]; }
    if (!did_action('wp')) { return $r; }                 // ana sorgu henüz çalışmadı: yalnızca yol bilgisi
    if ($r === '') {
        foreach (array_keys(INTRAFARMA_PAGES) as $slug) { if (is_page($slug)) { $r = $slug; break; } }
    }
    if ($r === '' && is_front_page()) { $r = 'home'; }
    if ($r === '' && !$rest && is_home() && !is_paged()) { $r = 'home'; }
    if ($r === '' && !$rest && is_404() && empty($_GET)) { $r = 'home'; }   // kök adres her koşulda ana sayfadır
    $v = $r;
    return $v;
}

add_action('after_setup_theme', function () { add_theme_support('title-tag'); });

/* Yol üzerinden bulunan sayfa WordPress'e göre "bulunamadı" ise durumu düzelt */
add_action('template_redirect', function () {
    if (intrafarma_view() === '') { return; }
    global $wp_query;
    if ($wp_query->is_404) { $wp_query->is_404 = false; status_header(200); }
}, 0);
add_filter('template_include', function ($t) {
    return intrafarma_view() === '' ? $t : get_template_directory() . '/sayfa.php';
}, 99);
/* Tasarım sayfalarında WordPress ve Polylang adres "düzeltmesi" yapmasın (benzer adlı eski sayfaya atlama, dil öneki ekleme) */
add_filter('redirect_canonical', function ($to) { return intrafarma_view() === '' ? $to : false; }, 99);
add_filter('pll_check_canonical_url', function ($to) { return intrafarma_view() === '' ? $to : false; }, 99);
add_filter('do_redirect_guess_404_permalink', '__return_false');
add_filter('pre_get_document_title', function ($t) {
    $v = intrafarma_view(); if ($v === '') { return $t; }
    list($mt) = intrafarma_meta_get($v); if ($mt !== '') { return $mt; }
    return $v === 'home' ? 'Intrafarma' : INTRAFARMA_PAGES[$v] . ' · Intrafarma';
}, 99);

add_action('wp_enqueue_scripts', function () {
    $v = intrafarma_view(); $u = intrafarma_uri();
    wp_enqueue_style('intrafarma-fonts', $u . '/assets/fonts.css', array(), INTRAFARMA_VER);
    if ($v === '') { wp_enqueue_style('intrafarma-plain', get_stylesheet_uri(), array('intrafarma-fonts'), INTRAFARMA_VER); return; }
    wp_enqueue_style('intrafarma-app', $u . '/assets/app.css', array('intrafarma-fonts'), INTRAFARMA_VER);
    wp_enqueue_script('intrafarma-app1', $u . '/assets/app1.js', array(), INTRAFARMA_VER, true);
    wp_enqueue_script('intrafarma-app2', $u . '/assets/app2.js', array('intrafarma-app1'), INTRAFARMA_VER, true);
    $js = 'window.IF_API=' . wp_json_encode(rest_url('intrafarma/v1/talep'), JSON_UNESCAPED_SLASHES) . ';window.IF_BASE=' . wp_json_encode(intrafarma_media_base() . '/', JSON_UNESCAPED_SLASHES) . ';window.IF_TEMA=' . wp_json_encode($u . '/', JSON_UNESCAPED_SLASHES) . ';window.IF_URLS=' . wp_json_encode(intrafarma_urls())
        . ';window.IF_CK=' . wp_json_encode(intrafarma_ck_config(), JSON_UNESCAPED_SLASHES) . ';';
    $cms = intrafarma_cms_payload();
    $sg = intrafarma_segments();
    if ($sg['lang'] !== '') { $js .= 'window.IF_DIL=' . wp_json_encode($sg['lang']) . ';'; }   // /en/... gibi dil önekli adres
    if (isset($cms['_g'])) { foreach ($cms['_g'] as $gk => $gv) { $js .= 'window.' . $gk . '=' . wp_json_encode($gv, JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE) . ';'; } unset($cms['_g']); }   // listeler (0.7.0): sitenin varsayılanlarından önce
    if ($cms) { $js .= 'window.IF_CMS=' . wp_json_encode($cms, JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE) . ';'; }
    wp_add_inline_script('intrafarma-app1', $js, 'before');
}, 20);

/* Tasarım sayfalarında yalnızca tema dosyaları yüklenir; diğer eklentilerin stil ve betikleri tasarımı bozmasın */
add_action('wp_print_styles', function () {
    if (intrafarma_view() === '' || is_admin()) { return; }
    global $wp_styles;
    foreach ((array) $wp_styles->queue as $h) { if (strpos($h, 'intrafarma-') !== 0) { wp_dequeue_style($h); } }
}, 999);
add_action('wp_print_scripts', function () {
    if (intrafarma_view() === '' || is_admin()) { return; }
    global $wp_scripts;
    foreach ((array) $wp_scripts->queue as $h) { if (strpos($h, 'intrafarma-') !== 0) { wp_dequeue_script($h); } }
}, 999);
add_action('wp_print_footer_scripts', function () {
    if (intrafarma_view() === '') { return; }
    global $wp_scripts;
    foreach ((array) $wp_scripts->queue as $h) { if (strpos($h, 'intrafarma-') !== 0) { wp_dequeue_script($h); } }
}, 1);

/* Hücre modülü: three.js tema içinden, içe aktarma haritasıyla */
add_action('wp_footer', function () {
    if (intrafarma_view() === '') { return; }
    $u = intrafarma_uri();
    $map = array('imports' => array('three' => $u . '/assets/vendor/three.module.js', 'three/addons/' => $u . '/assets/vendor/addons/'));
    echo '<script type="importmap" data-no-optimize="1">' . wp_json_encode($map, JSON_UNESCAPED_SLASHES) . "</script>\n";
    echo '<script type="text/x-cell-module" id="cellMod" data-no-optimize="1" data-src="' . esc_url($u . '/assets/cell.js?v=' . INTRAFARMA_VER) . '"></script>' . "\n";
}, 99);

add_filter('script_loader_tag', function ($tag, $handle) {
    if (strpos($handle, 'intrafarma-') === 0) { $tag = str_replace('<script ', '<script data-no-optimize="1" data-no-minify="1" data-cfasync="false" ', $tag); }
    return $tag;
}, 10, 2);
foreach (array('rocket_exclude_js', 'rocket_exclude_defer_js', 'rocket_delay_js_exclusions', 'litespeed_optimize_js_excludes', 'litespeed_optm_js_defer_exc') as $intrafarma_f) {
    add_filter($intrafarma_f, function ($list) { $list = is_array($list) ? $list : array(); $list[] = 'themes/intrafarma-2026/assets/'; $list[] = 'cellMod'; return $list; });
}

add_filter('show_admin_bar', function ($show) { return is_admin() ? $show : false; });
remove_action('wp_head', 'print_emoji_detection_script', 7);
remove_action('wp_print_styles', 'print_emoji_styles');

/* test adresinde arama motorlarına kapalı */
add_filter('wp_robots', function ($r) {
    $host = isset($_SERVER['HTTP_HOST']) ? strtolower($_SERVER['HTTP_HOST']) : '';
    if (strpos($host, 'test.') === 0 || strpos($host, 'localhost') === 0) { $r['noindex'] = true; $r['nofollow'] = true; }
    return $r;
});

/**
 * Tasarım sayfalarının WordPress kayıtları: eksik olan oluşturulur, var olana dokunulmaz.
 * Tema ilk etkinleştiğinde ve her sürüm güncellemesinde bir kez çalışır.
 */
function intrafarma_ensure_pages() {
    $made = array();
    foreach (INTRAFARMA_PAGES as $slug => $title) {
        $p = intrafarma_page($slug);
        $id = $p ? $p->ID : 0;
        if (!$id) {
            $content = $slug === 'kvkk' ? intrafarma_kvkk_default() : '<!-- Bu sayfanın içeriği Intrafarma menüsünden düzenlenir. -->';
            $id = wp_insert_post(array('post_type' => 'page', 'post_status' => 'publish', 'post_title' => $title, 'post_name' => $slug,
                'post_content' => $content));
            if ($id && !is_wp_error($id)) { $made[] = $slug; } else { $id = 0; }
        }
        // Polylang: dili atanmamış sayfa gizlenir; varsayılan dili ata
        if ($id && function_exists('pll_get_post_language') && function_exists('pll_set_post_language') && function_exists('pll_default_language')) {
            if (!pll_get_post_language($id)) { $d = pll_default_language(); if ($d) { pll_set_post_language($id, $d); } }
        }
    }
    // KVKK sayfası: içeriği panelde elle değiştirilmemişse temadaki güncel imzalı metne geçer; değiştirilmişse dokunulmaz (0.7.1)
    $k = intrafarma_page('kvkk');
    if ($k) {
        $yeni = in_array('kvkk', $made, true); $md = (string) get_option('intrafarma_kvkk_md5');
        if ($yeni || ($md !== '' ? $md === md5((string) $k->post_content) : $k->post_date_gmt === $k->post_modified_gmt)) {
            if (!$yeni) { wp_update_post(array('ID' => $k->ID, 'post_content' => wp_slash(intrafarma_kvkk_default()))); }
            clean_post_cache($k->ID); update_option('intrafarma_kvkk_md5', md5((string) get_post($k->ID)->post_content), false);
        }
    }
    update_option('intrafarma_pages_ver', INTRAFARMA_VER);
    return $made;
}
add_action('after_switch_theme', 'intrafarma_ensure_pages');
add_action('init', function () { if (get_option('intrafarma_pages_ver') !== INTRAFARMA_VER) { intrafarma_ensure_pages(); } }, 20);

/** Önbellek eklentilerini temizler (içerik kaydedilince site hemen güncellensin) */
function intrafarma_purge_cache() {
    if (function_exists('wpo_cache_flush')) { wpo_cache_flush(); }
    if (function_exists('rocket_clean_domain')) { rocket_clean_domain(); }
    if (function_exists('w3tc_flush_all')) { w3tc_flush_all(); }
    if (function_exists('wp_cache_clear_cache')) { wp_cache_clear_cache(); }
    if (class_exists('autoptimizeCache')) { autoptimizeCache::clearall(); }
    do_action('litespeed_purge_all');
    wp_cache_flush();
}

require get_template_directory() . '/inc/cerez.php';
require get_template_directory() . '/inc/icerik.php';
require get_template_directory() . '/inc/listeler.php';
require get_template_directory() . '/inc/yonlendirme.php';
require get_template_directory() . '/inc/talep.php';
require get_template_directory() . '/inc/editor.php';
require get_template_directory() . '/inc/medya.php';
require get_template_directory() . '/inc/yazilar.php';

/** KVKK metninin varsayılanı (imzalı metin, tema içinde) */
function intrafarma_kvkk_default() {
    $f = get_template_directory() . '/parts/kvkk.html';
    return file_exists($f) ? (string) file_get_contents($f) : '';
}
/**
 * KVKK metni: WordPress'teki "KVKK aydınlatma metni" sayfasının içeriği.
 * Sayfa yoksa ya da içeriği boşsa temadaki imzalı metin gösterilir. İçindekiler listesi başlıklardan kendiliğinden oluşur.
 */
function intrafarma_kvkk_html() {
    $p = intrafarma_page('kvkk');
    $c = $p ? trim((string) $p->post_content) : '';
    if ($c === '' || strpos($c, '<!-- Bu sayfanın') === 0) { return intrafarma_kvkk_default(); }
    $c = has_blocks($c) ? do_blocks($c) : wpautop($c);
    return do_shortcode($c);
}

/* ===================== Medya paketi (0.7.0) =====================
 * Videolar ve görseller 60 MB'ı aştığı için ayrı pakettedir: wp-content/uploads/intrafarma-medya/media/...
 * Tema güncellemesi bu klasöre dokunmaz. Tema klasöründe media/ varsa (tek paket) o kullanılır.
 */
function intrafarma_media_dir() { $u = wp_upload_dir(null, false); return trailingslashit($u['basedir']) . 'intrafarma-medya'; }
function intrafarma_media_base() {
    static $b = null; if ($b !== null) { return $b; }
    if (is_dir(get_template_directory() . '/media/video')) { return $b = intrafarma_uri(); }
    $u = wp_upload_dir(null, false);
    return $b = untrailingslashit(set_url_scheme(trailingslashit($u['baseurl']) . 'intrafarma-medya'));
}
/** Paketteki yolun tam adresi: media/… medya paketinde, assets/… temada (0.7.1: yönlendirmesiz, nginx sunucularda da çalışır) */
function intrafarma_yol($p) {
    $p = (string) $p;
    if (preg_match('#^media/[\w./?=&-]+$#', $p)) { return intrafarma_media_base() . '/' . $p; }
    if (preg_match('#^assets/[\w./-]+$#', $p)) { return intrafarma_uri() . '/' . $p; }
    return $p;
}
/** Medya paketindeki dosya var mı (media/… yolu) */
function intrafarma_yol_var($p) {
    $p = strtok((string) $p, '?');
    return is_file(get_template_directory() . '/' . $p) || is_file(intrafarma_media_dir() . '/' . $p);
}
/* eski önbelleklenmiş sayfaların tema adresinden istediği medya dosyası (…/themes/intrafarma-2026/media/…) paketteki adrese gönderilir */
add_action('init', function () {
    $path = (string) parse_url(isset($_SERVER['REQUEST_URI']) ? $_SERVER['REQUEST_URI'] : '', PHP_URL_PATH);
    $tp = (string) parse_url(intrafarma_uri(), PHP_URL_PATH) . '/media/';
    if (strpos($path, $tp) !== 0) { return; }
    $rel = substr($path, strlen($tp));
    if (!preg_match('#^[\w./-]+$#', $rel) || strpos($rel, '..') !== false || !is_file(intrafarma_media_dir() . '/media/' . $rel)) { return; }
    $q = isset($_SERVER['QUERY_STRING']) && $_SERVER['QUERY_STRING'] !== '' ? '?' . $_SERVER['QUERY_STRING'] : '';
    header('Cache-Control: public, max-age=31536000');
    wp_redirect(intrafarma_media_base() . '/media/' . $rel . $q, 301); exit;
}, 0);
/* panel: medya paketini açma (zip dosyası Ortam Kütüphanesi'ne ya da wp-content/uploads/ klasörüne yüklenmiş olmalı) */
function intrafarma_media_zip() {
    $u = wp_upload_dir(null, false); $c = glob(trailingslashit($u['basedir']) . 'intrafarma-medya-*.zip') ?: array();
    foreach (get_posts(array('post_type' => 'attachment', 'post_mime_type' => 'application/zip', 'posts_per_page' => 20, 's' => 'intrafarma-medya')) as $a) { $f = get_attached_file($a->ID); if ($f && is_file($f)) { $c[] = $f; } }
    usort($c, function ($a, $b) { return strnatcmp(basename($b), basename($a)) ?: filemtime($b) - filemtime($a); }); return $c ? $c[0] : '';   // klasörü ne olursa olsun en yeni sürüm (0.7.3)
}
function intrafarma_media_ok() { return is_dir(get_template_directory() . '/media/video') || is_dir(intrafarma_media_dir() . '/media/video'); }
add_action('admin_notices', function () {
    if (intrafarma_media_ok() || !current_user_can('manage_options')) { return; }
    echo '<div class="notice notice-warning"><p><b>Intrafarma: medya paketi kurulu değil.</b> Sitedeki videolar ve görseller görünmez. <a href="' . esc_url(admin_url('admin.php?page=intrafarma-medya-paketi')) . '">Medya paketini kur</a></p></div>';
});
add_action('admin_menu', function () {
    add_submenu_page('intrafarma', 'Medya paketi', 'Medya paketi', 'manage_options', 'intrafarma-medya-paketi', function () {
        $z = intrafarma_media_zip(); $ver = is_file(intrafarma_media_dir() . '/SURUM.txt') ? trim((string) file_get_contents(intrafarma_media_dir() . '/SURUM.txt')) : '';
        echo '<div class="wrap if-wrap"><h1>Medya paketi</h1><p class="if-lede">Sitenin videoları, ürün görselleri ve 3D dosyaları <code>intrafarma-medya-SÜRÜM.zip</code> paketindedir. Paket <code>wp-content/uploads/intrafarma-medya/</code> klasörüne açılır; tema güncellemesi bu klasöre dokunmaz.</p>';
        if (isset($_GET['kayit'])) { echo '<div class="notice notice-' . ($_GET['kayit'] === '1' ? 'success' : 'error') . '"><p>' . ($_GET['kayit'] === '1' ? 'Medya paketi açıldı.' : 'Paket açılamadı: ' . esc_html(sanitize_text_field(wp_unslash($_GET['kayit'])))) . '</p></div>'; }
        echo '<p>Durum: <b>' . (intrafarma_media_ok() ? 'kurulu' . ($ver ? ' (' . esc_html($ver) . ')' : '') : 'kurulu değil') . '</b></p>';
        echo '<p>Bulunan paket: <b>' . ($z ? esc_html(basename($z)) : 'yok') . '</b>. Paketi <b>Ortam → Yeni ekle</b> ile yükleyin (yükleme sınırı yetmezse hosting dosya yöneticisiyle <code>wp-content/uploads/</code> içine koyun), sonra aşağıdaki düğmeye basın.</p>';
        if ($z) { echo '<form method="post" action="' . esc_url(admin_url('admin-post.php')) . '">'; wp_nonce_field('intrafarma_media_unzip'); echo '<input type="hidden" name="action" value="intrafarma_media_unzip"><button class="button button-primary">Paketi aç</button></form>'; }
        echo '</div>';
    });
}, 30);
add_action('admin_post_intrafarma_media_unzip', function () {
    if (!current_user_can('manage_options')) { wp_die('Yetki yok'); }
    check_admin_referer('intrafarma_media_unzip');
    require_once ABSPATH . 'wp-admin/includes/file.php'; WP_Filesystem();
    $z = intrafarma_media_zip(); $u = wp_upload_dir(null, false);
    $r = $z ? unzip_file($z, $u['basedir']) : new WP_Error('yok', 'paket bulunamadı');
    wp_safe_redirect(admin_url('admin.php?page=intrafarma-medya-paketi&kayit=' . rawurlencode(is_wp_error($r) ? $r->get_error_message() : '1'))); exit;
});

/** Gövdede tüm sayfaların görünümleri vardır; açılan sayfanın dışındakilerde görsel "lazy" olur (gizli olduğu için hiç inmez). Tasarım değişmez. */
function intrafarma_lazy_other_views($body, $page) {
    $V = array('home' => 'vHome', 'urunler' => 'vUrunler', 'hakkimizda' => 'vHakkimizda', 'uzmanlik' => 'vUzmanlik', 'uretim' => 'vUretim', 'bilim' => 'vBilim', 'guncel' => 'vGuncel', 'iletisim' => 'vIletisim', 'kvkk' => 'vYasal');
    $cur = isset($V[$page]) ? $V[$page] : 'vHome';
    if (!preg_match_all('/<div (?:class="view" )?id="(v[A-Z]\w+)"/', $body, $m, PREG_OFFSET_CAPTURE)) { return $body; }
    $marks = array(); foreach ($m[1] as $x) { $marks[] = array($x[1], $x[0]); }
    return preg_replace_callback('/<img\b[^>]*>/', function ($im) use ($marks, $cur) {
        $v = ''; foreach ($marks as $mk) { if ($mk[0] < $im[0][1]) { $v = $mk[1]; } }
        if ($v === '' || $v === $cur || ($cur === 'vUzmanlik' && $v === 'vAlan')) { return $im[0][0]; }
        $t = preg_replace('/\s(loading|fetchpriority)="[^"]*"/', '', $im[0][0]);
        return substr($t, 0, 4) . ' loading="lazy"' . substr($t, 4);
    }, $body, -1, $cnt, PREG_OFFSET_CAPTURE);
}

/** Sayfa başlığı, açıklaması ve paylaşım etiketleri (data/meta.json: GitHub sürümüyle aynı). SEO eklentisi varsa eklenti basar. */
function intrafarma_meta_get($page) {
    static $m = null;
    if ($m === null) { $f = get_template_directory() . '/data/meta.json'; $m = is_readable($f) ? json_decode((string) file_get_contents($f), true) : array(); if (!is_array($m)) { $m = array(); } }
    return isset($m[$page]) ? $m[$page] : array('', '');
}
function intrafarma_meta($page) {
    if (defined('WPSEO_VERSION') || defined('RANK_MATH_VERSION') || defined('SEOPRESS_VERSION') || defined('AIOSEO_VERSION')) { return; }
    list($t, $d) = intrafarma_meta_get($page); if ($t === '') { return; }
    $u = intrafarma_urls(); $url = $page === 'home' ? home_url('/') : $u[$page]; $img = intrafarma_media_base() . '/media/gorsel/paylasim.jpg';
    $p = function ($k, $v, $a = 'property') { echo '<meta ' . $a . '="' . $k . '" content="' . esc_attr($v) . '">' . "\n"; };
    $p('description', $d, 'name'); $p('og:type', 'website'); $p('og:site_name', 'Intrafarma'); $p('og:locale', 'tr_TR'); $p('og:title', $t); $p('og:description', $d);
    $p('og:url', $url); $p('og:image', $img); $p('og:image:width', '1200'); $p('og:image:height', '630');
    $p('twitter:card', 'summary_large_image', 'name'); $p('twitter:title', $t, 'name'); $p('twitter:description', $d, 'name'); $p('twitter:image', $img, 'name');
}

/** Tasarım sayfasını basar */
function intrafarma_render($page) {
    $body = file_get_contents(get_template_directory() . '/parts/body.html');
    $u = intrafarma_urls();
    $body = intrafarma_medya_apply($body);   // panelde değiştirilen görsel/video dosyaları ve slayt perdeleri
    $body = str_replace('{{KVKK}}', intrafarma_kvkk_html(), $body);   // önce: varsayılan metindeki {{U:...}} bağlantıları da çözülsün
    $body = str_replace('{{THEME}}/media/', esc_url(intrafarma_media_base()) . '/media/', $body);   // medya ayrı paketteyse uploads/intrafarma-medya
    $body = str_replace('{{THEME}}', esc_url(intrafarma_uri()), $body);
    $body = intrafarma_lazy_other_views($body, $page);   // 0.7.0 açılış hızı: başka sayfa görünümlerindeki görseller ilk yüklemede inmez
    $body = preg_replace_callback('/\{\{U:([a-z]+)\}\}/', function ($m) use ($u) { return esc_url(isset($u[$m[1]]) ? $u[$m[1]] : home_url('/')); }, $body);
    ?><!doctype html>
<html lang="tr" data-page="<?php echo esc_attr($page); ?>">
<head>
<meta charset="<?php bloginfo('charset'); ?>">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<link rel="icon" type="image/png" href="<?php echo esc_url(intrafarma_uri() . '/assets/favicon.png'); ?>">
<link rel="preload" href="<?php echo esc_url(intrafarma_uri() . '/assets/fonts/poppins-latin-700-normal.woff2'); ?>" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="<?php echo esc_url(intrafarma_uri() . '/assets/fonts/poppins-latin-400-normal.woff2'); ?>" as="font" type="font/woff2" crossorigin>
<?php intrafarma_meta($page); wp_head(); ?>
</head>
<body>
<?php echo $body; ?>
<?php wp_footer(); ?>
</body>
</html>
<?php
}

/* WP-Optimize: tema dosyaları birleştirilip küçültülmesin (küçültücü tema kodunu bozuyor, sayfa boş kalıyordu) */
add_filter('wp-optimize-minify-default-exclusions', function ($ex) {
    $ex = is_array($ex) ? $ex : array();
    $ex[] = '/themes/intrafarma-2026/';
    return $ex;
});
