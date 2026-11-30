---
description: Daily SEO research agent run (virtina, chatsku, eldercarematters; eldercareguild and tribelistings on hold). Collect onsite.so data, recover dropped keywords, pick and create content for new keywords (drafts only), check AI visibility, and update the Google Doc report.
---

# /seo-run: SEO, AEO, GEO and AI visibility run

Set up 2026-11-27 from the user's brief. It runs DAILY at 7:00 (user, 2026-11-27) via Windows Task Scheduler (`scripts/seo_run.ps1`, task `ContentIntelSEO`), and can be run by hand with `/seo-run`. Settings are in `seo/config.json`. Read it first.

The goal is to make virtina.com, chatsku.com, eldercarematters.com, eldercareguild.com and tribelistings.com visible in search (SEO), AI Overviews (AIO), generative engines (GEO) and answer engines (AEO).

## Standing decisions (user, 2026-11-27)

- **About 10 tasks per site per run, as a guide, not a quota.** Do more when a site needs it and fewer when it does not. **Every Needs Attention item is always worked or logged**, even past 10. Pick by impact from the backlog (`state.tasks` not done, recoveries, striking-distance keywords). There are no daily quotas: new keywords and new content are optional, only when they are the best use of a slot. The goal is simple: every site neat, clear, optimized, ranking higher, missed opportunities fixed. Priority order:
  1. Missed opportunities: striking-distance keywords at positions 4-20, and pages with many impressions and low CTR.
  2. Drops.
  3. Technical cleanliness: titles, metas, H1s, schema, broken links, indexing.
  4. Content refreshes.
  5. New content.
  Monitoring and the report still run every day.

- **The agent fixes, not just reports (user, 2026-11-27: "agent needs to fix it also, do tasks and add tasks done or not").** Every run turns findings into tasks and does them.
  - **On-page fixes to live pages are applied directly**: SEO title and meta (Yoast via REST on virtina and chatsku), internal links, schema, headings, technical fixes. Before each change, save the old values to `seo/backups/{date}/`. After it, verify with a `context=edit` GET and a live fetch. Never send `status` or media in a fix payload (see the `feedback_wp_update_in_place` memory). On Thrive posts (virtina), never generate new Thrive elements; body edits go through the existing block structure only.
  - **New posts and pages, and content rewrites**, go through the full pipeline. They are **PUBLISHED once every QA gate passes**, then the client's social posts go out (rainmaker: LinkedIn page 76173287). The user said on 2026-11-27: "do same as other, why you need my approval". No approval wait. A post that fails a gate stays a draft, with the blockers listed.
  - **ECM** Yoast is not REST-exposed: meta changes there go through the dashboard in Chrome. YMYL limits apply.
  - Things the agent cannot do (GA4 admin, sign-ins, CAPTCHAs) become tasks with status `needs you`.
- **Bounce limit 70%.** Bounce = 100 − GA4 engagement rate. A page is flagged when it has at least 30 sessions.
- **eldercareguild.com and tribelistings.com are ON HOLD** (`mode: hold`, user 2026-11-27). Skip them completely: no collection, no work. The report lists them as on hold. Resume only when the user gives their WordPress logins.
- **rainmaker.uno is FULL** (WP application password in `.env` as `RAINMAKER_WP_*`, `scripts/wp.py rainmaker`). It runs WordPress + Elementor 4.4.2. Blog content needs `clients/rainmaker/` style files first.
- **ImpelHub is not in scope.**

## Rules that always apply

- Every content task follows `reference/blog-writing-master-manual.md` (wins over the others), `reference/blog-standard-seo-aeo-geo-aio.md`, `reference/conversational-voice.md`, the client's `MUST-FOLLOW-RULES.md` and its `style/*.md`, plus CLAUDE.md and the memory notes. Hard client limits win, for example ECM YMYL and "no ChatSKU in Virtina".
- **Only verified data, with the tool named.** Every keyword, number and position in the report says where it came from (`onsite`, `onsite rank tracking`, `GSC via onsite`, `Ahrefs`, `Google SERP check YYYY-MM-DD`). Never estimate a search volume. If a number wasn't read, write "–".
- **Never** type passwords, complete CAPTCHAs, or sign in to anything. Ahrefs is used only if a session already exists. If Google shows a challenge, stop the SERP checks and say so in the report.
- Open a new Chrome tab for the run and close it at the end. Don't touch the user's other tabs.

## Steps

### 0b. Impact monitor (user, 2026-11-30): EVERY run

Run `.claude/commands/seo-monitor.md` steps 1 to 7: sync finished tasks, measure the checks that are due (+7/+14/+28 days) through the onsite JSON API, and record them. Impact rows go to the dashboard with the other tasks. Put an **Impact** section in the run summary: what each finished task changed in clicks, position, sessions and leads.

### 1. Collect (sites not on hold)

For each site in `seo/config.json` whose mode is not `hold`, open `https://onsite.so/sites/{onsite_slug}` and the `/ga4`, `/rank-tracking` and `/alerts` subpages. Paste `scripts/onsite_extract.js` into javascript_tool, first setting `window.__want` to the section headings you need. Read one or two sections per call, because tool output is cut off at about 1,500 characters.

