<?php
if (!defined('ABSPATH')) { exit; }
/* ===================== Yazılar → sitedeki kartlar =====================
 * Her kategorinin son yazıları IF_CMS.yazilar ile siteye gider; inc/yazilar.js ilgili bölümdeki "yakında" kartının
 * yerine kartları koyar ve İletişim'deki Medya Merkezi'ni (k24Fill) doldurur. Yazı yoksa yer tutucu kalır.
 */
define('INTRAFARMA_CAT_SEC', array(
    'basinda-biz' => 'basinda-biz', 'haberler' => 'haberler', 'videolar' => 'videolar', 'guncel' => 'duyurular',
    'bilimsel-platform' => 'blog', 'hekim-roportaji' => 'blog', 'makale-ozeti' => 'blog',
));
function intrafarma_yazilar_payload() {
    static $out = null; if ($out !== null) { return $out; }
    $out = array();
    foreach (INTRAFARMA_CAT_SEC as $cat => $sec) {
        $q = new WP_Query(array('post_type' => 'post', 'post_status' => 'publish', 'category_name' => $cat, 'posts_per_page' => 6, 'no_found_rows' => true, 'ignore_sticky_posts' => true));
        foreach ($q->posts as $p) {
            $img = get_the_post_thumbnail_url($p, 'medium_large');
            $yt = '';
            if (preg_match('#(?:youtu\.be/|youtube(?:-nocookie)?\.com/(?:watch\?(?:.*&)?v=|embed/|shorts/|live/))([\w-]{11})#', (string) $p->post_content, $m)) { $yt = $m[1]; }
            /* Kapak: yalnız yazının öne çıkan görseli. YouTube kapağı yüklenmez (KVKK metni: oynat düğmesine basana kadar bağlantı yok). */
            $ex = has_excerpt($p) ? get_the_excerpt($p) : wp_trim_words(wp_strip_all_tags(strip_shortcodes((string) $p->post_content)), 22, '…');
            $out[$sec][] = array('t' => html_entity_decode(get_the_title($p), ENT_QUOTES, 'UTF-8'), 'u' => get_permalink($p), 'img' => $img ? $img : '', 'd' => get_the_date('Y-m-d', $p),
                'dt' => date_i18n('j F Y', get_post_time('U', false, $p)), 'c' => INTRAFARMA_CATS[$cat], 'x' => $ex, 'yt' => $yt);
        }
        wp_reset_postdata();
    }
    foreach ($out as &$l) { usort($l, function ($a, $b) { return strcmp($b['d'], $a['d']); }); $l = array_slice($l, 0, 6); } unset($l);
    return $out;
}
add_action('wp_enqueue_scripts', function () {
    if (intrafarma_view() === '') { return; }
    wp_enqueue_script('intrafarma-yazilar', intrafarma_uri() . '/inc/yazilar.js', array('intrafarma-app2'), INTRAFARMA_VER, true);
    wp_add_inline_script('intrafarma-yazilar', 'window.IF_YAZI=' . wp_json_encode(intrafarma_yazilar_payload(), JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE) . ';', 'before');
    wp_add_inline_style('intrafarma-app', '.k28-g{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:24px}.k28-a a{display:flex;flex-direction:column;gap:8px;height:100%;color:inherit;text-decoration:none;background:#fff;border:1px solid rgba(18,54,95,.12);border-radius:14px;overflow:hidden;transition:box-shadow .2s,transform .2s}.k28-a a:hover{box-shadow:0 10px 28px rgba(18,54,95,.12);transform:translateY(-2px)}.k28-im{aspect-ratio:16/10;background:#EEF3F8;overflow:hidden}.k28-im img{width:100%;height:100%;object-fit:cover;display:block}.k28-a small,.k28-a h3,.k28-a time,.k28-a p{margin:0 18px}.k28-a small{color:var(--pri,#1E5AA8);font-weight:600;font-size:12px;letter-spacing:.04em;text-transform:uppercase}.k28-a h3{font-size:18px;line-height:1.3}.k28-a time{font-size:13px;opacity:.7}.k28-a p{font-size:15px;line-height:1.5;opacity:.85;padding-bottom:18px}');
}, 25);
/* yazının kendi sayfası (tek yazı, kategori arşivi) sade şablonla açılır: index.php */
