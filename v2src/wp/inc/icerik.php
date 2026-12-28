<?php
if (!defined('ABSPATH')) { exit; }
/* ===================== İçerik yönetimi =====================
 * Yönetim panelinde "Intrafarma" menüsü: Metinler (7 dil), Ürünler, İş ortakları, İletişim ve sosyal medya.
 * Burada kaydedilen her şey sitedeki varsayılan içeriğin üzerine yazılır; hiçbir şey kaydedilmemişse
 * tema kendi varsayılanlarıyla (data/varsayilan.json) çalışır. Kod bilgisi gerekmez.
 */
define('INTRAFARMA_CAP', 'intrafarma_icerik');   // yönetici ve Intrafarma Editör (inc/editor.php)
define('INTRAFARMA_LANG_NAMES', array('tr' => 'Türkçe', 'en' => 'English', 'es' => 'Español', 'fr' => 'Français', 'ar' => 'العربية', 'it' => 'Italiano', 'ru' => 'Русский'));
define('INTRAFARMA_GROUPS', array('Ana sayfa', 'Menü', 'Uzmanlık', 'Ürünler', 'Üretim', 'Bilim', 'Güncel', 'İletişim', 'Hakkımızda',
    'Sağlık çalışanı girişi', 'Sağlık çalışanları alanı (Pro)', 'Alt bilgi', 'Çerez bandı ve video'));
/* iletişim bilgileri ayrı sayfadan yönetilir */
define('INTRAFARMA_TX_SKIP', array('il_av', 'il_tv', 'il_mv'));

/* ---------- veri ---------- */
function intrafarma_cms_defaults() {
    static $d = null; if ($d !== null) { return $d; }
    $f = get_template_directory() . '/data/varsayilan.json';
    $d = is_readable($f) ? json_decode((string) file_get_contents($f), true) : array();
    if (!is_array($d)) { $d = array(); }
    $d += array('langs' => INTRAFARMA_LANGS, 'tx' => array(), 'grp' => array(), 'prods' => array(), 'partners' => array(), 'axca' => array());
    return $d;
}
function intrafarma_cms_tx() { $o = get_option('intrafarma_tx'); return is_array($o) ? $o : array(); }
/** Bir metnin şu anki değeri (panelde değiştirilmişse o, değilse varsayılan) */
function intrafarma_cms_text($lang, $key) {
    $o = intrafarma_cms_tx(); if (isset($o[$lang][$key])) { return $o[$lang][$key]; }
    $d = intrafarma_cms_defaults(); return isset($d['tx'][$lang][$key]) ? $d['tx'][$lang][$key] : '';
}
function intrafarma_cms_prods() {
    $o = get_option('intrafarma_prods');
    if (is_array($o) && $o) {
        // 0.7.0 ve öncesinde kaydedilen satırlar (n0 alanı yok): sonradan gelen uygulama videoları, klinik alanlar ve etiket boşsa temadan tamamlanır
        $d = intrafarma_cms_defaults(); $by = array(); foreach ($d['prods'] as $x) { $by[$x['n']] = $x; }
        foreach ($o as &$r) {
            if (isset($r['n0']) || !isset($by[$r['n']])) { continue; }
            foreach (array('videolar', 'ca', 'etk') as $k) { if (empty($r[$k]) && !empty($by[$r['n']][$k])) { $r[$k] = $by[$r['n']][$k]; } }
            $r['n0'] = $r['n'];
        }
        unset($r);
        return array_values($o);
    }
    $d = intrafarma_cms_defaults(); return $d['prods'];
}
function intrafarma_cms_partners() {
    $o = get_option('intrafarma_partners'); if (is_array($o) && $o) { return array_values($o); }
    $d = intrafarma_cms_defaults(); return $d['partners'];
}
function intrafarma_cms_set_defaults() {
    // sitede görünen adres, telefon ve e-posta panelde de dolu gelir (0.7.1)
    $t = function ($k) { return trim(html_entity_decode(wp_strip_all_tags(preg_replace('#<br\s*/?>#', "\n", intrafarma_cms_text('tr', $k))), ENT_QUOTES, 'UTF-8')); };
    return array('adres' => $t('il_av'), 'telefon' => $t('il_tv'), 'eposta' => $t('il_mv'), 'katalog_tr' => '', 'katalog_en' => '',
        'instagram' => 'https://www.instagram.com/intrafarma.official/', 'facebook' => 'https://www.facebook.com/intrafarma.com.tr/',
        'linkedin' => 'https://www.linkedin.com/company/intrafarma-ila-/', 'youtube' => 'https://www.youtube.com/@intrafarmasaglik');
}
function intrafarma_cms_set() { $o = get_option('intrafarma_set'); return is_array($o) ? $o + intrafarma_cms_set_defaults() : intrafarma_cms_set_defaults(); }
/** İş ortağı logosunun adresi: tema dosyası anahtarı ya da ortam kütüphanesi adresi */
function intrafarma_partner_img($f) {
    return preg_match('/^[a-z0-9-]+$/', (string) $f) ? (intrafarma_yol_var('media/ortaklar/' . $f . '.webp') ? intrafarma_yol('media/ortaklar/' . $f . '.webp') : '') : (string) $f;
}

/** "/wp-content/uploads/..." gibi site içi yolu tam adrese çevirir (alt klasöre kurulumda da çalışsın) */
function intrafarma_media_url($u) {
    $u = (string) $u;
    // temanın kendi görselleri: tema klasörü başka adla yüklenmiş olsa da doğru adrese gider
    if (strpos($u, '/wp-content/themes/intrafarma-2026/') === 0) { return get_template_directory_uri() . '/' . substr($u, strlen('/wp-content/themes/intrafarma-2026/')); }
    if (strpos($u, '/wp-content/') === 0) { return content_url(substr($u, strlen('/wp-content'))); }
    return $u;
}
/** Siteye gönderilen içerik (window.IF_CMS). Panelde hiçbir şey değişmemişse boş döner. */
function intrafarma_cms_payload() {
    $out = array();
    $portfolio = get_theme_mod('intrafarma_home_product_image', '');
    if ($portfolio) { $out['home_product_image'] = esc_url_raw(intrafarma_media_url($portfolio)); }
    $tx = array_filter(array_map(function ($a) { return is_array($a) ? array_filter($a, 'strlen') : array(); }, intrafarma_cms_tx()));
    if ($tx) { $out['tx'] = $tx; }
    $out['prods'] = array_values(array_filter(array_map(function ($p) { if (!empty($p['cop'])) { return null; } if (!empty($p['img'])) { $p['img'] = intrafarma_media_url($p['img']); } foreach (array('v', 'kutu3d', 'on3d', 'ic3d', 'model3d') as $mk) { if (!empty($p[$mk])) { $p[$mk] = intrafarma_media_url($p[$mk]); } } if (!empty($p['docs'])) { foreach ($p['docs'] as &$dc) { if (!empty($dc['url'])) { $dc['url'] = intrafarma_yol(intrafarma_media_url($dc['url'])); } } unset($dc); } return $p; }, array_values(intrafarma_cms_prods()))));
    $pt = get_option('intrafarma_partners');
    if (is_array($pt) && $pt) {
        $out['partners'] = array_values(array_map(function ($x) { return array($x['f'], $x['n'], isset($x['u']) ? $x['u'] : '', !empty($x['dk'])); }, array_filter($pt, function ($x) { return empty($x['gz']); })));
    }
    $s = get_option('intrafarma_set');
    if (is_array($s)) { foreach (array('katalog_tr', 'katalog_en') as $kk) { if (!empty($s[$kk])) { $s[$kk] = intrafarma_media_url($s[$kk]); } } $out['set'] = $s; }
    $o = get_option('intrafarma_orn');
    if (is_array($o) && $o) { $out['orn'] = intrafarma_orn_public($o); }
    intrafarma_medya_payload($out);
    $out['_g'] = intrafarma_prods_extra($out) + intrafarma_lists_payload($out);
    return $out;
}

/** Ürünlerin 0.7.0 alanları: gizli ürün hiç gönderilmez; ad yanı etiket, blok görünürlüğü, Pro açıklaması */
function intrafarma_prods_extra(&$out) {
    $g = array('IF_ETK71' => new stdClass()); $etk = array(); $tx = isset($out['tx']) && is_array($out['tx']) ? $out['tx'] : array();
    $prods = array(); $i = 0; $sla = array();
    foreach (isset($out['prods']) ? $out['prods'] : array() as $p) {
        if (!empty($p['gz'])) { continue; }
        $n = $p['n'];
        if (!empty($p['etk']['tr'])) { $k = 'l77_etk_' . $i; foreach (INTRAFARMA_LANGS as $l) { $tx[$l][$k] = intrafarma_l7($p['etk'], $l); } $etk[$n] = $k; }
        if (!empty($p['pd']['tr'])) { $k = 'l77_pd_' . $i; foreach (INTRAFARMA_LANGS as $l) { $tx[$l][$k] = intrafarma_l7($p['pd'], $l); } $out['pd'][$n] = $k; }
        if (!empty($p['blk'])) { $out['blk'][$n] = $p['blk']; }
        if (!empty($p['n0']) && $p['n0'] !== $n) { $sla[$n] = intrafarma_slug($p['n0']); } else { unset($p['n0']); }   // adı değişen ürün: adresi, metinleri ve görselleri korunur
        unset($p['gz'], $p['etk'], $p['pd'], $p['blk'], $p['cop']);
        $prods[] = $p; $i++;
    }
    $out['prods'] = $prods; $out['tx'] = $tx;
    if ($etk) { $g['IF_ETK71'] = $etk; }
    $dd = intrafarma_cms_defaults(); if (!empty($dd['ifimg'])) { $g['IF_IMG'] = array_map('intrafarma_yol', $dd['ifimg']); }
    if ($sla) { $g['IF_SLA'] = $sla; }   // ürün görselleri (paketteki yerel dosyalar)
    $g['IF_BD_IDDIA_ACIK'] = (bool) get_option('intrafarma_bd_acik', false);
    if (isset($out['partners'])) { $g['IF_PT50'] = $out['partners']; }
    return $g;
}

/* 3D model (.glb) yükleme: yalnız içerik yetkisi olan kullanıcılar */
add_filter('upload_mimes', function ($m) { if (current_user_can(INTRAFARMA_CAP)) { $m['glb'] = 'model/gltf-binary'; } return $m; });
add_filter('wp_check_filetype_and_ext', function ($r, $file, $name) {
    if (empty($r['type']) && preg_match('/\.glb$/i', (string) $name) && current_user_can(INTRAFARMA_CAP) && @file_get_contents($file, false, null, 0, 4) === 'glTF') { $r['ext'] = 'glb'; $r['type'] = 'model/gltf-binary'; }
    return $r;
}, 10, 3);