- Overview: KPIs (aria-labels), events (core updates), `Pages`, `Keywords` (also click Rising / Falling), `Lost rankings`, `New rankings`, `Visits from AI answers`.
- GA4: sessions and engagement rate, site-wide and per landing page where shown. Bounce = 100 − engagement rate.
- Rank tracking: tracked keyword positions. Add the agent's worked keywords to onsite rank tracking if the UI allows it without payment. Never buy anything.
- Alerts: open alerts.

Write `seo/snapshots/{today}/{site}.json` in the schema at the top of `scripts/seo_report.py`. Give full URLs and record the comparison window.

### 2. Drops and recovery (sites not on hold)

Candidates:
- onsite `Lost rankings`
- `Falling` pages and keywords that cross the thresholds in config
- alerts
- any worked keyword whose position got 3 or more worse

For each real drop, work out why:
1. Fetch the page with curl (status, canonical, robots, title, H1, word count, last modified). `scripts/wp.py` works for WP data.
2. Check onsite Indexing for the URL.
3. Check whether a different page of ours now ranks for the query (cannibalisation).
4. Check whether a Google core update falls in the window (onsite shows the dates).
5. Look at the query's live SERP if a check is still within the limit: who outranks us now, and is there an AI Overview?

Then write the fix to `clients/{client}/output/seo-fixes/{slug}-{date}.md`, with the exact proposed changes (content, links, headings, meta, schema, technical). For report-only sites, write the cause and the suggested fix in the report only.

Add or update the entry in `seo/state/{site}.json` `recoveries`:
- `status: open`, then `fixing` once the fix is applied (or `awaiting_approval` for a drafted rewrite)
- then `recovered` once the position is back within 1 of where it was
- append the position to `history` on every run until it's recovered

Apply the fix in the same run when it is an on-page change (see standing decisions), then set the recovery to `fixing`. Content rewrites that need new facts are drafted for approval.

### 3. New keywords: NEVER SKIP (user, 2026-11-27, an extra target on top of fixes)

Every run, for every full site:
- research new keywords
- write one blog DRAFT for the best new keyword
- track every new keyword until it ranks in the top 10

Never duplicate an existing post or page.

In every end-of-run summary to the user, list each new keyword with:
- its first position, current position and change
- what was done
- anything the agent needs from the user (logins, data, approvals)

The writing manual (`reference/blog-writing-master-manual.md`) is never skipped.

(The limits are in `limits.new_keywords_per_full_site_per_run`.)

Sources, in order:
1. onsite Keywords: Rising queries, and queries at positions 5–20 with real impressions (striking distance).
2. Ahrefs, if signed in.
3. Google SERP checks.

Take both short-tail and long-tail. Each keyword must:
- fit what the client sells (see the `feedback_topic_must_fit_product` memory)
- not already be owned by an existing post or page. Check `/wp-json/wp/v2/posts?search=` and `/pages?search=`, read the H2s of the nearest posts, and check the inventories.

Decide **blog or page** by intent: informational or comparison → blog; commercial or service → page.

Record each keyword in `state.keywords`: keyword, source, kind (short/long), intent, target_url (planned), status `planned`, baseline position from onsite, and a dated action.

### 4. Content (full sites only, up to `limits.new_content_per_full_site_per_run`)

Take the best `planned` keyword per site through the normal pipeline: researcher, then analyzer, then creator, then publisher. Pass the client slug and tell each agent to read the master manual, the conversational voice reference and MUST-FOLLOW-RULES first.

- The analyzer decides whether supporting content is needed (FAQ section, related post, internal links to and from existing pages). Supporting pieces count toward the limit, or wait for the next run.
- Publish as a **WordPress draft** only, then run `scripts/seo_audit.py` and the client's QA gate.
- Record it in `state.content` with the preview link and `status: awaiting approval`. Set the keyword to `drafted`.
- Social posting does not happen for drafts. When the user approves and it goes live, the normal social rules apply.

When a draft goes live (approved), set the keyword to `live` and track its position every run.

### 5. AI visibility (up to `limits.serp_checks_per_site_per_run` per site)

For worked and recovering keywords, search Google in the run tab and record:
- whether an AI Overview appears and whether our domain is cited in it
- People Also Ask questions, which also feed FAQ ideas
- our organic position

Also record onsite "Visits from AI answers" (ChatGPT, Perplexity and others as referrers). Save these in the snapshot `ai` block, as `{query, feature, result, checked}`.

### 5b. Task log (every site not on hold)

Every action in steps 2 to 5 is written to `seo/state/{site}.json` `tasks` as `{date, task, page, result, status}`, where status is `done`, `not done` (say why and when it will be done), `in progress` or `needs you`. Tasks left `not done` on the previous run are carried forward and worked first. The report shows today's tasks in the "Tasks: done or not done" table at the top.

### 6. Report

```
python scripts/seo_report.py {today}
powershell -NoProfile -STA -File scripts/seo_clip.ps1 seo/reports/report-{today}.html
```

