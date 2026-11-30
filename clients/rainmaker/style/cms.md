# CMS: rainmaker

- WordPress + Elementor 4.4.2 (site), but blog posts are plain HTML in post_content (Elementor data is empty on posts; verified on post 2132, 2026-11-27). No page-builder markup in posts.
- REST via `python scripts/wp.py rainmaker METHOD PATH [json]` (application password in .env `RAINMAKER_WP_USERNAME` / `RAINMAKER_WP_APP_PASSWORD`, admin user 2).
- Yoast title, description and focus keyphrase ARE REST-writable on posts: `meta._yoast_wpseo_title`, `_yoast_wpseo_metadesc`, `_yoast_wpseo_focuskw`. Always verify with `context=edit`.
- Post author 1, category 1 (Blog default). Featured image set via `featured_media`; the post body also opens with `<figure class="draft-hero-image"><img ... style="display:block;width:100%;height:auto;border-radius:18px"></figure>` (house pattern).
- Tables are wrapped in `<div class="draft-table-wrap">`. H2 ids `draft-section-N` are optional.
- New posts are pushed as DRAFT. Publish only on the user's approval.
- Image floor (all clients): file at least 2x display width, JPEG q90+, realistic documentary-style photo of the section's situation.