/* ---------- menü ---------- */
add_action('admin_menu', function () {
    add_menu_page('Intrafarma', 'Intrafarma', INTRAFARMA_CAP, 'intrafarma', 'intrafarma_admin_home', 'dashicons-edit-page', 3);
    add_submenu_page('intrafarma', 'Başlangıç ve yardım', 'Başlangıç ve yardım', INTRAFARMA_CAP, 'intrafarma', 'intrafarma_admin_home');
    add_submenu_page('intrafarma', 'Metinler', 'Metinler', INTRAFARMA_CAP, 'intrafarma-metinler', 'intrafarma_admin_tx');
    add_submenu_page('intrafarma', 'Ürünler', 'Ürünler', INTRAFARMA_CAP, 'intrafarma-urunler', 'intrafarma_admin_prods');
    add_submenu_page('intrafarma', 'İş ortakları', 'İş ortakları', INTRAFARMA_CAP, 'intrafarma-ortaklar', 'intrafarma_admin_partners');
    add_submenu_page('intrafarma', 'Bölüm görselleri', 'Bölüm görselleri', INTRAFARMA_CAP, 'intrafarma-bolumler', 'intrafarma_admin_orn');
    add_submenu_page('intrafarma', 'İletişim ve sosyal medya', 'İletişim ve sosyal medya', INTRAFARMA_CAP, 'intrafarma-iletisim', 'intrafarma_admin_set');
});
add_action('admin_enqueue_scripts', function ($hook) {
    if (strpos((string) $hook, 'intrafarma') === false) { return; }
    wp_enqueue_media(); wp_enqueue_script('jquery-ui-sortable');
    wp_enqueue_style('intrafarma-admin', intrafarma_uri() . '/inc/admin.css', array(), INTRAFARMA_VER);
    wp_enqueue_script('intrafarma-admin', intrafarma_uri() . '/inc/admin.js', array('jquery', 'jquery-ui-sortable'), INTRAFARMA_VER, true);
});

function intrafarma_admin_url($page, $args = array()) { return add_query_arg(array('page' => $page) + $args, admin_url('admin.php')); }
function intrafarma_admin_head($title, $lede) {
    echo '<div class="wrap if-wrap"><h1>' . esc_html($title) . '</h1><p class="if-lede">' . wp_kses_post($lede) . '</p>';
    if (isset($_GET['kayit'])) {
        $m = array('1' => 'Kaydedildi. Değişiklik sitede yayında.', 'sifir' => 'Varsayılan içeriğe dönüldü.');
        $k = sanitize_key($_GET['kayit']);
        echo '<div class="notice notice-success is-dismissible"><p><b>' . esc_html(isset($m[$k]) ? $m[$k] : $m['1']) . '</b> <a href="' . esc_url(home_url('/')) . '" target="_blank" rel="noopener">Siteyi aç ↗</a></p></div>';
    }
}
function intrafarma_admin_guard($action) {
    if (!current_user_can(INTRAFARMA_CAP)) { wp_die('Bu işlem için yetkiniz yok.'); }
    check_admin_referer($action);
}
function intrafarma_admin_back($page, $args = array()) {
    intrafarma_purge_cache();
    wp_safe_redirect(intrafarma_admin_url($page, $args)); exit;
}

/* ---------- Başlangıç ve yardım ---------- */
function intrafarma_admin_home() {
    intrafarma_admin_head('Intrafarma içerik yönetimi', 'Sitedeki yazıları, ürünleri, iş ortaklarını ve iletişim bilgilerini buradan değiştirirsiniz. Kod bilgisi gerekmez; kaydettiğiniz değişiklik hemen yayına girer.');
    $cards = array(
        array('intrafarma-metinler', 'Metinler', 'Sitedeki tüm başlık, paragraf ve düğme yazıları, 7 dilde. Boş bırakılan dilde Türkçesi görünür.', 'dashicons-editor-textcolor'),
        array('intrafarma-urunler', 'Ürünler', 'Ürün ekleme, silme, sıralama; ad, kategori, görsel ve açıklama.', 'dashicons-products'),
        array('intrafarma-ortaklar', 'İş ortakları', 'Ana sayfa ve Hakkımızda\'daki logo şeridi: logo, ad ve web adresi.', 'dashicons-groups'),
        array('intrafarma-medya', 'Bölüm medyası', 'Sayfalardaki tüm görseller ve videolar (açılış slaytları dahil): yerinde değiştirme, odak noktası, varsayılana dönme.', 'dashicons-format-video'),
        array('intrafarma-rakam', 'Rakamlar ve bağlantılar', 'Sayaçlar (15 / 20+ / 35+ / 299+; ürün sayısı otomatik), tanıtım filmi YouTube bağlantısı, Regenyal adresi, kalite belgeleri.', 'dashicons-chart-bar'),
        array('edit.php', 'Yazılar', 'Basında Biz, Haberler, Videolar, Güncel, Bilimsel Platform, Hekim Röportajı, Makale Özeti. Kartlar sitede kendiliğinden dolar.', 'dashicons-admin-post'),
        array('intrafarma-bolumler', 'Bölüm görselleri', 'Klinik alan ve üretim fotoğrafları, danışma kurulu fotoğrafları, yazı kapakları, tanıtım filmi; kart sayıları ve "Örnektir" etiketi.', 'dashicons-format-gallery'),
        array('intrafarma-talepler', 'Talepler', 'Sitedeki belge ve bilgi talepleri; e-postanın gideceği adres. Yanıtı siz elle gönderirsiniz.', 'dashicons-email-alt'),
        array('intrafarma-l-hekim', 'Hekimler', 'Danışma kurulu: fotoğraf, ad, uzmanlık; ana sayfada en fazla 4.', 'dashicons-businessperson'),
        array('intrafarma-l-etkinlik', 'Etkinlik, duyuru, video', 'Medya Merkezi listeleri. Boş liste sitede boşluk bırakmaz.', 'dashicons-calendar-alt'),
        array('intrafarma-l-sss-bilim', 'Soru-cevap ve belgeler', 'Sık sorulan sorular (Bilimsel Platform, Kurumsal) ve Pro belge listesi.', 'dashicons-editor-help'),
        array('intrafarma-l-slayt', 'Açılış slaytları ve klinik alanlar', 'Slayt metinleri, sırası ve görünürlüğü; klinik alan adları ve görünürlüğü.', 'dashicons-images-alt2'),
        array('intrafarma-iletisim', 'İletişim ve sosyal medya', 'Adres, telefon, e-posta ve sosyal medya bağlantıları.', 'dashicons-location'),
    );
    echo '<div class="if-cards">';
    foreach ($cards as $c) {
        echo '<a class="if-card" href="' . esc_url(strpos($c[0], '.php') ? admin_url($c[0]) : intrafarma_admin_url($c[0])) . '"><span class="dashicons ' . esc_attr($c[3]) . '"></span><b>' . esc_html($c[1]) . '</b><span>' . esc_html($c[2]) . '</span></a>';
    }
    echo '</div>';
    $u = intrafarma_urls();
    echo '<h2>Sitenin sayfaları</h2><p>Sayfaların tasarımı temadan gelir; içerikleri bu menüden düzenlenir. <b>Sayfalar</b> menüsündeki aynı adlı kayıtları silmeyin, içlerine yazı yazmanıza gerek yoktur.</p><ul class="if-pages">';
    echo '<li><a href="' . esc_url($u['home']) . '" target="_blank" rel="noopener">Ana sayfa ↗</a></li>';
    foreach (INTRAFARMA_PAGES as $slug => $title) { echo '<li><a href="' . esc_url($u[$slug]) . '" target="_blank" rel="noopener">' . esc_html($title) . ' ↗</a></li>'; }
    echo '</ul>';
    ?>
    <h2>Nasıl yapılır</h2>
    <div class="if-help">
      <details open><summary>Sitedeki bir yazıyı değiştirmek</summary>
        <ol><li>Sitede değiştirmek istediğiniz cümleyi kopyalayın.</li><li><b>Intrafarma → Metinler</b>'e girin, üstteki <b>arama kutusuna</b> yapıştırıp Ara'ya basın.</li><li>Çıkan kutudaki yazıyı düzeltin ve <b>Kaydet</b>'e basın.</li><li>Diğer diller için üstteki dil sekmesini değiştirip aynı işlemi yapın. Soldaki sütun Türkçesini gösterir.</li></ol>
        <p>Kutuyu boşaltıp kaydederseniz yazı ilk haline döner. <code>{n}</code> gibi süslü parantezli parçalar otomatik dolan yerlerdir (sayı, ürün adı); silmeyin. <code>&lt;em&gt;sözcük&lt;/em&gt;</code> arasındaki sözcük başlıkta renkli görünür.</p></details>
      <details><summary>Ürün eklemek ya da düzenlemek</summary>
        <ol><li><b>Intrafarma → Ürünler</b>'e girin.</li><li>Yeni ürün için en alttaki <b>Ürün ekle</b>'ye basın; var olan ürünü düzenlemek için adına tıklayın.</li><li>Ad ve kategori zorunludur. Görsel ve açıklama isteğe bağlıdır; açıklama boşsa sitede genel bir tanıtım cümlesi görünür.</li><li><b>Erişim</b>: "Herkese açık" ürünlerin bilgisi tüm ziyaretçilere, diğerlerininki yalnızca sağlık profesyoneli girişi yapanlara gösterilir.</li><li>Sırayı ↑ ↓ ile değiştirin, <b>Kaydet</b>'e basın.</li></ol>
        <p>Sitede hazır gelen ürünlerin adını değiştirebilirsiniz; sayfa adresi, hazır metinleri ve görselleri yerinde kalır. <b>Klinik alanlar</b> kutularında sitedeki işaretler hazır gelir. <b>Pro açıklaması</b> yalnız sağlık profesyoneli alanında görünür.</p></details>
      <details><summary>İş ortağı logosu eklemek</summary>
        <ol><li><b>Intrafarma → İş ortakları</b>'na girin, <b>İş ortağı ekle</b>'ye basın.</li><li><b>Logo seç</b> ile görseli yükleyin. Beyaz zeminli, yatay bir JPG ya da PNG en iyi sonucu verir.</li><li>Adı ve web adresini yazın, <b>Kaydet</b>'e basın.</li></ol></details>
      <details><summary>Telefon, adres ya da sosyal medya adresini değiştirmek</summary>
        <p><b>Intrafarma → İletişim ve sosyal medya</b>. Bir sosyal medya kutusunu boş bırakırsanız o simge sitede gizlenir.</p></details>
      <details><summary>Değişiklik sitede görünmüyorsa</summary>
        <p>Üst çubuktaki <b>Purge cache</b>'e basın, sonra siteyi <b>Ctrl/Cmd + Shift + R</b> ile yenileyin. Tarayıcı eski hali bir süre saklayabilir.</p></details>
      <details><summary>Bölüm videosu ya da görseli nasıl değişir</summary>
        <ol><li><b>Intrafarma → Bölüm medyası</b>'na girin, üstten sayfayı seçin (ör. Ana sayfa).</li><li>Değiştirmek istediğiniz dosyanın kartında <b>Videoyu değiştir</b> / <b>Görseli değiştir</b>'e basın, dosyayı yükleyin ya da kütüphaneden seçin.</li><li>Video: MP4 (H.264), sessiz, en fazla 25 MB; 4 MB üstünde uyarı çıkar. Uzun videoları YouTube'a yükleyip bağlantısını kullanın. Posteri (videonun ilk karesi) aynı listedeki “-poster” kartından değiştirin.</li><li>Görselde <b>odak noktası</b>: telefonda kırpılırken korunacak nokta. Önizlemeye tıklayarak seçebilirsiniz.</li><li><b>Kaydet</b>. Eskiye dönmek için kartta <b>Varsayılana dön</b>.</li></ol>
        <p>Açılış slaytlarının sayısı sabittir (4); her slaytın videosu, posteri, perdesi ve yazıları değişir.</p></details>
      <details><summary>Yazı nasıl yayımlanır</summary>
        <ol><li>Soldaki <b>Yazılar → Yeni ekle</b>.</li><li>Başlık ve metni yazın; sağda <b>Kategori</b> seçin (Basında Biz, Haberler, Videolar, Güncel, Bilimsel Platform, Hekim Röportajı, Makale Özeti).</li><li><b>Öne çıkan görsel</b> ekleyin: sitedeki kartın görseli budur (yatay, 16:10).</li><li>Videolar kategorisinde YouTube bağlantısını metnin içine yapıştırın; görsel yoksa YouTube kapağı kullanılır.</li><li><b>Yayımla</b>. Kart Güncel / Bilim sayfasında ve İletişim'deki Medya Merkezi'nde kendiliğinden görünür. Kategoride yazı yoksa “yakında” kartı görünür.</li></ol></details>
      <details><summary>Neyi değiştiremezsiniz ve neden</summary>
        <p>Sayfaların iskeleti, bölümlerin sırası ve yerleşimi, renkler, yazı tipleri, boşluklar, üst menü ve alt bilgi düzeni, hücre animasyonu ve sağlık profesyonelleri (Pro) alanının işleyişi temaya kilitlidir. Tema, eklenti, kullanıcı ve Özelleştirici ekranları bu rolde kapalıdır; sabit sayfalar silinemez. Böylece içerik güncellenirken sitenin tasarımı ve çalışması bozulmaz. Tasarım değişikliği gerekirse site yöneticisine yazın.</p></details>
      <?php if (current_user_can('manage_options')) : ?><details><summary>Çerez bandı ve eski adresler (yalnız yönetici)</summary>
        <p>Google Analytics / Ads kodları: <a href="<?php echo esc_url(admin_url('customize.php')); ?>">Görünüm → Özelleştir</a> → "Intrafarma · Çerezler". Onay kayıtları: <a href="<?php echo esc_url(admin_url('tools.php?page=intrafarma-ck')); ?>">Araçlar → Çerez onayları</a>. Eski site adreslerinin yönlendirmesi: Özelleştir → "Intrafarma · Yönlendirme".</p></details><?php endif; ?>
    </div>
    <p class="if-ver">Tema sürümü <?php echo esc_html(INTRAFARMA_VER); ?></p></div>
    <?php
}