Then open the Doc (`report_doc` in config) in the run tab, click into the body, press Ctrl+A then Ctrl+V, wait, and check that the title heading is at the top and the "Needs Attention" heading is present. The Doc is fully replaced each run. History is kept in `seo/reports/` and the Doc's version history.

### 6b. Task dashboard (user, 2026-11-27): fill it EVERY run

The user's dashboard is https://seo-dashboard-e8hw.onrender.com/ (`task_dashboard` in config). It is already signed in in Chrome. If it shows a login page, do not type a password: add a `needs you` task and say so in the log.

Open it in the run tab and use javascript_tool with same-origin `fetch` (the session cookie does the auth):
- `GET /api/tasks?site={Name}` lists existing tasks, each with an `id`, `date` and `status`.
- `POST /api/tasks` with JSON `{site, type, keyword, url, status, note, pos_before, pos_after}` adds a task. Leave the date out; the server stamps it.
  - `site`: Virtina, ChatSKU, ECM, Elder Care Guild, Tribe Listings or Rainmaker.
  - `type`: New blog, New page, Supporting content, Keyword recovery, Bounce fix or Alert.
  - `status`: Planned, In progress, Draft ready, Done, Open or Resolved.
- `POST /api/tasks/update` with `{id, status}` changes the status of an existing task. When a carried-forward task changes (for example Planned to Done, or an alert to Resolved), update that row. Do not add a duplicate: match on site, type, keyword and url first.

Map every entry in today's `state.tasks` to a dashboard row:
- on-page fix: `Keyword recovery`
- new section or links: `Supporting content`
- new post: `New blog` (status `Draft ready` once the WP draft exists, with the preview link in `url`)
- service page: `New page`
- bounce work: `Bounce fix`
- threshold breaches: `Alert` (`Open`, then `Resolved` once back under the limit)

**Every row needs a link the user can click (user, 2026-11-30).** Use the `url` field:
- a live page: its URL
- a WordPress draft: its edit link (`/wp-admin/post.php?post=ID&action=edit`)
- a draft section or refresh of a Thrive page: the live page it will go into. The user does not want Google Docs

Never leave a new blog, page or draft row without a link. `/api/tasks/update` accepts `url`.

Put the positions in `pos_before` and `pos_after`. The API accepts decimals such as "10.7"; the by-hand form only accepts whole numbers. `note` says what was done, plainly, with the source.

After posting, reload the page and check that "Tasks today" matches. Keep the dashboard row `id` in the state task (`dash_id`) so later runs can update it.

**Dashboard v2 (seen 2026-11-30): three tabs.**
- **My daily tasks** reads `/api/tasks`, as above.
- **Manually added tasks** shows rows that have an `owner` field (`Agent` or `Me`). `POST /api/tasks` accepts `owner`, but `/api/tasks/update` cannot change it. Rows from the user's own task lists carry `owner` in `seo/state/*.json`, and `scripts/dashboard_rows.py` sends it. Do the `Agent` rows and leave the `Me` rows to the user.
- **Improvements** reads `GET/POST /api/improvements` with `{site, title, why, impact: High|Medium|Low, keyword, url}`. Status runs Suggested, then Approved, In progress, Done or Skipped, changed through `/api/improvements/update`. Every impact-monitor "next step" goes there as an improvement. They are also saved in `seo/state/_improvements.json`, so they can be re-posted after a wipe.

There is no delete endpoint. To retire a row, set it to `Resolved` with a note that starts with `[moved]` or `[test row, ignore]`.

**Data loss (2026-11-27):** the Render free instance restarts when idle and wiped all saved tasks once. At the start of every run, GET the tasks for each site. If rows from `seo/state/*.json` `tasks` are missing, re-post them first. Local state is the source of truth.

Note (2026-11-27): `/api/overview` returns `No such file: /app/credentials.json` for every site. The dashboard's own server-side data feed is not configured. That is on the dashboard host, not the agent.

### 7. Log and finish

Write `seo/runs/{today}.md` with:
- what was collected
- drops found and fixes written
- keywords added
- drafts created, with links
- anything skipped and why (Ahrefs not signed in, a CAPTCHA, a tool error)

A step that errors is a failure, never a pass (see the `feedback_qa_script_silent_crash` memory). Close the run tab. End with a short summary.

## Manual tasks (user, 2026-11-27)
Tasks the user gives from a sheet (first: chatsku_task_list, 26 ChatSKU AI-visibility tasks) live in `seo/state/{site}.json` `tasks` with `"manual": true` and a note starting `Manual #N:`. They are re-synced to the dashboard like every other row. Each run, work the ones the agent can do (pages, schema, FAQ blocks, prompt re-runs, Brand Radar tracking) and update their status; account sign-ups, reviews, outreach and press stay with the user. #3a G2 profile is DONE (user confirmed); never report G2 as missing.
- **Every run (dashboard v2):** GET `/api/tasks`. Every row with `owner: "Agent"` that isn't Done or Resolved is work for this run, including rows the user creates in "Manually added tasks". Add any new one to the state file (keep its `owner`), do it, then set its status. Rows with `owner: "Me"` belong to the user. Only report on them; don't do them.
