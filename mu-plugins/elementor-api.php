<?php
/*
 * Plugin Name: Elementor na API (wpel)
 * Description: Libera o _elementor_data na API REST só para quem pode editar o post, e limpa o cache/CSS do Elementor quando ele muda.
 * License: MIT
 */
add_action('init', function () {
    foreach (['page', 'post'] as $tipo) {
        register_post_meta($tipo, '_elementor_data', [
            'type' => 'string', 'single' => true, 'show_in_rest' => true,
            'auth_callback' => fn($ok, $chave, $id) => current_user_can('edit_post', $id),
        ]);
    }
});
// depois de cada mudança: apaga o cache de elementos e o CSS, para o Elementor gerar de novo
add_action('updated_post_meta', function ($mid, $id, $chave) {
    if ($chave !== '_elementor_data') return;
    delete_post_meta($id, '_elementor_element_cache');
    delete_post_meta($id, '_elementor_css');
    if (class_exists('\Elementor\Plugin')) {
        \Elementor\Plugin::$instance->files_manager->clear_cache();
    }
}, 10, 3);