/* ---------- Metinler ---------- */
function intrafarma_tx_allowed() {
    return array('em' => array(), 'strong' => array(), 'b' => array(), 'i' => array(), 'br' => array(), 'sup' => array(), 'sub' => array(),
        'span' => array('class' => true), 'a' => array('href' => true, 'target' => true, 'rel' => true));
}
function intrafarma_admin_tx() {
    $D = intrafarma_cms_defaults(); $O = intrafarma_cms_tx();
    $lang = isset($_GET['dil']) && in_array($_GET['dil'], INTRAFARMA_LANGS, true) ? $_GET['dil'] : 'tr';
    $grp = isset($_GET['grup']) ? sanitize_text_field(wp_unslash($_GET['grup'])) : 'Ana sayfa';
    if (!in_array($grp, INTRAFARMA_GROUPS, true)) { $grp = 'Ana sayfa'; }
    $ara = isset($_GET['ara']) ? trim(sanitize_text_field(wp_unslash($_GET['ara']))) : '';
    $low = function ($s) { return function_exists('mb_strtolower') ? mb_strtolower((string) $s, 'UTF-8') : strtolower((string) $s); };

    intrafarma_admin_head('Metinler', 'Sitedeki yazılar. Aradığınız cümleyi sitede kopyalayıp arama kutusuna yapıştırmak en hızlı yoldur. Kutuyu boş bırakıp kaydederseniz yazı ilk haline döner.');
    if (empty($D['tx']['tr'])) { echo '<div class="notice notice-error"><p>Varsayılan metin dosyası okunamadı (data/varsayilan.json). Temayı yeniden yükleyin.</p></div></div>'; return; }

    // dil sekmeleri
    echo '<nav class="nav-tab-wrapper if-tabs">';
    foreach (INTRAFARMA_LANG_NAMES as $l => $name) {
        $n = isset($O[$l]) ? count(array_filter($O[$l], 'strlen')) : 0;
        echo '<a class="nav-tab' . ($l === $lang ? ' nav-tab-active' : '') . '" href="' . esc_url(intrafarma_admin_url('intrafarma-metinler', array('dil' => $l, 'grup' => $grp, 'ara' => $ara))) . '">' . esc_html($name) . ($n ? ' <span class="if-n" title="Değiştirilen metin sayısı">' . (int) $n . '</span>' : '') . '</a>';
    }
    echo '</nav>';
    if ($lang !== 'tr') { echo '<div class="notice notice-info inline"><p><b>Çeviriler onaydan sonra eklenecek.</b> Bu dilde boş bırakılan yazılar sitede Türkçe görünür.</p></div>'; }
    // bölüm ve arama
    echo '<form class="if-bar" method="get" action="' . esc_url(admin_url('admin.php')) . '"><input type="hidden" name="page" value="intrafarma-metinler"><input type="hidden" name="dil" value="' . esc_attr($lang) . '">';
    echo '<label>Bölüm <select name="grup" onchange="this.form.ara.value=\'\';this.form.submit()">';
    foreach (INTRAFARMA_GROUPS as $g) { echo '<option' . selected($g, $grp, false) . '>' . esc_html($g) . '</option>'; }
    echo '</select></label><label class="if-search">Sitede geçen yazıyı ara <input type="search" name="ara" value="' . esc_attr($ara) . '" placeholder="Örnek: Portföyü keşfet"></label><button class="button">Ara</button>';
    if ($ara !== '') { echo ' <a class="button-link" href="' . esc_url(intrafarma_admin_url('intrafarma-metinler', array('dil' => $lang, 'grup' => $grp))) . '">Aramayı temizle</a>'; }
    echo '</form>';

    // satırlar
    $rows = array();
    foreach ($D['tx']['tr'] as $k => $trdef) {
        if (in_array($k, INTRAFARMA_TX_SKIP, true)) { continue; }
        $g = isset($D['grp'][$k]) ? $D['grp'][$k] : 'Ana sayfa';
        if ($ara !== '') {
            $hay = $low($k . ' ' . intrafarma_cms_text($lang, $k) . ' ' . intrafarma_cms_text('tr', $k));
            if (strpos($hay, $low($ara)) === false) { continue; }
        } elseif ($g !== $grp) { continue; }
        $rows[$k] = $g;
        if (count($rows) >= 250) { break; }
    }
    if (!$rows) { echo '<p class="if-empty">Bu aramayla eşleşen yazı bulunamadı. Daha kısa bir parça deneyin ya da dil sekmesini değiştirin.</p></div>'; return; }

    echo '<form method="post" action="' . esc_url(admin_url('admin-post.php')) . '" class="if-form">';
    wp_nonce_field('intrafarma_save_tx');
    echo '<input type="hidden" name="action" value="intrafarma_save_tx"><input type="hidden" name="dil" value="' . esc_attr($lang) . '"><input type="hidden" name="grup" value="' . esc_attr($grp) . '"><input type="hidden" name="ara" value="' . esc_attr($ara) . '">';
    echo '<p class="if-count">' . count($rows) . ' yazı' . ($ara !== '' ? ' · “' . esc_html($ara) . '” araması' : ' · ' . esc_html($grp)) . ' · ' . esc_html(INTRAFARMA_LANG_NAMES[$lang]) . '</p>';
    echo '<table class="widefat if-tx"><thead><tr><th>' . ($lang === 'tr' ? 'İlk hali' : 'Türkçesi') . '</th><th>' . esc_html(INTRAFARMA_LANG_NAMES[$lang]) . ' — sitede görünen</th></tr></thead><tbody>';
    foreach ($rows as $k => $g) {
        $def = isset($D['tx'][$lang][$k]) ? $D['tx'][$lang][$k] : '';
        $cur = intrafarma_cms_text($lang, $k);
        $ref = $lang === 'tr' ? $def : intrafarma_cms_text('tr', $k);
        $changed = isset($O[$lang][$k]) && $O[$lang][$k] !== '';
        $len = function_exists('mb_strlen') ? mb_strlen($cur . $def, 'UTF-8') / 2 : strlen($cur);
        echo '<tr' . ($changed ? ' class="if-changed"' : '') . '><td class="if-ref"><div>' . esc_html($ref) . '</div><small>' . esc_html($g) . ' · <code>' . esc_html($k) . '</code></small></td><td>';
        echo '<textarea name="tx[' . esc_attr($k) . ']" rows="' . ($len > 150 ? 4 : ($len > 60 ? 2 : 1)) . '"' . ($lang === 'ar' ? ' dir="rtl"' : '') . ' data-def="' . esc_attr($def) . '">' . esc_textarea($cur) . '</textarea>';
        echo '<div class="if-row-meta">' . ($changed ? '<span class="if-badge">Değiştirildi</span> <button type="button" class="button-link if-reset">İlk haline dön</button>' : '');
        if (strpos($def, '<em>') !== false) { echo ' <span class="if-hint">&lt;em&gt;…&lt;/em&gt; arasındaki sözcük renkli görünür.</span>'; }
        if (preg_match('/\{[a-z]+\}/', $def)) { echo ' <span class="if-hint">Süslü parantezli parçaları ({n} gibi) silmeyin.</span>'; }
        echo '</div></td></tr>';
    }
    echo '</tbody></table><div class="if-save"><button class="button button-primary button-hero">Kaydet</button></div></form></div>';
}
add_action('admin_post_intrafarma_save_tx', function () {
    intrafarma_admin_guard('intrafarma_save_tx');
    $D = intrafarma_cms_defaults(); $O = intrafarma_cms_tx();
    $lang = isset($_POST['dil']) && in_array($_POST['dil'], INTRAFARMA_LANGS, true) ? $_POST['dil'] : 'tr';
    $tx = isset($_POST['tx']) && is_array($_POST['tx']) ? wp_unslash($_POST['tx']) : array();
    if (!isset($O[$lang]) || !is_array($O[$lang])) { $O[$lang] = array(); }
    foreach ($tx as $k => $v) {
        $k = (string) $k;
        if (!isset($D['tx']['tr'][$k]) || in_array($k, INTRAFARMA_TX_SKIP, true)) { continue; }
        $v = trim(str_replace(array("\r\n", "\r"), "\n", (string) $v));
        $def = isset($D['tx'][$lang][$k]) ? $D['tx'][$lang][$k] : '';
        if ($v === '' || $v === $def) { unset($O[$lang][$k]); continue; }
        $O[$lang][$k] = wp_kses($v, intrafarma_tx_allowed());
    }
    if (!$O[$lang]) { unset($O[$lang]); }
    update_option('intrafarma_tx', $O);
    intrafarma_admin_back('intrafarma-metinler', array('dil' => $lang, 'grup' => isset($_POST['grup']) ? sanitize_text_field(wp_unslash($_POST['grup'])) : '',
        'ara' => isset($_POST['ara']) ? sanitize_text_field(wp_unslash($_POST['ara'])) : '', 'kayit' => 1));
});

