---
description: Impact monitor. Measures what each finished SEO task changed afterwards (Google clicks, impressions, position, Google sessions, leads) at +7, +14 and +28 days, and reports it on the task dashboard.
---

# /seo-monitor: did the work pay off?

Started by the user on 2026-11-30: "monitor the work that we have done... see what improvement that brings after that particular task is done, for example an edit to a page: what improvement it brings in the next week or so, traffic, leads".

It runs inside every daily `/seo-run` (step 0b) and can be run on its own with `/seo-monitor`.

## What it measures

For every task in `seo/state/*.json` that is `done` and changed something on a page, the monitor checks at **+7, +14 and +28 days** after the change. The comparison is with the same number of days just before the change, and the change day itself is left out of both windows.

| Scope | Used for | Judged on |
|---|---|---|
| `page` | edits to an existing URL (title, meta, H1, links, sections, schema) | Search clicks, impressions and position for that page, before vs after. **Lift** = page change % minus whole-site change %, so a season or core update is not credited to the task. |
| `new` | a new blog or page (it has no "before") | First N days: is it in Google, its position, impressions and clicks. |
| `site` | site-wide changes (for example rainmaker's external links in a new tab) | Whole-site clicks and impressions, before vs after. |

Every check also records **Google (organic) sessions and leads for the whole site**. Leads are GA4 key events, for example Virtina's `form_submit___all_thankyou`. onsite does not split leads by page, so a lead is never credited to one task. Report them as "site leads in the same window".

Verdicts:
- `Improved`, `Worse` or `Mixed`: a page counts as Improved when its click lift is at least +20% and at least 3 more clicks, or its position moved up at least 1.0 on 50 or more impressions. Worse is the same, in the other direction.
- `No clear change yet`
- `Too little data to judge`
- for new URLs: `Not showing in Google yet`, `Showing in Google ... no clicks yet` or `Getting traffic`

Never round a small number into a claim. With 2 clicks before and 4 after, say exactly that.

## Data source

The data comes from onsite.so's own JSON API, through the signed-in Chrome tab, with a same-origin `fetch`:
- `/v1/sites` maps an onsite slug to its site id.
- `/v1/sites/{id}/daily` gives whole-site clicks and impressions by day.
- `/v1/sites/{id}/breakdown/page?dim=page&from=&to=&offset=&limit=100` gives each page's clicks, impressions and position for any window. The maximum limit is 100, so it pages through.
- `/v1/sites/{id}/ga4/organic?from=&to=` gives Google sessions and key events by day.

Search data in onsite ran 1 day behind on 2026-11-30, so a check waits 2 days after its window ends (`LAG_DAYS`). This Chrome profile's Search Console account has none of these properties, so do not use the GSC UI.

## Steps

1. `python scripts/monitor.py sync` adds newly finished tasks to `seo/monitor/watchlist.json`.
   - Work done outside the state files can be added with `python scripts/monitor.py add URL YYYY-MM-DD SITE page|new|site "Task text"`.
   - A state task can be forced in or out with `"monitor": true/false`.
2. `python scripts/monitor.py due` prints the checks that are due today, as a JSON list with one object per site. If it prints `[]`, skip to step 5.
3. Open any onsite.so page in the run tab. In javascript_tool, set `window.__mon = <one site object from step 2>`, then paste `scripts/monitor_collect.js`. Run one site per call, because tool output is cut off at about 1,500 characters. Save the returned JSON to `seo/monitor/collected-{today}.json`, as a list of the site results.
4. `python scripts/monitor.py record seo/monitor/collected-{today}.json` computes the verdicts.
5. `python scripts/monitor.py report` does three things:
   - It writes `seo/monitor/impact-{today}.md`.
   - It adds one task per check to the state files: `Impact +7d: <task>`, with the verdict, the numbers and any next step. A check with a next step is `needs you` (Open on the dashboard). Improved or getting traffic is `done`. Anything else is `in progress`.
   - It prints the `needs_action` list.
6. Post the new impact rows to the dashboard with the same sync as seo-run step 6b (`scripts/dashboard_rows.py`).
7. Act on `needs_action` inside the same run when it is the agent's job, for example a new post not indexed after a week:
   - check the WP status and Yoast robots
   - check the sitemap
   - add internal links from related posts

   Request indexing needs Search Console, which is the user's job.
8. Post each `needs_action` item and each clear opportunity (for example position 4 to 10 with no clicks) to the dashboard **Improvements** tab: `POST /api/improvements {site,title,why,impact,keyword,url}`. Add it to `seo/state/_improvements.json` too. Act on the items the user Approves in the next run.
9. In the run summary and report, add an **Impact** section: what improved, what didn't, and the site leads in the window.

## Notes from the first run (2026-11-30)

- First checks, +7 days, for the 2026-11-20 posts:
  - **Virtina 44254 eLogic:** in Google at position 16.5, 8 impressions, 0 clicks.
  - **ECM 284726 hearing loss:** position 6.2, 21 impressions, 0 clicks.
  - **ChatSKU 4427 Intercom Fin:** not in Google yet. WP shows it as published, index/follow, correct canonical, and it is in the post sitemap. It is waiting on indexing.
- Over the same week, Virtina's Google sessions fell from 334 to 224 and its leads from 3 to 0. That was site-wide, not caused by one task.
