# Rainmaker: mandatory rules

Onboarded 2026-11-27 from the live site. Every agent reads this, then `reference/blog-writing-master-manual.md` (wins on writing), `reference/blog-standard-seo-aeo-geo-aio.md`, `reference/conversational-voice.md`, and `clients/rainmaker/style/*.md`.

1. Structure: hero figure, Short answer, Key takeaways list, question-style H2s each answered in the first sentence, at least one sourced comparison or numbers table, a practical checklist, "Where should you start?", FAQ (H3 questions) mirrored in FAQPage JSON-LD that matches the visible text. No forced word or FAQ counts.
2. Evidence first: claim-to-source register in the research file. Never invent stats, studies, case results, prices, tools' features or quotes. Date and scope every comparison and cost.
3. Uniqueness: check every new topic against all 38+ existing posts and their H2s (`wp/v2/posts`) and the service pages. Link the closest existing posts (2132 ChatGPT prompts, 2026 GEO, 1939 AI eCommerce SEO, 2106 eCommerce keyword research) with 2-5 word descriptive anchors, never "our guide".
4. Internal links: 3-6, all returning 200. External links only to primary sources.
5. Meta: Yoast title <= 60 chars (no brand suffix, house pattern of post 2132), description 150-160 chars with the focus keyphrase, focus keyphrase set, excerpt = description.
6. Draft only. Nothing goes live without the user's approval. Then LinkedIn (and other channels only if the user asks).
7. Master manual section 17 stop gates: any failure means NOT READY FOR PUBLICATION with the blockers listed.

## Images (user, 2026-11-27)
- Featured image acts out the blog title, with short readable on-screen labels that name the topic. The theme does not print the featured image, so the same image is also the in-content hero (`figure.draft-hero-image`).
- 2-3 more images inside the post, each under the H2 it shows, acting out that section (labels on screens and props). No generic person-at-desk photos.
- LinkedIn creative: square, headline bar (#c8102e), wrong-way vs right-way split panel from the post's hook, "rainmaker.uno" footer.
- File 2x the 760px display width (1672px), JPEG q92 4:4:4, descriptive alt text. WordPress converts uploads to AVIF.

## External links (user, 2026-11-27)
- Every external link opens in a new tab: `target="_blank" rel="noopener noreferrer"`. Internal rainmaker.uno links stay in the same tab.
- Older posts are built with Elementor (`_elementor_edit_mode: builder`). They render from `_elementor_data`, not post content, so make link changes there too (text-editor HTML, and `is_external: "on"` on link settings). Then `DELETE elementor/v1/cache`.
- QA gate: count the external links in the live article that lack `_blank`. The count must be 0.