/* ---------- ortak: tekrarlanan satırlar ---------- */
function intrafarma_row_tools() {
    return '<span class="if-tools"><button type="button" class="button if-up" title="Yukarı taşı" aria-label="Yukarı taşı">↑</button><button type="button" class="button if-down" title="Aşağı taşı" aria-label="Aşağı taşı">↓</button><button type="button" class="button-link-delete if-del">Sil</button></span>';
}
function intrafarma_reset_form($action, $label, $extra = array()) {
    echo '<form method="post" action="' . esc_url(admin_url('admin-post.php')) . '" class="if-resetform" onsubmit="return confirm(\'Bu sayfada yaptığınız tüm değişiklikler silinecek ve ilk listeye dönülecek. Emin misiniz?\')">';
    wp_nonce_field($action);
    foreach ($extra as $k => $v) { echo '<input type="hidden" name="' . esc_attr($k) . '" value="' . esc_attr($v) . '">'; }
    echo '<input type="hidden" name="action" value="' . esc_attr($action) . '"><button class="button-link-delete">' . esc_html($label) . '</button></form>';
}

/* ---------- Ürünler ---------- */
define('INTRAFARMA_DOC_TYPES', array('Kullanım talimatı (IFU)', 'Teknik bilgi formu', 'Broşür', 'Sertifika', 'Yayın'));
/** ürün grubu sayısı (Metinler → ax_0 … ax_9 ile adları değişir) */
if (!defined('INTRAFARMA_AX_N')) { define('INTRAFARMA_AX_N', 10); }
function intrafarma_ca_n() { $d = intrafarma_cms_defaults(); return !empty($d['alk']) ? count($d['alk']) : 9; }
function intrafarma_ca_names() { $o = array(); for ($i = 0; $i < intrafarma_ca_n(); $i++) { $o[$i] = intrafarma_cms_text('tr', 'ca_' . $i); } return $o; }
function intrafarma_doc_row($x) {
    $x += array('n' => '', 'ty' => 0, 'url' => '');
    $h = '<div class="if-doc"><input type="text" class="regular-text" data-df="n" value="' . esc_attr($x['n']) . '" placeholder="Belge adı (ör. Kullanım talimatı TR)">';
    $h .= '<select data-df="ty">'; foreach (INTRAFARMA_DOC_TYPES as $ti => $tn) { $h .= '<option value="' . $ti . '"' . selected((int) $x['ty'], $ti, false) . '>' . esc_html($tn) . '</option>'; } $h .= '</select>';
    $h .= '<span class="if-file"><input type="url" class="if-url" data-df="url" value="' . esc_attr(intrafarma_yol($x['url'])) . '" placeholder="Dosya yok: talep üzerine gönderilir"><button type="button" class="button if-pickf" data-type="application/pdf">PDF seç</button></span>';
    $h .= '<button type="button" class="button-link-delete if-ddel">Sil</button></div>';
    return $h;
}
function intrafarma_vid_row($x) {
    $x += array('baslik' => '', 'youtube' => '', 'sure' => '', 'alan' => '', 'dil' => 'tr');
    $d = intrafarma_cms_defaults(); $alk = isset($d['alk']) ? $d['alk'] : array(); $can = intrafarma_ca_names();
    $h = '<div class="if-doc if-vrow"><input type="text" data-vf="baslik" value="' . esc_attr($x['baslik']) . '" placeholder="Başlık (ör. Diz içi uygulama)">';
    $h .= '<input type="url" class="if-yt" data-vf="youtube" value="' . esc_attr($x['youtube'] !== '' && preg_match('/^[\w-]{11}$/', $x['youtube']) ? 'https://youtu.be/' . $x['youtube'] : $x['youtube']) . '" placeholder="YouTube bağlantısı">';
    $h .= '<input type="text" class="small-text" data-vf="sure" value="' . esc_attr($x['sure']) . '" placeholder="Süre 3:20">';
    $h .= '<select data-vf="alan"><option value="">Klinik alan (isteğe bağlı)</option>'; foreach ($alk as $ai => $ak) { $h .= '<option value="' . esc_attr($ak) . '"' . selected($x['alan'], $ak, false) . '>' . esc_html(isset($can[$ai]) ? $can[$ai] : $ak) . '</option>'; } $h .= '</select>';
    $h .= '<select data-vf="dil">'; foreach (INTRAFARMA_LANG_NAMES as $l => $ln) { $h .= '<option value="' . $l . '"' . selected($x['dil'], $l, false) . '>' . esc_html($ln) . '</option>'; } $h .= '</select>';
    $h .= '<button type="button" class="button-link-delete if-vdel">Sil</button></div>';
    return $h;
}
function intrafarma_yt_id($u) {
    $u = trim((string) $u);
    if (preg_match('/^[\w-]{11}$/', $u)) { return $u; }
    return preg_match('#(?:youtu\.be/|youtube(?:-nocookie)?\.com/(?:watch\?(?:.*&)?v=|embed/|shorts/|live/))([\w-]{11})#i', $u, $m) ? $m[1] : '';
}
/** Ürünün temadaki hazır dosyaları ve ilk adı (panel önizlemesi ve ad değişikliğinde bağların korunması için) */
function intrafarma_prod_def($p) {
    $d = intrafarma_cms_defaults(); $o = array('n0' => '', 'img' => '', 'on' => '', 'ic' => '', 'glb' => '');
    $n = isset($p['n']) ? (string) $p['n'] : ''; $n0 = isset($p['n0']) ? (string) $p['n0'] : '';
    if ($n0 === '') { foreach ($d['prods'] as $x) { if ($x['n'] === $n) { $n0 = $n; break; } } }
    $o['n0'] = $n0; $g = isset($d['gor']) ? $d['gor'] : array(); $im = isset($d['ifimg']) ? $d['ifimg'] : array(); $s = intrafarma_slug($n0 !== '' ? $n0 : $n); $k = isset($p['k']) ? $p['k'] : '';
    if (isset($g[$s])) { $o = array_merge($o, $g[$s]); }
    if ($o['img'] === '') { $o['img'] = isset($im[$k]) ? $im[$k] : (isset($im[$s]) ? $im[$s] : ''); }
    return $o;
}
function intrafarma_prod_row($i, $p, $axes) {
    $p += array('n' => '', 'a' => 0, 'open' => false, 'pr' => false, 'nw' => false, 'img' => '', 'd' => array(), 'u' => array(), 'f' => array(), 't' => array(), 'v' => '', 'ca' => array(), 'docs' => array(), 'crop' => array(), 's' => '', 'k' => '', 'xa' => array(), 'kutu' => '', 'kutu3d' => '', 'videolar' => array(), 'cop' => false, 'gz' => false, 'etk' => array(), 'pd' => array(), 'blk' => array(), 'n0' => '', 'on3d' => '', 'ic3d' => '', 'model3d' => '', 'gz3' => array());
    $dv = intrafarma_prod_def($p); $gor = $dv['img'] !== '' ? intrafarma_yol($dv['img']) : '';
    $L = INTRAFARMA_LANG_NAMES;
    $h = '<details class="if-item if-prod' . (!empty($p['cop']) ? ' if-cop' : '') . '"' . ($p['n'] === '' ? ' open' : '') . ' data-a="' . (int) $p['a'] . '"><summary><span class="if-thumb">' . ($p['img'] || $gor ? '<img src="' . esc_url($p['img'] ? intrafarma_media_url($p['img']) : $gor) . '" alt="" loading="lazy">' : '') . '</span><span class="if-title">' . ($p['n'] !== '' ? esc_html($p['n']) : 'Yeni ürün') . '</span><span class="if-sub">' . esc_html(isset($axes[$p['a']]) ? $axes[$p['a']] : '') . '</span>' . intrafarma_row_tools() . '<span class="if-coptag">Çöp kutusunda <button type="button" class="button if-undel">Geri al</button></span></summary><div class="if-body">';
    // sitede kullanılan, panelde görünmeyen alanlar (alt grup, adres anahtarı, ek gruplar): kayıtta korunur
    $h .= '<input type="hidden" data-f="cop" value="' . (!empty($p['cop']) ? '1' : '') . '"><input type="hidden" data-f="n0" value="' . esc_attr($dv['n0']) . '"><input type="hidden" data-f="s" value="' . esc_attr($p['s']) . '"><input type="hidden" data-f="k" value="' . esc_attr($p['k']) . '"><input type="hidden" data-f="kutu" value="' . esc_attr(is_string($p['kutu']) ? $p['kutu'] : '') . '"><input type="hidden" data-f="xa" value="' . esc_attr(implode(',', array_map('intval', (array) $p['xa']))) . '">';
    $h .= '<p class="l77-gzp"><label class="if-check"><input type="checkbox" data-f="goster"' . checked(empty($p['gz']), true, false) . '> <b>Sitede göster</b></label> <span class="description">İşaret kaldırılırsa ürün silinmez; menüde, aramada, Ürünler sayfasında ve Pro alanında görünmez.</span></p>';
    // 1. temel bilgiler
    $h .= '<h3 class="if-h">1 · Temel bilgiler</h3><div class="if-grid"><label>Ürün adı<input type="text" class="if-name regular-text" data-f="n" value="' . esc_attr($p['n']) . '" required></label>';
    $h .= '<label>Ürün grubu<select data-f="a">';
    foreach ($axes as $ai => $an) { if ($an === '' && (int) $p['a'] !== $ai) { continue; } $h .= '<option value="' . (int) $ai . '"' . selected((int) $p['a'], $ai, false) . '>' . str_pad((string) ($ai + 1), 2, '0', STR_PAD_LEFT) . ' · ' . esc_html($an) . '</option>'; }
    $h .= '</select></label><label>Kimler görür<select data-f="open"><option value="0"' . selected(!empty($p['open']), false, false) . '>Yalnızca sağlık profesyonelleri (teknik ayrıntı)</option><option value="1"' . selected(!empty($p['open']), true, false) . '>Herkese açık</option></select></label><label class="if-check"><input type="checkbox" data-f="pr"' . checked(!empty($p['pr']), true, false) . '> Ana sayfadaki premium bantta göster</label><label class="if-check"><input type="checkbox" data-f="nw"' . checked(!empty($p['nw']), true, false) . '> Kartta &quot;Yeni&quot; etiketi göster</label></div>';
    $h .= '<fieldset class="if-cas"><legend>Klinik alanlar</legend>';
    $ca = array_map('intval', (array) $p['ca']);
    foreach (intrafarma_ca_names() as $ci => $cn) { $h .= '<label><input type="checkbox" data-ca="' . $ci . '"' . checked(in_array($ci, $ca, true), true, false) . '> ' . esc_html($cn) . '</label>'; }
    $h .= '<p class="description">Hiçbiri işaretli değilse ürün grubunun alanlarında görünür.</p></fieldset>';
    // 2. görsel
    $h .= '<h3 class="if-h">2 · Görsel</h3><div class="if-media"' . ($gor ? ' data-def="' . esc_url($gor) . '"' : '') . '><div class="if-prev">' . ($p['img'] || $gor ? '<img src="' . esc_url($p['img'] ? intrafarma_media_url($p['img']) : $gor) . '" alt="" loading="lazy">' : '<span>Görsel yok</span>') . '</div><div><input type="hidden" data-f="img" value="' . esc_attr($p['img']) . '"><button type="button" class="button if-pick">Görsel seç</button> <button type="button" class="button-link if-clear">' . ($gor ? 'Temadaki görsele dön' : 'Görseli kaldır') . '</button><p class="description">Ürün kartında ve ürün sayfasında görünür. ' . ($gor ? 'Seçmezseniz temadaki hazır görsel kullanılır; seçerseniz onun yerine geçer.' : 'Şimdilik görseli yok; sitede ad kartı görünür.') . ' Şeffaf ya da beyaz zeminli, en az 1200 px genişlikte bir görsel önerilir.</p></div></div>';
    $h .= '<div class="if-media if-k3"><div class="if-prev">' . ($p['kutu3d'] ? '<img src="' . esc_url(intrafarma_media_url($p['kutu3d'])) . '" alt="">' : '<span>3D kutu yok</span>') . '</div><div><input type="hidden" data-f="kutu3d" value="' . esc_attr($p['kutu3d']) . '"><button type="button" class="button if-pick">3D kutu görseli seç</button> <button type="button" class="button-link if-clear">Kaldır</button><p class="description">İsteğe bağlı. Kutunun 3D render görseli (şeffaf zeminli PNG/WebP); doluysa ürün görselinin yerine gösterilir.</p></div></div>';
    // 0.7.1: karşıdan ve kutu içi görseli, 3D model (paketteki hazır dosyalar önizlenir, değiştirilebilir ya da gizlenir)
    $gz3 = (array) $p['gz3'];
    foreach (array('on' => array('on3d', 'Karşıdan görsel'), 'ic' => array('ic3d', 'Kutu içeriği görseli')) as $gk => $gc) {
        $gd = $dv[$gk] !== '' ? intrafarma_yol($dv[$gk]) : ''; $gv = $p[$gc[0]] ? intrafarma_media_url($p[$gc[0]]) : $gd;
        $h .= '<div class="if-media if-k3"' . ($gd ? ' data-def="' . esc_url($gd) . '"' : '') . '><div class="if-prev">' . ($gv ? '<img src="' . esc_url($gv) . '" alt="" loading="lazy">' : '<span>Görsel yok</span>') . '</div><div><b>' . $gc[1] . '</b> <small>ürün sayfasındaki küçük resimlerde</small><br><input type="hidden" data-f="' . $gc[0] . '" value="' . esc_attr($p[$gc[0]]) . '"><button type="button" class="button if-pick">Görsel seç</button> <button type="button" class="button-link if-clear">' . ($gd ? 'Temadaki görsele dön' : 'Kaldır') . '</button><p><label class="if-check"><input type="checkbox" data-f="g3' . $gk . '"' . checked(!in_array($gk, $gz3, true), true, false) . '> Sitede göster</label></p></div></div>';
    }
    $h .= '<div class="if-file"><b>3D model</b> <input type="url" class="if-url" data-f="model3d" value="' . esc_attr($p['model3d']) . '" placeholder="' . ($dv['glb'] !== '' ? 'Temadaki model kullanılıyor' : 'Model yok') . '"><button type="button" class="button if-pickf" data-type="model">GLB seç</button> <label class="if-check"><input type="checkbox" data-f="g3glb"' . checked(!in_array('glb', $gz3, true), true, false) . '> 3D düğmesini göster</label></div>';
    $crop = (array) $p['crop'];
    $h .= '<details class="if-more"><summary>Kart görselinde odak ve yakınlık</summary><div class="if-grid if-crop">';
    foreach (array('x' => array('Yatay odak (%)', 50, 0, 100, 1), 'y' => array('Dikey odak (%)', 45, 0, 100, 1), 'zoom' => array('Yakınlık', 1.65, 1, 3, 0.05)) as $key => $cfg) {
        $v = isset($crop[$key]) && is_numeric($crop[$key]) ? max($cfg[2], min($cfg[3], (float) $crop[$key])) : $cfg[1];
        $h .= '<label>' . esc_html($cfg[0]) . '<input type="number" data-f="crop.' . esc_attr($key) . '" min="' . esc_attr($cfg[2]) . '" max="' . esc_attr($cfg[3]) . '" step="' . esc_attr($cfg[4]) . '" value="' . esc_attr($v) . '"></label>';
    }
    $h .= '</div><p class="description">Orijinal görsel değişmez; yalnız karttaki kadraj ayarlanır.</p></details>';
    // 3. video
    $h .= '<h3 class="if-h">3 · Video</h3><div class="if-file if-vid"><input type="url" class="large-text if-url" data-f="v" value="' . esc_attr($p['v']) . '" placeholder="YouTube ya da Vimeo bağlantısı, veya yüklenmiş MP4"><button type="button" class="button if-pickf" data-type="video">Videoyu yükle / seç</button></div><p class="description">Boş bırakılırsa ürün sayfasında video alanı görünmez. YouTube videoları ziyaretçi tıklayınca yüklenir.</p>';
    // 3b. uygulama videoları (Revize 20): en fazla 6, YouTube
    $h .= '<h3 class="if-h">Uygulama videoları <small>YouTube, en fazla 6 · Pro ürün penceresinde oynar, kurumsal tarafta kilitli kart</small></h3><div class="if-vids">';
    $vl = array_values((array) $p['videolar']); if (!$vl) { $vl = array(array(), array()); }
    foreach (array_slice($vl, 0, 6) as $vv) { $h .= intrafarma_vid_row((array) $vv); }
    $h .= '</div><p><button type="button" class="button if-vadd">+ Video ekle</button></p><p class="description">Bağlantı tam YouTube adresi (watch, youtu.be, shorts) olabilir; kayıtta video kimliğine çevrilir. Boş satırlar kaydedilmez.</p>';
    // 4. yazılar, dil sekmeli
    $h .= '<h3 class="if-h">4 · Yazılar</h3><div class="if-tabs" role="tablist">';
    $first = true; foreach ($L as $l => $ln) { $h .= '<button type="button" class="button' . ($first ? ' on' : '') . '" data-lang="' . $l . '">' . esc_html($ln) . '</button>'; $first = false; }
    $h .= '</div>';
    $first = true;
    foreach ($L as $l => $ln) {
        $rtl = $l === 'ar' ? ' dir="rtl"' : '';
        $g = function ($k) use ($p, $l) { return isset($p[$k][$l]) ? $p[$k][$l] : ''; };
        $h .= '<div class="if-lang" data-lang="' . $l . '"' . ($first ? '' : ' hidden') . '>';
        $h .= '<label>Kısa açıklama <small>kartta ve ürün sayfasının başında, 1–2 cümle</small><textarea rows="2" data-f="d.' . $l . '"' . $rtl . '>' . esc_textarea($g('d')) . '</textarea></label>';
        $h .= '<label>Ürün açıklaması <small>ürün sayfasında; paragrafları boş satırla ayırın</small><textarea rows="6" data-f="u.' . $l . '"' . $rtl . '>' . esc_textarea($g('u')) . '</textarea></label>';
        $h .= '<label>Öne çıkanlar <small>her satır bir madde</small><textarea rows="4" data-f="f.' . $l . '"' . $rtl . '>' . esc_textarea($g('f')) . '</textarea></label>';
        $h .= '<label>Teknik bilgiler <small>yalnızca sağlık profesyonelleri görür; her satır “Başlık: değer” (ör. Hacim: 2 ml)</small><textarea rows="5" data-f="t.' . $l . '"' . $rtl . '>' . esc_textarea($g('t')) . '</textarea></label>';
        $h .= '</div>'; $first = false;
    }
    $h .= '<p class="description">Boş bırakılan dilde İngilizce, o da yoksa Türkçe yazı gösterilir.</p>';
    // 4b. görünürlük, ad yanı etiket, Pro açıklaması (0.7.0)
    $h .= '<h3 class="if-h">Bölümlerin görünürlüğü <small>ürün sayfası ve Pro penceresindeki metin blokları</small></h3><div class="if-grid l77-blk">';
    foreach (array('slg' => 'Slogan', 'd' => 'Açıklama', 'rows' => 'Teknik satırlar ve rozet satırı', 'ca' => 'Kullanım alanı', 'rz' => 'Rozetler', 'ek' => 'Ek bloklar (SVF, sistem, üretim notu)') as $bk => $bn) {
        $bv = isset($p['blk'][$bk]) ? $p['blk'][$bk] : '';
        $h .= '<label>' . esc_html($bn) . '<select data-f="blk.' . $bk . '"><option value="">Herkese açık</option><option value="pro"' . selected($bv, 'pro', false) . '>Yalnız Pro</option><option value="gizli"' . selected($bv, 'gizli', false) . '>Gizle</option></select></label>';
    }
    $h .= '</div><p class="description">Bu blokların yazıları Metinler ekranında, ürün adıyla aranarak değişir.</p>';
    $h .= '<div class="if-grid l77-7"><div><b>Ad yanı etiket</b> <small>ör. "SVF seçeneği ile"; boşsa görünmez</small>';
    foreach ($L as $l => $ln) { $h .= '<label><span class="l77-lg">' . strtoupper($l) . '</span><input type="text" data-f="etk.' . $l . '" value="' . esc_attr(isset($p['etk'][$l]) ? $p['etk'][$l] : '') . '"' . ($l === 'ar' ? ' dir="rtl"' : '') . '></label>'; }
    $h .= '</div><div><b>Pro açıklaması</b> <small>yalnız Pro ürün penceresinde; boşsa görünmez</small>';
    foreach ($L as $l => $ln) { $h .= '<label><span class="l77-lg">' . strtoupper($l) . '</span><textarea rows="2" data-f="pd.' . $l . '"' . ($l === 'ar' ? ' dir="rtl"' : '') . '>' . esc_textarea(isset($p['pd'][$l]) ? $p['pd'][$l] : '') . '</textarea></label>'; }
    $h .= '</div></div><p class="description">Boş bırakılan dilde Türkçesi görünür.</p>';
    // 5. belgeler
    $h .= '<h3 class="if-h">5 · Belgeler <small>sağlık profesyonelleri alanında</small></h3><div class="if-docs">';
    foreach ((array) $p['docs'] as $d) { $h .= intrafarma_doc_row((array) $d); }
    $h .= '</div><p><button type="button" class="button if-dadd">+ Belge ekle</button></p><p class="description">PDF yüklenen belge indirilebilir. Dosyası olmayan belge “Talep et” olarak görünür; talep e-postanıza gelir, siz elle gönderirsiniz.</p>';
    $h .= '</div></details>';
    return $h;
}
function intrafarma_admin_prods() {
    $axes = array(); for ($i = 0; $i < INTRAFARMA_AX_N; $i++) { $axes[$i] = intrafarma_cms_text('tr', 'ax_' . $i); }
    $prods = intrafarma_cms_prods();
    intrafarma_admin_head('Ürünler', 'Her ürün beş bölümden oluşur: temel bilgiler, görsel, video, yazılar (7 dil) ve belgeler. Düzenlemek için ürünün adına tıklayın; yeni ürün için en alttaki “+ Ürün ekle”. Sıra, sitedeki sıradır.');
    echo '<form method="post" action="' . esc_url(admin_url('admin-post.php')) . '" class="if-form if-list-form" data-name="prods">';
    wp_nonce_field('intrafarma_save_prods');
    echo '<input type="hidden" name="action" value="intrafarma_save_prods"><input type="hidden" name="json" value=""><div class="if-bar if-pbar"><label class="if-search">Ürün ara <input type="search" class="if-q" placeholder="Ürün adı"></label><label>Ürün grubu <select class="if-qa"><option value="">Tümü</option>' . implode('', array_map(function ($ai) use ($axes) { return '<option value="' . $ai . '">' . esc_html($axes[$ai]) . '</option>'; }, array_keys(array_filter($axes, 'strlen')))) . '</select></label><label class="if-check"><input type="checkbox" class="if-qc"> Çöp kutusunu göster</label></div><p class="if-count"><span class="if-total">' . count($prods) . '</span> ürün · sırayı sürükleyerek ya da ↑ ↓ ile değiştirin</p><div class="if-list if-sortable">';
    foreach ($prods as $i => $p) { echo intrafarma_prod_row($i, (array) $p, $axes); }
    echo '</div><template class="if-tpl">' . intrafarma_prod_row(0, array(), $axes) . '</template><template class="if-dtpl">' . intrafarma_doc_row(array()) . '</template><template class="if-vtpl">' . intrafarma_vid_row(array()) . '</template>';
    echo '<p><button type="button" class="button if-add">+ Ürün ekle</button></p><div class="if-save"><button class="button button-primary button-hero">Kaydet</button></div></form>';
    echo '<form method="post" action="' . esc_url(admin_url('admin-post.php')) . '" class="if-form"><h2>Wellisair · dekontaminasyon iddiaları</h2>';
    wp_nonce_field('intrafarma_save_bd');
    echo '<input type="hidden" name="action" value="intrafarma_save_bd"><p><label class="if-check"><input type="checkbox" name="acik" value="1"' . checked((bool) get_option('intrafarma_bd_acik', false), true, false) . '> Dört iddia maddesi herkese açık görünsün</label></p><p class="description">İşaretsizken (varsayılan) yalnız Pro alanında görünür.</p><p><button class="button">Kaydet</button></p></form>';
    intrafarma_reset_form('intrafarma_reset_prods', 'İlk ürün listesine dön');
    echo '</div>';
}
add_action('admin_post_intrafarma_save_prods', function () {
    intrafarma_admin_guard('intrafarma_save_prods');
    $in = json_decode(isset($_POST['json']) ? wp_unslash($_POST['json']) : '', true);
    $out = array(); $seen = array();
    foreach (is_array($in) ? $in : array() as $p) {
        $n = isset($p['n']) ? sanitize_text_field($p['n']) : '';
        if ($n === '') { continue; }
        $sl = intrafarma_slug(!empty($p['n0']) ? sanitize_text_field($p['n0']) : $n); if ($sl === '' || isset($seen[$sl])) { continue; } $seen[$sl] = 1;   // adresi aynı olan ikinci ürün alınmaz
        $d = array();
        foreach (INTRAFARMA_LANGS as $l) { $t = isset($p['d'][$l]) ? sanitize_textarea_field($p['d'][$l]) : ''; if ($t !== '') { $d[$l] = $t; } }
        $row = array('n' => $n, 'a' => max(0, min(INTRAFARMA_AX_N - 1, isset($p['a']) ? (int) $p['a'] : 0)), 'open' => !empty($p['open']) && $p['open'] !== '0');
        if (!empty($p['pr'])) { $row['pr'] = true; }
        if (!empty($p['nw'])) { $row['nw'] = true; }
        $img = isset($p['img']) ? esc_url_raw($p['img']) : '';
        if ($img !== '') { $row['img'] = $img; }
        $row['crop'] = array();
        foreach (array('x' => array(50, 0, 100), 'y' => array(45, 0, 100), 'zoom' => array(1.65, 1, 3)) as $key => $cfg) {
            $v = isset($p['crop'][$key]) && is_numeric($p['crop'][$key]) ? (float) $p['crop'][$key] : $cfg[0];
            $row['crop'][$key] = max($cfg[1], min($cfg[2], $v));
        }
        if ($d) { $row['d'] = $d; }
        foreach (array('u', 'f', 't') as $fk) {
            $tx = array();
            foreach (INTRAFARMA_LANGS as $l) { $t = isset($p[$fk][$l]) ? sanitize_textarea_field($p[$fk][$l]) : ''; if ($t !== '') { $tx[$l] = $t; } }
            if ($tx) { $row[$fk] = $tx; }
        }
        $v = isset($p['v']) ? esc_url_raw(trim((string) $p['v'])) : '';
        if ($v !== '') { $row['v'] = $v; }
        $ca = array();
        foreach (isset($p['ca']) && is_array($p['ca']) ? $p['ca'] : array() as $c) { $c = (int) $c; if ($c >= 0 && $c < intrafarma_ca_n() && !in_array($c, $ca, true)) { $ca[] = $c; } }
        if ($ca) { sort($ca); $row['ca'] = $ca; }
        $docs = array();
        foreach (isset($p['docs']) && is_array($p['docs']) ? array_slice($p['docs'], 0, 30) : array() as $dc) {
            $dn = isset($dc['n']) ? sanitize_text_field($dc['n']) : ''; if ($dn === '') { continue; }
            $docs[] = array('n' => $dn, 'ty' => max(0, min(4, isset($dc['ty']) ? (int) $dc['ty'] : 0)), 'url' => isset($dc['url']) ? esc_url_raw(trim((string) $dc['url'])) : '');
        }
        if ($docs) { $row['docs'] = $docs; }
        $s2 = isset($p['s']) ? sanitize_title($p['s']) : ''; if ($s2 !== '') { $row['s'] = $s2; }
        $k2 = isset($p['k']) ? sanitize_title($p['k']) : ''; if ($k2 !== '') { $row['k'] = $k2; }
        $xa = array_values(array_filter(array_map('intval', explode(',', isset($p['xa']) ? (string) $p['xa'] : '')), function ($x) { return $x > 0 || $x === 0; }));
        if (isset($p['xa']) && trim((string) $p['xa']) !== '' && $xa) { $row['xa'] = $xa; }
        $kt = isset($p['kutu']) ? sanitize_text_field($p['kutu']) : ''; if ($kt !== '') { $row['kutu'] = $kt; }
        $k3 = isset($p['kutu3d']) ? esc_url_raw($p['kutu3d']) : ''; if ($k3 !== '') { $row['kutu3d'] = $k3; }
        foreach (array('on3d', 'ic3d', 'model3d') as $mk) { $mv = isset($p[$mk]) ? esc_url_raw(trim((string) $p[$mk])) : ''; if ($mv !== '') { $row[$mk] = $mv; } }
        $g3 = array(); foreach (array('on', 'ic', 'glb') as $gk) { if (isset($p['g3' . $gk]) && !$p['g3' . $gk]) { $g3[] = $gk; } } if ($g3) { $row['gz3'] = $g3; }
        $n0 = isset($p['n0']) ? sanitize_text_field($p['n0']) : ''; if ($n0 !== '') { $row['n0'] = $n0; }
        $vids = array(); $alk = intrafarma_cms_defaults(); $alk = isset($alk['alk']) ? $alk['alk'] : array();
        foreach (isset($p['videolar']) && is_array($p['videolar']) ? $p['videolar'] : array() as $vv) {
            $id = intrafarma_yt_id(isset($vv['youtube']) ? $vv['youtube'] : ''); if ($id === '') { continue; }
            $vr = array('baslik' => isset($vv['baslik']) ? sanitize_text_field($vv['baslik']) : '', 'youtube' => $id, 'sure' => isset($vv['sure']) ? sanitize_text_field($vv['sure']) : '');
            if (!empty($vv['alan']) && in_array($vv['alan'], $alk, true)) { $vr['alan'] = $vv['alan']; }
            $vr['dil'] = isset($vv['dil']) && in_array($vv['dil'], INTRAFARMA_LANGS, true) ? $vv['dil'] : 'tr';
            $vids[] = $vr; if (count($vids) >= 6) { break; }
        }
        if ($vids) { $row['videolar'] = $vids; }
        if (!empty($p['cop'])) { $row['cop'] = true; }
        if (empty($p['goster'])) { $row['gz'] = true; }
        foreach (array('etk', 'pd') as $fk) {
            $tx = array();
            foreach (INTRAFARMA_LANGS as $l) { $t = isset($p[$fk][$l]) ? sanitize_textarea_field($p[$fk][$l]) : ''; if ($t !== '') { $tx[$l] = $t; } }
            if ($tx) { $row[$fk] = $tx; }
        }
        $blk = array();
        foreach (array('slg', 'd', 'rows', 'ca', 'rz', 'ek') as $bk) { $bv = isset($p['blk'][$bk]) ? (string) $p['blk'][$bk] : ''; if ($bv === 'pro' || $bv === 'gizli') { $blk[$bk] = $bv; } }
        if ($blk) { $row['blk'] = $blk; }
        $out[] = $row;
    }
    if ($out) { update_option('intrafarma_prods', $out); }
    intrafarma_admin_back('intrafarma-urunler', array('kayit' => 1));
});
add_action('admin_post_intrafarma_save_bd', function () {
    intrafarma_admin_guard('intrafarma_save_bd'); update_option('intrafarma_bd_acik', !empty($_POST['acik']));
    intrafarma_admin_back('intrafarma-urunler', array('kayit' => 1));
});
add_action('admin_post_intrafarma_reset_prods', function () {
    intrafarma_admin_guard('intrafarma_reset_prods'); delete_option('intrafarma_prods');
    intrafarma_admin_back('intrafarma-urunler', array('kayit' => 'sifir'));
});

