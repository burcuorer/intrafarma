<?php
if (!defined('ABSPATH')) { exit; }
/* ===================== Intrafarma Editör rolü: içerik serbest, tasarım kilitli =====================
 * Müşteri ekibi: Intrafarma menüsü, Ortam, Yazılar, Talepler ve Profil. Tema, eklenti, kullanıcı, ayar ve
 * Özelleştirici yetkisi yok. Tasarım sayfaları (ana sayfa ve sabit sayfalar) silinemez, blok düzenleyiciyle açılmaz.
 */
define('INTRAFARMA_ROLE', 'intrafarma_editor');
define('INTRAFARMA_ROLE_VER', '3');

function intrafarma_role_caps() {
    return array(
        'read' => true, 'upload_files' => true, 'intrafarma_icerik' => true,
        'edit_posts' => true, 'edit_others_posts' => true, 'edit_published_posts' => true, 'edit_private_posts' => true,
        'publish_posts' => true, 'read_private_posts' => true,
        'delete_posts' => true, 'delete_others_posts' => true, 'delete_published_posts' => true, 'delete_private_posts' => true,
    );
}
/* rol ve yönetici yetkisi: tema kurulunca ve rol tanımı değişince bir kez */
add_action('init', function () {
    if (get_option('intrafarma_role_ver') === INTRAFARMA_ROLE_VER) { return; }
    remove_role(INTRAFARMA_ROLE);
    add_role(INTRAFARMA_ROLE, 'Intrafarma Editör', intrafarma_role_caps());
    $a = get_role('administrator'); if ($a) { $a->add_cap('intrafarma_icerik'); }
    update_option('intrafarma_role_ver', INTRAFARMA_ROLE_VER);
}, 1);
add_action('switch_theme', function () { remove_role(INTRAFARMA_ROLE); delete_option('intrafarma_role_ver'); });

function intrafarma_is_editor($u = null) {
    $u = $u ? $u : wp_get_current_user();
    return $u && in_array(INTRAFARMA_ROLE, (array) $u->roles, true) && !user_can($u, 'manage_options');
}

/* Kilitli yetkiler: rolün kendisinde yok; başka bir eklenti eklese bile editörde kapalı */
add_filter('user_has_cap', function ($all, $caps, $args, $user) {
    if (!$user || !in_array(INTRAFARMA_ROLE, (array) $user->roles, true) || !empty($all['manage_options'])) { return $all; }
    foreach (array('switch_themes', 'edit_themes', 'edit_theme_options', 'install_themes', 'delete_themes', 'update_themes', 'customize',
        'install_plugins', 'activate_plugins', 'edit_plugins', 'delete_plugins', 'update_plugins', 'edit_users', 'list_users', 'create_users',
        'delete_users', 'promote_users', 'manage_options', 'edit_pages', 'edit_others_pages', 'delete_pages', 'delete_others_pages',
        'publish_pages', 'manage_categories', 'unfiltered_html', 'import', 'export', 'moderate_comments', 'edit_files', 'update_core') as $c) {
        $all[$c] = false;
    }
    return $all;
}, 99, 4);

/* Menüler: yalnız Intrafarma, Ortam, Yazılar ve Profil (Talepler Intrafarma menüsünün altında) */
add_action('admin_menu', function () {
    if (!intrafarma_is_editor()) { return; }
    foreach (array('index.php', 'edit-comments.php', 'tools.php', 'edit.php?post_type=page', 'themes.php', 'plugins.php', 'options-general.php') as $m) { remove_menu_page($m); }
    remove_submenu_page('edit.php', 'edit-tags.php?taxonomy=category');
    remove_submenu_page('edit.php', 'edit-tags.php?taxonomy=post_tag');
}, 999);
/* Pano yerine Intrafarma başlangıç sayfası */
add_action('load-index.php', function () { if (intrafarma_is_editor()) { wp_safe_redirect(admin_url('admin.php?page=intrafarma')); exit; } });
add_filter('login_redirect', function ($to, $req, $user) {
    return ($user instanceof WP_User && intrafarma_is_editor($user)) ? admin_url('admin.php?page=intrafarma') : $to;
}, 10, 3);
/* Kilitli ekranlara adresle girilirse */
add_action('admin_init', function () {
    if (!intrafarma_is_editor() || wp_doing_ajax()) { return; }
    global $pagenow;
    $deny = array('customize.php', 'widgets.php', 'nav-menus.php', 'themes.php', 'theme-editor.php', 'theme-install.php', 'plugins.php', 'plugin-install.php',
        'plugin-editor.php', 'users.php', 'user-new.php', 'options-general.php', 'tools.php', 'site-editor.php', 'edit-tags.php', 'term.php', 'edit-comments.php');
    $page = isset($_GET['post_type']) ? sanitize_key($_GET['post_type']) : '';
    if (in_array($pagenow, $deny, true) || ($pagenow === 'edit.php' && $page === 'page') || ($pagenow === 'post-new.php' && $page === 'page')) {
        wp_die('Bu bölüm sitenin tasarımına aittir ve Intrafarma Editör rolüne kapalıdır. İçerik değişiklikleri için <a href="' . esc_url(admin_url('admin.php?page=intrafarma')) . '">Intrafarma menüsünü</a> kullanın.', 'Kapalı bölüm', array('response' => 403));
    }
});
/* Üst çubuk: Özelleştir, yeni sayfa, yorumlar yok */
add_action('admin_bar_menu', function ($bar) {
    if (!intrafarma_is_editor()) { return; }
    foreach (array('customize', 'new-page', 'comments', 'themes', 'widgets', 'menus', 'new-user', 'updates', 'site-editor') as $n) { $bar->remove_node($n); }
}, 999);

