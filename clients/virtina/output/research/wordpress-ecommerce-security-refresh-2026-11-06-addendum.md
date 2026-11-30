---
title: Addendum, verifications for WordPress security refresh (post 17014)
client: virtina
date: 2026-11-06
topic: Closes open items in wordpress-ecommerce-security-refresh-2026-11-06.md
audience: B2B and B2C ecommerce leaders running WordPress/WooCommerce
stage: research
slug: wordpress-ecommerce-security-refresh-addendum
---

# Addendum (read with the main notes file)

Verified 2026-11-06 by fetch:

- PHP supported versions, https://www.php.net/supported-versions.php (page snapshot dated 6 Nov 2026): 8.2 security support until 31 Dec 2026; 8.3 until 31 Dec 2027; 8.4 until 31 Dec 2028; 8.5 (released 20 Nov 2025) until 31 Dec 2029. 8.1 was not listed (already past end of life). Use: "PHP 8.2 loses security support at the end of 2026." Resolves the "PHP supported-version status not checked" item in section 10.
- Plugin and theme auto-update toggle: make.wordpress.org/core/2020/07/15/controlling-plugin-and-theme-auto-updates-ui/ (2020-07-15) says the dashboard UI arrived in WordPress 5.5 and that plugin and theme auto-updates are disabled by default. Resolves the "toggle in 5.5" unverified item. Note: this is the 5.5 default; main notes say API-flagged critical security patches can still auto-install, from developer.wordpress.org upgrading page. Do not merge the two statements without wording care.
- developer.wordpress.org hardening page: confirmed it covers least privilege only for the MySQL database user (read/write privileges) and DISALLOW_FILE_EDIT. It does NOT cover WordPress user roles. Role-based least privilege stays `[unverified in fetched sources]`; state it as Virtina judgement or check WooCommerce docs.

Still open (no Bash/curl in this run; cannot be done here):
- HTTP status and no-redirect check for the six Virtina URLs. WebFetch returned content for all six, but it follows same-host redirects. /wordpress-development (no slash) renders the same content as /wordpress/, so treat it as a redirect and do not link it. Orchestrator must curl -I each before linking.
- Inventory refresh (last_updated 2026-09-09, stale).
- Wordfence figures remain unverified at source (edge-blocked); cut them.