/* ---------- İş ortakları ---------- */
function intrafarma_partner_row($x) {
    $x += array('f' => '', 'n' => '', 'u' => '', 'dk' => false);
    $img = $x['f'] !== '' ? intrafarma_partner_img($x['f']) : '';
    $x += array('gz' => false);
    $h = '<details class="if-item' . (!empty($x['gz']) ? ' l77-gz' : '') . '"' . ($x['n'] === '' ? ' open' : '') . '><summary><span class="if-thumb">' . ($img ? '<img src="' . esc_url($img) . '" alt="">' : '') . '</span><span class="if-title">' . ($x['n'] !== '' ? esc_html($x['n']) : 'Yeni iş ortağı') . '</span><span class="l77-gzt">gizli</span>' . intrafarma_row_tools() . '</summary><div class="if-body">';
    $h .= '<p><label class="if-check"><input type="checkbox" data-f="goster"' . checked(empty($x['gz']), true, false) . '> <b>Sitede göster</b></label></p>';
    $h .= '<div class="if-media"><div class="if-prev">' . ($img ? '<img src="' . esc_url($img) . '" alt="">' : '<span>Logo yok</span>') . '</div><div><input type="hidden" data-f="f" value="' . esc_attr($x['f']) . '"><button type="button" class="button if-pick">Logo seç</button><p class="description">İsteğe bağlı: logo yoksa firmanın adı yazı olarak görünür. Beyaz zeminli, yatay logo en iyi sonucu verir.</p></div></div>';
    $h .= '<div class="if-grid"><label>Ad<input type="text" class="if-name regular-text" data-f="n" value="' . esc_attr($x['n']) . '" required></label><label>Web adresi<input type="url" class="regular-text" data-f="u" value="' . esc_attr($x['u']) . '" placeholder="https://"></label>';
    $h .= '<label class="if-check"><input type="checkbox" data-f="dk"' . checked(!empty($x['dk']), true, false) . '> Logo koyu zemin için (beyaz logo)</label></div></div></details>';
    return $h;
}
function intrafarma_admin_partners() {
    $list = intrafarma_cms_partners();
    intrafarma_admin_head('İş ortakları', 'Ana sayfadaki kayan logo şeridi ve Hakkımızda sayfasındaki iş ortakları bölümü bu listeden oluşur.');
    echo '<form method="post" action="' . esc_url(admin_url('admin-post.php')) . '" class="if-form if-list-form" data-name="partners">';
    wp_nonce_field('intrafarma_save_partners');
    echo '<input type="hidden" name="action" value="intrafarma_save_partners"><input type="hidden" name="json" value=""><p class="if-count"><span class="if-total">' . count($list) . '</span> iş ortağı</p><div class="if-list">';
    foreach ($list as $x) { echo intrafarma_partner_row((array) $x); }
    echo '</div><template class="if-tpl">' . intrafarma_partner_row(array()) . '</template>';
    echo '<p><button type="button" class="button if-add">+ İş ortağı ekle</button></p><div class="if-save"><button class="button button-primary button-hero">Kaydet</button></div></form>';
    intrafarma_reset_form('intrafarma_reset_partners', 'İlk iş ortağı listesine dön');
    echo '</div>';
}
add_action('admin_post_intrafarma_save_partners', function () {
    intrafarma_admin_guard('intrafarma_save_partners');
    $in = json_decode(isset($_POST['json']) ? wp_unslash($_POST['json']) : '', true);
    $out = array();
    foreach (is_array($in) ? $in : array() as $x) {
        $n = isset($x['n']) ? sanitize_text_field($x['n']) : '';
        $f = isset($x['f']) ? (string) $x['f'] : '';
        $f = preg_match('/^[a-z0-9-]+$/', $f) ? $f : esc_url_raw($f);
        if ($n === '') { continue; }                               // adı olmayan satır alınmaz; logosuz firma adıyla görünür
        $out[] = array('f' => $f, 'n' => $n, 'u' => isset($x['u']) ? esc_url_raw($x['u']) : '', 'dk' => !empty($x['dk']), 'gz' => empty($x['goster']));
    }
    if ($out) { update_option('intrafarma_partners', $out); }
    intrafarma_admin_back('intrafarma-ortaklar', array('kayit' => 1));
});
add_action('admin_post_intrafarma_reset_partners', function () {
    intrafarma_admin_guard('intrafarma_reset_partners'); delete_option('intrafarma_partners');
    intrafarma_admin_back('intrafarma-ortaklar', array('kayit' => 'sifir'));
});