/* ---------- tasarım sayfaları: silinemez, şablonu değişmez, blok düzenleyici kapalı ---------- */
function intrafarma_locked_page($post) {
    $post = get_post($post);
    return $post && function_exists('intrafarma_is_design_page') && intrafarma_is_design_page($post) && $post->post_name !== 'kvkk';
}
add_filter('pre_trash_post', function ($r, $post) { return intrafarma_locked_page($post) ? false : $r; }, 10, 2);
add_filter('pre_delete_post', function ($r, $post) { return intrafarma_locked_page($post) ? false : $r; }, 10, 2);
add_filter('map_meta_cap', function ($caps, $cap, $uid, $args) {
    if (in_array($cap, array('delete_post', 'delete_page'), true) && !empty($args[0]) && intrafarma_locked_page($args[0])) { $caps[] = 'do_not_allow'; }
    return $caps;
}, 10, 4);
add_filter('use_block_editor_for_post', function ($use, $post) { return intrafarma_locked_page($post) ? false : $use; }, 10, 2);
add_filter('theme_page_templates', function ($t) { return array(); });
/* tasarım sayfasının adresi (slug) ve üst sayfası değişmesin */
add_filter('wp_insert_post_data', function ($data, $arr) {
    if (empty($arr['ID'])) { return $data; }
    $old = get_post((int) $arr['ID']);
    if (!intrafarma_locked_page($old)) { return $data; }
    $data['post_name'] = $old->post_name; $data['post_parent'] = $old->post_parent;
    if ($data['post_status'] !== 'publish' && $old->post_status === 'publish') { $data['post_status'] = 'publish'; }
    return $data;
}, 99, 2);

/* ---------- yazı kategorileri: sabit liste (editör ekleyemez, siler; yazıya atar) ---------- */
define('INTRAFARMA_CATS', array(
    'bilimsel-platform' => 'Bilimsel Platform', 'guncel' => 'Güncel', 'hekim-roportaji' => 'Hekim Röportajı', 'makale-ozeti' => 'Makale Özeti',
    'basinda-biz' => 'Basında Biz', 'haberler' => 'Haberler', 'videolar' => 'Videolar',
));
function intrafarma_ensure_cats() {
    foreach (INTRAFARMA_CATS as $slug => $name) {
        if (!term_exists($slug, 'category')) { wp_insert_term($name, 'category', array('slug' => $slug)); }
    }
}
add_action('after_switch_theme', 'intrafarma_ensure_cats');
add_action('init', function () { if (get_option('intrafarma_cats_ver') !== INTRAFARMA_VER) { intrafarma_ensure_cats(); update_option('intrafarma_cats_ver', INTRAFARMA_VER); } }, 21);
/* yazı ekranında kısa not */
add_action('admin_notices', function () {
    $s = function_exists('get_current_screen') ? get_current_screen() : null;
    if (!$s || $s->post_type !== 'post' || !in_array($s->base, array('post', 'edit'), true)) { return; }
    echo '<div class="notice notice-info"><p><b>Yazılar sitede kategoriye göre görünür:</b> Basında Biz, Haberler, Videolar ve Güncel → Güncel sayfası ve İletişim\'teki Medya Merkezi; Bilimsel Platform, Hekim Röportajı ve Makale Özeti → Bilim sayfası. <b>Öne çıkan görsel</b> kartın görselidir. Videolar kategorisinde YouTube bağlantısını yazının içine yapıştırın.</p></div>';
});