/* ---------- Bölüm görselleri ----------
 * Bilim, Güncel ve Hakkımızda sayfalarındaki kart bölümleri: kaç kart görüneceği, fotoğraflar, bağlantılar
 * ve "Örnektir" etiketi. Kartların yazıları Metinler ekranından değişir (bk1_n, ev1_t, bl1_t, md1_t ...).
 */
define('INTRAFARMA_ORN', array(
    'etkinlik' => array('Etkinlikler', 'Güncel sayfası', 3, false, true, ''),
    'yazi' => array('Yazılar', 'Güncel sayfası', 3, true, true, 'Kapak görseli'),
    'basin' => array('Basında biz', 'Hakkımızda sayfası', 3, false, true, ''),
));
function intrafarma_orn_get() { $o = get_option('intrafarma_orn'); return is_array($o) ? $o : array(); }
/** Siteye giden biçim: yalnızca dolu alanlar, adresler tam halde */
function intrafarma_orn_public($o) {
    $out = array('tag' => !isset($o['tag']) || !empty($o['tag']));
    foreach (INTRAFARMA_ORN as $k => $d) {
        if (isset($o['n_' . $k]) && $o['n_' . $k] !== '') { $out['n_' . $k] = (int) $o['n_' . $k]; }
        $rows = isset($o[$k]) && is_array($o[$k]) ? $o[$k] : array();
        $out[$k] = array_values(array_map(function ($r) {
            return array('img' => !empty($r['img']) ? esc_url_raw(intrafarma_media_url($r['img'])) : '', 'url' => !empty($r['url']) ? esc_url_raw($r['url']) : '');
        }, array_slice($rows, 0, $d[2])));
    }
    foreach (array('alan' => 6, 'uretim' => 3) as $k => $max) {
        if (!empty($o[$k]) && is_array($o[$k])) { $out[$k] = array_map(function ($u) { return $u ? esc_url_raw(intrafarma_media_url($u)) : ''; }, array_slice(array_values($o[$k]), 0, $max)); }
    }
    if (!empty($o['film']) && is_array($o['film'])) {
        $out['film'] = array('img' => !empty($o['film']['img']) ? esc_url_raw(intrafarma_media_url($o['film']['img'])) : '', 'url' => !empty($o['film']['url']) ? esc_url_raw($o['film']['url']) : '');
    }
    return $out;
}
function intrafarma_orn_media($name, $val, $label) {
    $val = (string) $val;
    return '<div class="if-media"><div class="if-prev">' . ($val ? '<img src="' . esc_url(intrafarma_media_url($val)) . '" alt="">' : '<span>Görsel yok</span>') . '</div><div><input type="hidden" name="' . esc_attr($name) . '" value="' . esc_attr($val) . '"><button type="button" class="button if-pick">' . esc_html($label) . ' seç</button> <button type="button" class="button-link if-clear">Kaldır</button></div></div>';
}
function intrafarma_admin_orn() {
    $o = intrafarma_orn_get();
    $tagOn = !isset($o['tag']) || !empty($o['tag']);
    intrafarma_admin_head('Bölüm görselleri', 'Bilim, Güncel ve Hakkımızda sayfalarındaki kart bölümleri. Kartların yazılarını Metinler ekranından, fotoğraflarını, bağlantılarını ve sayılarını buradan değiştirirsiniz.');
    echo '<form method="post" action="' . esc_url(admin_url('admin-post.php')) . '" class="if-form">';
    wp_nonce_field('intrafarma_save_orn');
    echo '<input type="hidden" name="action" value="intrafarma_save_orn">';
    echo '<h2>"Örnektir" etiketi</h2><p><label><input type="checkbox" name="orn[tag]" value="1"' . checked($tagOn, true, false) . '> Kartlarda "Örnektir" etiketini ve bölüm altındaki örnek notunu göster</label></p><p class="description">Gerçek isimleri, fotoğrafları ve yazıları girdikten sonra bu kutunun işaretini kaldırın.</p>';
    foreach (INTRAFARMA_ORN as $k => $d) {
        list($title, $where, $max, $hasImg, $hasUrl, $imgLabel) = $d;
        $cnt = isset($o['n_' . $k]) && $o['n_' . $k] !== '' ? (int) $o['n_' . $k] : $max;
        echo '<h2>' . esc_html($title) . ' <span class="if-sub">· ' . esc_html($where) . '</span></h2><table class="form-table"><tbody>';
        echo '<tr><th><label for="if_n_' . $k . '">Görünen kart sayısı</label></th><td><select id="if_n_' . $k . '" name="orn[n_' . $k . ']">';
        for ($i = 0; $i <= $max; $i++) { echo '<option value="' . $i . '"' . selected($cnt, $i, false) . '>' . ($i ? $i : 'Hiçbiri (bölümde "Hazırlanıyor" yazar)') . '</option>'; }
        echo '</select><p class="description">Kartlar sırayla gösterilir: 2 seçerseniz 1. ve 2. kart görünür. En çok ' . $max . ' kart.</p></td></tr>';
        if ($hasImg || $hasUrl) {
            for ($i = 1; $i <= $max; $i++) {
                $r = isset($o[$k][$i - 1]) && is_array($o[$k][$i - 1]) ? $o[$k][$i - 1] : array();
                echo '<tr><th>' . $i . '. kart</th><td>';
                if ($hasImg) { echo intrafarma_orn_media('orn[' . $k . '][' . ($i - 1) . '][img]', isset($r['img']) ? $r['img'] : '', $imgLabel); }
                if ($hasUrl) { echo '<p><label>Bağlantı <input type="url" class="large-text" name="orn[' . $k . '][' . ($i - 1) . '][url]" value="' . esc_attr(isset($r['url']) ? $r['url'] : '') . '" placeholder="https://"></label></p>'; }
                echo '</td></tr>';
            }
        }
        echo '</tbody></table>';
    }
    echo '<h2>Klinik alan görselleri <span class="if-sub">· ana sayfa ve klinik alan kartları</span></h2><table class="form-table"><tbody>';
    foreach (intrafarma_ca_names() as $ci => $cn) { echo '<tr><th>' . esc_html($cn) . '</th><td>' . intrafarma_orn_media('orn[alan][' . $ci . ']', isset($o['alan'][$ci]) ? $o['alan'][$ci] : '', 'Görsel') . '</td></tr>'; }
    echo '</tbody></table><p class="description">Boş bırakılan alanda temanın kendi görseli görünür.</p>';
    echo '<h2>Üretim fotoğrafları <span class="if-sub">· Özel üretim sayfası</span></h2><table class="form-table"><tbody>';
    foreach (array('Tesis', 'Laboratuvar ve üretim', 'Ürün detayları') as $ui => $un) { echo '<tr><th>' . ($ui + 1) . '. fotoğraf<br><small>' . esc_html($un) . '</small></th><td>' . intrafarma_orn_media('orn[uretim][' . $ui . ']', isset($o['uretim'][$ui]) ? $o['uretim'][$ui] : '', 'Fotoğraf') . '</td></tr>'; }
    echo '</tbody></table><p class="description">Fotoğrafların üstündeki başlıklar Metinler ekranından değişir (ur_f1, ur_f2, ur_f3).</p>';
    $f = isset($o['film']) && is_array($o['film']) ? $o['film'] : array();
    echo '<h2>Tanıtım filmi <span class="if-sub">· Hakkımızda sayfası</span></h2><table class="form-table"><tbody><tr><th>Kapak görseli</th><td>' . intrafarma_orn_media('orn[film][img]', isset($f['img']) ? $f['img'] : '', 'Kapak') . '<p class="description">Boşsa laboratuvar fotoğrafı görünür.</p></td></tr>';
    echo '<tr><th><label for="if_film">Film adresi</label></th><td><input id="if_film" type="url" class="large-text" name="orn[film][url]" value="' . esc_attr(isset($f['url']) ? $f['url'] : '') . '" placeholder="https://www.youtube.com/watch?v=..."><p class="description">Kapağa tıklanınca bu adres yeni sekmede açılır.</p></td></tr></tbody></table>';
    echo '<div class="if-save"><button class="button button-primary button-hero">Kaydet</button></div></form>';
    intrafarma_reset_form('intrafarma_reset_orn', 'Bölüm görsellerini ilk haline döndür');
    echo '</div>';
}
add_action('admin_post_intrafarma_save_orn', function () {
    intrafarma_admin_guard('intrafarma_save_orn');
    $in = isset($_POST['orn']) && is_array($_POST['orn']) ? wp_unslash($_POST['orn']) : array();
    $clean = function ($u) { $u = trim((string) $u); return $u === '' ? '' : esc_url_raw($u); };
    $out = array('tag' => !empty($in['tag']));
    foreach (INTRAFARMA_ORN as $k => $d) {
        $out['n_' . $k] = isset($in['n_' . $k]) ? max(0, min($d[2], (int) $in['n_' . $k])) : $d[2];
        $rows = array();
        for ($i = 0; $i < $d[2]; $i++) {
            $r = isset($in[$k][$i]) && is_array($in[$k][$i]) ? $in[$k][$i] : array();
            $rows[] = array('img' => $d[3] && isset($r['img']) ? $clean($r['img']) : '', 'url' => $d[4] && isset($r['url']) ? $clean($r['url']) : '');
        }
        $out[$k] = $rows;
    }
    foreach (array('alan' => 6, 'uretim' => 3) as $k => $max) {
        $out[$k] = array(); for ($i = 0; $i < $max; $i++) { $out[$k][] = isset($in[$k][$i]) ? $clean($in[$k][$i]) : ''; }
    }
    $f = isset($in['film']) && is_array($in['film']) ? $in['film'] : array();
    $out['film'] = array('img' => isset($f['img']) ? $clean($f['img']) : '', 'url' => isset($f['url']) ? $clean($f['url']) : '');
    update_option('intrafarma_orn', $out);
    intrafarma_admin_back('intrafarma-bolumler', array('kayit' => 1));
});
add_action('admin_post_intrafarma_reset_orn', function () {
    intrafarma_admin_guard('intrafarma_reset_orn'); delete_option('intrafarma_orn');
    intrafarma_admin_back('intrafarma-bolumler', array('kayit' => 'sifir'));
});

/* ---------- İletişim ve sosyal medya ---------- */
function intrafarma_admin_set() {
    $s = intrafarma_cms_set();
    intrafarma_admin_head('İletişim ve sosyal medya', 'İletişim sayfasındaki adres, telefon ve e-posta ile sitedeki sosyal medya simgelerinin bağlantıları. Bu bilgiler tüm dillerde aynıdır.');
    echo '<form method="post" action="' . esc_url(admin_url('admin-post.php')) . '" class="if-form">';
    wp_nonce_field('intrafarma_save_set');
    echo '<input type="hidden" name="action" value="intrafarma_save_set"><h2>İletişim</h2><table class="form-table"><tbody>';
    echo '<tr><th><label for="if_adres">Adres</label></th><td><textarea id="if_adres" name="set[adres]" rows="3" class="large-text">' . esc_textarea($s['adres']) . '</textarea><p class="description">Boş bırakılan alanda sitenin ilk bilgisi görünür.</p></td></tr>';
    echo '<tr><th><label for="if_tel">Telefon</label></th><td><input id="if_tel" type="text" name="set[telefon]" class="regular-text" value="' . esc_attr($s['telefon']) . '" placeholder="+90 212 000 00 00"><p class="description">Telefondan tıklanınca arama başlatır.</p></td></tr>';
    echo '<tr><th><label for="if_mail">E-posta</label></th><td><input id="if_mail" type="email" name="set[eposta]" class="regular-text" value="' . esc_attr($s['eposta']) . '" placeholder="info@intrafarma.com.tr"></td></tr>';
    echo '</tbody></table><h2>Ürün kataloğu</h2><p>Katalog yalnızca Pro alanında (sağlık profesyoneli girişinden sonra) indirilebilir. PDF yükleyin ya da kütüphaneden seçin.</p><table class="form-table"><tbody>';
    foreach (array('katalog_tr' => 'Türkçe katalog (PDF)', 'katalog_en' => 'İngilizce katalog (PDF)') as $k => $lab) {
        echo '<tr><th><label for="if_' . $k . '">' . $lab . '</label></th><td><div class="if-file"><input id="if_' . $k . '" type="url" name="set[' . $k . ']" class="large-text if-url" value="' . esc_attr($s[$k]) . '" placeholder="https://"> <button type="button" class="button if-pickf" data-type="application/pdf">PDF seç</button></div></td></tr>';
    }
    echo '</tbody></table><h2>Sosyal medya</h2><p>Boş bırakılan hesabın simgesi sitede gizlenir.</p><table class="form-table"><tbody>';
    foreach (array('instagram' => 'Instagram', 'facebook' => 'Facebook', 'linkedin' => 'LinkedIn', 'youtube' => 'YouTube') as $k => $lab) {
        echo '<tr><th><label for="if_' . $k . '">' . $lab . '</label></th><td><input id="if_' . $k . '" type="url" name="set[' . $k . ']" class="large-text" value="' . esc_attr($s[$k]) . '" placeholder="https://"></td></tr>';
    }
    echo '</tbody></table><div class="if-save"><button class="button button-primary button-hero">Kaydet</button></div></form></div>';
}
add_action('admin_post_intrafarma_save_set', function () {
    intrafarma_admin_guard('intrafarma_save_set');
    $in = isset($_POST['set']) && is_array($_POST['set']) ? wp_unslash($_POST['set']) : array();
    $out = array(
        'adres' => isset($in['adres']) ? sanitize_textarea_field($in['adres']) : '',
        'telefon' => isset($in['telefon']) ? sanitize_text_field($in['telefon']) : '',
        'eposta' => isset($in['eposta']) ? sanitize_email($in['eposta']) : '',
    );
    foreach (array('instagram', 'facebook', 'linkedin', 'youtube', 'katalog_tr', 'katalog_en') as $k) { $out[$k] = isset($in[$k]) ? esc_url_raw(trim($in[$k])) : ''; }
    update_option('intrafarma_set', $out);
    intrafarma_admin_back('intrafarma-iletisim', array('kayit' => 1));
});

/* ---------- Sayfalar listesinde ve düzenleyicide yönlendirici notlar ---------- */
function intrafarma_is_design_page($post) {
    if (!$post || $post->post_type !== 'page') { return false; }
    if ((int) get_option('page_on_front') === (int) $post->ID) { return true; }
    return !$post->post_parent && isset(INTRAFARMA_PAGES[$post->post_name]);
}
add_filter('display_post_states', function ($states, $post) {
    if (intrafarma_is_design_page($post)) { $states['intrafarma'] = 'Intrafarma tasarım sayfası'; }
    return $states;
}, 10, 2);
add_action('admin_notices', function () {
    $s = function_exists('get_current_screen') ? get_current_screen() : null;
    if (!$s || $s->base !== 'post' || $s->post_type !== 'page') { return; }
    global $post;
    if (!intrafarma_is_design_page($post)) { return; }
    echo '<div class="notice notice-info"><p><b>Bu sayfanın tasarımı ve içeriği temadan gelir.</b> Buraya yazılan yazı sitede görünmez. Yazıları değiştirmek için <a href="' . esc_url(intrafarma_admin_url('intrafarma-metinler')) . '">Intrafarma → Metinler</a>\'i kullanın. Bu sayfayı silmeyin.</p></div>';
});


/* Home portfolio artwork remains replaceable without editing the template. */
add_action('customize_register', function ($wp_customize) {
    $wp_customize->add_section('intrafarma_portfolio', array('title' => 'Intrafarma · Ana sayfa ürün görseli', 'priority' => 35));
    $wp_customize->add_setting('intrafarma_home_product_image', array('default' => '', 'sanitize_callback' => 'esc_url_raw', 'transport' => 'refresh'));
    $wp_customize->add_control(new WP_Customize_Image_Control($wp_customize, 'intrafarma_home_product_image', array(
        'label' => 'Ürün portföyü görseli', 'section' => 'intrafarma_portfolio',
        'description' => 'Gerçek ürün görselinizi seçin. Boş bırakıldığında temadaki Regenflex Kit görseli kullanılır. Yatay, beyaz veya şeffaf zeminli görsel önerilir.'
    )));
});

/* KVKK sayfası düzenlenirken kısa yol gösterici not */
add_action('admin_notices', function () {
    $s = function_exists('get_current_screen') ? get_current_screen() : null;
    if (!$s || $s->base !== 'post' || $s->post_type !== 'page') { return; }
    $p = get_post(isset($_GET['post']) ? (int) $_GET['post'] : 0);
    if (!$p || $p->post_name !== 'kvkk') { return; }
    echo '<div class="notice notice-info"><p><strong>KVKK aydınlatma metni:</strong> Bu sayfadaki metin sitede aynen gösterilir. Başlıklar (Başlık 2 ve Başlık 3) sol taraftaki içindekiler listesini kendiliğinden oluşturur. Metni tamamen silerseniz temadaki imzalı metin geri gelir. Metinde değişiklik yapmadan önce hukuk danışmanınızın onayını alın.</p></div>';
});
